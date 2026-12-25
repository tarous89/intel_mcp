"""New TrialAgents Intel forwarding: /intel/claude, /intel/chatgpt and their resource metadata go to the shared web service.
"""
import asyncio

import httpx
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route

from intel_mcp.intel_next_ingress import IntelNextIngress

seen = []


def upstream(request: httpx.Request) -> httpx.Response:
    seen.append(request)
    if request.url.path.startswith("/.well-known/"):
        return httpx.Response(200, headers={"content-type": "application/json"},
                              stream=httpx.ByteStream(b'{"resource": "https://mcp.trialagents.com/intel/claude"}'))
    if "authorization" not in request.headers:
        return httpx.Response(401, headers={"www-authenticate": 'Bearer resource_metadata="x"', "set-cookie": "a=b"}, stream=httpx.ByteStream(b""))
    return httpx.Response(200, headers={"content-type": "text/event-stream", "x-internal": "1"}, stream=httpx.ByteStream(b"data: {}\n\n"))


shared = Starlette(routes=[Route("/mcp", lambda r: PlainTextResponse("shared"), methods=["POST"])])


def call(method, path, **kw):
    async def go():
        app = IntelNextIngress(shared, transport=httpx.MockTransport(upstream))
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://mcp.trialagents.com") as c:
            return await c.request(method, path, **kw)
    return asyncio.run(go())


def test_forwards_the_exact_new_paths_only():
    seen.clear()
    assert call("POST", "/mcp").text == "shared"
    assert call("POST", "/intel/claude/extra").status_code == 404
    assert not seen
    meta = call("GET", "/.well-known/oauth-protected-resource/intel/claude")
    assert meta.json()["resource"].endswith("/intel/claude")
    assert str(seen[-1].url) == "http://intel-agent-app:10000/.well-known/oauth-protected-resource/intel/claude"



def test_forwards_the_chatgpt_paths_the_same_way():
    seen.clear()
    assert call("POST", "/intel/chatgpt/extra").status_code == 404
    assert not seen
    call("GET", "/.well-known/oauth-protected-resource/intel/chatgpt")
    assert str(seen[-1].url) == "http://intel-agent-app:10000/.well-known/oauth-protected-resource/intel/chatgpt"
    r = call("POST", "/intel/chatgpt", content=b"{}", headers={"authorization": "Bearer t"})
    assert r.status_code == 200 and str(seen[-1].url) == "http://intel-agent-app:10000/intel/chatgpt"
    assert call("PUT", "/intel/chatgpt").status_code == 405


def test_passes_auth_and_mcp_headers_and_drops_the_rest():
    seen.clear()
    r = call("POST", "/intel/claude", content=b'{"jsonrpc":"2.0"}', headers={
        "authorization": "Bearer t", "mcp-protocol-version": "2025-11-25", "cookie": "s=1", "x-forwarded-for": "1.2.3.4",
        "content-type": "application/json"})
    assert r.status_code == 200 and r.text == "data: {}\n\n" and "x-internal" not in r.headers
    sent = seen[-1].headers
    assert sent["authorization"] == "Bearer t" and sent["mcp-protocol-version"] == "2025-11-25"
    assert "cookie" not in sent and "x-forwarded-for" not in sent and seen[-1].content == b'{"jsonrpc":"2.0"}'
    r = call("POST", "/intel/claude", content=b"{}")
    assert r.status_code == 401 and "www-authenticate" in r.headers and "set-cookie" not in r.headers


def test_methods_size_and_upstream_errors():
    assert call("PUT", "/intel/claude").status_code == 405
    assert call("POST", "/.well-known/oauth-protected-resource/intel/claude").status_code == 405
    assert call("POST", "/intel/claude", content=b"x" * 1_500_001).status_code == 413
    assert call("POST", "/intel/claude", content=b"x" * 900_000, headers={"authorization": "Bearer t"}).status_code == 200

    def down(request):
        raise httpx.ConnectError("down")

    async def go():
        app = IntelNextIngress(shared, transport=httpx.MockTransport(down))
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://x") as c:
            return await c.post("/intel/claude")
    assert asyncio.run(go()).status_code == 502



def test_the_production_app_is_wrapped():
    from intel_mcp import bootstrap
    layers, app = [], bootstrap.app
    while app is not None:
        layers.append(type(app))
        app = getattr(app, "app", None)
    assert IntelNextIngress in layers
