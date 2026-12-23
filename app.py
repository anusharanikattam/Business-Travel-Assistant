import math

from flask import Flask, render_template, request

from rag import graph
from tools import CITY_LABELS, HOTEL_CAPS


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    question = ""
    answer = None
    sources = []

    grade = "A"
    city_category = "metro"
    nights_value = ""
    charge_value = ""
    tool_result = None

    error = None

    if request.method == "POST":
        action = request.form.get("action", "")

        # Preserve form values after submission.
        question = request.form.get("question", "").strip()
        grade = request.form.get("grade", grade)
        city_category = request.form.get("city_category", city_category)
        nights_value = request.form.get("nights", "").strip()
        charge_value = request.form.get("nightly_charge", "").strip()

        try:
            if action == "ask":
                if not question:
                    raise ValueError("Please enter a question.")

                result = graph.invoke({
                    "action": "ask",
                    "question": question,
                })

                answer = result["answer"]
                sources = result["sources"]

            elif action == "estimate_hotel":
                try:
                    nights = int(nights_value)
                except ValueError:
                    raise ValueError(
                        "Please enter a whole number of nights."
                    ) from None

                try:
                    nightly_charge = float(charge_value)
                except ValueError:
                    raise ValueError(
                        "Please enter a valid nightly charge."
                    ) from None

                if nights < 1:
                    raise ValueError("Number of nights must be at least 1.")

                if not math.isfinite(nightly_charge) or nightly_charge < 0:
                    raise ValueError(
                        "Nightly charge must be a finite, "
                        "non-negative number."
                    )

                result = graph.invoke({
                    "action": "estimate_hotel",
                    "grade": grade,
                    "city_category": city_category,
                    "nights": nights,
                    "nightly_charge": nightly_charge,
                })

                tool_result = result["tool_result"]

            else:
                raise ValueError("Please select a supported action.")

        except ValueError as exc:
            error = str(exc)

        except Exception:
            app.logger.exception("Assistant request failed")
            error = (
                "The request could not be completed. "
                "Check the terminal for details. For travel questions, "
                "check ingestion, internet access, and Groq configuration."
            )

    return render_template(
        "index.html",
        grades=list(HOTEL_CAPS),
        city_labels=CITY_LABELS,
        question=question,
        answer=answer,
        sources=sources,
        grade=grade,
        city_category=city_category,
        nights_value=nights_value,
        charge_value=charge_value,
        tool_result=tool_result,
        error=error,
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False,
    )