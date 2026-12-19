# Matching Engine recovery and archival audit

18 December 2026 · Windows x64 · **NOT SAFE TO DELETE**

Keep the checkout and both Docker volumes. GitHub lacks the UI Dockerfile, local revisions and historical results. The two SQLite databases contain different records. PostgreSQL has an initialized cluster. No independent backup or successful full restore was verified.

## 1. Project overview

Job-Candidate Matching Engine accepts job descriptions and candidate profiles, ranks applicants and explains scores. Treat imports, reports and database copies as private. Keep this guide outside the project too.

## 2. Architecture and technology stack

Next.js 14.2.3 App Router, React 18, TypeScript 5.9.3 and Tailwind handle upload and matching. frontend/src/lib/api.ts calls FastAPI via fetch. app/main.py registers ingest and match routers. Openpyxl, python-docx and pdfplumber parse files in memory. Pydantic validates requests. SQLAlchemy stores jobs, candidates and cached results. app/matcher.py combines scikit-learn TF-IDF cosine similarity with experience, seniority and availability. No separate workers, queue, scheduler, Redis, vector service, GPU or paid AI API found.

## 3. GitHub repository information

[Kalp-Shah9820/Matching-Engine](https://github.com/Kalp-Shah9820/Matching-Engine) · main tracks origin/main. Local HEAD, live remote HEAD, remote main and clean clone all matched **907f08198629142503718cc6b4760bf20904ef4a**. Retain access through your GitHub account and credential manager.

## 4. GitHub completeness audit

39 tracked files. Only main locally and remotely, no tags, stashes, unpushed branch commits, staged edits, submodule entries or LFS pointers found. Git fsck passed. The remote contains app/, frontend source, sample workbook, lockfile, root Dockerfile, Compose, render.yaml and docs. The following nine paths need preservation before deletion.

| Paths | Difference and proposed review |
|---|---|
| frontend/Dockerfile, .dockerignore | Ignored by .gitignore lines 65–66. Remove those two patterns and track both after review. Root Dockerfile already tracked. Add frontend/.dockerignore excluding node_modules, .next and local env files before building from a used tree. |
| requirements.txt | Local pins Pydantic 2.6.4, NumPy 1.26.4 and scikit-learn 1.3.2, drops unused sentence-transformers 3.0.0. Test these pins and lock transitives before adopting. |
| runtime.txt | Local 3.10.13 vs GitHub 3.12.3, Docker 3.11 and observed venv 3.12.6. Align after testing. |
| frontend/tsconfig.json | Local adds ignoreDeprecations 6.0, confirmed invalid for locked TS 5.9.3. Archive separately and use GitHub version first. |
| measure_metrics.py, test_api_latency.py | Untracked benchmarks. Review for private data before considering version control. |
| METRICS_REPORT.md, VERIFIED_METRICS.txt | Untracked historical evidence. Preserve privately. |

No project edits proposed above were applied. Obtain approval before edits, commits or pushes. Never add database files, passwords, private reports or confidential samples. Review the already tracked public workbook for permission to distribute. Compose includes a plaintext database credential. Rotate if used and move it to secret storage before deployment. README and QUICK_START full-stack builds cannot work from this commit alone. No Python dependency lock, migration set, dedicated test configuration or CI workflow found.

## 5. Software prerequisites

Use 64-bit Windows with PowerShell, Git for Windows, Python 3.12 with launcher and Node.js 22 with npm 10 (audit host 22.19.0 and 10.9.3). Install missing tools via Windows Package Manager or their installers. Reopen PowerShell.

```powershell
winget install -e --id Git.Git
winget install -e --id Python.Python.3.12
winget install -e --id OpenJS.NodeJS.22
git --version
py -3.12 -V
node -v
npm.cmd -v
```

Docker is optional for native execution. For Docker data recovery install Docker Desktop with virtualization and WSL 2 enabled, start it in Linux container mode and verify docker version and docker compose version. Use a trusted isolated machine for this historical stack.

## 6. Required environment variables

None required for native defaults. DATABASE_URL selects SQLAlchemy storage, default sqlite:///./matching.db relative to the launch directory. No automatic backend dotenv loading found. NEXT_PUBLIC_API_URL sets a public browser URL at build/dev time. Unset uses /api and Next rewrites to localhost port 8000. frontend/.env.example is tracked. No project .env.local or root .env found. No matching DB or UI variables observed in audit shell. PORT is supplied by Render. POSTGRES_USER, POSTGRES_DB and POSTGRES_PASSWORD initialize the optional database. Retrieve real credentials from your password manager or provider, never from this guide. Keep secrets out of NEXT_PUBLIC variables.

## 7. External service dependencies

GitHub, PyPI and npm are required for online reconstruction, plus image registries for Docker. render.yaml installs requirements and runs Uvicorn on the platform port. Its managed database reference is a placeholder. **Owner input required** on any Render/Supabase or other remote database, original uploads and deployment settings. No external data was accessed. No machine-specific absolute source path required for native launch was identified.

## 8. Data and backup inventory

| Component | Classification | Evidence |
|---|---|---|
| Committed code, config and frontend/public/Sample_Candidate_Data.xlsx | GitHub | Clone verified |
| Python/npm packages, base images | Downloadable | Versions and registry availability still need installation tests |
| Tables, scores, builds | Reproducible | Startup creates schema, rerun computes new scores. Historical results may differ |
| Nine paths in §4, guide, originals and any hosted data | Separate backup | Private archive required |
| Root matching.db | Separate backup | 778240 bytes, 100 candidates, 2 jobs, 900 matches |
| matching_engine_db_data | Separate backup | matching.db 401408 bytes, 103 candidates, 2 jobs, 312 matches |
| matching_engine_postgres_data | Separate backup | 47.82 MB initialized cluster, row contents unknown |
| .venv, node_modules, .next, __pycache__ | Disposable after validation | Recreate with installation commands |

### Verified local staging backup

C:\Users\Kalp Shah\ProjectArchives\Matching-Engine-20261218 contains main.bundle, nine files under local, host.db, docker.db, sqlite.tar and pg16.tar. No image export or external originals. Ignore partial hashes.csv from a failed initial self-hash. Use SHA256-verified.csv. This is on the same computer. To copy it to an encrypted external drive after confirming E: run

```powershell
$source=Join-Path $HOME 'ProjectArchives\Matching-Engine-20261218'
$B='E:\Archives\Matching-Engine-20261218'
if(Test-Path $B){throw 'Choose a new destination'}
New-Item -ItemType Directory -Path $B -ErrorAction Stop | Out-Null
Get-ChildItem $source -Force | Copy-Item -Destination $B -Recurse -ErrorAction Stop
```

Skip creation below for an existing backup. Run the Import-Csv verification on each copy.

### Create a new private backup before deletion

Run from the original checkout with all writers inactive and all three audited containers still exited. Use a new folder on encrypted external storage. E: is a suggested drive, confirm the actual drive letter first. Use the same folder in all restore blocks. Keep a second encrypted copy offline. Stop on any error. Never reuse a partial backup folder.

```powershell
$ErrorActionPreference = 'Stop'
$B = 'E:\Archives\Matching-Engine-20261218'
if (Test-Path $B) { throw 'Choose a new archive directory' }
New-Item -ItemType Directory -Path "$B\local\frontend" | Out-Null
$files = @('.dockerignore','frontend\Dockerfile','requirements.txt','runtime.txt','frontend\tsconfig.json','measure_metrics.py','test_api_latency.py','METRICS_REPORT.md','VERIFIED_METRICS.txt')
foreach ($f in $files) {
  Copy-Item -LiteralPath $f -Destination "$B\local\$f"
  if ((Get-FileHash $f).Hash -ne (Get-FileHash "$B\local\$f").Hash) { throw $f }
}
Copy-Item Matching_Engine_RESTORE.md $B
git bundle create "$B\main.bundle" main
if ($LASTEXITCODE) { throw 'Bundle failed' }
git bundle verify "$B\main.bundle"
if ($LASTEXITCODE) { throw 'Bundle verification failed' }
py -3.12 -c "import sqlite3,sys; s=sqlite3.connect('file:matching.db?mode=ro',uri=True); d=sqlite3.connect(sys.argv[1]); s.backup(d); d.close()" "$B\host.db"
if ($LASTEXITCODE) { throw 'SQLite backup failed' }
foreach ($n in 'api','db','frontend') {
  if ((docker inspect -f '{{.State.Status}}' "matching_engine_$n") -ne 'exited') { throw 'Recheck service state' }
}
docker cp matching_engine_api:/app/data/matching.db "$B\docker.db"
if ($LASTEXITCODE) { throw 'Docker SQLite copy failed' }
$env:ARCHIVE_DIR=$B
@'
import os, pathlib, subprocess, tarfile
b=pathlib.Path(os.environ['ARCHIVE_DIR'])
for name,src in [('sqlite','matching_engine_api:/app/data/.'),('pg16','matching_engine_db:/var/lib/postgresql/data/.')]:
    path=b/(name+'.tar')
    with path.open('xb') as out:
        subprocess.run(['docker','cp','-a',src,'-'],stdout=out,check=True)
    with tarfile.open(path) as t:
        names=[x.removeprefix('./') for x in t.getnames()]
        assert ('matching.db' if name=='sqlite' else 'PG_VERSION') in names
        if name=='sqlite':
            assert not any(x.endswith(('-wal','-journal')) for x in names), 'Recheck SQLite sidecars'
'@ | py -3.12 -
if ($LASTEXITCODE) { throw 'Volume backup failed' }
```

Python preserves binary tar streams across Windows shells. For exact historical images, especially if the older deployment differs, optionally preserve them before hashing. Allow ample space.

```powershell
if (Test-Path "$B\images.tar") { throw 'Already exists' }
docker image save -o "$B\images.tar" matching_engine-api:latest matching_engine-frontend:latest postgres:16-alpine
if ($LASTEXITCODE) { throw 'Image export failed' }
```

For external originals use a new destination and a user-selected source. Restore to an empty folder using the second command on the new machine. Include private provider exports before hashing.

```powershell
Copy-Item -LiteralPath (Read-Host 'Original upload folder') -Destination "$B\originals" -Recurse
# Restore only
Copy-Item -LiteralPath "$B\originals" -Destination "$HOME\MatchingEngineOriginals" -Recurse
```

Create the manifest once. Verify again on the independent copy and new machine after setting $B. Protect the manifest separately too.

```powershell
if (Test-Path "$B\SHA256-verified.csv") { throw 'Manifest exists' }
$inventory = Get-ChildItem $B -File -Force -Recurse
$inventory | ForEach-Object {
  [pscustomobject]@{File=$_.FullName.Substring($B.Length+1); SHA256=(Get-FileHash $_.FullName).Hash}
} | Export-Csv "$B\SHA256-verified.csv" -NoTypeInformation -NoClobber
# Repeat this verification for every copy
Import-Csv "$B\SHA256-verified.csv" | ForEach-Object {
  if ((Get-FileHash (Join-Path $B $_.File) -ErrorAction Stop).Hash -ne $_.SHA256) { throw $_.File }
}
```

## 9. Complete fresh installation guide

In PowerShell set $B to the verified archive location. Run from a fresh user directory. For offline source recovery substitute git clone -b main "$B\main.bundle" Matching_engine for the online clone. Packages still need a registry or separately preserved images.

```powershell
$B = 'E:\Archives\Matching-Engine-20261218'
Set-Location $HOME
git clone --branch main https://github.com/Kalp-Shah9820/Matching-Engine.git Matching_engine
if ($LASTEXITCODE) { throw 'Clone failed' }
Set-Location Matching_engine
git switch --detach 907f08198629142503718cc6b4760bf20904ef4a
if ($LASTEXITCODE) { throw 'Revision missing' }
git status --short
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
Push-Location frontend
npm.cmd ci
Pop-Location
```

Expect large downloads from the remote transformer dependency. To test the lean local requirements use a separate venv and replace -r requirements.txt with -r "$B\local\requirements.txt". Keep the original configs archived. To reproduce all nine local differences in a **second clean clone only**, run the following from its root. This replaces three tracked versions.

```powershell
Get-ChildItem "$B\local" -Force | Copy-Item -Destination . -Recurse -Force
git status --short --ignored
```

## 10. Docker restoration guide

Original project matching_engine, network matching_engine_default. All three containers exited with code 0. Docker labels reference the former parent checkout, whose Compose file is gone. Existing images may predate this source. No project bind mounts, anonymous mounts or other consumers of either named volume observed. Docker diff showed only PostgreSQL runtime directories changed. No persistent application files evident in writable layers.

| Service and container | Image and build | Storage and health |
|---|---|---|
| api / matching_engine_api | matching_engine-api:latest f73d6a895934, root Dockerfile, python:3.11-slim, two Uvicorn workers | db_data at /app/data, SQLite, GET / on 8000 |
| frontend / matching_engine_frontend | matching_engine-frontend:latest 61d206b100ed, frontend/Dockerfile, node:20-alpine standalone | waits for healthy API, wget on 3000 |
| db / matching_engine_db | postgres:16-alpine 20edbde7749f, also used by fyp-testdb-1 | postgres_data at /var/lib/postgresql/data, pg_isready on 5432 |

API and UI probe every 30s with 10s timeout, 3 retries and 20s grace in Compose. DB probes every 10s with 5s timeout and 5 retries. All restart unless stopped. DB runs independently in a full up even though the API uses SQLite. Published ports default to all interfaces. Keep this setup isolated.

**Fresh machine only.** Confirm no existing matching_engine containers, volumes or network. A different project flag alone cannot avoid fixed container name collisions. Restore §11 volumes first if needed. Optional image recovery uses docker image load -i "$B\images.tar" on a clean Docker installation. Verify IDs with docker image ls. Skip builds when testing saved images.

For a rebuild use a separate clean checkout from §9 before npm ci or any local env files. Restore missing build files. The archived UI sets the public variable only at runtime. Its default rewrite can target localhost inside the UI container. The following adjustment in a disposable restore checkout embeds a host-browser URL at build time. It is untested. Use the native frontend with a Docker API if necessary.

```powershell
Copy-Item "$B\local\.dockerignore" .
Copy-Item "$B\local\frontend\Dockerfile" frontend
(Get-Content frontend\Dockerfile) -replace '^RUN npm run build$', 'RUN NEXT_PUBLIC_API_URL=http://localhost:8000 npm run build' | Set-Content frontend\Dockerfile -Encoding ascii
docker compose -p matching_engine config -q
docker pull python:3.11-slim
docker pull node:20-alpine
docker compose -p matching_engine pull db
docker compose -p matching_engine build --pull --no-cache api frontend
docker compose -p matching_engine up -d api
docker compose -p matching_engine up -d frontend
docker compose -p matching_engine ps -a
docker compose -p matching_engine logs --tail 100 api frontend
docker inspect -f '{{.State.Health.Status}}' matching_engine_api matching_engine_frontend
```

Compose creates the default network and missing named volumes automatically. Start db only if needed, after securing the Compose password and restricting exposure. For a new empty cluster the image initializes matchuser and matchingdb. Existing clusters retain their credentials.

```powershell
docker compose -p matching_engine up -d db
docker compose -p matching_engine logs --tail 80 db
docker exec matching_engine_db pg_isready -U matchuser -d matchingdb
```

## 11. Database restoration guide

First validate both private SQLite snapshots. Run from the new clone with $B set. Counts apply to the audit date. Reconcile any differences with later activity before proceeding.

```powershell
@'
import sqlite3,sys,pathlib
for file,expected in [('host.db',(100,2,900)),('docker.db',(103,2,312))]:
    c=sqlite3.connect((pathlib.Path(sys.argv[1])/file).as_uri()+'?mode=ro',uri=True)
    assert c.execute('pragma integrity_check').fetchone()==('ok',)
    counts=tuple(c.execute('select count(*) from '+t).fetchone()[0] for t in ('candidates','job_descriptions','match_results'))
    print(file,counts)
    assert counts==expected
'@ | py -3.12 - $B
if ($LASTEXITCODE) { throw 'Check database backups' }
if (Test-Path .\matching.db) { throw 'Use a fresh checkout' }
Copy-Item "$B\host.db" .\matching.db
if ((Get-FileHash .\matching.db).Hash -ne (Get-FileHash "$B\host.db").Hash) { throw 'Copy failed' }
```

Leave matching.db absent for a blank system. FastAPI lifespan calls Base.metadata.create_all for job_descriptions, candidates and match_results. This cannot migrate existing columns. Keep snapshots separate and never merge by overwriting.

**Docker cold restore** on a fresh Linux amd64 Docker Desktop engine, before any up command. Use the same PostgreSQL build for physical recovery. The following creates Compose resources without starting services. Use saved images or build §10 first through the build step. If the exact digest is unavailable, load the archived image and verify its ID. Avoid substituting another major version.

```powershell
$pg='postgres@sha256:20edbde7749f822887a1a022ad526fde0a47d6b2be9a8364433605cf65099416'
docker pull $pg
if ($LASTEXITCODE) { throw 'Recover archived PostgreSQL image first' }
docker tag $pg postgres:16-alpine
$vols=docker volume ls -q
if ($LASTEXITCODE -or ($vols -match '^matching_engine_(db_data|postgres_data)$')) { throw 'Need fresh Docker volumes' }
docker compose -p matching_engine create --no-build api db
if ($LASTEXITCODE) { throw 'Check images and fixed names' }
foreach ($pair in @('db_data sqlite.tar','postgres_data pg16.tar')) {
  $v,$file=$pair.Split(' ')
  $volume="matching_engine_$v"
  docker volume inspect $volume --format '{{.Name}}'
  if ($LASTEXITCODE) { throw 'Missing volume' }
  docker run --rm --network none --user 0 --mount "type=bind,source=$B,target=/backup,readonly" -v "${volume}:/restore" --entrypoint sh python:3.11-slim -ec "test ! -e /restore/PG_VERSION && test ! -e /restore/matching.db && tar --numeric-owner -xpf /backup/$file -C /restore"
  if ($LASTEXITCODE) { throw 'Volume extraction failed' }
}
docker run --rm --network none -v matching_engine_db_data:/data:ro --mount "type=bind,source=$B,target=/backup,readonly" python:3.11-slim python -c "import filecmp; assert filecmp.cmp('/data/matching.db','/backup/docker.db',shallow=False)"
docker compose -p matching_engine start db
docker exec matching_engine_db pg_isready -U matchuser -d matchingdb
docker exec matching_engine_db psql -U matchuser -d matchingdb -c '\dt'
docker exec matching_engine_db psql -U matchuser -d matchingdb -c '\l'
```

Wait for readiness before psql. Compare databases, tables and per-table counts to a retained independent test restore. Record any additional databases. For a portable logical copy on the recovered test instance use a unique filename and a fresh destination database.

```powershell
if (Test-Path "$B\matchingdb.dump") { throw 'Choose new destination' }
docker exec matching_engine_db pg_dump -U matchuser -Fc matchingdb -f /tmp/matchingdb-recovery.dump
if ($LASTEXITCODE) { throw 'Dump failed' }
docker cp matching_engine_db:/tmp/matchingdb-recovery.dump "$B\matchingdb.dump"
docker cp "$B\matchingdb.dump" matching_engine_db:/tmp/verify.dump
docker exec matching_engine_db createdb -U matchuser verify_matching
if ($LASTEXITCODE) { throw 'Need a new database' }
docker exec matching_engine_db pg_restore -U matchuser -d verify_matching --exit-on-error --no-owner /tmp/verify.dump
docker exec matching_engine_db psql -U matchuser -d verify_matching -c '\dt'
```

For a confirmed external PostgreSQL instance obtain authorization and provider connection details first. With compatible PostgreSQL client tools and a secure pg_service.conf and password store configured for service matching_source, use the following. The real endpoint, provider roles, extensions, file storage and access policy require owner input. Retain provider snapshots as well.

```powershell
if (Test-Path "$B\external.dump") { throw 'Choose new destination' }
pg_dump --dbname=service=matching_source -Fc -f "$B\external.dump"
pg_restore --list "$B\external.dump"
# New isolated local PostgreSQL server only
createdb -h localhost -U postgres matching_external_test
if ($LASTEXITCODE) { throw 'Need empty test database' }
pg_restore -h localhost -U postgres -d matching_external_test --no-owner --no-acl --exit-on-error "$B\external.dump"
psql -h localhost -U postgres -d matching_external_test -c '\dt'
```

Verify source and restored counts privately. Hash later exports separately. To use PostgreSQL in the native API, supply DATABASE_URL from a secure session before launch. Compose hardcodes SQLite, so changing only the host environment will not switch its backend.

## 12. Model and dataset restoration

No trained weights, adapters, model download, persisted embedding index or custom training pipeline found. TF-IDF runs locally on inputs. Restore the databases for historical records. For new data use /upload with authorized candidate Excel and job files. Recompute only in a disposable copy using the force_rerun query. The sample workbook cannot reconstruct either database.

## 13. Application execution commands

From the clone root in two PowerShell windows. For a smoke test use the dedicated blank file below. For ordinary restored native use omit the smoke assignment and start in a fresh shell with DATABASE_URL unset.

```powershell
if (Test-Path smoke.db) { throw 'Use a fresh smoke database' }
$env:DATABASE_URL='sqlite:///./smoke.db'
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

```powershell
Set-Location frontend
$env:NEXT_PUBLIC_API_URL='http://127.0.0.1:8000'
npm.cmd run dev -- --hostname 127.0.0.1
```

For a production build check stop dev first, run npm.cmd run build in frontend. Docker copies static and public files into the standalone server. No additional worker startup required.

## 14. Testing and verification

Use only the isolated smoke server above. Confirm the listener belongs to the test before sending writes. In a third shell run

```powershell
$u='http://127.0.0.1:8000'
(Invoke-RestMethod "$u/").status
(Invoke-WebRequest -UseBasicParsing 'http://127.0.0.1:3000').StatusCode
$j=Invoke-RestMethod "$u/ingest/job" -Method Post -ContentType application/json -Body '{"title":"Python Engineer","required_skills":"Python, SQL"}'
Invoke-RestMethod "$u/ingest/candidate" -Method Post -ContentType application/json -Body '{"name":"Smoke","current_title":"Python Engineer","parsed_skills":"Python, SQL","years_of_experience":3}'
$r=Invoke-RestMethod "$u/match/$($j.jd_id)?force_rerun=true"
if ($r[0].rank -ne 1) { throw 'Ranking failed' }
Invoke-RestMethod "$u/match/$($j.jd_id)/$($r[0].candidate_id)"
```

Expect ok, HTTP 200, generated IDs and a rank-one result with score and explanation. Check /match in the browser and refresh to test cached results. Verify restored copies separately with read-only counts before opening the UI. No tracked automated suite. Optional local benchmarks run with .\.venv\Scripts\python.exe measure_metrics.py and .\.venv\Scripts\python.exe test_api_latency.py from a disposable populated copy after restoring scripts. Matching may write results.

## 15. Expected application URLs and ports

UI http://localhost:3000 including /upload and /match. API http://127.0.0.1:8000/ and interactive docs http://127.0.0.1:8000/docs. PostgreSQL localhost 5432 only if enabled. API CORS allows localhost and 127.0.0.1 on 3000.

## 16. Troubleshooting

- Missing fastapi indicates the wrong interpreter or incomplete pip install. Use the venv executable and pip check. If wheel resolution fails, record the failing version and test Python 3.11 as in Docker.
- For TS5103 use the pinned GitHub tsconfig. For npm resolution failures compare lockfile and manifest before trying npm.cmd ci --legacy-peer-deps as the Dockerfile does.
- Missing frontend Dockerfile requires the private overlay. For browser DNS errors rebuild with §10 or run UI natively. The hostname api belongs to the Compose network.
- Check occupied ports with Get-NetTCPConnection -State Listen -LocalPort 3000,8000,5432. Leave unrelated processes alone. Avoid changing UI port without addressing CORS.
- Empty results may mean wrong working directory or volume. Verify DATABASE_URL privately. Check volume ownership if SQLite is read-only. For concurrent table creation errors initialize once with a single Uvicorn worker. Compose warns about obsolete version 3.9.

## 17. Safe shutdown and restart

Use Ctrl+C in native server terminals. Restart via §13 with the intended database. For Docker use docker compose -p matching_engine stop and docker compose -p matching_engine start for existing services. Check ps and logs as above. Avoid volume reset commands.

## 18. Project-specific Docker cleanup commands

**Future only after independent restore, explicit deletion decision and rechecking ownership.** Run from the original checkout. Confirm IDs match §10, all services are stopped, no other consumers exist and the old parent path refers to this deployment. Skip anything uncertain. No forced removal.

```powershell
docker ps -a --filter label=com.docker.compose.project=matching_engine
docker ps -a --filter volume=matching_engine_db_data
docker ps -a --filter volume=matching_engine_postgres_data
docker network inspect matching_engine_default --format '{{json .Containers}}'
docker ps -a --filter ancestor=matching_engine-api:latest
docker ps -a --filter ancestor=matching_engine-frontend:latest
# Only after manual review
docker rm matching_engine_frontend matching_engine_api matching_engine_db
docker network rm matching_engine_default
docker image rm matching_engine-api:latest matching_engine-frontend:latest
```

Keep shared postgres:16-alpine and all unrelated or unidentified resources. Only if intentionally retiring both original databases after verifying two backups and test restores, the irreversible commands are

```powershell
docker volume rm matching_engine_db_data
docker volume rm matching_engine_postgres_data
```

## 19. Local files safe to delete

After successful recreation, .venv (1.071 GB), frontend/node_modules (294 MB), frontend/.next (57 MB) and Python caches are disposable. Tree total about 1.423 GB logical, no duplicate or multiply linked files flagged. Docker reported 8.611 GB and 209.9 MB unique image bytes, about 48 MB volumes and approximately 37 kB writable layers. Combined estimate about 10.29 GB decimal before backups. Shared layers, build cache, allocation and Docker Desktop virtual disk behavior may reduce actual host savings.

## 20. Files and data that must be preserved

Keep §4 changes, this guide, main revision, both SQLite snapshots, both volume archives, historical results, private originals, provider exports and secure credential access. Preserve old images if exact deployed behavior matters. Keep backups encrypted outside the checkout. A checkout ZIP alone cannot capture Docker storage.

## 21. Restoration verification results

- Executed live GitHub reference check, isolated clone and fsck, Python compileall of cloned app, fresh Python 3.12 venv creation, frontend lock v3 direct declaration comparison and Compose config validation. All passed. Initial sandbox Git ownership, ignore and Docker access issues were resolved by owner-context checks.
- Empty venv import failed with missing fastapi before dependency installation. Compose parsing did not verify Dockerfile availability. Frontend Dockerfile absent remotely.
- Read-only local and Docker SQLite integrity checks returned ok. Docker files streamed from stopped containers. PostgreSQL cluster structure confirmed without starting it or querying rows.
- Git bundle verified, nine local file hashes matched. SQLite online backup matched the complete source SQL dump. Both reopened snapshots passed integrity and row counts. Docker has three additional candidate IDs. Neither job ID overlaps. Keep both histories. PostgreSQL 16 tar read through 1,269 files. Offline catalog scan found no matching application table names or high-numbered user relation files across four database directories. Likely bootstrap-only, pending SQL validation.
- Preliminary test used the remote clone with existing venv, temporary SQLite and FastAPI TestClient. Health, job and candidate ingestion, fresh and cached ranking and match details passed with torch, transformers, sentence_transformers and huggingface_hub imports blocked. Git search found transformer references only in requirements, README discussion and SCALING.md future example. No runtime usage in local scripts. Removal is a proposal only. Existing venv includes sentence-transformers 3.0.0, torch 2.11.0, Pydantic 2.7.1 and scikit-learn 1.4.2. Neither dependency set tested from scratch.
- Existing frontend dependencies gave TS5103 on local config. GitHub config with local source and dependencies gave zero TypeScript diagnostics. QUICK_START hardcodes obsolete parent paths. Use clone root. Job files accept .docx and .pdf, spreadsheets .xlsx and .xlsm.
- No large pip/npm installs, pulls, builds, live server or browser tests, provider access or PostgreSQL trial start. Budget roughly 1–3 GB installed for native verification plus temporary space based on existing folders. Image rebuild could require 9 GB or more plus build cache based on Docker usage. Only needed to validate clean dependency resolution and builds. No proof of end-to-end restoration.

## 22. Outstanding blockers and unresolved issues

Missing remote files, unresolved runtime and TypeScript differences, unverified external state, different SQLite histories, unknown PostgreSQL contents and no verified off-machine archive. Confirm whether historical images and external originals are needed. Do not assume the earlier deployment matches the current checkout.

## 23. Final archival checklist

- [ ] Confirm encrypted destination, GitHub access, external databases and original document locations.
- [ ] Preserve nine paths and guide, both SQLite copies, two volume archives and any required images and exports.
- [ ] Verify manifest on two independent copies. Check SQLite counts and recover PostgreSQL in isolation.
- [ ] Review proposed fixes and approve any repository changes separately. Record final tested SHA.
- [ ] Perform clean installs, UI build, API ranking and browser checks. Confirm historical data on restored copies.
- [ ] Recheck Git status, DB changes, Docker consumers and backup freshness immediately before retirement.

## 24. Final deletion readiness verdict

**NOT SAFE TO DELETE.** The remote source baseline is recoverable. Unique work and persistent data remain at risk until the checklist passes.

