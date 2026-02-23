from flask import Flask, request
import requests
import os
import logging

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

TERMUX_IP = os.getenv('TERMUX_IP', 'http://SEU_IP_AQUI:5000')

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    logging.info(f"Webhook recebido: {data}")
    
    payment_id = data['data']['id'] if 'data' in data else None
    
    if payment_id:
        try:
            response = requests.post(
                f"{TERMUX_IP}/notify",
                json={'payment_id': payment_id},
                timeout=5
            )
            logging.info(f"Repassado pro Termux: {response.status_code}")
        except Exception as e:
            logging.error(f"Erro ao repassar: {e}")
    
    return 'OK', 200

@app.route('/health', methods=['GET'])
def health():
    return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
