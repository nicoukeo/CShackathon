# Web version for Vercel. Run locally: python app.py
import os
from flask import Flask, request, render_template_string
from actions import ACTIONS
import part_d

if os.environ.get("VERCEL"):    # on Vercel only /tmp can be written to
    os.chdir("/tmp")
part_d.load()

app = Flask(__name__)

PAGE = """
<!doctype html>
<title>SafeRoute</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: sans-serif; max-width: 900px; margin: auto; padding: 16px; }
  nav a { display: inline-block; margin: 3px; padding: 6px 10px;
          border: 1px solid #888; border-radius: 4px; text-decoration: none; }
  input { display: block; margin: 4px 0 12px; padding: 6px; width: 300px; }
  pre { background: #eee; color: #000; padding: 12px; white-space: pre-wrap; }
</style>
<h1>SafeRoute</h1>
<nav>
  {% for item in actions %}<a href="/?a={{ loop.index0 }}">{{ item[0] }}</a>{% endfor %}
</nav>
{% if name %}
  <h2>{{ name }}</h2>
  <form method="post" action="/?a={{ number }}">
    {% for label in inputs %}
      <label>{{ label }}<input name="v{{ loop.index0 }}"></label>
    {% endfor %}
    <button>OK</button>
  </form>
{% endif %}
{% if result %}<pre>{{ result }}</pre>{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():
    number = request.args.get("a", type=int)
    name, inputs, result = None, [], None
    if number is not None and 0 <= number < len(ACTIONS):
        name, function, inputs = ACTIONS[number]
        if request.method == "POST":
            values = [request.form.get(f"v{i}", "").strip() for i in range(len(inputs))]
            result = function(*values)
            part_d.save()       # auto-save
    return render_template_string(PAGE, actions=ACTIONS, number=number,
                                  name=name, inputs=inputs, result=result)


if __name__ == "__main__":
    app.run(debug=True)
