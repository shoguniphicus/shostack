# MySQL-family diagnostic command reference

Companion to [credential exposure diagnosis](../SKILL.md). These are generic operator-executed read-only probes, not an autonomous scanner. Use only on authorized systems. Select the relevant commands after identifying the server/version, privileges and deployment type. Execute separately, use existing approved access, and keep output local; redact before transferring any results. Commands and SQL are reference-checked against MySQL 8.4, not live-tested here. MariaDB, older MySQL, managed variants and permission models differ.

## 1. Capture server identity and telemetry coverage first

Connect through the approved socket, credential manager or interactive client. For example, with an already configured MySQL login path:

```sh
mysql --login-path=incident-readonly
```

Do not place passwords on a command line, in a URL, in shell history or in a report. The login path above is illustrative, not a required account. A diagnostic identity may need separately approved visibility across sessions and metadata; do not grant it automatically.

```sql
SELECT VERSION() AS version, @@version_comment AS product,
       UTC_TIMESTAMP() AS observed_utc,
       @@global.time_zone AS configured_time_zone;

SHOW GLOBAL VARIABLES WHERE Variable_name IN (
  'port','bind_address','skip_networking','skip_name_resolve',
  'require_secure_transport','performance_schema','host_cache_size',
  'general_log','log_output','slow_query_log','log_bin',
  'binlog_format','binlog_expire_logs_seconds','expire_logs_days',
  'mysqlx_port','mysqlx_bind_address'
);

SHOW GLOBAL STATUS WHERE Variable_name IN (
  'Uptime','Connections','Aborted_connects','Aborted_clients',
  'Threads_connected','Max_used_connections'
);
```

A missing variable is not a safe setting. Inspect actual deployment configuration and version-specific alternatives. Record uptime, restarts, retention, permissions and counter resets. Global counts do not attribute success to a specific source. Current logging configuration does not prove historical coverage.

## 2. Current sessions: who is connected now?

For MySQL with accessible Performance Schema:

```sql
SELECT PROCESSLIST_ID AS session_id,
       PROCESSLIST_USER AS account_name,
       PROCESSLIST_HOST AS observed_host,
       PROCESSLIST_DB AS selected_db,
       PROCESSLIST_COMMAND AS command_type,
       PROCESSLIST_TIME AS state_seconds,
       CONNECTION_TYPE
FROM performance_schema.threads
WHERE TYPE = 'FOREGROUND' AND PROCESSLIST_ID IS NOT NULL
ORDER BY PROCESSLIST_ID
LIMIT 200;
```

Fallback where the product exposes INFORMATION_SCHEMA.PROCESSLIST:

```sql
SELECT ID, USER, HOST, DB, COMMAND, TIME
FROM information_schema.PROCESSLIST
ORDER BY ID
LIMIT 200;
```

If the preferred table or column is unavailable, adapt to the installed version; avoid copying SHOW FULL PROCESSLIST or raw INFO/PROCESSLIST_INFO, which can include SQL and sensitive literals. Confirm whether the account can see other users' sessions (e.g. PROCESS privilege for processlist visibility; access to Performance Schema tables is separately controlled). A result limited to one's own session is not server-wide evidence.

State time is not login time. Exclude/label the diagnostic session itself, internal/background and unauthenticated threads. Account for proxies, NAT, DNS and local sockets. An unfamiliar source is a finding to investigate, not automatic attribution. These are live snapshots and cannot recover terminated sessions.

## 3. Recent connection metadata: evidence after disconnection

Where MySQL Performance Schema connection statistics are enabled and accessible:

```sql
SELECT USER, HOST, CURRENT_CONNECTIONS, TOTAL_CONNECTIONS
FROM performance_schema.accounts
WHERE USER IS NOT NULL AND HOST IS NOT NULL
ORDER BY TOTAL_CONNECTIONS DESC, USER, HOST
LIMIT 200;

SELECT IP, HOST, COUNT_AUTHENTICATION_ERRORS,
       SUM_CONNECT_ERRORS, FIRST_SEEN, LAST_SEEN,
       FIRST_ERROR_SEEN, LAST_ERROR_SEEN
FROM performance_schema.host_cache
ORDER BY LAST_SEEN DESC, IP
LIMIT 200;
```

