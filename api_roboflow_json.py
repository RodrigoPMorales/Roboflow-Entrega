import cv2, requests

img = cv2.imread("teste.jpg")
_, img_encoded = cv2.imencode(".jpg", img)

res = requests.post(
    "https://serverless.roboflow.com/classificador-celular-computador/2",
    params={"api_key": "2s2wZESxSTGAbff8bQMW"},
    files={"file": img_encoded.tobytes()}
)

print(res.json())