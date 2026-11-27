import json
from pathlib import Path
from flask import Flask, request, render_template_string
from flask import redirect, url_for

app = Flask(__name__)
DATA_FILE = Path("data") / "shopping.json"

TEMPLATE = """
<h1>Список покупок</h1>

<form method="POST">
    <input name="name" placeholder="Название товара" required>
    <input name="quantity" type="number" min="1" value="1" required>
    <button>Добавить</button>
</form>

<ul>
    {% for item in items %}
        <li>{{ item.name }} — {{ item.quantity }} шт.</li>
    {% endfor %}
</ul>

<p>Всего позиций: {{ items | length }}</p>
"""


def load_items():
    if DATA_FILE.exists():
        return json.loads(
            DATA_FILE.read_text(encoding="utf-8")
        )
    return []


def save_items(items):
    DATA_FILE.parent.mkdir(exist_ok=True)
    DATA_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


@app.route("/", methods=["GET", "POST"])
def index():
    items = load_items()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        quantity = request.form.get("quantity", type=int)

        if name and quantity is not None and quantity > 0:
            items.append({
                "name": name,
                "quantity": quantity
            })
            save_items(items)

        return redirect(url_for("index"))

    return render_template_string(TEMPLATE, items=items)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)