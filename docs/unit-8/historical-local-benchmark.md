# Historical local benchmark on c34f414

Measured on the pinned alpha revision with Python 3.13.18, Flask’s test client, and disposable SQLite on an Apple silicon Mac. One signed-in fictional customer ran each flow sequentially. The first 10 operations per flow were warm-up. The app clock advanced between batches to stay within its normal per-customer rate limit. Both question timings include fetching the CSRF token and submitting the inquiry.

| Flow | Successful operations | Median | p95 |
| --- | ---: | ---: | ---: |
| VPN with fixture transport | 100/100 | 1.89 ms | 2.47 ms |
| Printer support fallback | 100/100 | 1.33 ms | 1.62 ms |
| Open VPN citation | 100/100 | 0.47 ms | 0.59 ms |

The VPN benchmark used a fixed provider fixture. The printer fallback and citation lookup made zero provider calls. These measurements describe local application latency and exclude Cohere network time, browser rendering, concurrency, and Render performance. No production performance threshold was assessed.
