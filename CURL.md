# Review of `curl`
```
uv run collect-repo-issues curl/curl --limit 3000
uv run flustered-cluck cluster-issues research/issues_curl_curl_20260315T162355.json --n-clusters 10

Loading cached embeddings from research/issues_curl_curl_20260315T162355.json.embeddinggemma_300m.npy
Clustering into 10 groups...
Labeling clusters using mistral-small:24b...
                                                                              Systemic Issue Clusters                                                                               
┏━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Cluster ┃ Proposed Label                 ┃ Count ┃ Representative Examples                                                                                                       ┃
┡━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    0    │ Networking                     │   474 │ • #20823: Infinite loop on CURLOPT_COOKIEFILE="/"                                                                             │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20771: Document that --fail undoes --retry                                                                                 │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20699: Documentation gap: manpage.md lacks reproducible example for generating curl man page                               │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    1    │ Documentation Issues           │   101 │ • #20922: curl manpage:                                                                                                       │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20415: curl_easy_perform manpage:                                                                                          │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20401: SSLCERTS.md                                                                                                         │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    2    │ SSL/TLS Issues                 │   267 │ • #20590: ossl_get_channel_binding fails with ML-DSA certificates with "Could not find digest algorithm UNDEF (NID 0)"        │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20663: curl error 35                                                                                                       │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #11411: Look for certificates in all "well-known" locations                                                                 │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    3    │ Networking Issues              │   337 │ • #15628: localhost. resolution is broken                                                                                     │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20715: --follow doesn't respect 303 method change unless --data also present                                               │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20669: Broken auto retry                                                                                                   │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    4    │ Networking SSL                 │   335 │ • #20927: ldap: cannot setup connect via cleartext ldap since 8.18.0 (Windows)                                                │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20897: Curl 8.19 Fails With SSL Error on Win 10                                                                            │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20655: Using --insecure and --ech hard together breaks                                                                     │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    5    │ CI Build Failures              │   141 │ • #20580: Fuzzer CI builds fail: client version 1.41 is too old                                                               │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20436: pytest: 03_02_h3_goaway flakiness follow-up on #20162                                                               │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20376: RELEASE-NOTES triggers false positive langauge errors in CI                                                         │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    6    │ Build Issues                   │   242 │ • #20924: [Regression] 8.19.0 fails to build with gcc-4.2 due to pragmas inside functions                                     │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20889: build: regression LibreSSL native crypto lib with ngtcp2 1.15.0+                                                    │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20816: HTTP3 support with Openssl 3.6.1 and ngtcp2                                                                         │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    7    │ Networking                     │   341 │ • #20815: Infinite loop in mqtt                                                                                               │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #19462: docs/examples/multi-uv.c 's on_uv_timeout 's req->data is invalid                                                   │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20641: 8.18: re-adding of handle into multi while paused due to asynchronous certificate verification does not unpause it. │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    8    │ Networking Issues              │   391 │ • #20105: Requests start failing after long running connections on 8.17 release                                               │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20753: implicit conversion reports from `~FLAG` / `~MASK` macros (suggest `U` suffix)                                      │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20740: EMFILE when uploading more files than `ulimit -n`                                                                   │
├─────────┼────────────────────────────────┼───────┼───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    9    │ Build Issues                   │   371 │ • #20892: 8.19.0 breaks compilation with ancient GCC (eg GCC 4.2)                                                             │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20766: typo in build from source doc                                                                                       │
│         │                                │       │                                                                                                                               │
│         │                                │       │ • #20658: cmake: CURL_USE_SCHANNEL option                                                                                     │
└─────────┴────────────────────────────────┴───────┴───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

Clustered data saved to 'clustered_issues_curl_curl_20260315T162355_20260317T211156.json'

Fetching diffs for 500 commits...
Loading cached embeddings from research/source_history_curl.json.diff_aware.embeddinggemma_300m.npy
Clustering into 10 structural intent groups...
Labeling structural intent groups using mistral-small:24b...
                                    Structural Intent Clusters (Logic Workstreams)                                     
┏━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Cluster ┃ Structural Intent Label        ┃ Commits ┃ Representative Logic Changes                                   ┃
┡━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    0    │ Incremental Improvements       │      38 │ • mk-ca-bundle.pl: make generated timestamps deterministic     │
│         │                                │         │                                                                │
│         │                                │         │ • badwords-all: exit with correct code on errors               │
│         │                                │         │                                                                │
│         │                                │         │ • badwords: detect the the and with with                       │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    1    │ Incremental Maintenance        │      61 │ • configure: add option to trace pkg-config detection details  │
│         │                                │         │                                                                │
│         │                                │         │ • docs/lib: fix typos                                          │
│         │                                │         │                                                                │
│         │                                │         │ • HTTP3.md: drop outdated mentions of OpenSSL-QUIC             │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    2    │ Code Cleanup                   │      39 │ • build: compiler warning silencing tidy-ups                   │
│         │                                │         │                                                                │
│         │                                │         │ • tidy-up: miscellaneous                                       │
│         │                                │         │                                                                │
│         │                                │         │ • mprintf: silence clang-tidy `readability-suspicious-call-arg │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    3    │ Incremental Refactoring        │      31 │ • tool_cfgable: free the SSL signature algorithms              │
│         │                                │         │                                                                │
│         │                                │         │ • configure: fix LibreSSL ngtcp2 1.15.0+ crypto lib selection  │
│         │                                │         │                                                                │
│         │                                │         │ • openssl: trace count of found / imported Windows native CA r │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    4    │ Documentation Updates          │      14 │ • RELEASE-NOTES: fix typo                                      │
│         │                                │         │                                                                │
│         │                                │         │ • RELEASE-NOTES: synced                                        │
│         │                                │         │                                                                │
│         │                                │         │ • RELEASE-NOTES: synced                                        │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    5    │ Build System Enhancement       │      58 │ • cmake: resolve imported targets recursively when generating  │
│         │                                │         │                                                                │
│         │                                │         │ • cmake: add `CURL_GCC_ANALYZER` option, enable in CI, fix/sil │
│         │                                │         │                                                                │
│         │                                │         │ • build: hook up badwords check to lint targets                │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    6    │ Bug Fixes and Refactoring      │      72 │ • curl_get_line: fix potential infinite loop when filename is  │
│         │                                │         │                                                                │
│         │                                │         │ • protocol source, all about protocols and uri schemes         │
│         │                                │         │                                                                │
│         │                                │         │ • lib: keepon improving                                        │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    7    │ Dependency Management          │      54 │ • GHA: make typos ignore RELEASE-NOTES                         │
│         │                                │         │                                                                │
│         │                                │         │ • GHA: drop installing impacket for curl built without SMB sup │
│         │                                │         │                                                                │
│         │                                │         │ • GHA: update awslabs/aws-lc to v1.69.0                        │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    8    │ Build System Refactoring       │      35 │ • build: include curlx headers directly in src and tests       │
│         │                                │         │                                                                │
│         │                                │         │ • build: drop unused `snprintf()` feature check on Windows     │
│         │                                │         │                                                                │
│         │                                │         │ • build: do not include wolfSSL header in `curl_setup.h`       │
├─────────┼────────────────────────────────┼─────────┼────────────────────────────────────────────────────────────────┤
│    9    │ Bug Fixes                      │      98 │ • ldap: fix to initialize cleartext connection on Windows      │
│         │                                │         │                                                                │
│         │                                │         │ • url: use URL for url even in comments                        │
│         │                                │         │                                                                │
│         │                                │         │ • doh: fix memory-leak when doing a second DoH resolve         │
└─────────┴────────────────────────────────┴─────────┴────────────────────────────────────────────────────────────────┘

