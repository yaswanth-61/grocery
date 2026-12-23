
from flask import Flask, jsonify
import os

app = Flask(__name__)

products = [
    {"id": 1, "name": "rice", "price": 60},
    {"id": 2, "name": "milk", "price": 30},
    {"id": 3, "name": "sugar", "price": 45},
    {"id": 4, "name": "tomatoes", "price": 40},
    {"id": 5, "name": "potatoes", "price": 60},
]

cart = []
orders = []


@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Online Grocery Delivery</title>
    </head>
    <body>
        <h1>ONLINE GROCERY DELIVERY</h1>
        <h2>WELCOME TO GROCERY STORE</h2>
        <p>Python Flask Cloud Application</p>

        <a href="/products">View Products</a><br><br>
        <a href="/cart">View Cart</a><br><br>
        <a href="/orders">Place Orders</a>
    </body>
    </html>
    """


@app.route("/products", methods=["GET"])
def view_products():
    return jsonify(products)


@app.route("/cart", methods=["GET"])
def view_cart():
    total = sum(item["price"] for item in cart)

    return jsonify({
        "cart": cart,
        "total": total
    })


@app.route("/add/<int:product_id>", methods=["GET"])
def add_to_cart(product_id):

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    cart.append(product)

    return jsonify({
        "message": product["name"] + " added to cart",
        "cart": cart
    })


@app.route("/orders", methods=["GET"])
def place_order():

    if not cart:
        return jsonify({"message": "Cart is empty"})

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "items": cart.copy(),
        "total": total,
        "status": "Order confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order)


@app.route("/all-orders", methods=["GET"])
def view_orders():
    return jsonify(orders)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
