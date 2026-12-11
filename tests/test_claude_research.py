"""Claude endpoint (/claude/mcp): Claude-facing text, and no change to the ChatGPT endpoint."""
import asyncio
import json
import re
from types import SimpleNamespace

import pytest

from intel_mcp import claude_research, research_server
from intel_mcp.claude_research import (
    PARAMETER_TEXT, RESULT_TEXT, TOOL_TEXT, _claude_value, apply_claude_text, claude_results,
    create_claude_research_server,
)
from intel_mcp.research_presentation import RESEARCH_WORKFLOW

SETTINGS = SimpleNamespace(mcp_public_resource_url='https://mcp.synthetic.invalid/mcp',
                           oauth_authorization_server_url='https://app.synthetic.invalid')
DIRECTIVE = re.compile(r"\b(Do not|Never call|Always|You must|Keep chat|Present ONLY|in chat)\b")


def _chatgpt():
    return research_server.create_research_server(SETTINGS, lambda: None, lambda: None)


def _listing(server):
    tools = asyncio.run(server.list_tools())
    return {
        'instructions': server._lowlevel_server.instructions,
        'middleware': [getattr(m, '__name__', type(m).__name__) for m in server._lowlevel_server.middleware],
        'tools': {t.name: t.model_dump(by_alias=True, exclude_none=True) for t in tools},
    }


def test_chatgpt_endpoint_is_identical_before_and_after_claude_is_built():
    before_server, *_ = _chatgpt()
    before = json.dumps(_listing(before_server), sort_keys=True)
    create_claude_research_server(SETTINGS, lambda: None, lambda: None, research_server.ResearchStore(lambda: None))
    after_server, *_ = _chatgpt()
    # Same ChatGPT instance and a freshly built one both keep the original text.
    assert json.dumps(_listing(before_server), sort_keys=True) == before
    assert json.dumps(_listing(after_server), sort_keys=True) == before
    assert before_server._lowlevel_server.instructions == RESEARCH_WORKFLOW
    assert research_server.ResearchStore.__name__ == 'ResearchStore'


def test_claude_instance_shares_the_research_store(monkeypatch):
    built = []
    real = research_server.ResearchStore
    store = real(lambda: None)
    monkeypatch.setattr(research_server, 'ResearchStore', lambda f: built.append(f) or real(f))
    create_claude_research_server(SETTINGS, lambda: None, lambda: None, store)
    assert built == []
    # The workspace memory gate is the store's own, so both endpoints share one budget.
    assert hasattr(store, '_workspace_memory_lock')


def test_claude_tools_have_titles_and_descriptive_text():
    server, _auth, resource, challenge = create_claude_research_server(SETTINGS, lambda: None, lambda: None, research_server.ResearchStore(lambda: None))
    assert resource == 'https://mcp.synthetic.invalid/claude/mcp'
    assert '/claude/.well-known/oauth-protected-resource' in challenge
    listing = _listing(server)
    assert set(listing['tools']) == set(TOOL_TEXT)
    for name, tool in listing['tools'].items():
        assert (tool['title'], tool['description']) == TOOL_TEXT[name]
        assert not DIRECTIVE.search(tool['description']), name
        assert 'ChatGPT' not in tool['description'], name
        schema = json.dumps(tool['inputSchema'])
        for old in PARAMETER_TEXT:
            assert json.dumps(old)[1:-1] not in schema, (name, old[:40])
    assert listing['instructions'] == claude_research.CLAUDE_INSTRUCTIONS
    assert 'ChatGPT' not in listing['instructions'] and not DIRECTIVE.search(listing['instructions'])
    assert listing['middleware'][-1] == 'claude_results'


def test_unreviewed_tool_fails_claude_startup():
    server, *_ = _chatgpt()

    @server.tool()
    def unreviewed_tool() -> str:
        """Unreviewed."""
        return ''

    with pytest.raises(RuntimeError, match='unreviewed_tool'):
        apply_claude_text(server)


