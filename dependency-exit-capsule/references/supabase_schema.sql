-- Supabase schema for Dependency Exit Capsule
-- Run this in your Supabase SQL Editor

create table if not exists public.runs (
    run_id text primary key,
    display_name text,
    repo_url text,
    commit_sha text,
    mode text,
    started_at timestamptz,
    sealed_at timestamptz,
    capsule_count integer default 0,
    run_json jsonb,
    manifest_json jsonb,
    created_at timestamptz default now()
);

create table if not exists public.capsules (
    capsule_id text primary key,
    run_id text references public.runs(run_id) on delete cascade,
    dependency_name text,
    action text,
    status text,
    status_reason text,
    capsule_json jsonb not null,
    created_at timestamptz default now()
);

create index if not exists idx_capsules_run_id on public.capsules(run_id);
