def load_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        return content
    except FileNotFoundError:
        print(f"[!]Archivo no encontrado: {path}")
        raise
    except Exception as e:
        print(f"[!] Error inesperado leyendo el archivo: {e}")
        raise


if __name__ == "__main__":
    contenido = load_file("samples/ejemplo.conf")
    print(contenido)