from decimal import Decimal, InvalidOperation
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
from sqlalchemy import desc
from config import Config
from models import db, Product

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # Auto-create tables (for demo). In production, use migrations.
    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        products = Product.query.order_by(desc(Product.id)).all()
        return render_template("products_list.html", products=products, title="All Products")

    @app.route("/in-stock")
    def in_stock():
        products = Product.query.filter_by(in_stock=True).order_by(desc(Product.id)).all()
        return render_template("products_list.html", products=products, title="In-Stock Products", only_in_stock=True)

    @app.route("/add", methods=["GET", "POST"])
    def add_product():
        if request.method == "POST":
            name = (request.form.get("name") or "").strip()
            price_raw = (request.form.get("price") or "0").strip()
            in_stock = request.form.get("in_stock") == "on"
            description = (request.form.get("description") or "").strip()

            if not name:
                flash("Name is required.", "danger")
                return render_template("product_form.html", form_title="Add Product")

            try:
                price = Decimal(price_raw)
                if price < 0:
                    raise InvalidOperation()
            except InvalidOperation:
                flash("Price must be a valid non-negative number.", "danger")
                return render_template("product_form.html", form_title="Add Product")

            p = Product(name=name, price=price, in_stock=in_stock, description=description)
            db.session.add(p)
            db.session.commit()
            flash("Product added successfully.", "success")
            return redirect(url_for("index"))

        return render_template("product_form.html", form_title="Add Product")

    @app.route("/edit/<int:product_id>", methods=["GET", "POST"])
    def edit_product(product_id):
        product = Product.query.get_or_404(product_id)

        if request.method == "POST":
            name = (request.form.get("name") or "").strip()
            price_raw = (request.form.get("price") or "0").strip()
            in_stock = request.form.get("in_stock") == "on"
            description = (request.form.get("description") or "").strip()

            if not name:
                flash("Name is required.", "danger")
                return render_template("product_form.html", product=product, form_title="Edit Product")

            try:
                price = Decimal(price_raw)
                if price < 0:
                    raise InvalidOperation()
            except InvalidOperation:
                flash("Price must be a valid non-negative number.", "danger")
                return render_template("product_form.html", product=product, form_title="Edit Product")

            product.name = name
            product.price = price
            product.in_stock = in_stock
            product.description = description

            db.session.commit()
            flash("Product updated successfully.", "success")
            return redirect(url_for("index"))

        return render_template("product_form.html", product=product, form_title="Edit Product")

    @app.route("/delete/<int:product_id>", methods=["POST"])
    def delete_product(product_id):
        product = Product.query.get_or_404(product_id)
        db.session.delete(product)
        db.session.commit()
        flash("Product deleted.", "warning")
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
