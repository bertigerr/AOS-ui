#!/usr/bin/env python3
"""Zero-dependency loopback HTTP server for AOS Vector Holo-HUD (`AOS-ui`).

Serves static assets strictly on 127.0.0.1 so browsers send a valid loopback
Origin (`http://127.0.0.1:<port>`) accepted by `entity up --ui`.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class _HUDHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        super().end_headers()

    def log_message(self, format: str, *args: object) -> None:
        return


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Serve AOS-ui locally on 127.0.0.1.")
    parser.add_argument("--port", type=int, default=8787, help="Loopback port (default: 8787)")
    parser.add_argument("--open", action="store_true", help="Open the HUD in the default browser")
    parser.add_argument(
        "--node",
        default="",
        help="Optional AgentOS UI API base URL to pre-fill in LINK NODE (e.g. http://127.0.0.1:7700)",
    )
    args = parser.parse_args(argv)
    if not (1 <= args.port <= 65535):
        print("Error: --port must be in 1..65535", file=sys.stderr)
        return 2

    handler = functools.partial(_HUDHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/"
    if args.node.strip():
        from urllib.parse import urlencode

        url += "?" + urlencode({"node": args.node.strip()})

    print(f"AOS-ui Vector Holo-HUD listening on {url}", flush=True)
    print("  1. Start AgentOS UI API:  entity up --ui", flush=True)
    print("  2. Read session token:    cat ~/.agentos/runtime/ui.token", flush=True)
    print("  3. Click LINK NODE in the top ribbon and paste the token (kept in RAM only).", flush=True)
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped AOS-ui.", flush=True)
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    os.umask(0o077)
    raise SystemExit(main())
