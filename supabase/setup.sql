-- Before Dawn: group progress table.
-- Paste this whole file into Supabase > SQL Editor > New query, then click Run.

create table if not exists public.readers (
  id uuid primary key references auth.users (id) on delete cascade,
  name text not null check (char_length(name) between 1 and 30),
  done int[] not null default '{}',
  updated_at timestamptz not null default now()
);

alter table public.readers enable row level security;

-- Everyone in the app can see the group's names and progress.
create policy "group can read" on public.readers
  for select to authenticated using (true);

-- Each person can only add and change their own row.
create policy "add own row" on public.readers
  for insert to authenticated with check (auth.uid() = id);

create policy "change own row" on public.readers
  for update to authenticated using (auth.uid() = id) with check (auth.uid() = id);

grant select, insert, update on public.readers to authenticated;
