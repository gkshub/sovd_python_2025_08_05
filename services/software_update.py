from flask import Blueprint, request, jsonify

software_update = Blueprint('software_update', __name__)

@software_update.route('/software-update', methods=['POST'])
def trigger_update():
    data = request.get_json()
    ecu_id = data.get('ecu_id', 'Unknown')
    return jsonify({"status": "Update triggered", "ecu_id": ecu_id})
