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
drop policy if exists "group can read" on public.readers;
create policy "group can read" on public.readers
  for select to authenticated using (true);

-- Each person can only add and change their own row.
drop policy if exists "add own row" on public.readers;
create policy "add own row" on public.readers
  for insert to authenticated with check (auth.uid() = id);

drop policy if exists "change own row" on public.readers;
create policy "change own row" on public.readers
  for update to authenticated using (auth.uid() = id) with check (auth.uid() = id);

grant select, insert, update on public.readers to authenticated;

-- ---------------------------------------------------------------------------
-- Merge a duplicate reader (added Dec 2026).
-- When someone opens the app in a new browser or from a different bookmark,
-- they start fresh and show up twice in the group. The app now offers
-- "That's me", which calls this function: it moves the old row's progress
-- into the reader's current row and removes the old row. It only merges rows
-- whose name matches the caller's own name. Safe to run more than once.
create or replace function public.claim_reader(old_id uuid)
returns int[]
language plpgsql
security definer
set search_path = public
as $fn$
declare
  me uuid := auth.uid();
  my_name text;
  old_name text;
  old_done int[];
  merged int[];
begin
  if me is null or old_id is null or old_id = me then
    return null;
  end if;
  select name into my_name from readers where id = me;
  select name, done into old_name, old_done from readers where id = old_id;
  if my_name is null or old_name is null then
    return null;
  end if;
  if lower(btrim(my_name)) <> lower(btrim(old_name)) then
    raise exception 'Only a reader with the same name can be merged';
  end if;
  update readers
     set done = (select coalesce(array_agg(distinct d order by d), '{}')
                   from unnest(done || old_done) as d),
         updated_at = now()
   where id = me
  returning done into merged;
  delete from readers where id = old_id;
  return merged;
end;
$fn$;

revoke all on function public.claim_reader(uuid) from public, anon;
grant execute on function public.claim_reader(uuid) to authenticated;
