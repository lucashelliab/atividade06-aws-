# cotacao_moeda_brl.py
import requests

API_TEMPLATE = "https://economia.awesomeapi.com.br/json/last/{pair}"  # pair ex: USD-BRL, EUR-BRL

def consultar_cotacao(moeda_origem):
    pair = f"{moeda_origem.upper()}-BRL"
    url = API_TEMPLATE.format(pair=pair)
    try:
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        key = pair.replace("-", "")
        if key in data:
            info = data[key]
            # Campos: high (max), low (min), bid (valor atual), create_date (data/hora)
            return {
                "valor_atual": float(info.get("bid", 0)),
                "maxima": float(info.get("high", 0)),
                "minima": float(info.get("low", 0)),
                "ultima_atualizacao": info.get("create_date", "")
            }
        else:
            return None
    except requests.RequestException:
        return None

if __name__ == "__main__":
    moeda = input("Digite a moeda (ex: USD, EUR, GBP): ").strip()
    resultado = consultar_cotacao(moeda)
    if resultado:
        print(f"Cotação de {moeda.upper()} em BRL:")
        print(f"Valor atual : R$ {resultado['valor_atual']:.4f}")
        print(f"Máxima      : R$ {resultado['maxima']:.4f}")
        print(f"Mínima      : R$ {resultado['minima']:.4f}")
        print(f"Última atualização: {resultado['ultima_atualizacao']}")
    else:
        print("Moeda não encontrada ou falha na requisição.")
