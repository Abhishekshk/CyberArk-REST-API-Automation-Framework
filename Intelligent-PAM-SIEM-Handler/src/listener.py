from flask import Flask, request, jsonify
import logging
from handlers.threat_handler import ThreatResponse

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route('/webhook', methods=['POST'])
def handle_alert():
    """
    Receives alerts from SIEM or PTA via Webhook.
    """
    data = request.json
    alert_id = data.get('alert_id')
    event_type = data.get('event_type')
    
    logging.info(f"Received alert {alert_id}: {event_type}")
    
    if event_type == "Suspected Credential Theft":
        # Trigger automated response
        response = ThreatResponse()
        result = response.rotate_credentials(data.get('account_id'))
        return jsonify({"status": "action_taken", "details": result}), 200
        
    return jsonify({"status": "ignored"}), 200

if __name__ == '__main__':
    app.run(port=5000, debug=True)
