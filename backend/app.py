from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///coffee.db" 

db = SQLAlchemy(app)

class Customer(db.Model):
    __tablename__ = "Customers"

    cus_id = db.Column(db.Integer, primary_key=True)
    cus_first_name = db.Column(db.String(30), nullable=False)
    cus_last_name = db.Column(db.String(30), nullable=False)
    cus_st_address = db.Column(db.String(100), nullable=False)
    cus_city = db.Column(db.String(50), nullable=False)
    cus_state = db.Column(db.String(2), nullable=False)
    cus_country = db.Column(db.String(100), nullable=False, default="USA")
    cus_zip = db.Column(db.String(10), nullable=False)
    cus_email = db.Column(db.String(75), unique=True, nullable=False)
    cus_phone_num = db.Column(db.String(20), nullable=True)

    orders = db.relationship("Order", back_populates="customer")
    
    def __repr__(self):                                      
        return f"<Customers {self.cus_first_name} {self.cus_last_name}>"

class Order(db.Model):
    __tablename__ = "Prod_order"

    order_id = db.Column(db.Integer, primary_key=True)
    order_cus = db.Column(db.Integer, db.ForeignKey("Customers.cus_id"), nullable=False)
    order_paid = db.Column(db.Numeric(10,2), nullable=False)
    order_date = db.Column(db.DateTime(), default=datetime.now, nullable=False)
    order_status = db.Column(db.String(20), default="placed",nullable=False)
    order_fulfillment = db.Column(db.String(50), default="pickup", nullable=False)
    order_shipping_cost = db.Column(db.Numeric(10,2), default=0,  nullable=False)
    order_stripe_id = db.Column(db.String(255), unique=True, nullable=True)

    customer = db.relationship("Customer", back_populates="orders")
    Order_item = db.relationship("OrderItem", back_populates="orders")

    def calculate_total(self):
        # TODO: sum of items (qty × unit_price) + shipping
        pass


    def __repr__(self):                                      
        return f"<Order by {self.order_cus} progress: {self.order_status}>"

class Product(db.Model):
    __tablename__ = "Product"

    prod_id = db.Column(db.Integer, primary_key=True)
    prod_label = db.Column(db.String(100), unique=True, nullable=False)
    prod_descript = db.Column(db.String(250), nullable=False)
    prod_quantity = db.Column(db.Integer, nullable=False, default=0)
    prod_price = db.Column(db.Numeric(10,2), nullable=False)
    prod_image_url = db.Column(db.String(500), nullable=False, default="coming soon") # replae with default image or text 
                                                                                      # make sure compatible with how built
    prod_active = db.Column(db.Boolean, nullable=False, default=False)

    Order_item = db.relationship("OrderItem", back_populates="products")

    def __repr__(self):                                      
        return f"<{self.prod_label}: {self.prod_quantity} in stock>"

class OrderItem(db.Model):
    __tablename__ = "Order_item"

    oi_order_id = db.Column(db.Integer, db.ForeignKey("Prod_order.order_id"), primary_key=True)
    oi_prod_id = db.Column(db.Integer, db.ForeignKey("Product.prod_id"), primary_key=True)
    oi_quantity =  db.Column(db.Integer, nullable=False, default=1)
    oi_unit_price = db.Column(db.Numeric(10,2), nullable=False)

    orders = db.relationship("Order", back_populates="Order_item")
    products = db.relationship("Product", back_populates="Order_item")
    

    def __repr__(self):
        return f"<Ordered {self.oi_quantity} {self.oi_prod_id}>"


if __name__ == "__main__":
    with app.app_context():
        db.create_all() # Look at every class that inherits from db.Model and build a table for each one.
        print("tables created")