window.BENCHMARK_DATA = {
  "lastUpdate": 1797338280073,
  "repoUrl": "https://github.com/EOPF-Explorer/titiler-eopf",
  "entries": {
    "titiler-eopf Benchmarks": [
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "abc30140cdbc78c1b8d5cb41bd377e12ee9ba5c6",
          "message": "Merge pull request #94 from EOPF-Explorer/feat/add-benchmark\n\nfeat: add pytest benchmark",
          "timestamp": "2026-04-01T11:47:30+02:00",
          "tree_id": "226b8936171edd1b21c1a080256430eea661c143",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/abc30140cdbc78c1b8d5cb41bd377e12ee9ba5c6"
        },
        "date": 1775037371878,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 36.33220200669118,
            "unit": "iter/sec",
            "range": "stddev: 0.011692564123072211",
            "extra": "mean: 27.52379280000241 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 31.976418307308556,
            "unit": "iter/sec",
            "range": "stddev: 0.0008658133446658439",
            "extra": "mean: 31.27304597999455 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.37385508734123,
            "unit": "iter/sec",
            "range": "stddev: 0.019370928618134147",
            "extra": "mean: 421.2557056800051 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.3575489998774932,
            "unit": "iter/sec",
            "range": "stddev: 0.02779707718672072",
            "extra": "mean: 297.8363085800049 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "d1835603a1b1c89e2d00d4d4b403de9416b1d594",
          "message": "Merge pull request #95 from EOPF-Explorer/feat/update-dependencies-01042026\n\nfeat: update dependencies and set python >=3.12",
          "timestamp": "2026-04-02T10:10:14+02:00",
          "tree_id": "302be8478cb2f43193da4659ffc9912b4d31a891",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/d1835603a1b1c89e2d00d4d4b403de9416b1d594"
        },
        "date": 1775117602415,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 34.55731736753834,
            "unit": "iter/sec",
            "range": "stddev: 0.010231859637400916",
            "extra": "mean: 28.93743137999934 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 31.28420816713128,
            "unit": "iter/sec",
            "range": "stddev: 0.0023350810205622647",
            "extra": "mean: 31.965009139999548 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.4544692459708237,
            "unit": "iter/sec",
            "range": "stddev: 0.019802002669543475",
            "extra": "mean: 407.4200569599995 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.3132968347101324,
            "unit": "iter/sec",
            "range": "stddev: 0.03190682630314654",
            "extra": "mean: 301.8141898799979 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "afe2d7c012b1a3d67547a95e67d595f1e7008f7d",
          "message": "Merge pull request #96 from EOPF-Explorer/perf/avoid-writing-crs\n\nperf: avoid writing CRS to dataarray",
          "timestamp": "2026-04-02T14:51:48+02:00",
          "tree_id": "6b11a894337ad4aab1e28771f78d050d45cec807",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/afe2d7c012b1a3d67547a95e67d595f1e7008f7d"
        },
        "date": 1775134486339,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 36.74287955824022,
            "unit": "iter/sec",
            "range": "stddev: 0.01001390157127091",
            "extra": "mean: 27.216157579999276 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 35.20773351780841,
            "unit": "iter/sec",
            "range": "stddev: 0.0004193299646183949",
            "extra": "mean: 28.402850739999792 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.615371244270951,
            "unit": "iter/sec",
            "range": "stddev: 0.01792940969660511",
            "extra": "mean: 382.3548959600018 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.4109211394504184,
            "unit": "iter/sec",
            "range": "stddev: 0.034165152885246665",
            "extra": "mean: 293.17593668000313 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "41898282+github-actions[bot]@users.noreply.github.com",
            "name": "github-actions[bot]",
            "username": "github-actions[bot]"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "06f0ddcff1f1cc4189be4e105578b884f34c5dae",
          "message": "chore: release 0.8.0 (#72)\n\nCo-authored-by: github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>",
          "timestamp": "2026-04-17T10:17:28+02:00",
          "tree_id": "1504f37edcdf7c9cb170901f78697445bb2a8404",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/06f0ddcff1f1cc4189be4e105578b884f34c5dae"
        },
        "date": 1776414019719,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 39.255209774399525,
            "unit": "iter/sec",
            "range": "stddev: 0.009509744778415022",
            "extra": "mean: 25.47432572000048 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 38.522334083232025,
            "unit": "iter/sec",
            "range": "stddev: 0.0005569045315923269",
            "extra": "mean: 25.95896701999891 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.8756083535308203,
            "unit": "iter/sec",
            "range": "stddev: 0.01613302919809611",
            "extra": "mean: 347.75250209999854 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.668027489386194,
            "unit": "iter/sec",
            "range": "stddev: 0.025573319687378485",
            "extra": "mean: 272.62609205999695 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "49f51a0f9672cff32c29bdd222ba4ecce4bafaa3",
          "message": "Merge pull request #102 from EOPF-Explorer/feat/add-scale-offset-support\n\nfeat: add support for scale/offset codec",
          "timestamp": "2026-05-20T09:23:35+02:00",
          "tree_id": "43c7aaf95e0c0b66b886463f31a238304866cf65",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/49f51a0f9672cff32c29bdd222ba4ecce4bafaa3"
        },
        "date": 1779262004213,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 37.28802505382324,
            "unit": "iter/sec",
            "range": "stddev: 0.011852257702054",
            "extra": "mean: 26.81826131999628 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 35.747272786934715,
            "unit": "iter/sec",
            "range": "stddev: 0.000721935725609733",
            "extra": "mean: 27.974162000002707 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.8038318887021916,
            "unit": "iter/sec",
            "range": "stddev: 0.01940222568069906",
            "extra": "mean: 356.6547638000043 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.4411367336124172,
            "unit": "iter/sec",
            "range": "stddev: 0.036162465041944994",
            "extra": "mean: 290.60164632000124 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "c09b2a205eb22cfa8a3af244924ff2adaa8a3f79",
          "message": "Merge pull request #100 from EOPF-Explorer/dependabot/github_actions/all-02ecabffd2\n\nchore(deps): bump the all group across 1 directory with 5 updates",
          "timestamp": "2026-05-20T09:23:57+02:00",
          "tree_id": "94ae1266deeeafc2f534e1256ac8df254f84a211",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/c09b2a205eb22cfa8a3af244924ff2adaa8a3f79"
        },
        "date": 1779262023733,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 36.66268387710716,
            "unit": "iter/sec",
            "range": "stddev: 0.013117434698568044",
            "extra": "mean: 27.275690000000736 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 36.35137614161458,
            "unit": "iter/sec",
            "range": "stddev: 0.0003685946931459037",
            "extra": "mean: 27.509274919999882 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.7640058923847097,
            "unit": "iter/sec",
            "range": "stddev: 0.025457608186172397",
            "extra": "mean: 361.7937294400002 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.404262022213264,
            "unit": "iter/sec",
            "range": "stddev: 0.03642087180240672",
            "extra": "mean: 293.74942160000217 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "beb1c07effd1c7a97dbe6c0907314f7a4a9f2e63",
          "message": "Merge pull request #105 from EOPF-Explorer/dependabot/github_actions/all-ba4e4f20eb\n\nchore(deps): bump the all group with 7 updates",
          "timestamp": "2026-05-27T17:13:52+02:00",
          "tree_id": "ddda2865817cf19c93dfc3e070a56b5584ff3fb3",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/beb1c07effd1c7a97dbe6c0907314f7a4a9f2e63"
        },
        "date": 1779895034874,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 35.16615843878092,
            "unit": "iter/sec",
            "range": "stddev: 0.012693220410780527",
            "extra": "mean: 28.43642991999971 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 33.930394082091695,
            "unit": "iter/sec",
            "range": "stddev: 0.0011101966087096154",
            "extra": "mean: 29.472100960000205 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.729943709707831,
            "unit": "iter/sec",
            "range": "stddev: 0.019744359298869422",
            "extra": "mean: 366.30791925999955 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.3375163671969434,
            "unit": "iter/sec",
            "range": "stddev: 0.03239929615473248",
            "extra": "mean: 299.6239988000008 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "94ce5d714a60eafa6f20251fe54439c2d6500953",
          "message": "Merge pull request #107 from EOPF-Explorer/fix/chunk-viewer\n\nfix: chunk viewer and remove comment",
          "timestamp": "2026-06-02T14:30:41+02:00",
          "tree_id": "26729f329cb77d4c2aa825828bece64d37dc7c31",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/94ce5d714a60eafa6f20251fe54439c2d6500953"
        },
        "date": 1780403651119,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 31.805053484338657,
            "unit": "iter/sec",
            "range": "stddev: 0.01328052897118944",
            "extra": "mean: 31.441544359999796 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 31.06388149180925,
            "unit": "iter/sec",
            "range": "stddev: 0.001990107182066014",
            "extra": "mean: 32.19172723999975 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.4194130917771743,
            "unit": "iter/sec",
            "range": "stddev: 0.020652709803695338",
            "extra": "mean: 413.3233813600026 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.1653901085288343,
            "unit": "iter/sec",
            "range": "stddev: 0.03742510326635078",
            "extra": "mean: 315.91682721999973 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "4972778c598c93739e10b45b7f15fe3a3f255a39",
          "message": "feat: use experimental xarray-GeoZarr Reader (#99)\n\n* feat: use experimental xarray-GeoZarr Reader\n\n* dep: update rio-tiler\n\n* chore: update rio-tiler dep\n\n* chore: lint and type\n\n* remove v0 in tests\n\n* chore: remove comment\n\n* chore: update rio-tiler version",
          "timestamp": "2026-06-03T12:06:26+02:00",
          "tree_id": "b57ccf533d597d19f8bffcf0bf3763da0c76568c",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/4972778c598c93739e10b45b7f15fe3a3f255a39"
        },
        "date": 1780481379207,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 58.880323413491695,
            "unit": "iter/sec",
            "range": "stddev: 0.009213117614040651",
            "extra": "mean: 16.983602365384805 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 61.293490024654695,
            "unit": "iter/sec",
            "range": "stddev: 0.0003999332179389762",
            "extra": "mean: 16.31494632786875 msec\nrounds: 61"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.6388704971050343,
            "unit": "iter/sec",
            "range": "stddev: 0.02053289860619349",
            "extra": "mean: 378.95000952000004 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.6022756053179785,
            "unit": "iter/sec",
            "range": "stddev: 0.03194068408421469",
            "extra": "mean: 384.2790509800008 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "41898282+github-actions[bot]@users.noreply.github.com",
            "name": "github-actions[bot]",
            "username": "github-actions[bot]"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "30ea69166f3fe57871e9094015f55419e63db259",
          "message": "chore: release 0.9.0 (#104)\n\nCo-authored-by: github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>",
          "timestamp": "2026-06-03T12:22:44+02:00",
          "tree_id": "8bc83f18cdb0d08a286f6dad1868f0fe1e8b59a1",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/30ea69166f3fe57871e9094015f55419e63db259"
        },
        "date": 1780482333399,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 64.53729552400962,
            "unit": "iter/sec",
            "range": "stddev: 0.0092957673928468",
            "extra": "mean: 15.494916418181374 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 69.22894095087236,
            "unit": "iter/sec",
            "range": "stddev: 0.00027287008878124286",
            "extra": "mean: 14.444825910447486 msec\nrounds: 67"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9625498783503694,
            "unit": "iter/sec",
            "range": "stddev: 0.015718549912774417",
            "extra": "mean: 337.54705948000037 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.6736736470398745,
            "unit": "iter/sec",
            "range": "stddev: 0.031840381177416256",
            "extra": "mean: 374.01722573999933 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "distinct": true,
          "id": "3e5b9641455f77126e723e7168763aae9054d44f",
          "message": "fix: removed legacy cahce",
          "timestamp": "2026-06-08T21:52:54+02:00",
          "tree_id": "57a7a4817b1355c96f409e81f4a5c43fc293247b",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/3e5b9641455f77126e723e7168763aae9054d44f"
        },
        "date": 1780948555482,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 63.79420499821126,
            "unit": "iter/sec",
            "range": "stddev: 0.009968084118280603",
            "extra": "mean: 15.675405000000225 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 62.854533051413185,
            "unit": "iter/sec",
            "range": "stddev: 0.0008829354309386394",
            "extra": "mean: 15.909751476190733 msec\nrounds: 63"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.0407984034914155,
            "unit": "iter/sec",
            "range": "stddev: 0.017785927314156184",
            "extra": "mean: 328.8609987599999 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.6094212457257107,
            "unit": "iter/sec",
            "range": "stddev: 0.03531183980599273",
            "extra": "mean: 383.2267410399996 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "distinct": true,
          "id": "48057748e5e8adc32eaceb6bc0976520967c37bb",
          "message": "Revert \"chore: release 0.9.0 (#104)\"\n\nThis reverts commit 30ea69166f3fe57871e9094015f55419e63db259.",
          "timestamp": "2026-06-08T21:53:27+02:00",
          "tree_id": "1b54a9825330f6beb98a9a335b8fda9e109e66e9",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/48057748e5e8adc32eaceb6bc0976520967c37bb"
        },
        "date": 1780948590071,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 61.87893982317563,
            "unit": "iter/sec",
            "range": "stddev: 0.013206603172117677",
            "extra": "mean: 16.160587153845647 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 66.07695407972449,
            "unit": "iter/sec",
            "range": "stddev: 0.0003605500818587676",
            "extra": "mean: 15.133869499999351 msec\nrounds: 66"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9557430074397946,
            "unit": "iter/sec",
            "range": "stddev: 0.021556148921027925",
            "extra": "mean: 338.32440691999807 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.555234053389277,
            "unit": "iter/sec",
            "range": "stddev: 0.04751722852459352",
            "extra": "mean: 391.3535821399978 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "distinct": true,
          "id": "1876047cc033d9a5cf2497eb55009c472521a7b6",
          "message": "Reapply \"chore: release 0.9.0 (#104)\"\n\nThis reverts commit 48057748e5e8adc32eaceb6bc0976520967c37bb.",
          "timestamp": "2026-06-08T21:57:46+02:00",
          "tree_id": "8bc83f18cdb0d08a286f6dad1868f0fe1e8b59a1",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/1876047cc033d9a5cf2497eb55009c472521a7b6"
        },
        "date": 1780948852708,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.04689785210768,
            "unit": "iter/sec",
            "range": "stddev: 0.011937910587250864",
            "extra": "mean: 18.851243719999502 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 57.390734473189575,
            "unit": "iter/sec",
            "range": "stddev: 0.0008748834234533563",
            "extra": "mean: 17.424415442307257 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5164233858929883,
            "unit": "iter/sec",
            "range": "stddev: 0.020343272058182173",
            "extra": "mean: 397.3894081600008 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.5015939304732218,
            "unit": "iter/sec",
            "range": "stddev: 0.03873860177702756",
            "extra": "mean: 399.7451336200004 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "b0beec2a9c44ff030e2eef5cfc4622bd9ac19565",
          "message": "fix: removed legacy cahce (#111)",
          "timestamp": "2026-06-09T13:55:49+02:00",
          "tree_id": "57a7a4817b1355c96f409e81f4a5c43fc293247b",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/b0beec2a9c44ff030e2eef5cfc4622bd9ac19565"
        },
        "date": 1781006329633,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 62.436828671412,
            "unit": "iter/sec",
            "range": "stddev: 0.011309730615021312",
            "extra": "mean: 16.016188222222613 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 62.916061103325056,
            "unit": "iter/sec",
            "range": "stddev: 0.0009284596298863638",
            "extra": "mean: 15.894192714285333 msec\nrounds: 56"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9126445325059804,
            "unit": "iter/sec",
            "range": "stddev: 0.021037328812234267",
            "extra": "mean: 343.33060174000025 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.495020955766594,
            "unit": "iter/sec",
            "range": "stddev: 0.04516457690082897",
            "extra": "mean: 400.79823685999884 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "41898282+github-actions[bot]@users.noreply.github.com",
            "name": "github-actions[bot]",
            "username": "github-actions[bot]"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "20b01048a1e24d237be1fac5774c15c949a90ce5",
          "message": "chore: release 0.9.1 (#110)\n\nCo-authored-by: Emmanuel Mathot <emmanuel.mathot@gmail.com>",
          "timestamp": "2026-06-09T16:23:41+02:00",
          "tree_id": "db79288ea63cd603462e19eb1b9f2ae3406d11a2",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/20b01048a1e24d237be1fac5774c15c949a90ce5"
        },
        "date": 1781015212896,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 59.2976815374153,
            "unit": "iter/sec",
            "range": "stddev: 0.013791816719013805",
            "extra": "mean: 16.86406574545458 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.644768779682245,
            "unit": "iter/sec",
            "range": "stddev: 0.0010602712532525374",
            "extra": "mean: 17.653880870967335 msec\nrounds: 62"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.91416091292337,
            "unit": "iter/sec",
            "range": "stddev: 0.028861254369572268",
            "extra": "mean: 343.1519500399996 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.494830939319218,
            "unit": "iter/sec",
            "range": "stddev: 0.047541833179820046",
            "extra": "mean: 400.82876327999884 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "8e3814ad022c5595a2c049687dbbe52d3307a2f3",
          "message": "Merge pull request #109 from EOPF-Explorer/dependabot/github_actions/all-3dabcd880e\n\nchore(deps): bump the all group with 3 updates",
          "timestamp": "2026-06-11T11:56:41+02:00",
          "tree_id": "6c0fbcc1a9f4b298524ab93354e2aec1103e2820",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/8e3814ad022c5595a2c049687dbbe52d3307a2f3"
        },
        "date": 1781171984631,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 62.85004406157201,
            "unit": "iter/sec",
            "range": "stddev: 0.0113546230423037",
            "extra": "mean: 15.910887811316961 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 61.82911399781294,
            "unit": "iter/sec",
            "range": "stddev: 0.0010957020653404525",
            "extra": "mean: 16.173610380950514 msec\nrounds: 63"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9921938704962296,
            "unit": "iter/sec",
            "range": "stddev: 0.019440379047430022",
            "extra": "mean: 334.2029438200001 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.606678200433968,
            "unit": "iter/sec",
            "range": "stddev: 0.0406166923087925",
            "extra": "mean: 383.6300160999991 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "a6dbbbf8b65c4f2560df70ed1c9c200112ca933d",
          "message": "Merge pull request #116 from EOPF-Explorer/fix/chunck-viewer\n\nfix: chunck viewer",
          "timestamp": "2026-06-11T13:45:13+02:00",
          "tree_id": "2d4e59ab0b2beb56669846b7029cc65481bafc1b",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/a6dbbbf8b65c4f2560df70ed1c9c200112ca933d"
        },
        "date": 1781178506629,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 47.86413707255043,
            "unit": "iter/sec",
            "range": "stddev: 0.013647602747499226",
            "extra": "mean: 20.892468999999778 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 51.008686133458056,
            "unit": "iter/sec",
            "range": "stddev: 0.0015147889918555796",
            "extra": "mean: 19.604504169811804 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.051151968444377,
            "unit": "iter/sec",
            "range": "stddev: 0.03270780715480465",
            "extra": "mean: 487.53091696000183 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.2897348787620424,
            "unit": "iter/sec",
            "range": "stddev: 0.045016606423535124",
            "extra": "mean: 436.73178466000195 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "ef3dbc42ca0f98a961b6f95d72fa77885540ec31",
          "message": "Merge pull request #129 from EOPF-Explorer/dependabot/github_actions/all-c9f307b2bc\n\nchore(deps): bump the all group across 1 directory with 9 updates",
          "timestamp": "2026-07-06T17:24:48+02:00",
          "tree_id": "94fc0eedeb0828f9e0569643c813232ef970ac3e",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/ef3dbc42ca0f98a961b6f95d72fa77885540ec31"
        },
        "date": 1783351673912,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 56.833627635496505,
            "unit": "iter/sec",
            "range": "stddev: 0.009476317341262858",
            "extra": "mean: 17.595216803923165 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 59.38871373075612,
            "unit": "iter/sec",
            "range": "stddev: 0.0003643468957781155",
            "extra": "mean: 16.838216172412597 msec\nrounds: 58"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.529504780435348,
            "unit": "iter/sec",
            "range": "stddev: 0.01898407897968183",
            "extra": "mean: 395.33429932000047 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4511206520091378,
            "unit": "iter/sec",
            "range": "stddev: 0.0385850729867486",
            "extra": "mean: 407.9766531199999 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "4c2c538c2e06d3aef3675e24ba11aa8044887272",
          "message": "Merge pull request #123 from EOPF-Explorer/fix/issue-118-datetime-sel\n\nfix: graceful 400 on datetime sel against a stale int64 axis",
          "timestamp": "2026-07-06T17:06:38+01:00",
          "tree_id": "0d35216f0c9a3faf2fc3301024bd5f41351b1ef7",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/4c2c538c2e06d3aef3675e24ba11aa8044887272"
        },
        "date": 1783354198834,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 57.442573046913495,
            "unit": "iter/sec",
            "range": "stddev: 0.009588643611379602",
            "extra": "mean: 17.408690923077167 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 60.260705991123395,
            "unit": "iter/sec",
            "range": "stddev: 0.00035725998604387114",
            "extra": "mean: 16.594561639342615 msec\nrounds: 61"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.476120570788421,
            "unit": "iter/sec",
            "range": "stddev: 0.0158999686485284",
            "extra": "mean: 403.8575551600019 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.394759249774287,
            "unit": "iter/sec",
            "range": "stddev: 0.04495307153809789",
            "extra": "mean: 417.5785102800012 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "9a6ad00127523ecdce6850225b37b7976e6ce20e",
          "message": "Merge pull request #122 from EOPF-Explorer/fix/issue-118-stale-cache\n\nfix: version-aware datatree cache (stale-on-append)",
          "timestamp": "2026-07-07T10:38:30+01:00",
          "tree_id": "f95e9b1625eca38611e4e3d573ef8a9eaef49805",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/9a6ad00127523ecdce6850225b37b7976e6ce20e"
        },
        "date": 1783417307153,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 56.77257917944208,
            "unit": "iter/sec",
            "range": "stddev: 0.010198603042783229",
            "extra": "mean: 17.61413721999986 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 62.558943145984315,
            "unit": "iter/sec",
            "range": "stddev: 0.0003970306906465724",
            "extra": "mean: 15.984924771929917 msec\nrounds: 57"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.740702305505144,
            "unit": "iter/sec",
            "range": "stddev: 0.016330545292136633",
            "extra": "mean: 364.86998168000156 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.8092569148773388,
            "unit": "iter/sec",
            "range": "stddev: 0.03285975641493271",
            "extra": "mean: 355.96601888000095 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "488c19c343306e749e38995edd061f08c4e38f38",
          "message": "Merge pull request #128 from EOPF-Explorer/fix/align-cache-redis-settings-and-ttl-wiring\n\nfix(cache): align Redis settings and fix Helm env-var wiring for cache TTLs",
          "timestamp": "2026-07-07T12:29:22+01:00",
          "tree_id": "d400497c0f6efeedd2680249ecd75229247cd0d3",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/488c19c343306e749e38995edd061f08c4e38f38"
        },
        "date": 1783423951647,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 48.87453194082589,
            "unit": "iter/sec",
            "range": "stddev: 0.014482599525536861",
            "extra": "mean: 20.460554000000144 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 53.296557234961675,
            "unit": "iter/sec",
            "range": "stddev: 0.0006450342017351338",
            "extra": "mean: 18.76293801851832 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5239157295897066,
            "unit": "iter/sec",
            "range": "stddev: 0.02135594641918956",
            "extra": "mean: 396.2097419799996 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.314912957264387,
            "unit": "iter/sec",
            "range": "stddev: 0.04290159286194135",
            "extra": "mean: 431.98168504000023 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "58b1dada10e87c5d597232b476dc40332448766b",
          "message": "Merge pull request #115 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.10.0",
          "timestamp": "2026-07-07T12:46:28+01:00",
          "tree_id": "3f88e440e0d78230f6113e40a9a89efba47e9d50",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/58b1dada10e87c5d597232b476dc40332448766b"
        },
        "date": 1783424973432,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 51.027365536280065,
            "unit": "iter/sec",
            "range": "stddev: 0.01327927166143059",
            "extra": "mean: 19.597327620000442 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.897761709288396,
            "unit": "iter/sec",
            "range": "stddev: 0.0008943782936149116",
            "extra": "mean: 18.904391560000704 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.6095983337043194,
            "unit": "iter/sec",
            "range": "stddev: 0.018648448044764152",
            "extra": "mean: 383.2007351800007 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4627390183482167,
            "unit": "iter/sec",
            "range": "stddev: 0.03912884879749362",
            "extra": "mean: 406.05195782000067 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "4c9f7a88995baada367992c0b84b76552a30ec73",
          "message": "Merge pull request #133 from EOPF-Explorer/dependabot/github_actions/all-7ac10ae291\n\nchore(deps): bump astral-sh/setup-uv from 8.3.0 to 8.3.2 in the all group",
          "timestamp": "2026-07-21T20:28:10-04:00",
          "tree_id": "bfff0b76eed220676addccf32bfab3e0e360c2b5",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/4c9f7a88995baada367992c0b84b76552a30ec73"
        },
        "date": 1784680282501,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.758708301935826,
            "unit": "iter/sec",
            "range": "stddev: 0.010642519814491633",
            "extra": "mean: 18.601637419997132 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.98713507446107,
            "unit": "iter/sec",
            "range": "stddev: 0.0003587325717422587",
            "extra": "mean: 17.54782020000427 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.6476247605951637,
            "unit": "iter/sec",
            "range": "stddev: 0.016821191289733313",
            "extra": "mean: 377.69702674000087 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.528527766345505,
            "unit": "iter/sec",
            "range": "stddev: 0.03374838914325312",
            "extra": "mean: 395.4870550800024 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "641ff4cdc8425cc31fd86206c3515b375e1b9412",
          "message": "Merge pull request #137 from EOPF-Explorer/dependabot/github_actions/all-cebc850d27\n\nchore(deps): bump the all group across 1 directory with 5 updates",
          "timestamp": "2026-08-06T11:40:44+02:00",
          "tree_id": "58009bc3fc33db2a29ad77f8dd0d7fa16edb9955",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/641ff4cdc8425cc31fd86206c3515b375e1b9412"
        },
        "date": 1786009427840,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.859581719342444,
            "unit": "iter/sec",
            "range": "stddev: 0.009826339286583864",
            "extra": "mean: 18.566798479997715 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.63061427843246,
            "unit": "iter/sec",
            "range": "stddev: 0.00037097535538460093",
            "extra": "mean: 17.65829335848907 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5800083817980464,
            "unit": "iter/sec",
            "range": "stddev: 0.018447305017106203",
            "extra": "mean: 387.59564002000843 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.563244712347344,
            "unit": "iter/sec",
            "range": "stddev: 0.03135145931597537",
            "extra": "mean: 390.13052292000225 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "a4e72bab07cc1e53248d7af8a77bec9abe2c64b5",
          "message": "fix: select correct overview when tilesize=None in endpoint (#140)",
          "timestamp": "2026-08-14T07:16:46+02:00",
          "tree_id": "0e40f713dc5539c402c22d372828b651a2d23db4",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/a4e72bab07cc1e53248d7af8a77bec9abe2c64b5"
        },
        "date": 1786684794794,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 54.011073676553465,
            "unit": "iter/sec",
            "range": "stddev: 0.010676709631621949",
            "extra": "mean: 18.514721739999516 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 57.20993218942674,
            "unit": "iter/sec",
            "range": "stddev: 0.0003508529173819528",
            "extra": "mean: 17.47948235087779 msec\nrounds: 57"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.7118280561494235,
            "unit": "iter/sec",
            "range": "stddev: 0.01739373795356834",
            "extra": "mean: 368.7549429000005 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.5304961385794966,
            "unit": "iter/sec",
            "range": "stddev: 0.03802393156544651",
            "extra": "mean: 395.17942144000017 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "2e9c83d6d3884334e335df23eeb43d8241abb8d1",
          "message": "chore: release 0.10.1 (#141)",
          "timestamp": "2026-08-14T07:35:58+02:00",
          "tree_id": "b04af9b0f7fc125a44353749574f8bd4430b3e6d",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/2e9c83d6d3884334e335df23eeb43d8241abb8d1"
        },
        "date": 1786685944239,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 50.21710647881442,
            "unit": "iter/sec",
            "range": "stddev: 0.013795454892534427",
            "extra": "mean: 19.913532860000203 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.82503179634862,
            "unit": "iter/sec",
            "range": "stddev: 0.0005988578439090932",
            "extra": "mean: 18.930419272726727 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5936094645789898,
            "unit": "iter/sec",
            "range": "stddev: 0.02180725128544482",
            "extra": "mean: 385.56305938000037 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4854929722573056,
            "unit": "iter/sec",
            "range": "stddev: 0.03973373505500094",
            "extra": "mean: 402.334672100001 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "distinct": true,
          "id": "eab6ae502c87c8434b38d12b2466c02771d1844d",
          "message": "fix: fix cache key for repeated query params",
          "timestamp": "2026-08-21T17:36:48+02:00",
          "tree_id": "674c2a6a709b1b410342101e61ae6dcf75906f52",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/eab6ae502c87c8434b38d12b2466c02771d1844d"
        },
        "date": 1787326804616,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 56.2609354297428,
            "unit": "iter/sec",
            "range": "stddev: 0.014077344893499603",
            "extra": "mean: 17.77432231372644 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 59.735719699344884,
            "unit": "iter/sec",
            "range": "stddev: 0.0003894466324774941",
            "extra": "mean: 16.74040264406435 msec\nrounds: 59"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.719801476381206,
            "unit": "iter/sec",
            "range": "stddev: 0.020782240441736006",
            "extra": "mean: 367.67389409999737 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.7177310944383284,
            "unit": "iter/sec",
            "range": "stddev: 0.040076057167067566",
            "extra": "mean: 367.9539900199984 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "distinct": true,
          "id": "92807f3e4ea7c24ee04aa0abb27c42a04ca39207",
          "message": "Revert \"fix: fix cache key for repeated query params\"\n\nThis reverts commit eab6ae502c87c8434b38d12b2466c02771d1844d.",
          "timestamp": "2026-08-21T17:43:38+02:00",
          "tree_id": "b04af9b0f7fc125a44353749574f8bd4430b3e6d",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/92807f3e4ea7c24ee04aa0abb27c42a04ca39207"
        },
        "date": 1787327231500,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 58.93253178519894,
            "unit": "iter/sec",
            "range": "stddev: 0.012844300361857994",
            "extra": "mean: 16.96855658000345 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 63.4655285210176,
            "unit": "iter/sec",
            "range": "stddev: 0.0003501919517964209",
            "extra": "mean: 15.756585083331252 msec\nrounds: 60"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9582086255990947,
            "unit": "iter/sec",
            "range": "stddev: 0.01947987713577179",
            "extra": "mean: 338.0424190999986 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.590414439195874,
            "unit": "iter/sec",
            "range": "stddev: 0.04076207809706544",
            "extra": "mean: 386.0386140800017 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "ab2b205b1c331a81d8d4cb412cce1f5fcc7b5dfe",
          "message": "Merge pull request #147 from EOPF-Explorer/dependabot/github_actions/all-7e1f3e37c5\n\nchore(deps): bump the all group across 1 directory with 3 updates",
          "timestamp": "2026-08-24T10:15:10+02:00",
          "tree_id": "f7691f4e922504c33280004330ce6b5d871b9477",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/ab2b205b1c331a81d8d4cb412cce1f5fcc7b5dfe"
        },
        "date": 1787559466626,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 77.68764367113106,
            "unit": "iter/sec",
            "range": "stddev: 0.009240630403642475",
            "extra": "mean: 12.872059863640875 msec\nrounds: 66"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 81.80011952447148,
            "unit": "iter/sec",
            "range": "stddev: 0.0002628348129576803",
            "extra": "mean: 12.224921012503387 msec\nrounds: 80"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.791673626978695,
            "unit": "iter/sec",
            "range": "stddev: 0.019116968080051887",
            "extra": "mean: 263.73577960000375 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.350823466636169,
            "unit": "iter/sec",
            "range": "stddev: 0.035409488499033026",
            "extra": "mean: 298.4341043199993 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "a3b0bca77253833b49e5e343d69dcd452f556ebc",
          "message": "Merge pull request #146 from EOPF-Explorer/fix/cache-key-repeated-query-params\n\nfix: fix cache key for repeated query params",
          "timestamp": "2026-09-02T11:10:41+02:00",
          "tree_id": "02ad145a26dd51450a1912db22eac4e27b804a8d",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/a3b0bca77253833b49e5e343d69dcd452f556ebc"
        },
        "date": 1788340428719,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 51.44587822769478,
            "unit": "iter/sec",
            "range": "stddev: 0.013370972006643653",
            "extra": "mean: 19.437903179999978 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 53.362943363346865,
            "unit": "iter/sec",
            "range": "stddev: 0.0010919147774327111",
            "extra": "mean: 18.739595999999974 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.6377171756760824,
            "unit": "iter/sec",
            "range": "stddev: 0.021287676997592986",
            "extra": "mean: 379.1157024800002 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.5292393582272386,
            "unit": "iter/sec",
            "range": "stddev: 0.03688555302410179",
            "extra": "mean: 395.3757862999993 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "dc8eba747126536d60c3d308225e34b235bcf8bd",
          "message": "Merge pull request #138 from EOPF-Explorer/chore/chainguard-wolfi-base\n\nbuild(docker): base the image on digest-pinned Chainguard Wolfi",
          "timestamp": "2026-09-03T10:53:13+02:00",
          "tree_id": "39452ffb71ad393db89089767adbacf827e6cb1a",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/dc8eba747126536d60c3d308225e34b235bcf8bd"
        },
        "date": 1788425783160,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 49.18366937509786,
            "unit": "iter/sec",
            "range": "stddev: 0.013609626835080792",
            "extra": "mean: 20.33195190000015 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 54.74839902392243,
            "unit": "iter/sec",
            "range": "stddev: 0.0003604677606231895",
            "extra": "mean: 18.26537429090936 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.6026340547708204,
            "unit": "iter/sec",
            "range": "stddev: 0.01906650710775461",
            "extra": "mean: 384.2261258999997 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.420397548393919,
            "unit": "iter/sec",
            "range": "stddev: 0.03948732373629174",
            "extra": "mean: 413.15526892000065 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "2092e5266511155658d6686731ef3143c05aa674",
          "message": "Merge pull request #132 from lhoupert/feat/viewer-query-presets\n\nfeat(api): pre-select viewer rendering options from query parameters",
          "timestamp": "2026-09-04T15:50:12+01:00",
          "tree_id": "9feadc7ebd518cdcdd9706117c0066843bfeeebd",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/2092e5266511155658d6686731ef3143c05aa674"
        },
        "date": 1788533614790,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 52.519793993461114,
            "unit": "iter/sec",
            "range": "stddev: 0.011368603598484728",
            "extra": "mean: 19.04044025999994 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 50.5696084343862,
            "unit": "iter/sec",
            "range": "stddev: 0.001246168017793635",
            "extra": "mean: 19.774723019607613 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.675632090482228,
            "unit": "iter/sec",
            "range": "stddev: 0.01970842829268359",
            "extra": "mean: 373.74346180000043 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.520632509357201,
            "unit": "iter/sec",
            "range": "stddev: 0.03814468449039446",
            "extra": "mean: 396.7258203200018 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "e4d047dfa0626193cd2f35378832b1e466115e1c",
          "message": "chore: release 0.11.0 (#144)",
          "timestamp": "2026-09-08T12:06:58+02:00",
          "tree_id": "c4e2cb4813a55d4e8ce8c822a1b91e1843dfcb1e",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/e4d047dfa0626193cd2f35378832b1e466115e1c"
        },
        "date": 1788862190413,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 51.760918293598095,
            "unit": "iter/sec",
            "range": "stddev: 0.012016052328229321",
            "extra": "mean: 19.319595420000155 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.19822710730238,
            "unit": "iter/sec",
            "range": "stddev: 0.00033023240768082624",
            "extra": "mean: 17.794155642857643 msec\nrounds: 56"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.589173042296598,
            "unit": "iter/sec",
            "range": "stddev: 0.017382400848082236",
            "extra": "mean: 386.2237029599997 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.521900995378284,
            "unit": "iter/sec",
            "range": "stddev: 0.03375608296662954",
            "extra": "mean: 396.5262719799992 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "8b582a42b69bb84077f1b9040c1bb8d3e75f04e1",
          "message": "Merge pull request #114 from EOPF-Explorer/feat/stac-item-endpoint\n\nfeat: use stac api to access EOPF item",
          "timestamp": "2026-09-08T14:11:09+02:00",
          "tree_id": "bfab2a190ac0cd5a5051bd02a5c54b72cae5ca8a",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/8b582a42b69bb84077f1b9040c1bb8d3e75f04e1"
        },
        "date": 1788869738605,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 49.20556822806932,
            "unit": "iter/sec",
            "range": "stddev: 0.010004939909735874",
            "extra": "mean: 20.32290319999902 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 51.48467797139713,
            "unit": "iter/sec",
            "range": "stddev: 0.0003041678701135755",
            "extra": "mean: 19.423254440001756 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5779840666099596,
            "unit": "iter/sec",
            "range": "stddev: 0.016590576513530148",
            "extra": "mean: 387.89999245999866 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.520386982211353,
            "unit": "iter/sec",
            "range": "stddev: 0.03326819954299539",
            "extra": "mean: 396.7644679400041 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "657abe4cdff44c3d48805f1f26f82ebb77b9412f",
          "message": "fix(reader): pick a multiscale level that actually has the requested band (#156)\n\n* fix(reader): GeoZarr multiscale level selection must only pick scales that carry the variable\n\nget_multiscale_level() picked a resolution level by proximity alone,\nignoring whether the requested band even exists there (its `variable`\nparameter was accepted but never used). EOPF's Sentinel-2 GeoZarr layout\nstores 10m-native bands (b02/b03/b04/b08) only at r10m; every other band\n(e.g. b05) starts at r20m. A high-resolution request for b05 computed a\ntarget resolution near 10m, selected r10m anyway, and\n`tree[scale][variable]` raised a raw KeyError('Could not find node at\nb05') instead of falling back to r20m -- surfacing as an uncaught 500\nthrough apply_pixel_selection's first-pixel mosaic (not a titiler-openeo\nissue: EOPF's own zarr/datatree reader is the actual source).\n\nFixed by filtering candidate scales to those containing the variable\nbefore the resolution match. Reproduced and verified with the existing\n`geozarr` (v1) fixture, which already models this exact per-scale band\nlayout; new regression test confirmed to fail pre-fix. Full suite:\n111/111.\n\nCo-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>\n\n* docs(openeo): record the multiscale fallback fix and the main rebase\n\n§7.19: PR #156 (get_multiscale_level ignoring the variable parameter).\n§7.20: rebasing the 4-PR stack onto main after PR #114/#158 landed, and\nreconciling the one real conflict in titiler/eopf/stac.py (upstream's own\nparallel _get_options extraction vs. our _resolve_zarr_bands dedup).\n\nCo-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>\n\n---------\n\nCo-authored-by: Claude Sonnet 5 <noreply@anthropic.com>",
          "timestamp": "2026-09-08T14:57:52+02:00",
          "tree_id": "bb01b9b294e04a144d74383683e8d0f93e0a7121",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/657abe4cdff44c3d48805f1f26f82ebb77b9412f"
        },
        "date": 1788872501029,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 50.340294298280796,
            "unit": "iter/sec",
            "range": "stddev: 0.017433527533653015",
            "extra": "mean: 19.86480241999999 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 53.18945525274821,
            "unit": "iter/sec",
            "range": "stddev: 0.001995304367464503",
            "extra": "mean: 18.800718962962716 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.8463576830716204,
            "unit": "iter/sec",
            "range": "stddev: 0.02664650264447884",
            "extra": "mean: 351.3261899400005 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.2208791134003256,
            "unit": "iter/sec",
            "range": "stddev: 0.06090954765346739",
            "extra": "mean: 450.2721440199994 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "f8a07ef0bde8e7d7475df92197048aa37ecbd953",
          "message": "Merge pull request #162 from EOPF-Explorer/fix/openeo-oidc-httpx-extra\n\nfix(openeo): install titiler-openeo's oidc extra so httpx reaches production",
          "timestamp": "2026-09-09T12:05:00+01:00",
          "tree_id": "f7ec18c3de32fca2f90677b702fbd4b57a2a8063",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/f8a07ef0bde8e7d7475df92197048aa37ecbd953"
        },
        "date": 1788952158937,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 56.079874824542856,
            "unit": "iter/sec",
            "range": "stddev: 0.014350260758262809",
            "extra": "mean: 17.831708846153823 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.60151448884229,
            "unit": "iter/sec",
            "range": "stddev: 0.0011909901740039391",
            "extra": "mean: 19.010859472727113 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.9357645289051257,
            "unit": "iter/sec",
            "range": "stddev: 0.02360390185540238",
            "extra": "mean: 340.6267737600002 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.515356273315633,
            "unit": "iter/sec",
            "range": "stddev: 0.04536610644367454",
            "extra": "mean: 397.5579963000007 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "15525a8acb90c059d7c39e631c66786a2503391e",
          "message": "Merge pull request #170 from EOPF-Explorer/fix/async-mgmt-endpoints\n\nfix: keep the event loop free so /_mgmt probes answer under load",
          "timestamp": "2026-09-23T15:48:38+01:00",
          "tree_id": "26692e42429c812a55860a0c4c230df417798d18",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/15525a8acb90c059d7c39e631c66786a2503391e"
        },
        "date": 1790175150678,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.21430844971975,
            "unit": "iter/sec",
            "range": "stddev: 0.010564875934711903",
            "extra": "mean: 18.791938279999698 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 55.49798326245002,
            "unit": "iter/sec",
            "range": "stddev: 0.0004778838449046868",
            "extra": "mean: 18.018672773585283 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.579689692160653,
            "unit": "iter/sec",
            "range": "stddev: 0.019286349596523276",
            "extra": "mean: 387.64352279999883 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4969820105825447,
            "unit": "iter/sec",
            "range": "stddev: 0.035159775792085506",
            "extra": "mean: 400.4834619400003 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "5fbea81ff7b6cfd556c46be5bf1bf6671fb5ac58",
          "message": "Merge pull request #174 from EOPF-Explorer/fix/cache-admin-auth\n\nfix(cache): make the cache admin API opt-in and token-protected",
          "timestamp": "2026-09-24T16:14:58+01:00",
          "tree_id": "b5f099dee434d76c79d635bf2a7a187d855d7353",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/5fbea81ff7b6cfd556c46be5bf1bf6671fb5ac58"
        },
        "date": 1790263231034,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 56.89643804444762,
            "unit": "iter/sec",
            "range": "stddev: 0.012527708887295113",
            "extra": "mean: 17.57579269230875 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 61.721555462483444,
            "unit": "iter/sec",
            "range": "stddev: 0.000379323686173741",
            "extra": "mean: 16.201795183334866 msec\nrounds: 60"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.965748619551238,
            "unit": "iter/sec",
            "range": "stddev: 0.022732118327901805",
            "extra": "mean: 337.1829943399973 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.5746159031780715,
            "unit": "iter/sec",
            "range": "stddev: 0.04185597965153793",
            "extra": "mean: 388.40745090000155 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "defab425aa680037bc1389cc4facdb0516e1555e",
          "message": "Merge pull request #159 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.12.0",
          "timestamp": "2026-09-30T10:10:27+01:00",
          "tree_id": "fccdc0f21ed9496ebd4728234f569f8dbe5c6a18",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/defab425aa680037bc1389cc4facdb0516e1555e"
        },
        "date": 1790759706596,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 57.2173111930903,
            "unit": "iter/sec",
            "range": "stddev: 0.012853365164801194",
            "extra": "mean: 17.477228117646366 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 61.073752030403604,
            "unit": "iter/sec",
            "range": "stddev: 0.0003652545063458801",
            "extra": "mean: 16.373646071428233 msec\nrounds: 56"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.952715924285088,
            "unit": "iter/sec",
            "range": "stddev: 0.025667195933223565",
            "extra": "mean: 338.67125238 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.57616009939914,
            "unit": "iter/sec",
            "range": "stddev: 0.041195708142711354",
            "extra": "mean: 388.17463256000224 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "49699333+dependabot[bot]@users.noreply.github.com",
            "name": "dependabot[bot]",
            "username": "dependabot[bot]"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "50e0e1c9cd9718cb0dac68f279d05a69f52dfb5e",
          "message": "chore(deps): bump the all group across 1 directory with 8 updates (#169)\n\nBumps the all group with 8 updates in the / directory:\n\n| Package | From | To |\n| --- | --- | --- |\n| [astral-sh/setup-uv](https://github.com/astral-sh/setup-uv) | `10.0.1` | `10.2.0` |\n| [codecov/codecov-action](https://github.com/codecov/codecov-action) | `7.0.0` | `7.1.1` |\n| [benchmark-action/github-action-benchmark](https://github.com/benchmark-action/github-action-benchmark) | `1.22.1` | `1.22.2` |\n| [docker/setup-qemu-action](https://github.com/docker/setup-qemu-action) | `4.2.0` | `4.4.0` |\n| [docker/setup-buildx-action](https://github.com/docker/setup-buildx-action) | `4.3.0` | `4.4.1` |\n| [docker/build-push-action](https://github.com/docker/build-push-action) | `7.3.0` | `7.4.0` |\n| [github/codeql-action/upload-sarif](https://github.com/github/codeql-action) | `4.37.8` | `4.38.2` |\n| [helm/kind-action](https://github.com/helm/kind-action) | `1.14.0` | `1.15.0` |\n\n\n\nUpdates `astral-sh/setup-uv` from 10.0.1 to 10.2.0\n- [Release notes](https://github.com/astral-sh/setup-uv/releases)\n- [Commits](https://github.com/astral-sh/setup-uv/compare/20cfd1bf945f4377ade1205e4dbc17946fc9a30d...c18668ad3cf93ea998bef934396af7bb5c839dc7)\n\nUpdates `codecov/codecov-action` from 7.0.0 to 7.1.1\n- [Release notes](https://github.com/codecov/codecov-action/releases)\n- [Changelog](https://github.com/codecov/codecov-action/blob/main/CHANGELOG.md)\n- [Commits](https://github.com/codecov/codecov-action/compare/fb8b3582c8e4def4969c97caa2f19720cb33a72f...303a32d7a59b442fa8d48b6a1cc6825c09c847a5)\n\nUpdates `benchmark-action/github-action-benchmark` from 1.22.1 to 1.22.2\n- [Release notes](https://github.com/benchmark-action/github-action-benchmark/releases)\n- [Changelog](https://github.com/benchmark-action/github-action-benchmark/blob/master/CHANGELOG.md)\n- [Commits](https://github.com/benchmark-action/github-action-benchmark/compare/52576c92bccf6ac60c8223ec7eb2565637cae9ba...4322e5726e6334590d251fc4f92bec0efafc45dc)\n\nUpdates `docker/setup-qemu-action` from 4.2.0 to 4.4.0\n- [Release notes](https://github.com/docker/setup-qemu-action/releases)\n- [Commits](https://github.com/docker/setup-qemu-action/compare/96fe6ef7f33517b61c61be40b68a1882f3264fb8...99012661954931238ded8c8b007157a8430204e1)\n\nUpdates `docker/setup-buildx-action` from 4.3.0 to 4.4.1\n- [Release notes](https://github.com/docker/setup-buildx-action/releases)\n- [Commits](https://github.com/docker/setup-buildx-action/compare/37fe631027851001ddb9b187196cc803df7f5f0e...f87e5991a6d7451dcb8d9637bfbc97413f497069)\n\nUpdates `docker/build-push-action` from 7.3.0 to 7.4.0\n- [Release notes](https://github.com/docker/build-push-action/releases)\n- [Commits](https://github.com/docker/build-push-action/compare/53b7df96c91f9c12dcc8a07bcb9ccacbed38856a...c3c9e263c25d99ce0380d002d59b67737d91b0dc)\n\nUpdates `github/codeql-action/upload-sarif` from 4.37.8 to 4.38.2\n- [Release notes](https://github.com/github/codeql-action/releases)\n- [Changelog](https://github.com/github/codeql-action/blob/main/CHANGELOG.md)\n- [Commits](https://github.com/github/codeql-action/compare/db488ddef3bf6cb639b32c2e9a7c0a7ea8271d28...2892aa5e19bbd11bc0cff5427e3b750a04d9e3c2)\n\nUpdates `helm/kind-action` from 1.14.0 to 1.15.0\n- [Release notes](https://github.com/helm/kind-action/releases)\n- [Commits](https://github.com/helm/kind-action/compare/ef37e7f390d99f746eb8b610417061a60e82a6cc...06c1ae10762d3b9c1644e7fe69596ae519e015a2)\n\n---\nupdated-dependencies:\n- dependency-name: astral-sh/setup-uv\n  dependency-version: 10.1.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: benchmark-action/github-action-benchmark\n  dependency-version: 1.22.2\n  dependency-type: direct:production\n  update-type: version-update:semver-patch\n  dependency-group: all\n- dependency-name: codecov/codecov-action\n  dependency-version: 7.1.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: docker/build-push-action\n  dependency-version: 7.4.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: docker/setup-buildx-action\n  dependency-version: 4.4.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: docker/setup-qemu-action\n  dependency-version: 4.4.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: github/codeql-action/upload-sarif\n  dependency-version: 4.38.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n- dependency-name: helm/kind-action\n  dependency-version: 1.15.0\n  dependency-type: direct:production\n  update-type: version-update:semver-minor\n  dependency-group: all\n...\n\nSigned-off-by: dependabot[bot] <support@github.com>\nCo-authored-by: dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>\nCo-authored-by: Emmanuel Mathot <emmanuel.mathot@gmail.com>",
          "timestamp": "2026-10-06T16:31:27-06:00",
          "tree_id": "09f277d40f8b4a1e33ccd1e588fc1737d29e77ee",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/50e0e1c9cd9718cb0dac68f279d05a69f52dfb5e"
        },
        "date": 1791326224154,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 73.2569470523679,
            "unit": "iter/sec",
            "range": "stddev: 0.008914097123035066",
            "extra": "mean: 13.650582507692377 msec\nrounds: 65"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 79.7476635879676,
            "unit": "iter/sec",
            "range": "stddev: 0.00028282705879242767",
            "extra": "mean: 12.539552320513137 msec\nrounds: 78"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.669987681287053,
            "unit": "iter/sec",
            "range": "stddev: 0.01666832342252915",
            "extra": "mean: 272.48047864 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.287130576446493,
            "unit": "iter/sec",
            "range": "stddev: 0.03654307419337379",
            "extra": "mean: 304.2166950000009 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "3d67090ba0f6fac7047b8d4f51e27ec2c634babd",
          "message": "chore: release 0.12.1 (#180)",
          "timestamp": "2026-10-06T21:26:30-06:00",
          "tree_id": "fa316c21587c3b47c94e1d370109336d2f7e207b",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/3d67090ba0f6fac7047b8d4f51e27ec2c634babd"
        },
        "date": 1791343914640,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 71.58031305903432,
            "unit": "iter/sec",
            "range": "stddev: 0.011295755512058366",
            "extra": "mean: 13.97032168852449 msec\nrounds: 61"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 77.59862227474248,
            "unit": "iter/sec",
            "range": "stddev: 0.0003511028888008529",
            "extra": "mean: 12.886826733333502 msec\nrounds: 75"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.802886162774232,
            "unit": "iter/sec",
            "range": "stddev: 0.020331625424389314",
            "extra": "mean: 262.9581736600006 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.220262342837497,
            "unit": "iter/sec",
            "range": "stddev: 0.04285880794726082",
            "extra": "mean: 310.53370611999935 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "2bc7e21d516d61971c916db927a07ce91a19fd3f",
          "message": "fix: set zarr-format=3 for xarray (#182)",
          "timestamp": "2026-10-07T05:09:35-06:00",
          "tree_id": "6317a8a1a216fd9bea34d4be409627df8f8cb13d",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/2bc7e21d516d61971c916db927a07ce91a19fd3f"
        },
        "date": 1791371699518,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 49.08084447299255,
            "unit": "iter/sec",
            "range": "stddev: 0.011256240367212463",
            "extra": "mean: 20.37454756000102 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.19978240343554,
            "unit": "iter/sec",
            "range": "stddev: 0.0002459817286090436",
            "extra": "mean: 17.79366319999967 msec\nrounds: 55"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5947165887098063,
            "unit": "iter/sec",
            "range": "stddev: 0.022716258011216878",
            "extra": "mean: 385.3985457799993 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.53289043345626,
            "unit": "iter/sec",
            "range": "stddev: 0.03544858313373085",
            "extra": "mean: 394.80586558 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "73b01a5a53896958da7bd70a9565cb0358a2dc2a",
          "message": "Merge pull request #183 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.12.2",
          "timestamp": "2026-10-08T14:18:01+01:00",
          "tree_id": "ccad81fdf0d51679665b21f8487b002c2ad13f77",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/73b01a5a53896958da7bd70a9565cb0358a2dc2a"
        },
        "date": 1791465785148,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 103.02635341358103,
            "unit": "iter/sec",
            "range": "stddev: 0.009102744040147517",
            "extra": "mean: 9.706254437499862 msec\nrounds: 80"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 107.96863308845155,
            "unit": "iter/sec",
            "range": "stddev: 0.0013293785062044993",
            "extra": "mean: 9.261949247618668 msec\nrounds: 105"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 5.203443669241917,
            "unit": "iter/sec",
            "range": "stddev: 0.017360848221147623",
            "extra": "mean: 192.18042195999956 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 4.692443497729895,
            "unit": "iter/sec",
            "range": "stddev: 0.033466297435524484",
            "extra": "mean: 213.10858628000076 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "96e3a2b75e7a2b52dee878f90db198ba6cce4810",
          "message": "Merge pull request #190 from EOPF-Explorer/fix--require-titiler-openeo-0.18.3\n\nfix(deps): require titiler-openeo 0.18.3",
          "timestamp": "2026-10-15T14:22:15+01:00",
          "tree_id": "292913217d5ce5574792bc5614faae67d600c9de",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/96e3a2b75e7a2b52dee878f90db198ba6cce4810"
        },
        "date": 1792070851615,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 68.33729601380783,
            "unit": "iter/sec",
            "range": "stddev: 0.013486981621211553",
            "extra": "mean: 14.633297750000906 msec\nrounds: 60"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 73.92059139605742,
            "unit": "iter/sec",
            "range": "stddev: 0.0004637703322380165",
            "extra": "mean: 13.528030297297317 msec\nrounds: 74"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.6693965165290923,
            "unit": "iter/sec",
            "range": "stddev: 0.022784249314581166",
            "extra": "mean: 272.5243770999998 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.032937186614742,
            "unit": "iter/sec",
            "range": "stddev: 0.04469085470135779",
            "extra": "mean: 329.71338952000025 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "d3c7a4aaea1e7ecdab8e33222bf743cd74e7cb25",
          "message": "Merge pull request #191 from EOPF-Explorer/ci--locked-uv-and-dependabot\n\nci: fail builds on a stale uv.lock and track titiler-openeo",
          "timestamp": "2026-10-15T14:23:05+01:00",
          "tree_id": "07e2126604a4e2f40586b6b1910fa1992b3f2f74",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/d3c7a4aaea1e7ecdab8e33222bf743cd74e7cb25"
        },
        "date": 1792070923604,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 52.1802132915036,
            "unit": "iter/sec",
            "range": "stddev: 0.011421809321536146",
            "extra": "mean: 19.164352480000844 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 54.681424663179016,
            "unit": "iter/sec",
            "range": "stddev: 0.0002737309921292059",
            "extra": "mean: 18.287745905665343 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.530172967061485,
            "unit": "iter/sec",
            "range": "stddev: 0.0200990090045735",
            "extra": "mean: 395.2298965399939 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.3975502003908873,
            "unit": "iter/sec",
            "range": "stddev: 0.040158648107594244",
            "extra": "mean: 417.0924136799988 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "8c1313a1111a09dcd8f60babc41a31923ded63d4",
          "message": "Merge pull request #184 from EOPF-Explorer/fix/add-isochron-deps\n\nfix: add isochron dep to avoid import error with rio-tiler 9.4.12",
          "timestamp": "2026-10-15T17:10:30+02:00",
          "tree_id": "b329d60d80276a49af17c2067cf39b2b4d764bc4",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/8c1313a1111a09dcd8f60babc41a31923ded63d4"
        },
        "date": 1792077351209,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 98.87656853743262,
            "unit": "iter/sec",
            "range": "stddev: 0.009869760859311273",
            "extra": "mean: 10.113619584415702 msec\nrounds: 77"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 108.2669699685452,
            "unit": "iter/sec",
            "range": "stddev: 0.00017485468457698102",
            "extra": "mean: 9.236427326732521 msec\nrounds: 101"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 4.869540325791667,
            "unit": "iter/sec",
            "range": "stddev: 0.02043283665075925",
            "extra": "mean: 205.35819257999975 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 4.247137150544829,
            "unit": "iter/sec",
            "range": "stddev: 0.04399650285616729",
            "extra": "mean: 235.45272134000157 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "92de83cc1f48da62af81edc94434087662fe0df1",
          "message": "Merge pull request #206 from EOPF-Explorer/dependabot/uv/titiler-openeo-99e957a061\n\nchore(deps): update titiler-openeo[oidc] requirement from <0.19,>=0.18.3 to >=0.18.3,<0.20 in the titiler-openeo group",
          "timestamp": "2026-10-15T16:32:35+01:00",
          "tree_id": "66f5f86e62ab9e218e480c641657b6064b4be81e",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/92de83cc1f48da62af81edc94434087662fe0df1"
        },
        "date": 1792078672854,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 77.00558957906229,
            "unit": "iter/sec",
            "range": "stddev: 0.010224677138604721",
            "extra": "mean: 12.986070303030296 msec\nrounds: 66"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 82.71962145356825,
            "unit": "iter/sec",
            "range": "stddev: 0.0003515243880034334",
            "extra": "mean: 12.089030177215147 msec\nrounds: 79"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.7168689625973776,
            "unit": "iter/sec",
            "range": "stddev: 0.019741724649018976",
            "extra": "mean: 269.04365208000013 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.333708958990277,
            "unit": "iter/sec",
            "range": "stddev: 0.038250124449151504",
            "extra": "mean: 299.96619750000093 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "db62d6db949c942e9b9bab06771a954acfef92eb",
          "message": "Merge pull request #201 from EOPF-Explorer/dependabot/github_actions/all-11cbe38e2b\n\nchore(deps): bump the all group across 1 directory with 4 updates",
          "timestamp": "2026-10-15T17:22:23+01:00",
          "tree_id": "4118c14512ea157e627a3ca425af0212e4693e88",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/db62d6db949c942e9b9bab06771a954acfef92eb"
        },
        "date": 1792081576470,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 47.20777764149369,
            "unit": "iter/sec",
            "range": "stddev: 0.01510156018910056",
            "extra": "mean: 21.182950140000685 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 49.8378182204839,
            "unit": "iter/sec",
            "range": "stddev: 0.0005926813410367266",
            "extra": "mean: 20.065083820001348 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.490961645184362,
            "unit": "iter/sec",
            "range": "stddev: 0.02364232597405655",
            "extra": "mean: 401.4513840200007 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.167491516256131,
            "unit": "iter/sec",
            "range": "stddev: 0.05592946610025198",
            "extra": "mean: 461.36282080000115 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "a037f6b73eadb6c60ce49d229bf44d939c6bbdbf",
          "message": "Merge pull request #192 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.12.3",
          "timestamp": "2026-10-15T21:18:24+01:00",
          "tree_id": "d1637cf431990b2a495d101a25996040b4d5b6ec",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/a037f6b73eadb6c60ce49d229bf44d939c6bbdbf"
        },
        "date": 1792095729820,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 52.01635425803829,
            "unit": "iter/sec",
            "range": "stddev: 0.010737448320278394",
            "extra": "mean: 19.22472295999995 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 55.61661561881879,
            "unit": "iter/sec",
            "range": "stddev: 0.00032825719938483263",
            "extra": "mean: 17.980238259259227 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.569838944361209,
            "unit": "iter/sec",
            "range": "stddev: 0.01809943725434815",
            "extra": "mean: 389.1294441600006 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.443344839165699,
            "unit": "iter/sec",
            "range": "stddev: 0.03696000014226507",
            "extra": "mean: 409.27501675999963 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "87605d82be6b683ab3f790885171405a99e573d8",
          "message": "Merge pull request #212 from EOPF-Explorer/fix--openeo-psycopg3\n\nfix(openeo): install psycopg 3, SQLAlchemy 2.1's default Postgres driver",
          "timestamp": "2026-10-16T10:45:09+01:00",
          "tree_id": "4315c52f8b4305c04b9cbb0aa85f8215b7283cfb",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/87605d82be6b683ab3f790885171405a99e573d8"
        },
        "date": 1792144143031,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 50.83159410323288,
            "unit": "iter/sec",
            "range": "stddev: 0.01271156038491553",
            "extra": "mean: 19.672804239999238 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.71800648056165,
            "unit": "iter/sec",
            "range": "stddev: 0.001111882830852643",
            "extra": "mean: 18.96885081132048 msec\nrounds: 53"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.623441319868133,
            "unit": "iter/sec",
            "range": "stddev: 0.01724985699388895",
            "extra": "mean: 381.1787183599993 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.407949143016462,
            "unit": "iter/sec",
            "range": "stddev: 0.03777416044052877",
            "extra": "mean: 415.2911629799996 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "d7f86e88222d2fe3c1f09292ae105616dd057819",
          "message": "Merge pull request #211 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.12.4",
          "timestamp": "2026-10-26T13:54:56+01:00",
          "tree_id": "04c4a9e9b86396c6e4ed3a3ef1d06097fecf77a7",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/d7f86e88222d2fe3c1f09292ae105616dd057819"
        },
        "date": 1793019478570,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 61.907679290500504,
            "unit": "iter/sec",
            "range": "stddev: 0.012849620312673813",
            "extra": "mean: 16.15308490740738 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 64.39953578858828,
            "unit": "iter/sec",
            "range": "stddev: 0.0014325862312909855",
            "extra": "mean: 15.528062240740589 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.037084042702161,
            "unit": "iter/sec",
            "range": "stddev: 0.020071384769234066",
            "extra": "mean: 329.26319652000075 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.9427720540594446,
            "unit": "iter/sec",
            "range": "stddev: 0.04050709403891405",
            "extra": "mean: 339.8156505600008 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "dc98a9a582777957c0ca83b8e0bc629dcfade477",
          "message": "chore(openeo): upgrade titiler-openeo to version 0.20.0 and add angle band support (#225)\n\n* chore: update titiler-openeo dependency to version 0.20.0 and adjust tests accordingly\n\n* Add support for angle bands in EOPF Sentinel-2 reader\n\n- Introduced a new module `angles.py` to handle view and sun angle bands from EOPF Zarr products.\n- Updated `STACReader` to include angle bands derived from the product's `conditions/geometry` arrays.\n- Enhanced the `_reader` function to inherit derived band masks only when necessary.\n- Modified the STAC API to expose angle bands in the collection's asset information.\n- Added tests to ensure correct behavior when requesting derived bands with siblings and without siblings.\n\n* Add buffer_grid function and apply buffer logic in GeoZarrReader\n\n- Implemented buffer_grid to expand output grid by buffer pixels.\n- Updated GeoZarrReader to apply buffer when reading dataset parts.\n- Added tests for buffer functionality in reader tests.\n- Enhanced angle handling in angles.py to align with buffered grids.\n\n* Add URL handling and validation for product root in angles.py; enhance tests for angle grid dimensions\n\n* Add cachetools dependency and implement caching for angle grids and footprints\n\n* Enhance angle and STAC readers: support additional CRS formats and improve error handling",
          "timestamp": "2026-11-10T08:40:41+01:00",
          "tree_id": "06d76a90ea7dd8ad7dd3d22201c20bd4387036e4",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/dc98a9a582777957c0ca83b8e0bc629dcfade477"
        },
        "date": 1794296687058,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 51.16085431406695,
            "unit": "iter/sec",
            "range": "stddev: 0.011858288845901451",
            "extra": "mean: 19.546194320000723 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 47.92559212657262,
            "unit": "iter/sec",
            "range": "stddev: 0.0017466206511839073",
            "extra": "mean: 20.86567855768952 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5846208938501354,
            "unit": "iter/sec",
            "range": "stddev: 0.021337766038977832",
            "extra": "mean: 386.90393719999975 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.43203793099437,
            "unit": "iter/sec",
            "range": "stddev: 0.03874265592647769",
            "extra": "mean: 411.17779753999855 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "f56a1ff059450ba1098387a8963514e55296e952",
          "message": "fix: raise 400 when an asset points to a Zarr array (#165)\n\nGeoZarrReader opens a Zarr group. When a STAC asset points to a Zarr\narray, raise InvalidGeoZarrStore (400) with a clear message, on the\nasset routes, on /info (explicit assets and :all:), and in openEO.\nFileNotFoundError maps to 404.\n\nSquashed and rebased onto main.\n\nCloses #163\n\nCo-authored-by: Emmanuel Mathot <emmanuel.mathot@gmail.com>\nCo-authored-by: Claude Opus 5.5 <noreply@anthropic.com>",
          "timestamp": "2026-11-10T12:23:40+01:00",
          "tree_id": "4dc62cdc54a06b514a0db7c61dd9ad5413832198",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/f56a1ff059450ba1098387a8963514e55296e952"
        },
        "date": 1794310044521,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 67.77907336261393,
            "unit": "iter/sec",
            "range": "stddev: 0.013081672100927422",
            "extra": "mean: 14.753816338710632 msec\nrounds: 62"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 75.07126788934708,
            "unit": "iter/sec",
            "range": "stddev: 0.0005595712867467922",
            "extra": "mean: 13.320675514285591 msec\nrounds: 70"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 3.49198515342285,
            "unit": "iter/sec",
            "range": "stddev: 0.02172968759246044",
            "extra": "mean: 286.3700605999995 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 3.104283480378048,
            "unit": "iter/sec",
            "range": "stddev: 0.04640643468326692",
            "extra": "mean: 322.1355286399995 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "0618e98a479e2dcec1831fea42e55d4de4b269be",
          "message": "refactor: update STACReader integration and remove deprecated code (#231)\n\n- Removed redundant copies of `_reader` and related functions, relying on upstream `STACReader`.\n- Updated `LoadCollection` to utilize the new EOPF band notation and upstream fixes.\n- Enhanced tests to validate new behavior with GeoZarr assets and STACReader.\n- Cleaned up unused imports and improved code organization in `stacapi.py` and `reader.py`.",
          "timestamp": "2026-11-10T14:00:56+01:00",
          "tree_id": "454398f7c9071c13054a0366b480da7e0f55a9da",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/0618e98a479e2dcec1831fea42e55d4de4b269be"
        },
        "date": 1794315868992,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.642191856606665,
            "unit": "iter/sec",
            "range": "stddev: 0.010575347181618342",
            "extra": "mean: 18.642042120000326 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 56.441812915296346,
            "unit": "iter/sec",
            "range": "stddev: 0.0003216485936581145",
            "extra": "mean: 17.71736144444413 msec\nrounds: 54"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5936528159619114,
            "unit": "iter/sec",
            "range": "stddev: 0.020731737297854904",
            "extra": "mean: 385.55661491999984 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.472993933249451,
            "unit": "iter/sec",
            "range": "stddev: 0.04114301109674172",
            "extra": "mean: 404.36815738000035 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "9093d2434eb46a39d6fbb9d812979d88ae442a8a",
          "message": "fix: return 400 for missing variables and multidim expression (#230)\n\n* fix: handle invalid layer parameters and improve error messaging for multidim datasets\n\n* fix: replace multidim expression error handling with direct InvalidExpression raises\n\n---------\n\nCo-authored-by: Claude Opus 5.5 <noreply@anthropic.com>",
          "timestamp": "2026-11-10T14:17:47+01:00",
          "tree_id": "cdee35d30fbacf07a36ec6238457e2448522d2ea",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/9093d2434eb46a39d6fbb9d812979d88ae442a8a"
        },
        "date": 1794316889174,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 44.103056211249545,
            "unit": "iter/sec",
            "range": "stddev: 0.014378812391162617",
            "extra": "mean: 22.674165600000435 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 45.10992460726955,
            "unit": "iter/sec",
            "range": "stddev: 0.001825720996599755",
            "extra": "mean: 22.168070745098255 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.532818750361653,
            "unit": "iter/sec",
            "range": "stddev: 0.02348198870905712",
            "extra": "mean: 394.81703925999966 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.3334800999132526,
            "unit": "iter/sec",
            "range": "stddev: 0.053493222974891355",
            "extra": "mean: 428.54447314000026 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "30d4567c4aee1a7603cfcfe295b8ea66979121e3",
          "message": "fix(openeo): read the time slice of the item datetime (#238)\n\nA Zarr store can stack several acquisitions on a `time` dimension, with\none STAC item per acquisition (Sentinel-1 RTC). `load_collection` did\nnot select the item's slice: the reader returned every slice, and\nopenEO used the first one. So the item of 2021-12-03 showed the data\nof 2021-09-10.\n\n`STACReader` now gives the item datetime to `GeoZarrReader`\n(`item_datetime`). When the variable has a `time` dimension and `sel`\ndoes not select `time`, the reader takes the slice nearest to it, by\nthe smallest difference (the time axis is not always sorted). A slice\nmore than 1 hour away is a 400 error.\n\nCo-authored-by: Claude Opus 5.5 <noreply@anthropic.com>",
          "timestamp": "2026-11-10T22:13:37+01:00",
          "tree_id": "4df1b7ca6558972c576bbb6427b8789808eb909e",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/30d4567c4aee1a7603cfcfe295b8ea66979121e3"
        },
        "date": 1794345476927,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 52.42303102489893,
            "unit": "iter/sec",
            "range": "stddev: 0.01096844992355598",
            "extra": "mean: 19.075585299999887 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.264509690517265,
            "unit": "iter/sec",
            "range": "stddev: 0.0008842369865686945",
            "extra": "mean: 19.1334426730772 msec\nrounds: 52"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.567964748449632,
            "unit": "iter/sec",
            "range": "stddev: 0.020407695318662697",
            "extra": "mean: 389.41344525999983 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4451326471976196,
            "unit": "iter/sec",
            "range": "stddev: 0.04115146799853273",
            "extra": "mean: 408.975767080001 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "c928819a1d8b79f0895190b5ecc11d84396c8e83",
          "message": "fix(cache): keep the namespace and prefix in S3 object keys (#233)",
          "timestamp": "2026-11-12T09:25:35Z",
          "tree_id": "f3ee8811f1d985e09d1129428317928b8c0c43b0",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/c928819a1d8b79f0895190b5ecc11d84396c8e83"
        },
        "date": 1794475753477,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 49.710645171378374,
            "unit": "iter/sec",
            "range": "stddev: 0.015129333869973872",
            "extra": "mean: 20.11641563999987 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 53.03608450711166,
            "unit": "iter/sec",
            "range": "stddev: 0.00047618432185486583",
            "extra": "mean: 18.85508723529372 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5295235077787277,
            "unit": "iter/sec",
            "range": "stddev: 0.024750219374652386",
            "extra": "mean: 395.3313724600008 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.3474897997548094,
            "unit": "iter/sec",
            "range": "stddev: 0.050310370342704976",
            "extra": "mean: 425.98694150000057 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "7d91a40a654201e0e3be5938dd876e6342f7c6cb",
          "message": "fix(cache): store tiles for tile_ttl (#235)",
          "timestamp": "2026-11-12T09:36:06Z",
          "tree_id": "9375dcbe1b9e99a93be17d1225b331bbde42e7c6",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/7d91a40a654201e0e3be5938dd876e6342f7c6cb"
        },
        "date": 1794476366789,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 102.85007473170401,
            "unit": "iter/sec",
            "range": "stddev: 0.00887661824060506",
            "extra": "mean: 9.722890358695533 msec\nrounds: 92"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 110.31919510056251,
            "unit": "iter/sec",
            "range": "stddev: 0.000235198483504768",
            "extra": "mean: 9.064605657142806 msec\nrounds: 105"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 5.36473617158773,
            "unit": "iter/sec",
            "range": "stddev: 0.017743988033466496",
            "extra": "mean: 186.40245633999987 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 4.794106842399732,
            "unit": "iter/sec",
            "range": "stddev: 0.03233143930552877",
            "extra": "mean: 208.58942716000072 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "9cd94dac83fca8276986618226759c70c528d7ef",
          "message": "fix(cache): report what s3-redis actually invalidated (#236)",
          "timestamp": "2026-11-12T09:44:24Z",
          "tree_id": "63edbce6aa4dc73876bf689c07be22f4195805b5",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/9cd94dac83fca8276986618226759c70c528d7ef"
        },
        "date": 1794476878416,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 90.81351170163093,
            "unit": "iter/sec",
            "range": "stddev: 0.011374633993736184",
            "extra": "mean: 11.011577256097244 msec\nrounds: 82"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 105.24517933595621,
            "unit": "iter/sec",
            "range": "stddev: 0.0002492073144728333",
            "extra": "mean: 9.501622842105393 msec\nrounds: 95"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 4.894494637260173,
            "unit": "iter/sec",
            "range": "stddev: 0.024889183828146883",
            "extra": "mean: 204.3111851399999 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 4.212464591889819,
            "unit": "iter/sec",
            "range": "stddev: 0.0490118629238171",
            "extra": "mean: 237.3907194199998 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "13876c7fd6e0c99421bba8173b7cc3acf8669fca",
          "message": "Merge pull request #226 from EOPF-Explorer/release-please--branches--main--components--titiler.eopf\n\nchore: release 0.12.5",
          "timestamp": "2026-11-12T11:14:38Z",
          "tree_id": "5845389735ae951a9b185922b83158aacadda9cb",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/13876c7fd6e0c99421bba8173b7cc3acf8669fca"
        },
        "date": 1794482293717,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 96.78606003358519,
            "unit": "iter/sec",
            "range": "stddev: 0.009051610652451476",
            "extra": "mean: 10.33206641176421 msec\nrounds: 85"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 93.07285199475383,
            "unit": "iter/sec",
            "range": "stddev: 0.001373785261432352",
            "extra": "mean: 10.74427159550635 msec\nrounds: 89"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 4.69843128433292,
            "unit": "iter/sec",
            "range": "stddev: 0.02596893910681863",
            "extra": "mean: 212.83699590000055 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 4.270000119074091,
            "unit": "iter/sec",
            "range": "stddev: 0.040273276359786676",
            "extra": "mean: 234.19203093999926 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "fd56bbfb1e2045e00ef1a97791016cf0d38d2549",
          "message": "feat(api): add /renders endpoint for STAC render extension (#229)\n\n* feat(render): add /renders endpoint for STAC render extension\n\n* feat(render): use titiler stacRenderExtension\n\ntitiler 2.4.1 no longer adds `url=` to the render links of path-based\nfactories (developmentseed/titiler#1558). Remove the local\nEOPFRenderExtension and register the upstream extension.\n\nBump titiler to >=2.4.1 and titiler-stacapi to >=2.2.0 (2.1.1 pins\ntitiler <2.3).\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n\n---------\n\nCo-authored-by: Claude Opus 5.5 <noreply@anthropic.com>",
          "timestamp": "2026-11-17T12:02:04+01:00",
          "tree_id": "d4921bdd16e609b31deb6225034e7f5c4ba097ed",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/fd56bbfb1e2045e00ef1a97791016cf0d38d2549"
        },
        "date": 1794913548934,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 49.39677463977393,
            "unit": "iter/sec",
            "range": "stddev: 0.011625542080652532",
            "extra": "mean: 20.244236739999764 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.7459293460895,
            "unit": "iter/sec",
            "range": "stddev: 0.0006750068302708645",
            "extra": "mean: 18.958808999999892 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.524209144295128,
            "unit": "iter/sec",
            "range": "stddev: 0.02447282004529447",
            "extra": "mean: 396.16368646 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.4321678800104376,
            "unit": "iter/sec",
            "range": "stddev: 0.04114207804055546",
            "extra": "mean: 411.1558286000013 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "10154151+lhoupert@users.noreply.github.com",
            "name": "Loïc Houpert",
            "username": "lhoupert"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "429dd0b64df73cde18d989e9572857f2390f9b2c",
          "message": "Merge pull request #251 from EOPF-Explorer/fix/wcmatch-11.2\n\nchore(deps): raise wcmatch floor to 11.2",
          "timestamp": "2026-11-26T15:10:58Z",
          "tree_id": "21a6b6ce9dd8384a02e305f014a9a21ce4c1c5d2",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/429dd0b64df73cde18d989e9572857f2390f9b2c"
        },
        "date": 1795706100238,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 53.633653186562114,
            "unit": "iter/sec",
            "range": "stddev: 0.015061840817775715",
            "extra": "mean: 18.645010000000326 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 58.11221761650513,
            "unit": "iter/sec",
            "range": "stddev: 0.0004869596404534286",
            "extra": "mean: 17.208085339286352 msec\nrounds: 56"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.747243358171206,
            "unit": "iter/sec",
            "range": "stddev: 0.023722581530812123",
            "extra": "mean: 364.00124401999943 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.5470506358595437,
            "unit": "iter/sec",
            "range": "stddev: 0.05137933404070038",
            "extra": "mean: 392.61096184000036 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "db1a4b02771cde73a1ecbf4da12caf64849fa7ef",
          "message": "Merge pull request #254 from EOPF-Explorer/fix/sentinel-3-support\n\nfix: add support for rows/columns dimensions",
          "timestamp": "2026-12-03T14:01:52+01:00",
          "tree_id": "ea388d41da2e7fb48edd15207368bc366370a66d",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/db1a4b02771cde73a1ecbf4da12caf64849fa7ef"
        },
        "date": 1796303157457,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 48.3636574368279,
            "unit": "iter/sec",
            "range": "stddev: 0.01380440527352116",
            "extra": "mean: 20.67668271999878 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 46.62099694940814,
            "unit": "iter/sec",
            "range": "stddev: 0.0010430298429482078",
            "extra": "mean: 21.44956275999789 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5391200126849887,
            "unit": "iter/sec",
            "range": "stddev: 0.02193024897140489",
            "extra": "mean: 393.83723298000064 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.3703063102121464,
            "unit": "iter/sec",
            "range": "stddev: 0.04218743498581539",
            "extra": "mean: 421.88640164000503 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "vincent.sarago@gmail.com",
            "name": "Vincent Sarago",
            "username": "vincentsarago"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "9bbf85d7a0d8298388033146aeb195d46c34e193",
          "message": "Merge pull request #257 from EOPF-Explorer/fix/remove-orjson\n\nfix: remove orjson",
          "timestamp": "2026-12-10T20:36:45+01:00",
          "tree_id": "0ae3eb21defd8d48fa3c0cce7766a16549a6af53",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/9bbf85d7a0d8298388033146aeb195d46c34e193"
        },
        "date": 1796931602100,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 52.13528533055138,
            "unit": "iter/sec",
            "range": "stddev: 0.011426770752278985",
            "extra": "mean: 19.180867500000005 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 52.40500388501409,
            "unit": "iter/sec",
            "range": "stddev: 0.0012462804598914047",
            "extra": "mean: 19.082147235294137 msec\nrounds: 51"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5663073923588935,
            "unit": "iter/sec",
            "range": "stddev: 0.02247280464470795",
            "extra": "mean: 389.6649337399998 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.532260645217283,
            "unit": "iter/sec",
            "range": "stddev: 0.036676466979623665",
            "extra": "mean: 394.90405614000053 msec\nrounds: 50"
          }
        ]
      },
      {
        "commit": {
          "author": {
            "email": "emmanuel.mathot@gmail.com",
            "name": "Emmanuel Mathot",
            "username": "emmanuelmathot"
          },
          "committer": {
            "email": "noreply@github.com",
            "name": "GitHub",
            "username": "web-flow"
          },
          "distinct": true,
          "id": "6dda93e7472e991ba083fb6282396d6cec2e1f41",
          "message": "Merge pull request #249 from EOPF-Explorer/dependabot/github_actions/all-4b06948811\n\nchore(deps): bump the all group across 1 directory with 7 updates",
          "timestamp": "2026-12-15T13:34:05+01:00",
          "tree_id": "c208eacb4c182958ba2ad7fa92a4fa8e6ecabc6b",
          "url": "https://github.com/EOPF-Explorer/titiler-eopf/commit/6dda93e7472e991ba083fb6282396d6cec2e1f41"
        },
        "date": 1797338279686,
        "tool": "pytest",
        "benches": [
          {
            "name": "GeoZarrReader-Open",
            "value": 48.028632964994635,
            "unit": "iter/sec",
            "range": "stddev: 0.013448969372852324",
            "extra": "mean: 20.82091324000089 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Info",
            "value": 50.76738285367495,
            "unit": "iter/sec",
            "range": "stddev: 0.0005881869117801054",
            "extra": "mean: 19.697686660001068 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Preview",
            "value": 2.5343922503932905,
            "unit": "iter/sec",
            "range": "stddev: 0.020247048108398984",
            "extra": "mean: 394.57191357999875 msec\nrounds: 50"
          },
          {
            "name": "GeoZarrReader-Tile",
            "value": 2.438429855607016,
            "unit": "iter/sec",
            "range": "stddev: 0.0349182829279429",
            "extra": "mean: 410.09996564000517 msec\nrounds: 50"
          }
        ]
      }
    ]
  }
}