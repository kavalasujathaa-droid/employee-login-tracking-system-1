# API and route documentation
The supplied project guide explicitly identifies `/login` and `/logout`; it describes dashboard, account-management and reporting routes without supplying their exact paths or HTTP methods. No third-party API is identified. The following are illustrative AI-assisted additions, not claims about the original implementation.

| Method | Example path | Purpose |
|---|---|---|
| GET | /api/health | Local service status |
| POST | /api/punctuality | Compare two same-zone times; no personal data |

Run `python apis/example_api.py` from the repository root. Example request:
```json
{"first_login":"09:10","shift_start":"09:00"}
```
Response: `{"is_late":true}` (HTTP 200). Invalid input returns HTTP 400.

The original project design requires authentication, CSRF protection for state-changing browser forms, admin-only account management, department-scoped manager reports and employee-only personal history. These controls must be applied when integrating actual employee data. The example API performs a stateless calculation only.