Clustered structural history saved to 'clustered_diffs_source_history_curl_20260317T211456.json'
╭───────────────────────────────────────────────────────╮
│ Structural Entropy Profile (Treadmill Forensic Audit) │
╰───────────────────────────────────────────────────────╯
                  Top 10 Architectural Hotspots & Wrestling Signals                  
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━┓
┃ File Path                     ┃ Churn ┃ Primary Author ┃ Avg Impact ┃   Status    ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━┩
│ CMakeLists.txt                │    43 │ Viktor Szakats │      114.0 │  WRESTLING  │
│ lib/url.c                     │    36 │ Viktor Szakats │      371.6 │  WRESTLING  │
│ lib/http.c                    │    31 │ Viktor Szakats │      368.5 │  WRESTLING  │
│ lib/vtls/openssl.c            │    31 │ Viktor Szakats │      465.9 │ STABILIZING │
│ .github/workflows/windows.yml │    30 │ Viktor Szakats │       68.1 │ STABILIZING │
│ lib/curl_setup.h              │    30 │ Viktor Szakats │      166.2 │ STABILIZING │
│ lib/ftp.c                     │    29 │ Viktor Szakats │      355.0 │  WRESTLING  │
│ .github/workflows/linux.yml   │    27 │ Viktor Szakats │      131.7 │ STABILIZING │
│ lib/multi.c                   │    27 │ Viktor Szakats │      329.3 │ STABILIZING │
│ lib/cf-socket.c               │    23 │ Viktor Szakats │      307.7 │  WRESTLING  │
└───────────────────────────────┴───────┴────────────────┴────────────┴─────────────┘
              Repository Entropy Metrics              
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Dimension               ┃      Metric ┃ Status     ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Churn Concentration     │       30.0% │ UNSTABLE   │
│ Knowledge Fragmentation │       73.7% │ FRAGMENTED │
│ Commit Impact Ratio     │    97.3 LOC │ HEAVY      │
│ Maintenance Load        │ 21.8% Fixes │            │
└─────────────────────────┴─────────────┴────────────┘
Loading embeddings from research/source_history_curl.json.diff_aware.embeddinggemma_300m.npy
╭────────────────────────────────────────────────────────╮
│ Verification Mode: SOURCE Mode - 'Going Fast' Analysis │
╰────────────────────────────────────────────────────────╯
                                                  Detected Source Echoes (The Treadmill)                                                   
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cluster                        ┃ Original                                    ┃ Echo (Recent)                               ┃ Similarity ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Build System Optimization      │ build: constify `memchr()`/`strchr()`/et... │ build: constify `memchr()`/`strchr()`/et... │       0.93 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Error Handling and Consistency │ codespell: ignore false positive found i... │ CI: do not codespell `RELEASE-NOTES`...     │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Error Handling and Consistency │ badwords: move into ./scripts, speed up...  │ badwords: dedupe invocation into a runna... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: fix logic for openssl/zlib binuti... │ cmake: enable binutils ld workaround for... │       0.90 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: skip binutils ld hack if zlib/ope... │ cmake: enable binutils ld workaround for... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: fix `CURL_DROP_UNUSED` accidental... │ cmake: omit `curl.rc` from curltool lib...  │       0.86 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: add `BORINGSSL_VERSION` configura... │ cmake: add `CURL_PATCHSTAMP` configurati... │       0.91 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ include: avoid recursive macros...          │ curl/curl.h: revert to recursive macros ... │       0.92 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: improve clang-tidy invocation for... │ cmake: sync clang-tidy arg order in test... │       0.86 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: sync clang-tidy arg order in test... │ cmake: fix system include directory posi... │       0.86 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: include `curl/curl.h` as system h... │ cmake: add C++ integration test...          │       0.86 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ build: adjust minimum version for some c... │ build: enable `-Wjump-misses-init` for c... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: omit `curl.rc` from curltool lib...  │ cmake: limit clang-tidy to the shared li... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: replace internal option with a ne... │ cmake: rename `testbins` target to `tt`,... │       0.92 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ build: enable `-Wjump-misses-init` for c... │ build: map Apple clang 26.4+ to llvm/cla... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: fix passing system header directo... │ cmake: fix system include directory posi... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: minor fixes to test targets after... │ cmake: minor improvements to integration... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: fix system include directory posi... │ cmake: improve clang-tidy test command-l... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Build System Enhancements      │ cmake: fix `LOCATION` property read erro... │ cmake: fix `LOCATION` property access co... │       0.93 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Incremental Refactoring        │ curl_setup.h: simplify curl memory macro... │ fopen.h: simplify curl memory macro mapp... │       0.91 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Incremental Refactoring        │ build: tidy up curl-specific fstat calls... │ build: move curl stat struct type to the... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Incremental Refactoring        │ http: fix Curl_compareheader for multi v... │ http: make Curl_compareheader handle mul... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Incremental Refactoring        │ test1625: unit test for Curl_comparehead... │ test1626: Curl_copy_header_value unit te... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Incremental Refactoring        │ test1626: Curl_copy_header_value unit te... │ test1627: Curl_get_scheme unit test...      │       0.86 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Maintenance                    │ tidy-up: miscellaneous...                   │ tidy-up: miscellaneous...                   │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Maintenance                    │ INSTALL-CMAKE.md: document Apple framewo... │ INSTALL-CMAKE.md: document new static op... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Bug Fixes                      │ tool_doswin: avoid Windowsisms in socket... │ tool_doswin: avoid Windowsisms in socket... │       0.98 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Bug Fixes                      │ tests/server: tidy-up error messages (Wi... │ tests/server/sockfilt: avoid possible en... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: strip Windows/MS-DOS/Android binari... │ GHA/non-native: fix size/file listing fo... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: update ngtcp2/nghttp3 to v1.15.0...    │ GHA: update ngtcp2/ngtcp2 to v1.20.0...     │       0.95 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/windows: fail CI early on stunnel in... │ GHA/windows: install stunnel manually, e... │       0.92 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: use `ubuntu-slim` image in 3 jobs...   │ GHA: switch 3 more small jobs to `ubuntu... │       0.93 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: update openssl/openssl to v3.6.1...    │ GHA: update google/boringssl to v0.20260... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: update google/boringssl to v0.20260... │ GHA: update google/boringssl to v0.20260... │       0.99 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA: update google/boringssl to v0.20260... │ GHA: update ngtcp2/ngtcp2 to v1.21.0...     │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/windows: replace Cygwin distro serve... │ GHA/windows: bump cygwin/cygwin-install-... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/windows: mark test 3000 flaky too...    │ GHA/windows: mark 3023/3024 flaky...        │       0.94 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/linux: switch clang-tidy job to cmak... │ GHA/linux: bump sanitizer jobs to clang ... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/linux: bump sanitizer jobs to clang ... │ GHA/linux: replace scan-build with clang... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Dependency Management          │ GHA/linux: delete unused autotools clang... │ GHA/linux: replace scan-build with clang... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Documentation Maintenance      │ RELEASE-NOTES: synced...                    │ RELEASE-NOTES: synced...                    │       1.00 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Configuration Adjustments      │ openssl: fix compiler warning with OpenS... │ openssl: adapt to OpenSSL master adding ... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Configuration Adjustments      │ usercertinmem: use the correct cert BIO...  │ examples: improve OpenSSL certificate ex... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: enable and fix `readability-... │ clang-tidy: fix `readability-suspicious-... │       0.89 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: fix `readability-suspicious-... │ clang-tidy: enable `bugprone-signed-char... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: check `readability-redundant... │ clang-tidy: check `readability-redundant... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: enable `bugprone-signed-char... │ clang-tidy: check `bugprone-macro-parent... │       0.90 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: enable more checks...           │ clang-tidy: enable `clang-analyzer-*` ch... │       0.88 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: sort list ...                   │ clang-tidy: link to main documentation p... │       0.87 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: check `bugprone-macro-parent... │ clang-tidy: add missing parentheses to d... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: add arg names to prototypes ... │ clang-tidy: add arg names to prototypes ... │       0.91 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: add missing parentheses to d... │ clang-tidy: add more missing parentheses... │       0.85 │
├────────────────────────────────┼─────────────────────────────────────────────┼─────────────────────────────────────────────┼────────────┤
│ Code Quality Improvement       │ clang-tidy: enable `readability-math-mis... │ clang-tidy: add missing and delete redun... │       0.85 │
└────────────────────────────────┴─────────────────────────────────────────────┴─────────────────────────────────────────────┴────────────┘
╭──────────────────────────────── Hypothesis Verdict ──────────────────────────────────────╮
│                                                                                          │
│     Final Verification Report (SOURCE)                                                   │
│                                                                                          │
│     • Temporal Echoes: 62 detected.                                                      │
│       (Clusters of high-similarity work appearing in short windows.)                     │
│                                                                                          │
│     • Treadmill Probability: HIGH                                                        │
│                                                                                          │
╰──────────────────────────────────────────────────────────────────────────────────────────╯
```