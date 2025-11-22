# consulta_cep.py
import requests

def consultar_cep(cep):
    cep_limpo = ''.join(c for c in cep if c.isdigit())
    if len(cep_limpo) != 8:
        raise ValueError("CEP deve conter 8 dígitos.")

    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"

    try:
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        if data.get("erro"):
            return None
        # Retorna apenas os campos solicitados
        return {
            "logradouro": data.get("logradouro", ""),
            "bairro": data.get("bairro", ""),
            "cidade": data.get("localidade", ""),
            "estado": data.get("uf", "")
        }
    except requests.RequestException:
        return None

if __name__ == "__main__":
    cep = input("Digite o CEP (ex: 01001-000 ou 01001000): ")
    try:
        info = consultar_cep(cep)
        if info:
            print("Logradouro:", info["logradouro"])
            print("Bairro    :", info["bairro"])
            print("Cidade    :", info["cidade"])
            print("Estado    :", info["estado"])
        else:
            print("CEP não encontrado ou falha na requisição.")
    except ValueError as ve:
        print("Erro:", ve)
