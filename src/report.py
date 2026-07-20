import json


def generate_report(json_string: str, archivo_analizado: str) -> str:
    try:
        hallazgos = json.loads(json_string)
    except json.JSONDecodeError:
        return f"# Error\n\nEl modelo no devolvió un JSON válido:\n\n```\n{json_string}\n```"

    lineas = [f"# Security report: {archivo_analizado}\n"]

    if not hallazgos:
        lineas.append("No se detectaron vulnerabilidades conocidas.")
        return "\n".join(lineas)

    emoji_severidad = {"high": "🔴", "medium": "🟠", "low": "🟡"}

    for h in hallazgos:
        severidad = h.get("severity", "unknown")
        icono = emoji_severidad.get(severidad, "⚪")
        lineas.append(f"## {icono} [{severidad.upper()}] {h.get('issue', 'Sin descripción')}")
        lineas.append(f"- **Line:** `{h.get('line', 'N/A')}`")
        lineas.append(f"- **Recommendation:** {h.get('recommendation', 'N/A')}\n")

    return "\n".join(lineas)