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

    def __repr__(self):                                      
        return f"<Customers {self.cus_first_name} {self.cus_last_name}>"

class Prod_order(db.Model):
    __tablename__ = "Order"

    order_id = db.Column(db.Integer, primary_key=True)
    order_cus = db.Column(db.Integer, db.ForeignKey("Customers.cus_id"), nullable=False)
    order_paid = db.Column(db.Numeric(10,2), nullable=False)
    order_date = db.Column(db.Date(), default=datetime.now, nullable=False)
    

    def __repr__(self):                                      
        return f"<Order by {self.order_cus}>"

