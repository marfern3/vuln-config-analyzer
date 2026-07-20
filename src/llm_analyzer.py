import requests

def analyze(instrucciones: str, contenido_del_archivo: str) -> str:
    prompt_completo = instrucciones + "\n\nFile content to analyze:\n" + contenido_del_archivo
    
    url = "http://localhost:11434/api/generate"
    body = {
        "model": "llama3",
        "prompt": prompt_completo,
        "stream": False
    }
    response = requests.post(url, json=body)
    data = response.json()
    return data["response"]


if __name__ == "__main__":
    from file_loader import load_file 

    instrucciones = load_file("prompts/security_audit.txt")
    contenido_del_archivo = load_file("samples/ejemplo.conf")

    resultado = analyze(instrucciones, contenido_del_archivo)
    print(resultado)