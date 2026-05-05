import cv2, requests, json

API_KEY = "2s2wZESxSTGAbff8bQMW"
MODEL = "classificador-celular-computador/2"

img = cv2.imread("teste.jpg")

# envia pra API
_, img_encoded = cv2.imencode(".jpg", img)
res = requests.post(
    f"https://serverless.roboflow.com/{MODEL}",
    params={"api_key": API_KEY},
    files={"file": img_encoded.tobytes()}
).json()

# DEBUG (opcional, mas recomendado)
print(json.dumps(res, indent=2))

preds = res.get("predictions", [])

# pega a classe principal
if preds:
    valor = preds[0]["class"]
else:
    valor = "nada"

print("Valor:", valor)

# desenha só o texto (já que não tem bounding box)
cv2.putText(img, f"Detectado: {valor}", (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

# mostra e salva
cv2.imshow("Resultado", img)
cv2.imwrite("resultado.jpg", img)
cv2.waitKey(0)
cv2.destroyAllWindows()