from flask import Flask, jsonify, request
from flask_cors import CORS
import urx
import threading
import time


# Configuración del robot
ROBOT_IP = "127.0.0.1" # Cambia por la IP real del robot
ROBOT_PORT = 30002


app = Flask(__name__)
CORS(app)

robot = None
robot_lock = threading.Lock()
initial_position = None  # Para guardar la posición antes del primer movimiento
robot_alive = False
last_good_packet = 0

def connect_robot():
    global robot
    if robot is None:
        try:
            print("Conectando al robot...")
            robot = urx.Robot(ROBOT_IP, ROBOT_PORT)
            time.sleep(0.5)
            print("Robot conectado")
        except Exception as e:
            print("Error conectando al robot:", e)
            raise e
@app.route("/api/move", methods=["POST"])
def move_robot():
    global robot, initial_position
    try:
        data = request.json or {}
        # Coordenadas por defecto si no se envían
        home = data.get("position", [0.0, -0.5, 0.5, 0.0, 3.14, 0.0])
        acc = data.get("acc", 0.5)
        vel = data.get("vel", 0.2)

        with robot_lock:
            connect_robot()
            if initial_position is None:
                initial_position = robot.getj()
            robot.movej(home, acc=acc, vel=vel)
        return jsonify({"status": "success", "message": "Robot moviéndose", "position": home})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500 




@app.route("/api/robot_data")
def get_full_data():
    global robot, last_good_packet

    try:
        with robot_lock:
            connect_robot()

            raw_data = {}


            if hasattr(robot, 'secmon') and robot.secmon:
                try:
                    raw_data = robot.secmon.get_all_data()
               

                    if is_robot_frozen(raw_data):
                         print("robot frozen")
                         if robot is not None:
                           
                            robot = None
                            connect_robot()
                         return jsonify({
                         "robot_online": False,
                         "error": "Robot congelado (timestamp no cambia)"
                    })

                    # ✅ marcar como válido si llega algo
                    
                        

                except Exception as e:
                    return jsonify({
                        "robot_online": False,
                        "error": "Error leyendo secmon",
                        "detalles": str(e)
                    })
          
            return jsonify({
                "robot_online": True,
                "raw_data": raw_data
            })

    except Exception as e:
        return jsonify({
            "robot_online": False,
            "error": "Robot desconectado o simulador apagado",
            "detalles": str(e)
        })
last_robot_timestamp = None

def is_robot_frozen(raw_data):
    global last_robot_timestamp

    try:
        robot_mode = raw_data.get("RobotModeData", {})
        timestamp = robot_mode.get("timestamp")
  
        if timestamp is None:
            return False  # no podemos evaluar

        if last_robot_timestamp is None:
            last_robot_timestamp = timestamp
            return False
        print("Timestamp actual:", timestamp, last_robot_timestamp)
        if timestamp == last_robot_timestamp:
            return True  # ❌ congelado

        last_robot_timestamp = timestamp
        return False  # ✅ vivo

    except:
        return True
if __name__ == "__main__":
    app.run(debug=True, threaded=True)
