# Vietnamese Video Search

**Information retrieval · Web engineering** · [DevVault checks](.devvault.toml) · [Original project guide](REFERENCE.md)

Retrieve video frames by Vietnamese text and preserve subtitle timing for review.

## How it works

The FastAPI search service, React frontend and offline [subtitle search](shared/search_subtitles.py) are separate entry points. The subtitle path normalizes Unicode without discarding tones. The health endpoint reports process liveness only.

## Verify locally

Use Node.js 24. The Python check covers subtitle utilities, with a separate TypeScript production build. Full retrieval requires local indexes, models and media. Video ingestion remains disabled in this build.

```sh
npm ci --ignore-scripts --prefix frontend
uv run --no-project -p3.12 --with pytest-cov python -m pytest tests -q --cov=shared --cov-fail-under=80
npm --prefix frontend run build
```

## Subtitle review

Read newline-delimited JSON objects with string fields `start_ts`, `end_ts` and `text`. Run `python3 -m shared.search_subtitles "Hội An" < captions.jsonl`. Matched rows preserve text and express time in seconds. A nonzero exit means the stream is incomplete.
