"""OD 균액 계산기 웹 서버.

실행:  python app.py   →  브라우저에서 http://localhost:5000
"""

from flask import Flask, jsonify, render_template, request

from calc import calculate

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/calculate")
def api_calculate():
    data = request.get_json(silent=True) or {}
    try:
        target = float(data.get("target_od_units", 1))
        cells = data.get("cells_per_od_ml")
        cells = float(cells) if cells not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify(error="목표 OD unit 또는 세포 수 값이 숫자가 아닙니다."), 400

    results = []
    for sample in data.get("samples", []):
        name = str(sample.get("name", "")).strip()
        try:
            row = calculate(
                float(sample.get("od")),
                float(sample.get("dilution") or 1),
                target,
                cells,
            )
        except (TypeError, ValueError) as e:
            msg = str(e) if isinstance(e, ValueError) and "합니다" in str(e) else "OD값을 숫자로 입력하세요."
            row = {"error": msg}
        row["name"] = name
        results.append(row)
    return jsonify(results=results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
