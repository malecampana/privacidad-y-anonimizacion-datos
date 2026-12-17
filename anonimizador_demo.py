"""Ejemplo demostrativo de enmascaramiento/seudonimización de datos ficticios.

Uso educativo/demostrativo: no reemplaza una evaluación formal de anonimización
frente a ataques de reidentificación en conjuntos de datos reales.
"""

import hashlib


def enmascarar_email(email: str) -> str:
    if "@" not in email:
        return "***"
    usuario, dominio = email.split("@", 1)
    inicial = usuario[0] if usuario else "*"
    return f"{inicial}***@{dominio}"


def seudonimizar_identificador(valor: str, sal_demo: str = "demo-salt-no-usar-en-prod") -> str:
    digest = hashlib.sha256(f"{sal_demo}:{valor}".encode("utf-8")).hexdigest()
    return f"usr_{digest[:12]}"


def procesar_registros_demo(registros: list[dict[str, str]]) -> list[dict[str, str]]:
    salida = []
    for item in registros:
        salida.append(
            {
                "id_seudonimo": seudonimizar_identificador(item.get("dni_ficticio", "")),
                "email_enmascarado": enmascarar_email(item.get("email", "")),
                "pais": item.get("pais", ""),
            }
        )
    return salida


if __name__ == "__main__":
    datos_ficticios = [
        {"dni_ficticio": "30111222", "email": "ana.perez@ejemplo.com", "pais": "AR"},
        {"dni_ficticio": "31222333", "email": "juan.gomez@ejemplo.com", "pais": "AR"},
    ]
    for fila in procesar_registros_demo(datos_ficticios):
        print(fila)
