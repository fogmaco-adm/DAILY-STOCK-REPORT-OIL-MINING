from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Data stok (Versi yang akan dikirim ke web)
    inventory = [
        {'nama': 'Engine Oil 15W-40', 'awal': 100, 'masuk': 20, 'keluar': 15, 'unit': 'Liter'},
        {'nama': 'Hydraulic Oil ISO 68', 'awal': 200, 'masuk': 0, 'keluar': 50, 'unit': 'Liter'},
        {'nama': 'Gear Oil 80W-90', 'awal': 50, 'masuk': 10, 'keluar': 5, 'unit': 'Liter'},
        {'nama': 'Chassis Grease NLGI 2', 'awal': 30, 'masuk': 5, 'keluar': 2, 'unit': 'Pail'},
    ]
    
    # Hitung stok akhir untuk tiap item
    for item in inventory:
        item['sisa'] = item['awal'] + item['masuk'] - item['keluar']
        
    return render_template('index.html', stok=inventory)

if __name__ == '__main__':
    app.run(debug=True)

