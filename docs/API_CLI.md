# Local development API and CLI

Run from `repository root`. Python 3 standard library, no external dependencies.

```sh
python3 app.py operations
python3 app.py demo <operation>
python3 app.py run <operation> --json '{}'
python3 app.py serve --port 8105
curl http://127.0.0.1:8105/v1/operations
python3 -m unittest discover -s tests -v
```

POST JSON to `/v1/<operation>`; GET /health and /v1/operations. Loopback only; no public deployment, authentication or production guarantees. Put a reviewed authenticated gateway in front before remote access.

## Integration opportunities
Beachhead Market service discovery; Aztec Tribes specialist discovery; Oloid benchmark requests; BTCNotar provenance capability descriptions. Catalog is advisory; no live quotations, identity verification, payment or service execution.

## Requirements source
https://github.com/cognizant-ai-labs/agentic-web/blob/main/docs/worldwide_agentic_web_mvp_spec.md
