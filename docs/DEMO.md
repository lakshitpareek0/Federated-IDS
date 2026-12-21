# Five-session demo

Use [the quick start](../README.md#quick-start). The [fixture](../examples/session.csv) contains five invented sessions, ten columns and no identities or target labels. It is useful for checking plumbing, not estimating accuracy.

![Local inference upload view](images/inference.png)

1. In **Inference**, use the upload box below the built-in datasets. Choose session.csv and name the job Synthetic sessions.
2. Review the field types and missing values. Check that login counts and packet sizes keep their intended meanings. Inspect model routing before running inference.
3. Inspect the stage trace and flagged records. Compare triggered rules with the input. Export only synthetic results. The dashboard refreshes automatically and also has a manual refresh button.

## API replay

The API docs are at [Swagger UI](http://127.0.0.1:18003/docs). Use curl.exe on Windows. Commands assume a shell in the repository root. Replace DATASET_ID and JOB_ID with the returned identifiers.

```sh
curl -fsS http://127.0.0.1:18003/health
curl -fsS -F "file=@examples/session.csv" http://127.0.0.1:18003/api/inference/analyze-csv
curl -fsS -F "dataset_id=DATASET_ID" -F "name=Synthetic sessions" http://127.0.0.1:18003/api/inference/run-on-dataset
curl -fsS http://127.0.0.1:18003/api/inference/JOB_ID/stages
curl -fsS http://127.0.0.1:18003/api/inference/JOB_ID/export
```

Selected fields from the observed analysis response follow.

```json
{"filename":"session.csv","rows":5,"columns":10,"detected_format":"csv"}
```

Health returned healthy with the database connected. Analysis and inference returned HTTP 200, the trace had 18 stages and the CSV export returned HTTP 200. The default inference limit is 2,000 rows. The run-on-dataset endpoint accepts 1 through 25,000. Profiling may read more records. Stored uploads are capped at 10 MiB each. Multipart handling and decompression can consume additional resources.

## Docker API

The Dockerfile builds the backend only. The image skips the legacy DB, logs, local secrets, private uploads, custom weights and Kaggle-named samples. Review the build context and rights before distributing images. The following Bash example is pending local Docker verification.

```sh
docker build -t federated-ids-local .
export IDS_API_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
docker run --rm -p 127.0.0.1:10000:10000 -e IDS_API_KEY federated-ids-local
```

Use port 10000 and send an Authorization header with the Bearer scheme using a trusted API client. Health endpoints are public. Keep tokens out of URLs, source, Vite variables and screenshots. A container sees forwarded traffic as remote. The browser demo assumes local mode. Key mode requires an authenticated gateway that injects the header for HTTP and WebSocket requests.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Missing dashboard | Build frontend/dist with Node 24. For development use Vite on port 3000 and the API on 18003. |
| HTTP 401 or 403 | Use the exact loopback address. Check IDS_API_KEY and comma-separated CORS_ORIGINS in .env. Wildcards are rejected. |
| Database errors after upgrade | Stop the server and use a fresh DATABASE_URL such as sqlite+aiosqlite:///./demo-new.db. Preserve old databases for reviewed migration. |
| HTTP 413 or failed parsing | Use a smaller uncompressed synthetic fixture. Parquet requires pyarrow. |
| Modified artifact | Stop and compare the checkout with a trusted revision. Never regenerate hashes merely to bypass a mismatch. |
| CIC checks skipped | See [fixture requirements](../CONTRIBUTING.md). Do not download or upload private traces to make CI pass. |

The demo persists local records under the configured database, artifacts/uploaded_datasets and artifacts/inference_results. Review and remove them privately according to your retention policy.

## Malformed NDJSON

Save this example as flows.ndjson and analyze it using the upload endpoint.

```text
{"duration": 30}
invalid
{"duration": 10}
{"duration": 20}
```

The ingestion engine reports one skipped malformed line. The three valid durations remain in file order (30, 10, 20). Review skipped rows before comparing counts with the source.

## Keyboard check

After the synthetic inference run, open Detections. Tab to the details button for a record. Press Enter and read the category and severity text. Press Escape to close the dialog. Focus returns to the same record button. Switch themes and repeat.

## Privacy records

Select Privacy from the sidebar. The selector lists DP experiments among the latest 100 runs. Each row shows stored clipping and noise settings, target delta and any recorded accountant and epsilon. The screenshot comes from a one-round synthetic simulation using temporary storage.

![Privacy history with an unavailable epsilon for a synthetic experiment](images/privacy.png)

The dashboard clips batch gradients and adds parameter noise. It cannot establish a cumulative privacy budget. The separate Opacus training path uses different mechanics. Do not infer privacy guarantees from the algorithm name, a target delta or a missing epsilon.
