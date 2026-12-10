# Browser Action Policy

Check proposed browser actions against HTTPS origin allowlist and approval requirements.

## Quick start

Python 3.10+; no third-party runtime dependencies. From this directory:

```sh
python app.py
python -m unittest discover -v
```

The optional positional argument is a JSON file matching `example.json`. Output is JSON on stdout.

## Scope & limitations

Policy check only; not a browser automation engine. Host must check redirects and authenticate approvals.

## Sample input

```json
{
  "allowed_hosts": [
    "example.com"
  ],
  "actions": [
    {
      "id": "1",
      "url": "https://example.com",
      "action": "read"
    },
    {
      "id": "2",
      "url": "https://example.com",
      "action": "submit"
    }
  ]
}
```

## License

MIT. See LICENSE.


## Project ownership

Govind Singh Kushwah — GOVIND AI LABS. Early-stage independent reference implementation; AI-assisted development.
