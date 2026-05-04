// Dinamismo para el contador de piezas

	
	const API_URL = "http://127.0.0.1:5000/api";

async function updateSCADA() {
    try {
        const response = await fetch(`${API_URL}/robot_data`);
        const data = await response.json();

        if (data.robot_online) {
		
            // Actualizar ángulos (J1 y J2)
            document.getElementById('r1-j1').innerText = data.raw_data.CartesianInfo.Rx.toFixed(2) + "°";
            document.getElementById('r1-j2').innerText = data.raw_data.CartesianInfo.Ry.toFixed(2) + "°";

            // Actualizar Coordenadas TCP
            document.getElementById('r1-x').innerText = data.raw_data.CartesianInfo.X.toFixed(2);
            document.getElementById('r1-y').innerText = data.raw_data.CartesianInfo.Y.toFixed(2);

            // Actualizar Voltaje en la barra de sensores
          //  document.getElementById('val-voltaje').innerText = data.raw_data.MasterBoardData.robotVoltage48V.toFixed(2);

            // Actualizar estado visual
            const status = document.getElementById('r1-status');
		
			if(data.raw_data.RobotModeData.isPowerOnRobot)
			{
				status.innerText = "● POWER-ON";
                status.className = "";
				if (data.raw_data.RobotModeData.isProgramRunning) {
					status.innerText = "● PROGRAM RUNNING";
					status.className = ""; 
					 status.style.color = "green";
            } else {
                status.innerText = "● PROGRAM STOPPED";
                status.style.color = "orange";
                if(data.raw_data.RobotModeData.isSecurityStopped) {
                    status.innerText = "● PROGRAM SECURITY STOPPED";
                    status.className = "status-error";
                }

            }
			}
			else
			{
				status.innerText = "● POWER-OFF";
                status.className = "status-error"; // Quitar clases de error

			}
			
            
        }
		else
		{
			 document.getElementById('r1-status').innerText = "● OFFLINE";
              document.getElementById('r1-status').classList.add('status-error');
		}
			
    } catch (error) {
        console.error("Error conectando con el servidor Flask");
		alert(error);
        document.getElementById('r1-status').innerText = "● OFFLINE";
        document.getElementById('r1-status').classList.add('status-error');
    }
}

// Configurar botones
document.getElementById('btn-stop-1').addEventListener('click', () => {
    fetch(`${API_URL}/stop`, { method: 'POST' });
});

document.getElementById('btn-home-1').addEventListener('click', () => {
    fetch(`${API_URL}/move_back`, { method: 'POST' });
});

// Ciclo de actualización cada 500ms
setInterval(updateSCADA, 1000);