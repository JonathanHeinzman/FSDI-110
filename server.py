from flask import Flask, jsonify, request
from http import HTTPStatus

app = Flask(__name__) # instance of Flask


# http://127.0.0.1:5000/
@app.route("/", methods=["GET"])
def index():
    return "Welcome To Flask Framework"


# http://127.0.0.1:5000/cohort-62
@app.route("/cohort-62", methods=["GET"])
def cohort62():
    students_list = ["Michael", "Tyler", "Carlos", "Jonathan", "Robert", "Ashton", "Kirt"]
    return students_list


# http://127.0.0.1:5000/cohort-100
@app.route("/cohort-100", methods=["GET"])
def cohort100():
    students_list = ["Pam", "Dwight", "Michael", "Oscar"]
    return students_list


# http://127.0.0.1:5000/contact
@app.route("/contact", methods=["GET"])
def contact():
    information = {"email": "jonathan.heinzman@sdgku.edu", "phone": "123-456-7890"}
    return information


# http://127.0.0.1:5000/course-information
@app.route("/course-information", methods=["GET"])
def course_information():
    course_information = {
        "title": "Introduction Web API with Flask",
        "duration": "4 sessions",
        "level": "beginner"
    }
    return course_information


# Class 2

# mini-challenge
@app.route("/user", methods=["GET"])
def user():
    user = {
        "name": "Jonathan",
        "role": "student",
        "is_active": True,
        "favorite_technologies": ["Python", "Flask", "Javascript"]
    }
    return user, HTTPStatus.OK


# path parameter
# is a dynamic part of the URL used to identify a specific item or resource within an API.
@app.route("/greet/<string:name>")
def greet(name):
    return {"message": f"Hello {name}"}


# --------------- Products ---------------

products = [
  {
    "_id": 1,
    "title": "Nintendo Switch",
    "price": 299.99,
    "category": "Entertainment",
    "image": "https://picsum.photos/seed/1/300/300"
  },
  {
    "_id": 2,
    "title": "Smart Refrigerator",
    "price": 999.99,
    "category": "Kitchen",
    "image": "https://picsum.photos/seed/2/300/300"
  },
  {
    "_id": 3,
    "title": "Bluetooth Speaker",
    "price": 79.99,
    "category": "Electronics",
    "image": "https://picsum.photos/seed/3/300/300"
  }
]

@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify({
            "success": True,
            "message": "Products retrieved successfully",
            "data": products
        }), HTTPStatus.OK

@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):
    for product in products:
        print(product)
        if product["_id"] == product_id:
            return jsonify({
                "success": True,
                "message": "Products retrieved successfully",
                "data": product
            }), HTTPStatus.OK
        
    return "Not Found"


# POST
@app.route("/api/products", methods=["POST"])
def create_product():
    print(request.get_json())
    new_product = request.get_json()
    products.append(new_product)
    return jsonify({
                "success": True,
                "message": "Products retrieved successfully",
                "data": new_product
            }), HTTPStatus.CREATED


# --------------- COUPONS ---------------
coupons = [
  {"_id": 1, "code": "WELCOME10", "discount": 10},
  {"_id": 2, "code": "SPOOKY25", "discount": 25},
  {"_id": 3, "code": "VIP50", "discount": 50}
]

# endpoint 1

@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return coupons

# endpoint 2

@app.route("/api/coupons/count", methods=["GET"])
def count_coupons():
    return {"coupon_count": len(coupons)}


# assignment 2


@app.route("/api/coupons", methods=["POST"])
def create_coupon():
    print(request.get_json())
    new_coupon = request.get_json()
    coupons.append(new_coupon)
    return jsonify({
                "success": True,
                "message": "Coupon retrieved successfully",
                "data": new_coupon
            }), HTTPStatus.CREATED


@app.route("/api/coupons/<int:coupon_id>", methods=["GET"])
def get_coupon_by_id(coupon_id):
    for coupon in coupons:
        print(coupon)
        if coupon["_id"] == coupon_id:
            return jsonify({
                "success": True,
                "message": "Coupons retrieved successfully",
                "data": coupon
            }), HTTPStatus.OK
        
    return "Not Found"

if __name__ == "__main__":
    app.run(debug=True)
# When this file is run directly: __name__ == "__main__"
# When this file is imported as a module: __name__ == "server.py"