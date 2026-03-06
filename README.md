# http-server-from-scratch

A hand-built HTTP/1.1 server implemented using raw TCP sockets in Python — no Flask, no Django, no frameworks of any kind.

Built to understand the networking layer that web frameworks, load balancers, and cloud infrastructure abstract away.

---

## Why build this?

Every web request you've ever made — loading a page, submitting a form, calling an API — bottoms out at a TCP socket. Frameworks like Flask handle this invisibly, but understanding what's underneath is what separates engineers who use tools from engineers who understand them.

This project implements that layer from scratch.

---

## What it does

- Accepts incoming TCP connections on a configurable port
- Reads and parses raw HTTP/1.1 request text from the socket
- Routes requests to different handlers based on method and path
- Serves static HTML files from a local directory (`www/`)
- Handles `GET` requests with file serving and proper 404 responses
- Handles `POST` requests, parses URL-encoded form body, and authenticates users
- Returns correct HTTP status codes (`200 OK`, `404 Not Found`, `401 Unauthorized`)
- Logs every request to `server.log` with timestamp, IP address, method, path, and status code

---

## Concepts demonstrated

| Concept                  | Where it appears                                        |
| ------------------------ | ------------------------------------------------------- |
| TCP socket lifecycle     | `socket.socket()`, `bind()`, `listen()`, `accept()`     |
| HTTP request structure   | Parsing method, path, headers, body from raw text       |
| HTTP response structure  | Building status line, headers, blank line, body by hand |
| Request routing          | Method + path based if/elif dispatch                    |
| Static file serving      | Mapping URL paths to filesystem paths                   |
| Request/response logging | Persistent log file with structured entries             |
| Error handling           | `FileNotFoundError` → 404, failed auth → 401            |

---

## How it maps to cloud infrastructure

| This project                     | Real world equivalent               |
| -------------------------------- | ----------------------------------- |
| Socket listening on a port       | EC2 instance behind a load balancer |
| Routing by path                  | API Gateway route configuration     |
| Request logging to file          | AWS CloudTrail / CloudWatch logs    |
| Returning 401 on bad credentials | Cognito / IAM auth rejection        |
| File serving from `www/`         | S3 static website hosting           |

---

## Project structure

```
http-server-from-scratch/
├── server.py        # Core server — socket handling, routing, logging
├── server.log       # Auto-generated request log
└── www/
    ├── index.html   # Home page
    ├── about.html   # About page
    └── login.html   # Login form (POST demo)
```

---

## Running it

```bash
python server.py
```

Then open your browser and go to:

- `http://localhost:8080/` — home page
- `http://localhost:8080/about` — about page
- `http://localhost:8080/login` — login form
- `http://localhost:8080/anything` — 404 response

To test authentication, submit the login form with:

- Username: `admin`
- Password: `password123`

---

## What the log looks like

```
2026-03-06 14:24:54 ('127.0.0.1', 52552) GET / 200 OK
2026-03-06 14:24:58 ('127.0.0.1', 52553) GET /about 200 OK
2026-03-06 14:25:02 ('127.0.0.1', 52557) GET /a 404 Not Found
2026-03-06 14:25:11 ('127.0.0.1', 52561) POST /login 401 Unauthorized
2026-03-06 14:25:19 ('127.0.0.1', 52564) POST /login 200 OK
```

---

## Built with

- Python 3
- `socket` — TCP connections
- `datetime` — request timestamping
- Nothing else