The accounts table aggregates connections by observed user and host, subject to instrumentation capacity and resets; it does not supply a per-login timeline. Null entries may include failed authentication/internal activity. Use it to identify potentially relevant account/host pairs; correlate with authoritative authentication evidence. Host cache tracks connection attempts and errors for applicable non-loopback TCP clients; it can be evicted, disabled or reset. It is not a successful-login ledger. SUM_CONNECT_ERRORS has specific handshake/blocking semantics, not a count of all failures. FIRST_SEEN/LAST_SEEN are attempt observations, not login timestamps. MariaDB support/columns may differ. Do not truncate/reset these tables or flush hosts during diagnosis.

For every bounded query record the row limit and whether it was reached; narrow by authorized account/host or use stable keyset paging/bounded local extraction when completeness is needed. Repeated live pages can change; report this rather than claiming a consistent full snapshot. Do not treat a truncated result as exhaustive.

## 4. Network and listener controls

Linux host examples (read-only; use an already authorized operator shell):

```sh
date -u
ss -lntp
ss -ntp
```

Inspect only relevant endpoints locally, including configured nondefault ports and IPv6. Socket output may require privileges for process metadata. Listening and established sockets are not authentication records.

For containerized deployments:

```sh
docker ps --format '{{.Names}}\t{{.Ports}}'
docker port <db-container>
docker inspect --format '{{json .NetworkSettings.Ports}}' <db-container>
```

Substitute the authorized container name locally. Do not use full docker inspect, docker compose config or environment dumps as they may reveal secrets. Inspect container/host networking and the actual effective ingress policy. For Linux, use the installed firewall's read-only listing (e.g. nft list ruleset, iptables -S and iptables -t nat -S, or ufw status verbose) with existing authorized privileges. Review forwarding and cloud controls; keep full rule sets private. Docker port publication can bypass assumptions based on UFW's ordinary input/output path. Managed databases require equivalent provider checks of endpoint exposure, security groups, authorized networks, routing and audit settings.

From an approved trusted source and a separately approved external/denied source, test only the exact authorized endpoint, substituting the real hostname and port locally:

```sh
nc -vz -w 3 "$DB_HOST" "$DB_PORT"
```

Use the local nc implementation's equivalent timeout flags if needed. Record DNS/IP family, vantage point, timestamp, target alias and result; test configured families/paths separately. No passwords are necessary for this transport test. An open TCP socket establishes reachability only. A timeout/refusal describes that path at that time; validate correct DNS, route and healthy target using the trusted control. No external vantage point means the negative test is BLOCKED.

## 5. Account and privilege scope

```sql
SELECT User, Host
FROM mysql.user
ORDER BY User, Host
LIMIT 200;
```

Review account host patterns (including broad wildcards), anonymous accounts, unexpected admin/service identities and authentication/lock status using product-specific metadata. mysql.user visibility may be restricted. Do not select authentication_string, password hashes or entire grant-table rows.

Use the installed product's SHOW GRANTS for individually scoped accounts and effective roles, or equivalent privileged inspection through an approved operator. Inspect privately: some versions/products include authentication-related material in grant output. Summarize privilege categories, not raw grants. Compare with known-good inventory and account-change logs. A broad host rule plus network reachability increases risk but does not prove login; roles/global grants can widen potential blast radius. Confirm which databases/objects and admin capabilities are reachable without querying actual customer data.

## 6. Historical access, modifications and persistence

Establish available log types and the earliest/latest evidence timestamps. Review locally or in an authorized evidence store; restrict extraction to the relevant time window, known account/source and relevant event types. Preserve originals before rotation where possible.

| Evidence source | What to look for | Critical limitation |
|---|---|---|
| Database audit / provider authentication logs | Explicit successful/failed login, account, source, connection ID, statements if configured | Coverage varies by product, edition, audit policy and retention |
| General query log (if already enabled) | Connect/disconnect and received SQL; correlate outcomes and connection IDs | Often disabled; received SQL is not proof of execution, success or returned bytes; can contain secrets |
| Error log / service journal | Denied authentication, startup, crashes, relevant warnings | Not a comprehensive successful-login or statement log |
| Slow query log | Selected expensive operations | Not all statements/reads |
| Performance Schema statement history | Recent instrumented statement types, digests, row counters/errors if present | Bounded, volatile, optional; not a durable audit trail; thread attribution may be lost |
| Binary logs | Recorded committed changes/DDL and relevant administrative changes, depending on configuration | Ordinary SELECT activity is not a complete part of binlog evidence; attribution can be incomplete |
| Firewall/cloud flow/proxy logs | Source/destination, time, network volume/acceptance | Transport evidence, not database authentication or proof of specific records transferred |
| Reverse proxy/web/CDN logs | Requests, route, response metadata, time window of possible secret exposure | Status codes and byte counts alone do not establish response contents |

