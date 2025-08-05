from flask import Blueprint, jsonify

ecu_overview = Blueprint('ecu_overview', __name__)

@ecu_overview.route('/ecu-overview', methods=['GET'])
def get_ecu_overview():
    ecus = [
        {"id": "ECU1", "name": "Engine Control", "version": "1.2.3"},
        {"id": "ECU2", "name": "Brake System", "version": "2.1.0"},
        {"id": "ECU3", "name": "Infotainment", "version": "3.0.5"}
    ]
    return jsonify(ecus)
