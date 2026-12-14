import urllib.request
import urllib.error
import ssl
import certifi

url = "https://example.com"

ssl_context = ssl.create_default_context(cafile=certifi.where())

try:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Python-Cybersecurity-Lab"},
        method="GET"
    )

    with urllib.request.urlopen(
        request,
        timeout=10,
        context=ssl_context
    ) as response:

        print("HTTP Request Lab")
        print("----------------")
        print("URL:", url)
        print("Status Code:", response.status)
        print("Content Type:", response.headers.get("Content-Type"))

except urllib.error.URLError as error:
    print("Request failed:", error)

except TimeoutError:
    print("Request timed out.")