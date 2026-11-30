
from flask import Flask, render_template, request
import qrcode
import io
import base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    qr_code = None
    error = None

    if request.method == "POST":
        data = request.form.get("data", "").strip()

        if not data:
            error = "Please enter text or URL!"
        else:
            try:
                qr = qrcode.make(data)

                img_buffer = io.BytesIO()
                qr.save(img_buffer, format="PNG")
                img_buffer.seek(0)

                qr_code = base64.b64encode(
                    img_buffer.getvalue()
                ).decode("utf-8")

            except Exception:
                error = "Unable to generate QR Code."

    return render_template(
        "index.html",
        qr_code=qr_code,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
