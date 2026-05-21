from flask import Flask, render_template, request

app = Flask(__name__)

# PRODUCT DATA

salads = [

    {
        "id": 1,
        "name": "Chicken Power Bowl",
        "price": 299,
        "image": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c"
    },

    {
        "id": 2,
        "name": "Paneer Protein Salad",
        "price": 249,
        "image": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd"
    },

    {
        "id": 3,
        "name": "Egg Veggie Mix",
        "price": 199,
        "image": "https://images.unsplash.com/photo-1490645935967-10de6ba17061"
    }

]

# HOME PAGE

@app.route('/')
def home():
    return render_template('index.html')


# PRODUCTS PAGE

@app.route('/products')
def products():
    return render_template(
        'products.html',
        salads=salads
    )


# CHECKOUT PAGE

@app.route('/checkout/<int:id>')
def checkout(id):

    selected = None

    for salad in salads:

        if salad['id'] == id:
            selected = salad
            break

    return render_template(
        'checkout.html',
        salad=selected
    )


# PAYMENT PAGE

@app.route('/payment', methods=['POST'])
def payment():

    name = request.form.get('name')

    address = request.form.get('address')

    salad_name = request.form.get('salad_name')

    price = request.form.get('price')

    return render_template(
        'payment.html',

        name=name,

        address=address,

        salad_name=salad_name,

        price=price
    )


# SUCCESS PAGE

@app.route('/success')
def success():
    return render_template('success.html')


# RUN WEBSITE

if __name__ == '__main__':
    app.run(debug=True)