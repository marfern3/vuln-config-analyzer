import sys
from file_loader import load_file
from llm_analyzer import analyze
from report import generate_report

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <ruta_al_archivo>")
        sys.exit(1)

    ruta_archivo = sys.argv[1]

    instrucciones = load_file("prompts/security_audit.txt")
    contenido = load_file(ruta_archivo)

    print(f"[*] Analizando {ruta_archivo}...")
    resultado = analyze(instrucciones, contenido)

    reporte = generate_report(resultado, ruta_archivo)
    print(reporte)


if __name__ == "__main__":
    main()