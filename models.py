from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Numeric
from decimal import Decimal

db = SQLAlchemy()

class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    price = db.Column(Numeric(10, 2), nullable=False, default=Decimal("0.00"))
    in_stock = db.Column(db.Boolean, nullable=False, default=True)
    description = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f"<Product {self.id} {self.name}>"
