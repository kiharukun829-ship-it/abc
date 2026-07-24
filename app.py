from flask import Flask, request, Response
import requests

app = Flask(__name__)

TARGET = "https://weathernews.jp"

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def proxy(path):

    headers = dict(request.headers)

    # weathernews.jpだけ処理
    if "weathernews.jp" in TARGET:

        cookie = headers.get("Cookie")

        if cookie:
            new_cookies = []

            for c in cookie.split(";"):
                c = c.strip()

                # akey=(null)を削除
                if c == "akey=(null)":
                    continue

                new_cookies.append(c)

            if new_cookies:
                headers["Cookie"] = "; ".join(new_cookies)
            else:
                headers.pop("Cookie", None)

        print("Cookie:", headers.get("Cookie", "(none)"))

    url = TARGET + "/" + path

    r = requests.get(
        url,
        headers=headers,
        params=request.args
    )

    return Response(
        r.content,
        status=r.status_code,
        content_type=r.headers.get("Content-Type")
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
