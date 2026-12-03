"""Regression test for the workbench LOAD SAMPLE button (Phase D finding, 2026-12-03).

Bug: GET /samples/<name> returned text/plain while the page parsed it as JSON
({text, name}), so LOAD SAMPLE always failed with "Unexpected token ... is not
valid JSON" and the claim box stayed empty. Starts the real handler on a free
loopback port; no NLI model or network needed.
"""
import json
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ui  # noqa: E402


def _serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), ui.WorkbenchHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, "http://127.0.0.1:%d" % server.server_address[1]


def test_sample_is_json_with_the_fields_the_page_reads():
    server, base = _serve()
    try:
        listing = json.loads(urllib.request.urlopen(base + "/samples", timeout=10).read())
        name = listing["samples"][0]["name"]
        with urllib.request.urlopen(base + "/samples/" + name, timeout=10) as r:
            assert r.headers.get_content_type() == "application/json"
            data = json.loads(r.read())
        assert data["name"] == name
        assert data["text"].strip()
        assert data["text"] == (ui.SAMPLES / name).read_text(encoding="utf-8")
    finally:
        server.shutdown()


def test_unknown_or_traversal_sample_is_404():
    server, base = _serve()
    try:
        for path in ("/samples/nope.txt", "/samples/..%2Fui.py"):
            try:
                urllib.request.urlopen(base + path, timeout=10)
                raise AssertionError("expected 404 for " + path)
            except urllib.error.HTTPError as e:
                assert e.code == 404
    finally:
        server.shutdown()
