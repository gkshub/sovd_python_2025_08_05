from flask import Blueprint, request, jsonify

logging_service = Blueprint('logging_service', __name__)
logs = []

@logging_service.route('/logs', methods=['GET'])
def get_logs():
    return jsonify(logs)

@logging_service.route('/logs', methods=['POST'])
def add_log():
    data = request.get_json()
    message = data.get('message', '')
    logs.append({"message": message})
    return jsonify({"status": "Log added", "message": message})
