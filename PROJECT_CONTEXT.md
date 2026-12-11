# Claude endpoint people-data disclosure — 2026-12-11

The directory refused 0.1.10 partly because tool descriptions did not state the data source, legal basis and opt-out for named people. The Claude endpoint (/claude/mcp) instructions now carry a "People named in results" paragraph (public EU CTIS records only, contact details on explicit request, legitimate interests Art. 6(1)(f) GDPR by Atlas Consulting, removal via contact@trialagents.com subject "Remove my details"), and rank_research_entities, prepare_research_workspace and publish_research_workspace carry one sentence on it. claude_research.py only; the ChatGPT endpoint listing (instructions, 38 tools, schemas, annotations) is byte-identical, checked by hash and test. The plugin folder (0.1.11, under appeal) is unchanged.

# Claude plugin people-data disclosure and rename — 2026-12-09

The directory refused 0.1.10 (ea61ed3): the product returns named people's business contact channels, and the listing, README and tool descriptions did not state the data source, the legal basis and how a listed person opts out (a privacy-policy link alone was not counted). 0.1.11 adds a README section "People named in results: sources, legal basis and opt-out": public EU CTIS records only, masked by default; legitimate interests (Article 6(1)(f) GDPR) confirmed by the owner with Atlas Consulting as the responsible company; removal by email to contact@trialagents.com, which is also the plugin's support and author address (subject "Remove my details") or post to Atlas Consulting. Owner renamed the plugin displayName to "TrialAgents Intel" and asked for the ChatGPT plugin's descriptions: manifest description is the ChatGPT description, README intro is the ChatGPT longDescription. Plugin name `trialagents` (skill namespace) unchanged. Server, tools, ChatGPT plugin and App unchanged; the website privacy policy does not yet state a legal basis.

# Claude plugin author — 2026-11-08

Owner chose author.name "TrialAgents" for the Claude plugin (0.1.9); the README still names Atlas Consulting as operator. ChatGPT plugin publisher (Atlas Consulting) unchanged.

# Claude plugin icon re-encoded — 2026-11-08