Do not export raw log lines, SQL, response bodies, authentication strings or row events to an agent. Use a local parser or restricted analyst to produce redacted structured summaries. Preserve original timestamps/time zones and reconcile skew. Interpret bytes or rows sent as indicators only when attributable; prove actual data disclosure with corroborating evidence. If active logging is needed, propose it as a separate authorized change with privacy, volume and performance considerations.

Optional read-only Performance Schema history check, only if the installed table and consumer exist:

```sql
SELECT NAME, ENABLED
FROM performance_schema.setup_consumers
WHERE NAME LIKE 'events_statements%';

SELECT THREAD_ID, EVENT_ID, EVENT_NAME,
       MYSQL_ERRNO, ROWS_SENT, ROWS_AFFECTED, ROWS_EXAMINED
FROM performance_schema.events_statements_history_long
ORDER BY TIMER_START DESC
LIMIT 200;
```

Use bounded predicates if the retained buffer is large. Timer values are relative instrumentation time, not a UTC incident timeline; join to current thread identity only when attribution is still available and valid. Exclude SQL_TEXT, MESSAGE_TEXT, DIGEST_TEXT and query samples from agent-facing extracts. Empty/disabled history is UNKNOWN for past activity.

Inventory schema-object metadata where visibility permits; compare offline with a trusted baseline, including definers/privilege changes where relevant:

```sql
SELECT EVENT_SCHEMA, EVENT_NAME, STATUS
FROM information_schema.EVENTS
ORDER BY EVENT_SCHEMA, EVENT_NAME LIMIT 200;

SELECT TRIGGER_SCHEMA, TRIGGER_NAME, EVENT_OBJECT_TABLE
FROM information_schema.TRIGGERS
ORDER BY TRIGGER_SCHEMA, TRIGGER_NAME LIMIT 200;

SELECT ROUTINE_SCHEMA, ROUTINE_NAME, ROUTINE_TYPE
FROM information_schema.ROUTINES
ORDER BY ROUTINE_SCHEMA, ROUTINE_NAME LIMIT 200;
```

These inventories can include legitimate objects and may be privilege-filtered. Compare metadata, migration history, account/role logs, and a known-good schema/backup. Do not run discovered routines or disable/delete them during diagnosis. Review binary logs or backups on a restricted offline system if needed; row events and dumps are sensitive.

## 7. Secret-disclosure path

In an authorized source checkout, filename-only Git checks can help identify tracked environment files or historical artifact names:

```sh
git ls-files -- '.env' ':(glob)**/.env' '.env.*' ':(glob)**/.env.*'
git log --all --name-only --format= -- '.env' ':(glob)**/.env' '.env.*' ':(glob)**/.env.*'
```

These are examples, not a complete secret scan. Distinguish nonsecret templates from live files, account for untracked deployment artifacts, alternate names, backups, Git objects, CI and image layers. A clean current tree does not clear history or deployed content. Run any secret scanner with redacted output and restricted scope; never commit or send actual values.

Inspect deployed document root, static-file routing, reverse proxy/CDN behavior, hidden-file handling and backup artifacts without dumping configuration containing secrets. Reproduce the route safely with a nonsecret sentinel in a disposable equivalent deployment. Validate the actual production config and authorized negative route checks without retrieving the real secret. Do not generate new publicly accessible files on production merely to test.

## 8. Recheck after authorized remediation

Repeat the trusted and denied network probes, session/account inventory and relevant log review. Verify the secret route no longer serves sensitive artifacts, approved app/admin/worker paths still operate, revoked identities are rejected through a coordinated authorized test, and pre-existing unauthorized sessions are no longer present. Track key rotations and dependency health without copying values. Document actual observed outcomes and unresolved retrospective gaps; never claim historical exfiltration was disproved merely because current controls pass.

## References

- [MySQL 8.4 account names and host matching](https://dev.mysql.com/doc/refman/8.4/en/account-names.html)
- [MySQL process list](https://dev.mysql.com/doc/refman/8.4/en/performance-schema-processlist-table.html) and [threads](https://dev.mysql.com/doc/refman/8.4/en/performance-schema-threads-table.html)
- [MySQL connection statistics](https://dev.mysql.com/doc/refman/8.4/en/performance-schema-connection-tables.html) and [host cache](https://dev.mysql.com/doc/refman/8.4/en/performance-schema-host-cache-table.html)
- [MySQL Performance Schema](https://dev.mysql.com/doc/refman/8.4/en/performance-schema.html) and [server logs](https://dev.mysql.com/doc/refman/8.4/en/server-logs.html)
- [Docker packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
