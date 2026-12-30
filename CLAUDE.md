# KnowledgeWork

This is a learning project for working with Claude Code.

## About Claude Code

Claude Code is Anthropic's CLI agent for coding. It can read and edit files, run commands, and help you build software.

## Tips for getting started

- Ask Claude Code to explain code, fix bugs, or add features.
- Use natural language — you don't need special commands for most tasks.
- Claude Code works in your working directory, so keep your project files here.
- It can run tools (read, write, edit, bash, etc.) to help you, but you stay in control of what gets committed or changed.

## Folder layout

```
KnowledgeWork/
├── CLAUDE.md
├── .env              <- TAVILY_API_KEY (never commit)
├── .gitignore        <- blocks .env from commits
├── test_tavily.py    <- connection test script
└── .claude/
```

## Tavily search (research default)

When you ask me to do research, I should use **Tavily first**, then fall back to the default Claude web search tool.

### Configuration

- API key: stored as `TAVILY_API_KEY` in `.env` (ignored by git — never paste the key here or in chat)
- Endpoint: `POST https://api.tavily.com/search`
- Test script: `python -I test_tavily.py` (runs a simple search to verify the key works)

### How to use

Add your real key to `.env`:

```
TAVILY_API_KEY=your-actual-key-here
```

Then run `python -I test_tavily.py` to confirm the connection before asking me to research.

## Google Workspace (gws CLI)

The `gws` CLI is installed at `~/.local/bin/gws` (version 0.22.5) and is authenticated with credentials cached in `~/.config/gws`. It is **not** an officially supported Google product, but it wraps the Google Workspace APIs.

When you ask me to get something from your Google Workspace apps (Docs, Drive, Sheets, Gmail, Calendar, Slides, etc.), I can use `gws` directly. No separate setup is needed on your end.

### Common usage

```
gws <service> <resource> [sub-resource] <method> [flags]
```

| Service | What it covers |
|---------|----------------|
| `drive` | Files, folders, shared drives |
| `docs` | Google Docs (read and write) |
| `sheets` | Spreadsheets |
| `gmail` | Email |
| `calendar` | Calendars and events |
| `slides` | Presentations |
| `forms`, `keep`, `tasks`, `people`, `chat`, `classroom`, `meet` | Other Workspace apps |

### Example commands

List your Google Docs:
```
gws drive files list --params '{"pageSize": 20, "q": "mimeType=\"application/vnd.google-apps.document\" and trashed=false"}' --format table
```

Read a Google Doc by file ID:
```
gws docs documents get --params '{"documentId": "<FILE_ID>"}' --format json
```

Get the API schema for any method:
```
gws schema drive.files.list
```

### Flags

- `--params <JSON>` — URL/query parameters as JSON
- `--json <JSON>` — Request body (POST/PATCH/PUT)
- `--format <FMT>` — Output format: json (default), table, yaml, csv
- `--page-all` — Auto-paginate, one JSON line per page
- `--output <PATH>` — Save binary responses to a file

### Authentication (important — read before re-auth)

`gws auth login --services X` **replaces** scopes rather than adding them, so logging in for one service (e.g. gmail) removes another (e.g. calendar). To avoid re-authenticating repeatedly, combine all services you need in one login:

```
gws auth login --services gmail,calendar,keep
```

**Do not run `gws auth logout`** — it wipes all credentials and forces a full re-auth.

Services that work without extra scopes (covered by `cloud-platform`):
- `drive`, `docs`

Services that need their own OAuth scope:
- `gmail`, `calendar`, `keep`, `sheets`, `slides`, `tasks`, `people`, `chat`, `forms`, `classroom`, `meet`

If you get a `403 insufficient authentication scopes` error, run the combined login above for the services you need.

### Environment variables (if you ever need to re-auth manually)

- `GOOGLE_WORKSPACE_CLI_TOKEN` — OAuth2 access token (highest priority)
- `GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE` — Path to OAuth credentials JSON
- `GOOGLE_WORKSPACE_CLI_CONFIG_DIR` — Config dir override (default: `~/.config/gws`)
- `GOOGLE_WORKSPACE_CLI_KEYRING_BACKEND` — `keyring` (default) or `file`

Add your code files and folders here as you learn. Happy building!