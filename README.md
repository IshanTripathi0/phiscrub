# phiscrub

Removes patient-identifying details from medical text, entirely on your own machine.

**Status:** early development. No redaction features work yet.

phiscrub assists de-identification. It does not guarantee HIPAA or DPDP compliance.

## Development

```
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

## Licence

MIT
