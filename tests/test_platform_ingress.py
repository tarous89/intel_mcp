import unittest
from unittest.mock import patch

import httpx
from intel_mcp.platform_ingress import PlatformIngress, DISCOVERIES, RESOURCES, MAX_BODY


class PlatformForwarding(unittest.IsolatedAsyncioTestCase):
    async def test_disabled_preview_and_busy_never_interfere_with_siblings(self):
        requests = []

        async def upstream(request):
            requests.append(request)
            return httpx.Response(401, stream=httpx.ByteStream(b""))

        async def sibling(scope, receive, send):
            from starlette.responses import Response
            await Response(status_code=204)(scope, receive, send)

        for mode in (None, "false", "TRUE", "preview"):
            with patch.dict("os.environ", {} if mode is None else {"PLATFORM_ENABLED": mode}, clear=True):
                app = PlatformIngress(sibling, transport=httpx.MockTransport(upstream))
            self.addAsyncCleanup(app.client.aclose)
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://mcp.trialagents.com") as client:
                response = await client.post("/platform/chatgpt", headers={"Authorization": "Bearer synthetic"}, content=b"private")
                self.assertEqual(response.status_code, 401 if mode == "preview" else 404)
                async with app.capacity, app.capacity:
                    for path in ("/mcp", "/pipeline/chatgpt", "/outsource/claude", "/ctis/claude", "/feasibility/claude", "/fundraise/chatgpt"):
                        self.assertEqual((await client.get(path)).status_code, 204)
                    if mode == "preview":
                        self.assertEqual((await client.get("/platform/claude")).status_code, 503)
        self.assertEqual(len(requests), 1)
        self.assertNotIn("authorization", requests[0].headers)
        self.assertEqual(requests[0].content, b"")

    @patch.dict("os.environ", {"PLATFORM_ENABLED": "true"})
    async def test_forwarding(self):
        requests = []

        async def upstream(request):
            requests.append(request)
            return httpx.Response(200, stream=httpx.ByteStream(b'{"ok":true}'), headers={
                "Set-Cookie": "shared=never", "WWW-Authenticate": "Bearer", "X-Private": "no",
            })

        async def other(scope, receive, send):
            from starlette.responses import Response
            await Response(status_code=418)(scope, receive, send)

        app = PlatformIngress(other, transport=httpx.MockTransport(upstream))
        self.addAsyncCleanup(app.client.aclose)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                     base_url="https://mcp.trialagents.com") as client:
            for path in sorted(RESOURCES | DISCOVERIES):
                response = await client.get(path, headers={
                    "Cookie": "secret=never", "Authorization": "Bearer test", "X-Secret": "hidden",
                })
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.headers["www-authenticate"], "Bearer")
                self.assertNotIn("set-cookie", response.headers)
                self.assertNotIn("x-private", response.headers)
                self.assertEqual(requests[-1].url.path, path)
                self.assertEqual(requests[-1].headers["authorization"], "Bearer test")
                self.assertNotIn("cookie", requests[-1].headers)
                self.assertNotIn("x-secret", requests[-1].headers)
            self.assertEqual((await client.post("/platform/claude", content=b"test")).status_code, 200)
            self.assertEqual(requests[-1].content, b"test")
            self.assertEqual((await client.post(sorted(DISCOVERIES)[0])).status_code, 405)
            self.assertEqual((await client.put("/platform/chatgpt")).status_code, 405)
            self.assertEqual((await client.get("/platform/chatgpt/other")).status_code, 418)
            self.assertEqual((await client.post("/platform/chatgpt", content=b"x" * (MAX_BODY + 1))).status_code, 413)
            self.assertEqual(len(requests), 5)
