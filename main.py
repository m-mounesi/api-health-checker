import requests
import time

urls = [
    "https://httpbin.org/get",
    "https://httpbin.org/status/404",
    "https://httpbin.org/status/500",
    "https://httpbin.org/delay/3",
]

for url in urls:
    try:
        start = time.perf_counter()

        response = requests.get(url, timeout=5)

        elapsed = (time.perf_counter() - start) * 1000 

        response.raise_for_status()

        print(f"[UP] {url} | {response.status_code} | {elapsed:.2f} ms")


    except requests.exceptions.Timeout:
        print(f"[TIMEOUT] {url}")

    except requests.exceptions.ConnectionError:
        print(f"[CONNECTION ERROR] {url}")

    except requests.exceptions.HTTPError:
        print(f"[HTTP ERROR] {url} | {response.status_code}")