def test_results_keep_data_and_drop_directives():
    payload = {
        'selection_id': 's1',
        'presentation': {'tool': 'publish_research_workspace', 'selection_id': 's1',
                         'instruction': next(k for k, v in RESULT_TEXT.items() if v is None)},
        'discovery_guidance': {'status': 'within_target',
                               'next_step': next(k for k in RESULT_TEXT if k.startswith('Discovery is ready')),
                               'presentation': next(k for k in RESULT_TEXT if k.startswith('After broadening'))},
        'rows': [1, 2],
    }
    out = _claude_value(payload)
    assert out['presentation'] == {'tool': 'publish_research_workspace', 'selection_id': 's1'}
    assert out['discovery_guidance'] == {'status': 'within_target',
                                         'next_step': RESULT_TEXT[payload['discovery_guidance']['next_step']]}
    assert out['rows'] == [1, 2] and out['selection_id'] == 's1'

    async def call_next(_ctx):
        return {'structuredContent': payload, 'content': [{'type': 'text', 'text': json.dumps(payload)}]}

    result = asyncio.run(claude_results(SimpleNamespace(method='tools/call'), call_next))
    assert result['structuredContent'] == out
    assert json.loads(result['content'][0]['text']) == out


def test_enabled_app_serves_claude_and_leaves_research_unchanged():
    import os
    import subprocess
    import sys
    script = '''
import json
from starlette.testclient import TestClient
from intel_mcp.bootstrap import app

def tools(client, path):
    response = client.post(path, headers={'Accept': 'application/json, text/event-stream'},
                           json={'jsonrpc': '2.0', 'id': 1, 'method': 'tools/list', 'params': {}})
    assert response.status_code == 200, response.text
    if response.headers['content-type'].startswith('text/event-stream'):
        payload = json.loads(next(l[6:] for l in response.text.splitlines() if l.startswith('data: ')))
    else:
        payload = response.json()
    return {tool['name']: tool for tool in payload['result']['tools']}

with TestClient(app) as client:
    research = client.get('/.well-known/oauth-protected-resource/research/mcp').json()
    assert research['resource'].endswith('/research/mcp')
    for path in ('/.well-known/oauth-protected-resource/claude/mcp', '/claude/.well-known/oauth-protected-resource'):
        claude = client.get(path)
        assert claude.status_code == 200, claude.text
        assert claude.json()['resource'].endswith('/claude/mcp')
        assert claude.json()['authorization_servers'] == research['authorization_servers']
    chatgpt_tools = tools(client, '/research/mcp')
    claude_tools = tools(client, '/claude/mcp')
    assert set(chatgpt_tools) == set(claude_tools) and len(claude_tools) == 38
    assert 'access_info.message' in chatgpt_tools['rank_research_entities']['description']
    assert all(t.get('title') for t in claude_tools.values())
    assert claude_tools['rank_research_entities']['description'].startswith('Ranks the CROs')
    for name, tool in claude_tools.items():
        assert tool['securitySchemes'] == chatgpt_tools[name]['securitySchemes']
        assert tool['_meta'] == chatgpt_tools[name]['_meta']
        assert tool['annotations'] == chatgpt_tools[name]['annotations']
'''
    env = {**os.environ, 'MCP_RESEARCH_ENABLED': 'true', 'MCP_CLAUDE_ENABLED': 'true',
           'MCP_ALLOWED_HOSTS': 'testserver', 'MCP_INBOUND_SERVICE_TOKEN': 'synthetic-only'}
    result = subprocess.run([sys.executable, '-c', script], env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_disabled_app_has_no_claude_endpoint():
    import os
    import subprocess
    import sys
    script = '''
from starlette.testclient import TestClient
from intel_mcp.bootstrap import app
with TestClient(app) as client:
    assert client.get('/.well-known/oauth-protected-resource/claude/mcp').status_code != 200 or \\
        not client.get('/.well-known/oauth-protected-resource/claude/mcp').json().get('resource', '').endswith('/claude/mcp')
    response = client.post('/claude/mcp', json={})
    assert response.status_code in (401, 404), response.status_code
'''
    env = {**os.environ, 'MCP_RESEARCH_ENABLED': 'true', 'MCP_CLAUDE_ENABLED': 'false',
           'MCP_ALLOWED_HOSTS': 'testserver', 'MCP_INBOUND_SERVICE_TOKEN': 'synthetic-only'}
    result = subprocess.run([sys.executable, '-c', script], env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


# --- Inline workspace in Claude and the newest-first 800 cap --------------------

def _http(server):
    from mcp.server.transport_security import TransportSecuritySettings
    from starlette.testclient import TestClient
    app = server.streamable_http_app(stateless_http=True, transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False))
    client = TestClient(app)

    def call(method, params):
        response = client.post('/mcp', headers={'Accept': 'application/json, text/event-stream'},
                               json={'jsonrpc': '2.0', 'id': 1, 'method': method, 'params': params})
        assert response.status_code == 200, response.text
        if response.headers['content-type'].startswith('text/event-stream'):
            return json.loads(next(l[6:] for l in response.text.splitlines() if l.startswith('data: ')))['result']
        return response.json()['result']
    return client, call


def _ui_metas(call):
    listed = call('resources/list', {})['resources']
    metas = {r['uri']: r.get('_meta') for r in listed}
    for uri in metas:
        metas[uri] = (metas[uri], call('resources/read', {'uri': uri})['contents'][0].get('_meta'))
    return metas


def test_claude_ui_resources_omit_chatgpt_domain_and_chatgpt_keeps_it():
    chatgpt, *_ = _chatgpt()
    claude, *_ = create_claude_research_server(SETTINGS, lambda: None, lambda: None,
                                               research_server.ResearchStore(lambda: None))
    client_a, call_a = _http(chatgpt)
    client_b, call_b = _http(claude)
    with client_a, client_b:
        chatgpt_metas, claude_metas = _ui_metas(call_a), _ui_metas(call_b)
    assert set(chatgpt_metas) == set(claude_metas) and chatgpt_metas
    for uri, (listed, read) in chatgpt_metas.items():
        assert listed['ui']['domain'] == read['ui']['domain'] == research_server.UI_DOMAIN, uri
        for meta in claude_metas[uri]:
            assert 'domain' not in meta['ui'], uri
            # Everything else, including the sandbox CSP, is unchanged.
            expected = {**listed, 'ui': {k: v for k, v in listed['ui'].items() if k != 'domain'}}
            assert meta == expected, uri


CRITERIA = {'base': {}, 'base_text': {'fields': ['title'], 'terms': ['oncology']},
            'entity_type': 'sites', 'as_of': '2026-11-08'}


def _search_ctx(criteria):
    return SimpleNamespace(method='tools/call', params={'name': 'search_research_trials',
                                                        'arguments': {'criteria': criteria}})


def _ok(count, cap=None):
    payload = {'selection_id': f's{count}-{cap}', 'cohort': {'counts': {'base': count}}}
    return {'structuredContent': payload, 'content': [{'type': 'text', 'text': json.dumps(payload)}]}


TOO_LARGE = {'isError': True, 'content': [{'type': 'text', 'text': 'Error executing tool search_research_trials: '
                                           'COHORT_TOO_LARGE: Narrow base criteria; no partial ranking was produced.'}]}
BYTES = {'isError': True, 'content': [{'type': 'text', 'text': 'Error executing tool search_research_trials: '
                                       'COHORT_BYTES_EXCEEDED: Narrow the cohort; no partial ranking was produced.'}]}


def _run_cap(matching, criteria=CRITERIA, fits=1000):
    """Fake shared engine: `matching` trials, of which at most `fits` fit the size limit."""
    import dataclasses
    calls = []

    @dataclasses.dataclass
    class Ctx:
        method: str
        params: dict

    async def call_next(ctx):
        crit = ctx.params['arguments']['criteria']
        calls.append(crit.get('max_recent_trials'))
        cap = crit.get('max_recent_trials')
        n = min(matching, cap) if cap else matching
        if n > 1000:
            return TOO_LARGE
        return BYTES if n > fits else _ok(n, cap)
    ctx = Ctx(**vars(_search_ctx(criteria)))
    return asyncio.run(claude_research.claude_recent_cap(ctx, call_next)), calls


def test_large_claude_search_returns_latest_800_in_one_search():
    result, calls = _run_cap(1621)
    assert calls == [800]
    cap = result['structuredContent']['recent_cap']
    assert cap['applied'] is True and cap['max_recent_trials'] == 800 and cap['matching_trials'] is None
    assert cap['matching_trials_label'] == 'at least 800'
    assert not result.get('isError') and result['structuredContent']['selection_id'] == 's800-800'
    assert json.loads(result['content'][0]['text'])['recent_cap'] == cap


def test_claude_search_of_exactly_800_is_reported_as_capped():
    result, calls = _run_cap(800)
    assert calls == [800] and result['structuredContent']['recent_cap']['max_recent_trials'] == 800


@pytest.mark.parametrize('matching', [12, 799])
def test_claude_search_below_800_returns_the_uncapped_selection(matching):
    result, calls = _run_cap(matching)
    assert calls == [800, None]
    assert result['structuredContent']['selection_id'] == f's{matching}-None'
    assert 'recent_cap' not in result['structuredContent']


def test_cap_steps_down_when_800_records_exceed_the_size_limit():
    result, calls = _run_cap(1621, fits=650)
    assert calls == [800, 600]
    cap = result['structuredContent']['recent_cap']
    assert cap['max_recent_trials'] == 600 and result['structuredContent']['selection_id'] == 's600-600'
    assert 'latest 600' in cap['description'] and 'exceeded the size limit' in cap['description']


def test_every_cap_over_the_size_limit_returns_the_error():
    result, calls = _run_cap(1621, fits=100)
    assert result is BYTES and calls == [800, 600, 400, 250]


def test_explicit_recent_cap_and_other_errors_are_unchanged():
    criteria = {**CRITERIA, 'max_recent_trials': 500}
    result, calls = _run_cap(1621, criteria)
    assert calls == [500] and 'recent_cap' not in result['structuredContent']

    async def busy(_ctx):
        return other
    other = {'isError': True, 'content': [{'type': 'text', 'text': 'RESEARCH_BUSY: retry shortly.'}]}
    import dataclasses

    @dataclasses.dataclass
    class Ctx:
        method: str
        params: dict
    assert asyncio.run(claude_research.claude_recent_cap(Ctx(**vars(_search_ctx(CRITERIA))), busy)) is other


def test_chatgpt_search_still_rejects_over_limit_without_rerun():
    from intel_mcp.selection import SelectionError
    criteria_seen = []

    def build(server_factory):
        store = research_server.ResearchStore(lambda: None)

        async def search(criteria):
            criteria_seen.append(criteria.max_recent_trials)
            raise SelectionError('COHORT_TOO_LARGE: Narrow base criteria; no partial ranking was produced.')
        store.search = search
        return server_factory(store)

    chatgpt = build(_chatgpt_with_store)
    client, call = _http(chatgpt)
    with client:
        result = call('tools/call', {'name': 'search_research_trials', 'arguments': {'criteria': CRITERIA}})
    assert result['isError'] is True and 'COHORT_TOO_LARGE' in result['content'][0]['text']
    assert criteria_seen == [None]

    criteria_seen.clear()
    claude, *_ = build(lambda store: create_claude_research_server(SETTINGS, lambda: None, lambda: None, store))
    client, call = _http(claude)
    with client:
        call('tools/call', {'name': 'search_research_trials', 'arguments': {'criteria': CRITERIA}})
    assert criteria_seen == [800]


def _chatgpt_with_store(store):
    original = research_server.ResearchStore
    research_server.ResearchStore = lambda _f: store
    try:
        return research_server.create_research_server(SETTINGS, lambda: None, lambda: None)[0]
    finally:
        research_server.ResearchStore = original



def test_claude_text_states_people_data_source_basis_and_opt_out():
    # Directory policy: a product returning named people's business contacts states, in its
    # server and tool text too, where the data comes from, the legal basis and how to opt out.
    text = claude_research.CLAUDE_INSTRUCTIONS
    assert 'public EU CTIS records' in text and 'Article 6(1)(f) GDPR' in text
    assert 'contact@trialagents.com' in text and 'Remove my details' in text
    for name in ('rank_research_entities', 'prepare_research_workspace', 'publish_research_workspace'):
        assert 'contact@trialagents.com' in TOOL_TEXT[name][1], name
    # The ChatGPT endpoint text is not changed.
    server, *_ = _chatgpt()
    assert 'contact@trialagents.com' not in server._lowlevel_server.instructions
    assert all('contact@trialagents.com' not in (t.description or '') for t in asyncio.run(server.list_tools()))
