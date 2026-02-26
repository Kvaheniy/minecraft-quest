from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = "secret_key"

# Папка для збереження картинок
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Створюємо папку uploads якщо її нема
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# 🔹 Головна сторінка
@app.route("/")
def index():
    return render_template("index.html")


# 🔹 Додавання поста
@app.route("/add_post", methods=["POST"])
def add_post():
    title = request.form.get("title")
    text = request.form.get("text")
    image = request.files.get("image")

    # Перевірка заповнення
    if not title or not text or not image or image.filename == "":
        flash("Усі поля повинні бути заповнені!")
        return redirect(url_for("index"))

    # Обмеження довжини
    if len(title) > 100:
        flash("Заголовок не більше 100 символів!")
        return redirect(url_for("index"))

    if len(text) > 1000:
        flash("Текст не більше 1000 символів!")
        return redirect(url_for("index"))

    # Збереження картинки
    image_path = os.path.join(app.config["UPLOAD_FOLDER"], image.filename)
    image.save(image_path)

    flash("Пост успішно додано!")
    return redirect(url_for("index"))


# 🔹 Сторінка про мене
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)