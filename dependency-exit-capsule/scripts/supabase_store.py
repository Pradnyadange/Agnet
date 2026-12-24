"""
scripts/supabase_store.py
Optional Supabase persistence for Dependency Exit Capsule runs and capsules.
Reads SUPABASE_URL and SUPABASE_KEY (or SUPABASE_ANON_KEY) from environment variables only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


def is_configured() -> bool:
    url = os.environ.get("SUPABASE_URL", "").strip()
    key = (os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_ANON_KEY") or "").strip()
    return bool(url and key)


def _get_client():
    if not is_configured():
        return None
    from supabase import create_client
    url = os.environ["SUPABASE_URL"].strip()
    key = (os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_ANON_KEY") or "").strip()
    return create_client(url, key)


def save_run_to_supabase(run_dir: Path) -> bool:
    """Upload run.json, manifest.json, and capsules/*.json to Supabase. Returns True on success."""
    client = _get_client()
    if client is None or not run_dir.is_dir():
        return False

    run_id = run_dir.name
    run_meta: dict[str, Any] = {}
    run_json_p = run_dir / "run.json"
    if run_json_p.is_file():
        run_meta = json.loads(run_json_p.read_text(encoding="utf-8"))

    manifest_meta: dict[str, Any] = {}
    manifest_p = run_dir / "manifest.json"
    if manifest_p.is_file():
        manifest_meta = json.loads(manifest_p.read_text(encoding="utf-8"))

    capsules_dir = run_dir / "capsules"
    capsule_files = sorted(capsules_dir.glob("*.json")) if capsules_dir.is_dir() else []

    client.table("runs").upsert({
        "run_id": run_id,
        "display_name": run_meta.get("display_name", run_id),
        "repo_url": run_meta.get("repo_url"),
        "commit_sha": run_meta.get("commit_sha"),
        "mode": run_meta.get("mode", "static"),
        "started_at": run_meta.get("started_at"),
        "sealed_at": run_meta.get("sealed_at"),
        "capsule_count": len(capsule_files),
        "run_json": run_meta,
        "manifest_json": manifest_meta,
    }).execute()

    for cap_file in capsule_files:
        cap = json.loads(cap_file.read_text(encoding="utf-8"))
        client.table("capsules").upsert({
            "capsule_id": cap.get("capsule_id", cap_file.stem),
            "run_id": run_id,
            "dependency_name": cap.get("dependency", {}).get("name"),
            "action": cap.get("action"),
            "status": cap.get("status"),
            "status_reason": cap.get("status_reason"),
            "capsule_json": cap,
        }).execute()

    return True


def list_runs_from_supabase() -> list[dict]:
    """Fetch stored run summaries from Supabase. Returns [] if unconfigured."""
    client = _get_client()
    if client is None:
        return []
    res = client.table("runs").select("*").order("created_at", desc=True).execute()
    return res.data or []


def load_capsules_from_supabase(run_id: str) -> list[dict]:
    """Fetch capsule JSON objects for a run_id from Supabase."""
    client = _get_client()
    if client is None:
        return []
    res = client.table("capsules").select("capsule_json").eq("run_id", run_id).execute()
    return [row["capsule_json"] for row in (res.data or []) if "capsule_json" in row]
