# AOS-ui — Vector Holo-HUD for AgentOS (`v0.1.1`)

**Zero-build, offline-first FUI (Vector HUD) browser/PWA cockpit for [AgentOS (`entity`)](https://github.com/bertigerr/AOS) `v1.2.1+` and [AOS-workstation](https://github.com/bertigerr/AOS-workstation).**

- **Zero dependencies & zero build step:** pure HTML, CSS, SVG, and vanilla ES2022 (`serve.py` uses Python 3.12+ stdlib only). No Node/npm, no Rust/Tauri, no external font CDNs — works cleanly in air-gapped and corporate environments.
- **Security-first (`docs/UI_API.md`):** connects via `Authorization: Bearer <token>` header only; keeps the session token strictly in JavaScript RAM (never `localStorage`, `sessionStorage`, or URL query parameters).
- **Single-window adaptive HUD:**
  - **Top Telemetry Ribbon:** node status, clickable **`MODEL` → LLM Roster** (`GET /api/v1/models`, live **`CUSTOM API` gateway probe** via `POST /api/v1/models/probe` for LiteLLM / OpenRouter / vLLM / self-hosted endpoints, and hot `POST /api/v1/models/select` with clean epoch rotation), `EPOCH #N`, conditional event badges (`STREAMING`, `ROTATE DUE`, `HARD OOM`, `RECONNECTING`), `LINK NODE`, `Ctrl+K`, and `[≡]` Menu (`PILOT LOG`, Optics themes, 3-Col/2-Col grid, widget toggles).
  - **Primary Stage (`COMMS`):** real-time SSE token streaming (`text_delta`), live tool execution pills (`tool_start → tool_end` with `aos.workstation.v1` structured cards & `Draft Preview` rendering), Telegram channel badges, and cooperative turn **`ABORT`** (`POST /api/v1/chat/cancel`).
  - **4 adaptive peripheral widgets** (click for optical `LOCK`, `Alt+0..4`, or click **`STAGE`** / double-click any header to promote into the center with expanded workspace layouts):
    1. **`01 · MMU OPTICAL DIAL`** — dual radial SVG (`ctx_pct` + `kv_hit_pct`), `soft_rotate_due` / `hard_oom_active` gates, and 2-step `ROTATE EPOCH` with optional note.
    2. **`02 · EXTERNAL LINKS`** — live `AOS-workstation` account readiness (`workstation status`) in the wing, expanding into a unified 5-domain (`tracker`, `wiki`, `chat`, `mail`, `code`) browser in center stage over `POST /api/v1/skills/run` (`~0` LLM tokens) with one-click `→ COMMS` handoff.
    3. **`03 · TASKS`** — real `task_cards` (`open`, `review`, `blocked`) expanding into a 2-column board in center stage.
    4. **`04 · SORTIE MONITOR`** — worker PCB lifecycle (`RUNNING`, `VERIFYING`, `BLOCKED_QUESTION`, `BLOCKED_APPROVAL`) with `APPROVE`, `KILL`, and `RESUME` + `answer` controls, expanding into a Master-Detail inspector.
  - **Hidden by default (`≡` / `Ctrl+K`):** **`PILOT LOG`** slide-over drawer (`GET`/`POST /api/v1/pilot-log`) and an optional sandboxed **`IFRAME`** widget slot.

---

## Quick Start (Any Linux, WSL2, macOS, or Windows Machine)

### 1. Start AgentOS with the local UI API (`v1.2.0+`)

```bash
entity up --ui
```

Print the ephemeral session token (generated per run in `~/.agentos/runtime/ui.token`):

```bash
cat ~/.agentos/runtime/ui.token
```

### 2. Clone and serve `AOS-ui` on loopback

```bash
git clone https://github.com/bertigerr/AOS-ui.git
python3 AOS-ui/serve.py --open
```

Open `http://127.0.0.1:8787/`, click **`LINK NODE`**, paste the token from `ui.token`, and click **`CONNECT LIVE`**.

> **Note:** Always serve `AOS-ui` over loopback HTTP (`serve.py`) rather than opening `index.html` via `file://` — browsers send `Origin: null` for `file://`, which `entity up --ui` rejects with HTTP `403`.

### Remote Access (Tailscale Serve)

If running AgentOS on a remote Linux node behind `tailscale serve`:

```bash
entity up --ui --ui-origin https://my-node.tail1234.ts.net
```

Enter `https://my-node.tail1234.ts.net` as the Node Base URL in `LINK NODE`.

### Connecting `AOS-workstation` (Optional)

Mount [AOS-workstation](https://github.com/bertigerr/AOS-workstation) and authorize its broker skills:

```bash
entity workbench mount /path/to/AOS-workstation --approve-brokers
```

`02 · EXTERNAL LINKS` will automatically discover configured Jira/GitLab/GitHub/Confluence/Notion/Rocket.Chat/Slack/Mail accounts via `POST /api/v1/skills/run`.

## License

Apache-2.0 — see [LICENSE](LICENSE).
