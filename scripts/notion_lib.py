"""Tiny Notion client for the office scripts. Standard library only.

Reads NOTION_TOKEN from the environment (a GitHub Actions secret). Never put the token in a file.
"""
import json
import os
import urllib.request

API = "https://api.notion.com/v1"
VERSION = "2022-06-28"


class Notion:
    def __init__(self, token=None, transport=None):
        self.token = token or os.environ.get("NOTION_TOKEN", "")
        self._transport = transport  # tests pass a fake here

    def _call(self, method, path, body=None):
        if self._transport:
            return self._transport(method, path, body)
        if not self.token:
            raise SystemExit("NOTION_TOKEN is not set")
        req = urllib.request.Request(
            API + path,
            method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers={
                "Authorization": "Bearer " + self.token,
                "Notion-Version": VERSION,
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)

    def query(self, database_id, flt=None, sorts=None, limit=300):
        rows, cursor = [], None
        while len(rows) < limit:
            body = {"page_size": 100}
            if flt:
                body["filter"] = flt
            if sorts:
                body["sorts"] = sorts
            if cursor:
                body["start_cursor"] = cursor
            res = self._call("POST", "/databases/%s/query" % database_id, body)
            rows += res.get("results", [])
            cursor = res.get("next_cursor")
            if not res.get("has_more"):
                break
        return [flat(r) for r in rows]

    def create(self, database_id, props):
        return self._call("POST", "/pages", {"parent": {"database_id": database_id}, "properties": props})

    def update(self, page_id, props):
        return self._call("PATCH", "/pages/%s" % page_id, {"properties": props})


def flat(page):
    """Turn a Notion page into a plain dict of property name -> simple value."""
    out = {"_id": page.get("id"), "_url": page.get("url"), "_created": page.get("created_time")}
    for name, p in (page.get("properties") or {}).items():
        t = p.get("type")
        v = p.get(t)
        if t in ("title", "rich_text"):
            out[name] = "".join(x.get("plain_text", "") for x in (v or []))
        elif t in ("select", "status"):
            out[name] = v.get("name") if v else None
        elif t == "date":
            out[name] = v.get("start") if v else None
        elif t in ("number", "checkbox", "url"):
            out[name] = v
        elif t == "created_time":
            out[name] = v
        else:
            out[name] = None
    return out


# property builders for create/update
def title(s):
    return {"title": [{"text": {"content": s[:1900]}}]}


def text(s):
    return {"rich_text": [{"text": {"content": s[:1900]}}]}


def select(s):
    return {"select": {"name": s}}


def date(iso):
    return {"date": {"start": iso}}
