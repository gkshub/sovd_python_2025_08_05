from flask import Flask
from services.ecu_overview import ecu_overview
from services.fault_memory import fault_memory
from services.software_update import software_update
from services.logging_service import logging_service

app = Flask(__name__)

# Register blueprints
app.register_blueprint(ecu_overview)
app.register_blueprint(fault_memory)
app.register_blueprint(software_update)
app.register_blueprint(logging_service)

@app.route('/')
def index():
    return open('templates/index.html').read()

if __name__ == '__main__':
    app.run(debug=True)
