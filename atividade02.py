# buscar_usuario_random.py
import requests

API_URL = "https://randomuser.me/api/"

def buscar_usuario():
    try:
        resp = requests.get(API_URL, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        if "results" in data and len(data["results"]) > 0:
            u = data["results"][0]
            nome = f"{u['name']['title']} {u['name']['first']} {u['name']['last']}".strip()
            email = u.get("email", "N/A")
            pais = u.get("location", {}).get("country", "N/A")
            return {"nome": nome, "email": email, "pais": pais}
        else:
            raise RuntimeError("Resposta inesperada da API.")
    except (requests.RequestException, RuntimeError) as e:
        # retorna None em caso de erro
        return None

if __name__ == "__main__":
    resultado = buscar_usuario()
    if resultado:
        print("Nome :", resultado["nome"])
        print("Email:", resultado["email"])
        print("País :", resultado["pais"])
    else:
        print("Falha ao conectar com a API de usuário aleatório.")