After stripping metadata, the portal still flagged a download-and-run pattern in icon.png: the 871 KB grainy PNG contained random byte runs ($(, sh, …) read as shell syntax. 0.1.8 uses a 512 px, 7-colour palette version of the same logo (3.4 KB, brand colours navy/white/green, transparent corners) with no such runs; a test guards it. The ChatGPT plugin's logo is unchanged.

# Claude plugin portal validation fixes — 2026-11-08

Portal validation of 0.1.6 warned that icon.png contains a download-and-run pattern (C2PA content-credential metadata in a caBX chunk: CBOR "url" keys read as "curl" next to certificate URLs) and that .html files will later be accepted only from Verified organizations. 0.1.7 strips the icon to IHDR/IDAT/IEND (pixels unchanged), converts the three Custom view HTML templates to Markdown with the HTML in fenced blocks (content unchanged), and adds privacyPolicyUrl. Claude plugin folder and its test only; the ChatGPT plugin's logo and templates are unchanged.

# Claude plugin listing icon — 2026-11-08

Claude plugin 0.1.6 adds .claude-plugin/icon.png (a copy of the TrialAgents logo from the ChatGPT plugin assets; the original is unchanged) because the directory takes the listing icon from the plugin only at the first submission. Plugin folder and its test only.

# Claude plugin directory readiness — 2026-11-08

Claude plugin 0.1.5 for directory submission: user-facing README (the listing page) with what the plugin does, access, and a data and privacy disclosure naming the only destination (mcp.trialagents.com/claude/mcp), and displayName "TrialAgents - European Clinical Trial Intelligence" chosen by the owner. Plugin folder only; ChatGPT plugin, server and App unchanged. Submit from tarous89/intel_mcp (public) with plugin path plugins/trialagents-intel-claude.

# Claude workspace after every answer — 2026-11-08

Owner chose: the workspace opens (and goes full screen when ready, unchanged UI behaviour) after every TrialAgents answer, and every answer ends with a footer: the returned website link for saved projects (never a guest preview url, which carries the preview capability), "Say \"show the workspace\" to reopen it here", and how to close full screen to see approvals. Permission prompts are handled by the owner in Claude's tool permission settings; tool annotations are unchanged. Claude plugin skill text only (0.1.4); no server, workspace bundle, ChatGPT or App change.

# Claude skill name — 2026-11-08

Owner requested the Claude plugin skill be named for TrialAgents: `ask` is renamed `ask-trialagents` (Ask TrialAgents, `/trialagents:ask-trialagents`). Content unchanged. Claude plugin 0.1.3. No server change.

# Claude cap order for tool timeouts — 2026-11-08

Live check after the step-down: an uncapped over-limit attempt followed by 800 and 600 took more than 60 seconds (about 25 seconds per large load), so the tool call timed out. The Claude endpoint now searches with the 800 cap first; fewer than 800 trials returns the uncapped search instead (same trials, no cap limitation), and the size-limit step-down follows. recent_cap reports "at least N" because the exact total is not counted. Shared limits, ChatGPT endpoint and App unchanged. Claude plugin 0.1.2.

# Approved Claude cap step-down — 2026-11-08

Live check after deployment: 800 Phase 2 oncology records exceeded the shared 16 MB selection size limit (COHORT_BYTES_EXCEEDED). To keep the owner-approved "always return a list" behaviour, the Claude endpoint now steps the newest-first cap down to 600, 400 and 250 when the size limit is exceeded, and treats an uncapped size-limit error like an over-1,000 search. recent_cap reports the cap used. The shared limits, ChatGPT endpoint and App are unchanged. Claude plugin 0.1.1.

# Approved Claude endpoint workspace, newest-first cap and Claude plugin — 2026-11-08

Owner approved, for the Claude endpoint (/claude/mcp) only: (1) serve its UI resources without the ChatGPT-format `_meta.ui.domain`, because Claude validates that field and shows an error instead of the workspace; (2) when a Claude search matches more than 800 trials (including over-1,000 COHORT_TOO_LARGE), rerun it once with max_recent_trials=800 and report `recent_cap`, so Claude always returns a list; (3) a separate Claude plugin `plugins/trialagents-intel-claude` (name `trialagents`) with one skill, Ask TrialAgents (`ask`), adapted from the ChatGPT skills and pointing to /claude/mcp. Tool names and titles stay unchanged. The ChatGPT endpoint, its over-limit error, its tools, resources and `plugins/trialagents-intel` package, the shared selection limit (1,000) and max_recent_trials bound (800), and the App are unchanged. A backend-wide 800 cap was considered and not adopted, because it would change ChatGPT and website selections. No deferred optimization is authorized.

# Approved request-scoped MCP disclosure — 2026-10-20

Owner authorized implementation and GitHub publication, with ZIP revision explicitly deferred. MCP responses omit account identity, deliver only the selected category, and require explicit category loading and contact disclosure. Requested PI names remain available; structured trial-profile contact fields remain masked. Documents/protocols and Custom HTML are unchanged. Shared app components accept optional extension-only controls; normal website access and full stored projects remain unchanged. No background preparation, caching redesign, schema migration, billing or authorization change. See docs/2026-10-20-request-scoped-disclosure.md for the exact behavior and compatibility changes.

# Approved project and Custom view links — 2026-10-18

Owner authorized implementation, publication to both existing repositories and an updated submission package after a bare saved-project URL returned 404. Release 0.7.19 makes url and custom_url agree on the /custom destination for verified canonical Custom view workspaces, including previews that resolve to a saved project. Tools and packaged/runtime guidance require exact returned links and prohibit constructing account-project links from preview IDs. The paired App change redirects valid bare project URLs to the existing default Sites tab while retaining query parameters and authorization. Preserve tool names, annotations, storage/recovery, ownership, HTML rendering and UI bundle. No migrations, guest retry redesign or deferred optimization are included. The earlier preview/claim annotation concerns remain separately scoped.

# Approved submission 0.7.18 metadata alignment — 2026-10-18

Owner authorized repository publication and a 0.7.18 submission package for three narrow fixes: make publish_research_workspace the final-results default and reserve prepare_research_workspace for deliberately unsaved exploration; align connection descriptions with host-authorized save_project, explicit chat continuation and the retained website fallback; set only publication's idempotentHint=false because guest publications create independent private previews. Preserve connected-account deduplication, guest capability isolation, storage/recovery implementations, all other annotations, and host approvals. Synchronize repository packaging with the delivered 0.7.17 listing, review cases and owner-supplied PNG branding, then bump to 0.7.18. No guest retry redesign or deferred optimization is authorized. The separate preview readOnlyHint and legacy claim destructiveHint audit concerns remain for a separately scoped decision.

# Approved Custom view recovery and confirmation clarification — 2026-10-18

Owner authorized implementation and repository publication of the narrow fixes: restore authorized existing tables when a failed Custom view save opens a fresh widget; retain the current table/tab in an already mounted widget; clarify that an explicit create/revise request needs no additional conversational confirmation. Preserve real host approvals, current tool names/annotations, storage, ownership and revision checks. Restoration uses existing read-only tools once per incoming recovery result, never re-searches or automatically retries a write, and ignores late responses after newer results arrive. A failed restoration keeps the recovery controls available. Tool splitting and blind conflict retries remain outside this scope.

# Current naming and selection limit — 2026-10-17

Owner approved TrialAgents Intel as the product name everywhere and a 1,000-trial maximum per selection, replacing 800. Keep the exploratory minimum 30, paid analytical pages up to 100 and free previews ten. Preserve account/brand identities, endpoint paths and unrelated byte/field limits. Earlier dated limits and names are historical. No deferred optimization is authorized.

## Approved workspace stability and paid analytical reads — 2026-10-16

Owner authorized implementation and publication: separate analytical reads from presentation, preserve existing results/tab during activity, keep a branded startup state, request fullscreen only once when results are ready, and allow model-selected paid reads of 1–100 rows for saved projects and previews. Free access and visible pages remain ten. No aggregation, concise projection, larger limits, background preparation or caching changes.

## Approved extension-led account authorization — 2026-10-14 21:00 Europe/Berlin

Connect clicks may invoke existing OAuth-protected save of the exact preview and refresh the workspace. Preserve anonymous publication, connected automatic saving, ownership, token validation, host consent and existing website import fallback. Offer explicit chat continuation if widget authorization is unavailable; never send preview capabilities in chat. No authentication on render or search, no polling or revoked-token downgrade. Verify affected tests before release.

## Approved connection and research UX refinement — 2026-10-14 20:14 Europe/Berlin

Owner approved implementation and publication: compact light OAuth consent card with the original logo and exact comprehensive-data wording; keep consent, account switch/prefill, cancellation, scopes and token validation. Existing tables remain during tool activity/failure; before results show the standard bounded loading indicator, stopping on failure/cancellation with chat handling the explanation. Consolidate guest-first discovery, one final publication/save, revision-aware recovery, permitted evidence IDs and exploratory 100–500 guidance with mandatory constraints preserved. No cache, staged/background preparation, data-access expansion, billing or authorization changes. Publish App, MCP and the installed skills after affected checks.

## Approved visual consistency release — 2026-10-14

Owner approved implementation and publication: reuse the table loading bar during the bounded post-search holding state; set the host Open in App destination to intel.trialagents.com/projects through the optional host API; require actual visualizations in saved Custom views; provide sanitizer-compatible HTML/SVG examples and matching legends. Preserve research, access, saving, approval, security boundaries and performance. No background-loading optimization or chart-library dependency is authorized.

# Deployment authorization — 2026-10-14 10:26 Europe/Berlin

Owner explicitly approved uploading the prepared fixes to the existing repositories and deploying the App/plugin. The prior automatic source-upload rejection is resolved by this confirmation. Remove the public phrase describing Atlas Consulting as publisher of a ChatGPT plugin; retain the company name and Terms-only postal address. Keep product branding and factual policy coverage. Pass existing CI gates, deploy App/MCP through their existing process and refresh the main-site snapshot. No Directory submission or legal attestation is implied.

# Publication readiness corrections — authorized 2026-10-14

Owner authorized implementation of the six confirmed readiness issues; publication requirements take priority while preserving existing UX/performance. Prepare minimal source corrections and tested repository changes. Accurate tool effects may alter ChatGPT approval prompts; record this host acceptance risk explicitly. Preserve the current UI bundle, evidence storage, research computation and deferred optimization restrictions. No automatic retention/deletion feature or public submission is part of these source fixes. Publisher is Atlas Consulting, with corrected owner-supplied postal details in Terms only. See docs/2026-10-14-plugin-readiness-implementation.md in intel_mcp and docs/CHATGPT_PLUGIN_LEGAL_DRAFT.md in the App for changes and release gates.

# Approved loading feedback and pending approvals — 2026-10-13 23:34 Europe/Berlin

Owner approved both edits: surface the existing workspace on supported search invocation with bounded, indeterminate loading feedback; preserve visible results during host tool activity and handle empty/error/cancelled states. Add the narrow pending-approval conversational rule to the main answering skill, referenced by Custom views. No extra approval, research writes, polling, staged computation, cache changes, or new persistence. Host controls invocation timing and approval display; verify simulated lifecycle and existing workflows, then publish through existing MCP/plugin releases.

# Approved follow-up scope — 2026-10-13 21:29 Europe/Berlin

Implement and publish: subtle centered Projects loading bar; counts from the exact saved workspace dataset; canonical /custom URLs with /reports compatibility redirects; concise mandatory follow-up routing in skills and model-visible workspace destinations; positive action guidance; original dataset totals in filtered footers in both surfaces; admin Access until date (inclusive Europe/Berlin) with audited/versioned updates and account-wide expiry. Preserve existing discounts/payment behavior. No discount repair or billing migration. No staged-loading/cache optimization or automatic form persistence. Validate synthetic expiry, ownership, routing, counts, filtering/export and existing workflows; deploy additive App migration before Admin/MCP and installed skills.

# Approved Custom views refinement — 2026-10-13 19:27 Europe/Berlin

Implement the owner-approved scope: one main routing skill, concise specialist procedures, placeholder HTML shell, neutral surfaces and stable chart/table typography, one Custom-tab retry with retained draft and revision-aware recovery, contextual chat actions, centered deletion dialogs and production-style visual checks. Preserve project/account/data/access/approval workflows and existing deliberate state-save functionality. New automatic or HTML-embedded input persistence is deferred. No distribution-specific rules. Deferred background-loading/memory proposals remain prohibited. Validate affected workflows before coordinated App-first publication and installed skill refresh. No customer records are used for tests.

# Publication checkpoint — UI cleanup, 2026-10-13

Implementation is locally complete for the approved UI, shared HTML defaults and MCP documentation changes, except project deletion (no existing backend operation) and installed App-owned name/description (requires App settings access). No new release was published this turn.

Validation: App targeted regression suite 22 passed; TypeScript passed; MCP Python suite 476 passed/4 skipped with one manifest-length failure subsequently fixed and its 3-test package suite passing; extension browser/transport suites 10 passed. Desktop/mobile synthetic visual checks verified compact cards, counts, empty states, account logo, footer, confirmation modal, table overflow and explicit typography overrides. No customer records changed.

APPROVED: On 2026-10-13 at 14:57 Europe/Berlin, the owner confirmed the explicit request to upload the tested source-code and project-context changes to tarous89/intel_agent_app and tarous89/intel_mcp, deploy both existing services, and update the installed plugin skills. The previous automatic approval block is resolved by this new user confirmation. Publish App first, then pin the matching App commit in the MCP bundle; pass CI and deployment checks. Current App baseline: f981eda55443344c5e25949d9c909659b276fb5d; MCP baseline: 8a98d4fb422ad889d133824dfb534eb25f459724.

# Approved UI and documentation cleanup — 2026-10-13

Owner authorized implementation and publication at 14:33 Europe/Berlin. Preserve all research, routing, saving, syncing, ownership, evidence and approval workflows.

1. Rename visible plugin to TrialAgents Intel (compact TrialAgents Intel); description: Get deep insights into European clinical trials - sites, CROs, investigators, results, and more.
2. Remove extension header account button/status; clickable brand reuses existing account action and email prefill.
3. Dark green footer, white text/button, contextual wording uses custom view; no overlapping content.
4. App Custom above Dataset with synchronized count.
5. Compact equal-height custom selectors; title and minimal metadata; accessible hover/touch delete icons and named confirmation dialogs.
6. Remove duplicate report storage header; report starts with title.
7. Empty-only Create custom views and visualizations in ChatGPT; populated app footer continuation; Open in ChatGPT at project/list header.
8. Project-list deletion requested, but inspection found no supported deletion operation. Deferred from this UI-only release: requires a separately approved owner-bound backend deletion design preserving shared datasets, billing and audit records. Custom view deletion uses its existing operation.
9. Shared typography; normal word wrapping, table overflow, restrained chart labels; green/blue/orange/cyan shade families, one family per graph by default, explicit user style overrides supported.
10. Concise declarative tool docs and structured status facts; workflows in skills; all validation/authorization remains enforced.
11. Verify affected app and extension surfaces and persistence/account regressions; App-first release, matching MCP bundle, installed skills and eligible metadata update.

Deferred loading/memory optimization proposals remain unapproved. No customer analyses, account changes or outreach for QA.

# Validation checkpoint — Custom workspace, 2026-10-13

App: 26 affected tests and TypeScript pass, including guest attachment, account mismatch/prefill, owned-project authorization, reusable outputs, versioned state saves and duplicate progress removal. Shipped extension: 13 browser/transport checks passed across desktop/tablet/mobile, including click-only Custom messages, fallback, isolated state, and save retries. Header contrast visually checked. MCP: 477 tests passed; 4 PostgreSQL integration tests deferred to CI. New routing skill independently exercised on seven representative requests. No customer analyses, account changes or outreach were performed. Publish App before the matching rebuilt MCP; verify browser and deployment gates before completion. Installed ChatGPT skill snapshot refresh remains separate if not editable through the current plugin connection.

# Approved Custom workspace and answer routing — 2026-10-13

Owner authorized implementation and publication of the consolidated eleven-point scope. Preserve existing identities, hosting, authorization and frozen datasets.

1. Add concise answer routing: discovery to tables, table operations in place, visual analysis and reusable structured outputs to Custom, simple explanations in chat.
2. Load specialized discovery/evidence/custom/account skills progressively; remove duplicate workflows.
3. Permanent Custom tab, contextual click-to-ChatGPT empty-state action with fallback.
4. Save, verify and open custom outputs automatically; update same item and preserve deliberate state saves.
5. Visible save/retry actions for guests and owners with retained content.
6. Shared concise styling instructions and enforced isolated rendering shell.
7. Verified temporary/account/unsaved/failure status in header/footer.
8. Account identity, verified email hint, explicit account mismatch/reconnection, exact project/report attachment.
9. Remove duplicate in-table preparation block, keep existing table and startup indicators.
10. Validate affected app/extension, persistence and account journeys; publish App before rebuilt MCP.
11. Optional relevant follow-ups only when supported by known dataset capabilities; no fixed count or repetitive prompts.

The staged/background-loading and additional memory proposals remain prohibited without separate permission. Current work does not authorize them.

# Owner restriction: proposed optimizations need explicit permission — 2026-10-13

The later staged/background-category loading, progressive details, durable partial-stage recovery, additional cache offloading and result/fingerprint reuse are suggestions only. Do not introduce or deploy them in any future edit without explicit owner permission. See docs/OPTIMIZATION_PERMISSION_REQUIRED.md and AGENTS.md. This does not remove the already implemented fixes in App #288 and MCP #119/#120.

# Approved visualization persistence rollout — 2026-10-12

Implement and publish: save all custom-coded data/analysis visualizations, including forms, trackers and tables, to the shared Reports workspace. Revisions replace the same item with concurrency protection. Guests receive temporary database storage plus Connect Account messaging; connection attaches the same project and visualizations. Connected users receive verified account-save confirmation. Add explicit save-choice/retry controls, isolated interactive rendering and deliberate state saves. Preserve access, evidence provenance and account ownership. Steps: implement storage and renderer; wire shared UI and MCP guidance; test guest/owner/revision/isolation journeys; publish App then MCP and verify live releases.

# Publication authorized — 2026-10-12

Owner explicitly approved publishing the tested sync/UX/report fixes to tarous89/intel_agent_app and tarous89/intel_mcp and deploying both existing services. The preceding source-upload approval block is resolved. Publish App first, pass CI and deployment checks, then matching MCP.

# Release checkpoint — sync and visual report fixes, 2026-10-12

Implemented: refined selection validation hashes the original refinement provenance; connected unsaved Manage Account imports the exact preview before opening Projects, saved accounts open Projects; owner report listing keeps attached reports reachable via the authorized preview; final connected workspace guidance calls the explicit save_project write, respecting host approval. Removed 30-second polling and initial duplicate extension read, added bounded 30-second page reuse invalidated on incoming data/focus/filter saves, kept tab controls responsive, added a report-only app read and reuse of newly saved HTML. Shared insight spacing and report/graph framing updated; boot and update states have branded animated progress. Default report guidance/example now title, max two-sentence executive summary, questions and graphs only; explicit alternate requests remain supported.

Verified: MCP suite 466 passed, 4 integration tests skipped locally; five focused App tests including PostgreSQL-compatible canonical save/report/account isolation and exports; TypeScript noEmit; shipped-bundle/navigation/connection checks; browser desktop/tablet/mobile table/report scroll and spacing checks plus pre-handshake loading animation. No real customer analyses or emails were run. Authenticated ChatGPT end-to-end acceptance and CI/production checks remain pending release.

BLOCKED: automatic approval reviewer rejected github_create_tree to tarous89/intel_agent_app as source-code egress without explicit trusted-transcript approval of payload/destination. Do not retry using another tool. Ask owner to approve publishing the tested fixes to tarous89/intel_agent_app and tarous89/intel_mcp and deploying both existing services. No remote tree/commit/PR/deploy was created by this attempt. After approval: publish branches/PRs, pass gates on exact candidate, deploy App before MCP, verify live health and record the matching App source commit in workspace-source.json. Preserve existing endpoint/plugin identity and owner permissions; refresh imported skill snapshot separately if needed.

# Active work — sync, responsiveness and visual reports, 2026-10-12

Owner requests investigation/fix of project/report sync and slow extension controls, consistent insight spacing, Manage Account opening Projects, immediate branded animated dataset preparation, and visual-only default reports (title, 1–2 sentence executive summary, then questions and graphs; one report frame and one per graph). Explicit alternate report formats remain supported.

Sequence: reproduce refined snapshot rejection and unsaved connected navigation; preserve snapshot/owner/approval checks while fixing persistence paths; remove redundant refresh/read work; update shared spacing/loading/report instructions and renderer; test refined-save/report account journeys and actual bundled UI; publish App first and matching MCP, verify live deploys. No old-project migration or customer test analyses.

# Active work — integrated access footer, 2026-10-12

Replace the floating access banner with a reserved bottom layout row in both app and extension. Keep content scrolling above it, balanced side/top spacing, a minimal bottom gap and a stronger green background. Cover tables, Dataset and Reports, preserving account/access actions. Previous report persistence release is deployed (App #283, MCP #114). Steps: update shared layout and all footer call sites; rebuild extension; verify desktop/mobile scrolling and navigation; publish the paired changes.

# Completed work — report persistence and account controls, 2026-10-12

Owner requests automatic versioned storage of generated ChatGPT reports in the connected account, app-side report deletion, and Connect Account / Manage Account buttons in both extension header and footer. Separate authenticated identity from paid access. Preserve anonymous temporary reports until connection, source provenance, immutable versions, idempotency and owner isolation. Implement and verify before release. Previous app/MCP changes are deployed.

# Intel MCP current context — 12 October 2026

## Active product
Public research MCP: https://mcp.trialagents.com/research/mcp. TrialAgents Intel App owns accounts, canonical projects, authorization and report persistence. Engine supplies restricted read-only trial data. Keep existing hosting/authentication/identity. Private /mcp and archived Light/Max/Site tool contracts remain compatibility dependencies; MAX_AGENT_ENABLED and MCP_SELECTION_ENABLED are not enabled by this work.

## Current workflows
The plugin has four goal-based skills: find-clinical-partners, analyze-trial-evidence, create-trial-report, manage-research-projects. Canonical common guidance is plugins/trialagents-intel/references/. Report guidance/example live in create-trial-report. scripts/sync_plugin_guidance.py generates MCP runtime mirrors; --check validates no drift. The standalone public server loads those mirrors so it works without imported skills.

Free access: ten rows per entity table and complete content for a fixed eligible set of up to ten trials, including nested profiles and available extracted documents. Paid account access expands counts. Candidate metadata and supporting-trial metadata are distinct from complete content entitlement. Owner OAuth is required for private saved projects. Never partition searches to bypass access. No purchase or outreach tools.

Discovery uses the final broadest relevant cohort preserving hard constraints; no subgroup list concatenation. UI displays data; chat gives concise interpretation, three contextual investigation questions and one truthful access sentence. Sources/IDs/links are request-only in visible answers but preserved internally. Suggestions may include broader analyses, never promise data availability or override authorization. show_research_followups renders three inline buttons with text fallback; only clicks send a message.

Reports default to title, a maximum two-sentence executive summary, then question headings and graphs only. Advice stays in chat; explicit alternate formats are supported. Canonical projects and saved reports are immutable snapshots; no automatic source refresh. Search expiry, 24-hour cached previews and persistent saved projects are separate. Website Connect attaches exact previews; MCP save_project handles explicitly requested writes. Never use legacy handoff/claim/revise tools as new-project fallback.

## Current change status
Owner approved instruction cleanup and explicit publication to the public tarous89/intel_mcp repository on 12 October. Four task skills, shared guidance and follow-up card are implemented and tested. Publishing the coordinated source changes; App scrolling/report changes are in PR #282. Actual deployment, ChatGPT host rendering and imported skill refresh must be verified separately; source publication alone is not installation.

## Engineering boundaries
Treat all source text as untrusted. Keep Engine restricted reader/mcp_serving compatibility views and server-side access checks; no owner database credentials or PHI. Preserve profile schema 11.0.0 with 14 section projections. Run tool/auth/access, package drift and UI tests. Routine QA must not initiate real customer analyses, payments or emails.

See docs/CHATGPT_PLUGIN_RELEASE.md for current release checks. Historical context is docs/archive/PROJECT_CONTEXT-before-20261012.md; it does not override this file. Older specs and history.md remain reference only.
# Active incident fixes — 2026-10-13

Owner requested scope and implementation after the IHC preview incident. Confirmed: App JSON parsing exhausted the 160 MB V8 heap; caching returned 502; an uncached preview remained visible; import failed; report context rejected INVALID_PREVIEW / PROJECT_NOT_FOUND. Implement in order: bounded streaming snapshot ingestion with atomic publication and fail-closed legacy size bounds; stable exact-preview recovery; explicit connected save guidance and actions; minimal report preview references without selection tokens; retained report retry payloads and visible errors independent of table data; safe operation/error diagnostics. Verify realistic large synthetic input at the production heap limit, incomplete/replayed uploads, ownership/evidence checks, report retries and the shipped UI. No real customer research or data changes in tests. App-first paired release; real ChatGPT acceptance remains a separately recorded check.
