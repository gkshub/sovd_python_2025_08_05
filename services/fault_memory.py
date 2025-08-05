from flask import Blueprint, jsonify

fault_memory = Blueprint('fault_memory', __name__)

@fault_memory.route('/fault-memory', methods=['GET'])
def get_fault_memory():
    faults = [
        {"ecu_id": "ECU1", "code": "P0300", "description": "Random/Multiple Cylinder Misfire Detected"},
        {"ecu_id": "ECU2", "code": "C1234", "description": "Brake Pressure Sensor Fault"}
    ]
    return jsonify(faults)
