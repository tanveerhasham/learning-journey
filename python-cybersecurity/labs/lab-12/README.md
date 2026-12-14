# Lab 12 — HTTP Request

## Objective
Send a single HTTP GET request to the public test website `https://example.com`, apply a 10-second timeout, and inspect the HTTP response status and content type.

## Tools and libraries
- Python 3
- Python standard-library modules: `urllib.request`, `urllib.error`, and `ssl`
- `certifi` package to provide a CA certificate bundle for TLS verification

## Method
1. Created an HTTP request with the GET method and a simple User-Agent header.
2. Configured a default SSL context using the CA bundle supplied by `certifi`.
3. Sent one request using a 10-second timeout.
4. Printed the response status code and Content-Type header.
5. Added handling for URL/connection errors and request timeouts.

## Observed result
The program completed successfully with exit code 0 and returned:

- URL: `https://example.com`
- HTTP status: `200`
- Content-Type: `text/html; charset=utf-8`

HTTP 200 indicates that the server successfully handled the request. The content type identifies the response as HTML.

## Evidence

![Lab 12 — HTTP Request code and successful execution](../screenshort/lab-12/Screenshot%202026-12-14%20104025.png)

- [Python source code](../screenshort/lab-12/lab12_http_request.py)
- [Screenshot file](../screenshort/lab-12/Screenshot%202026-12-14%20104025.png)

## Security notes
This exercise made one GET request to a public example website. It did not perform scanning, enumeration, authentication attempts, or automated requests. TLS certificate verification remained enabled; the script used the `certifi` CA bundle rather than disabling SSL verification.

## Skills practiced
- Making a basic HTTP GET request with Python
- Applying network timeouts
- Reading HTTP response metadata
- Using an SSL context and CA certificates
- Handling connection and timeout errors

## Completion
The request returned HTTP 200 and the script exited normally. The screenshot and source code are included as practical evidence.
