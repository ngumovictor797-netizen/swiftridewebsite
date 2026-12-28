from flask import Flask, render_template, Response

app = Flask(__name__)

WHATSAPP = "254768661787"

CARS = [
    {"name": "Toyota Vitz", "category": "Economy", "price": 2500, "image": "vitz.jpg"},
    {"name": "Mazda Demio", "category": "Economy", "price": 2500, "image": "demio.jpg"},
    {"name": "Nissan Note", "category": "Economy", "price": 2800, "image": "note.jpg"},
    {"name": "Toyota Ractis", "category": "Economy", "price": 3000, "image": "ractis.jpg"},
    {"name": "Toyota Axio", "category": "Sedan", "price": 3000, "image": "axio.jpg"},
    {"name": "Toyota Fielder Hybrid", "category": "Sedan", "price": 3500, "image": "fielder.jpg"},
    {"name": "Honda Fit Shuttle", "category": "Sedan", "price": 3500, "image": "fit-shuttle.jpg"},
    {"name": "Toyota Premio", "category": "Sedan", "price": 3500, "image": "premio.jpg"},
    {"name": "Mazda Axela", "category": "Sedan", "price": 3500, "image": "axela.jpg"},
    {"name": "Subaru Impreza", "category": "Sedan", "price": 4000, "image": "impreza.jpg"},
    {"name": "Subaru Legacy", "category": "Sedan", "price": 4500, "image": "legacy.jpg"},
    {"name": "Honda Accord", "category": "Sedan", "price": 4500, "image": "accord.jpg"},
    {"name": "Honda Vezel", "category": "SUV", "price": 4500, "image": "vezel.jpg"},
    {"name": "Toyota Rush", "category": "SUV", "price": 4500, "image": "rush.jpg"},
    {"name": "Mazda CX-3", "category": "SUV", "price": 4500, "image": "cx3.jpg"},
    {"name": "Subaru Forester", "category": "SUV", "price": 5000, "image": "forester.jpg"},
    {"name": "Toyota RAV4", "category": "SUV", "price": 5000, "image": "rav4.jpg"},
    {"name": "Mazda CX-5", "category": "SUV", "price": 5000, "image": "cx5.jpg"},
    {"name": "Toyota Harrier", "category": "Luxury", "price": 6000, "image": "harrier.jpg"},
    {"name": "Toyota Prado", "category": "Luxury", "price": 8000, "image": "prado.jpg"},
    {"name": "Nissan Patrol", "category": "Luxury", "price": 10000, "image": "patrol.jpg"},
    {"name": "Toyota Noah", "category": "Vans", "price": 6000, "image": "noah.jpg"},
    {"name": "Nissan Serena", "category": "Vans", "price": 6000, "image": "serena.jpg"},
    {"name": "Toyota Hiace", "category": "Vans", "price": 8000, "image": "hiace.jpg"},
]

@app.route("/sitemap.xml")
def sitemap():
    urls = ["https://swiftride-ke.onrender.com/"]

    for i in range(len(CARS)):
        urls.append(f"https://swiftride-ke.onrender.com/car/{i}")

    xml = '<?xml version="1.0" encoding="UTF-8"?>'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'

    for url in urls:
        xml += f"<url><loc>{url}</loc></url>"

    xml += "</urlset>"

    return Response(xml, mimetype="application/xml")
@app.route("/")
def home():
    return render_template(
        "index.html",
        cars=CARS,
        whatsapp=WHATSAPP
    )

@app.route("/booking")
def booking():
    return render_template(
        "index.html",
        cars=CARS,
        whatsapp=WHATSAPP
    )

@app.route("/car/<int:car_id>")
def car_details(car_id):
    if car_id < 0 or car_id >= len(CARS):
        return "Car not found", 404

    car = CARS[car_id]

    return render_template(
        "car.html",
        car=car,
        whatsapp=WHATSAPP
    )

if __name__ == "__main__":
    app.run(debug=True)