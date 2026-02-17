from flask import Flask, request, jsonify
import json
from datetime import datetime

# Initialize Flask App
app = Flask(__name__)

# Route for the Webhook
@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        # Get JSON data from the request
        data = request.json
        if not data:
            return jsonify({"status": "error", "message": "No JSON payload found"}), 400

        # Log the received alert
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[ALERT RECEIVED at {timestamp}]")
        print(json.dumps(data, indent=4))

        # TODO: Add your Broker API Logic Here (IBKR, Tradovate, etc.)
        # Example: if data['action'] == 'buy': place_order(...)

        return jsonify({"status": "success", "message": "Alert received"}), 200

    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

# Home route to check if server is running
@app.route('/', methods=['GET'])
def home():
    return "TradingWebhook Server is Running!"

if __name__ == '__main__':
    print("Starting Webhook Server on Port 5001...")
    print("Use ngrok or local IP to connect TradingView.")
    # Run server
    app.run(host='0.0.0.0', port=5001)
