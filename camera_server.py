from flask import Flask, jsonify
import cv2
import base64

app = Flask(__name__)

URL = "rtsp://192.168.10.120:554/user=admin_password=tlJwpbo6_channel=0_stream=0&onvif=0.sdp?real_stream"

@app.route("/snapshot")
def snapshot():
    cap = cv2.VideoCapture(URL, cv2.CAP_FFMPEG)
    success, frame = cap.read()
    cap.release()

    if not success:
        print("Erro ao capturar frame da câmera")
        return jsonify({"error": "Erro ao capturar imagem"}), 500

    # Reduz resolução (pra performance)
    frame = cv2.resize(frame, (640, 360))

    # Codifica o frame como JPEG e converte pra base64
    ret, buffer = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 75])
    if not ret:
        return jsonify({"error": "Erro ao codificar imagem"}), 500

    img_base64 = base64.b64encode(buffer).decode("utf-8")

    # Retorna um JSON com a imagem base64
    return jsonify({"image": f"data:image/jpeg;base64,{img_base64}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
