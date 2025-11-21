from flask import Flask, jsonify
import json
import urllib.request

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>API Tipo de Cambio</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 50px auto; padding: 20px; }
            h1 { color: #333; }
            .card { border: 2px solid #4CAF50; border-radius: 8px; padding: 20px; margin: 10px 0; }
            .rate { font-size: 24px; color: #2c5282; font-weight: bold; }
        </style>
    </head>
    <body>
        <h1>💱 Tipo de Cambio</h1>
        <div id="rates">Cargando...</div>
        
        <script>
            fetch('/api/exchange-rates')
                .then(res => res.json())
                .then(data => {
                    if (data.success) {
                        let html = '';
                        for (let currency in data.rates) {
                            html += '<div class="card"><h3>' + currency + '</h3><div class="rate">' + data.rates[currency] + '</div></div>';
                        }
                        document.getElementById('rates').innerHTML = html;
                    } else {
                        document.getElementById('rates').innerHTML = '<p style="color:red;">Error: ' + data.error + '</p>';
                    }
                })
                .catch(err => {
                    document.getElementById('rates').innerHTML = '<p style="color:red;">Error de conexión</p>';
                });
        </script>
    </body>
    </html>
    '''

@app.route('/api/exchange-rates')
def get_exchange_rates():
    try:
        # Usar urllib (viene incluido en Python)
        req = urllib.request.Request(
            'https://api.exchangerate-api.com/v4/latest/USD',
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
        
        rates = {
            'USD': 1.0,
            'EUR': round(1 / data['rates']['EUR'], 4),
            'PEN': round(data['rates']['PEN'], 4)
        }
        
        return jsonify({
            'success': True,
            'rates': rates,
            'timestamp': data.get('time_last_updated')
        })
    except Exception as e:
        print(f"Error en API: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)