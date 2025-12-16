from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Carrega o modelo preditivo
# O modelo.joblib foi gerado na fase anterior
try:
    model = joblib.load('modelo.joblib')
except FileNotFoundError:
    print("Erro: Arquivo 'modelo.joblib' não encontrado. Certifique-se de que o script train_model.py foi executado.")
    model = None

@app.route("/", methods=["GET", "POST"])
def index():
    previsao = None
    
    if request.method == "POST" and model is not None:
        try:
            # Captura os dados do formulário
            square_footage = float(request.form.get("square_footage"))
            num_bedrooms = int(request.form.get("num_bedrooms"))
            num_bathrooms = int(request.form.get("num_bathrooms"))
            year_built = int(request.form.get("year_built"))
            lot_size = float(request.form.get("lot_size"))
            garage_size = int(request.form.get("garage_size"))
            neighborhood_quality = int(request.form.get("neighborhood_quality"))

            # Cria o array de features na ordem correta
            features = np.array([[
                square_footage,
                num_bedrooms,
                num_bathrooms,
                year_built,
                lot_size,
                garage_size,
                neighborhood_quality
            ]])

            # Realiza a predição
            previsao_valor = model.predict(features)[0]
            previsao = f"R$ {previsao_valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        except Exception as e:
            previsao = f"Erro na predição: {e}"

    return render_template("index.html", previsao=previsao)

if __name__ == "__main__":
    # O Flask é executado em modo de desenvolvimento na porta 5000
    app.run(debug=True, host='0.0.0.0', port=5000)
