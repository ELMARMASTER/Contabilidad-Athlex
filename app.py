"""
ATHLEX S.A — Sistema Contable
Aplicación Flask — Servidor principal
"""

from flask import Flask, render_template, request, jsonify, Response
import csv
import io
from motor_contable import (
    MotorContable,
    CATALOGO,
    normalizar_cuenta,
    fmt_money,
    fmt_money_short,
    parse_money,
)

app = Flask(__name__)
motor = MotorContable()


# ═══════════════════════════════════════════════════════════════
# Template Filters (Jinja2)
# ═══════════════════════════════════════════════════════════════
@app.template_filter("money")
def money_filter(value):
    """Jinja2 filter: {{ value|money }}"""
    return fmt_money(value)


@app.template_filter("money_short")
def money_short_filter(value):
    return fmt_money_short(value)


@app.template_filter("fecha_es")
def fecha_es_filter(value):
    """'2026-01-23' → '23 ene 2026'"""
    from datetime import datetime
    try:
        d = datetime.strptime(value, "%Y-%m-%d")
        meses = [
            "ene", "feb", "mar", "abr", "may", "jun",
            "jul", "ago", "sep", "oct", "nov", "dic",
        ]
        return f"{d.day:02d} {meses[d.month-1]} {d.year}"
    except Exception:
        return value


# ═══════════════════════════════════════════════════════════════
# Rutas principales
# ═══════════════════════════════════════════════════════════════
@app.route("/")
def index():
    """Página principal — renderiza toda la aplicación."""
    data = motor.recalcular()
    cuentas_agrupadas = {}
    for acct, info in CATALOGO.items():
        tipo = info["tipo"]
        if tipo not in cuentas_agrupadas:
            cuentas_agrupadas[tipo] = []
        cuentas_agrupadas[tipo].append(acct)
    data["cuentas_agrupadas"] = cuentas_agrupadas
    return render_template("index.html", **data)


# ═══════════════════════════════════════════════════════════════
# API Endpoints (AJAX)
# ═══════════════════════════════════════════════════════════════
@app.route("/api/asiento", methods=["POST"])
def agregar_asiento():
    """Agrega un asiento compuesto al diario."""
    body = request.get_json()
    if not body or "lineas" not in body or "fecha" not in body:
        return jsonify({"error": "Datos incompletos"}), 400

    fecha = body["fecha"]
    lineas = body["lineas"]

    if not lineas:
        return jsonify({"error": "El asiento debe tener al menos una línea"}), 400

    total_d = sum(l.get("debe", 0) for l in lineas)
    total_h = sum(l.get("haber", 0) for l in lineas)

    if abs(total_d - total_h) > 0.01:
        return jsonify({"error": "El asiento no está balanceado"}), 400

    entries = []
    for l in lineas:
        entries.append({
            "fecha": fecha,
            "cuenta": l["cuenta"],
            "parcial": "",
            "debe": fmt_money(l["debe"]) if l.get("debe", 0) > 0 else "",
            "haber": fmt_money(l["haber"]) if l.get("haber", 0) > 0 else "",
        })

    motor.agregar_asiento(entries)
    return jsonify({"ok": True, "msg": f"Asiento con {len(entries)} líneas registrado"})


@app.route("/api/eliminar/<int:idx>", methods=["DELETE"])
def eliminar_linea(idx):
    """Elimina una línea del diario por índice."""
    if motor.eliminar_linea(idx):
        return jsonify({"ok": True, "msg": "Línea eliminada"})
    return jsonify({"error": "Índice inválido"}), 400


@app.route("/api/data")
def get_data():
    """Devuelve todos los datos recalculados (JSON)."""
    data = motor.recalcular()
    # Serializar para JSON
    result = {
        "diario": data["diario"],
        "totales": data["totales"],
        "fechas": data["fechas"],
        "dashboard": {
            "total_activo": data["dashboard"]["total_activo"],
            "total_pasivo": data["dashboard"]["total_pasivo"],
            "capital_social": data["dashboard"]["capital_social"],
            "capital_contable": data["dashboard"]["capital_contable"],
            "ventas_netas": data["dashboard"]["ventas_netas"],
            "utilidad_op": data["dashboard"]["utilidad_op"],
            "margen": data["dashboard"]["margen"],
            "costo_ventas": data["dashboard"]["costo_ventas"],
            "utilidad_bruta": data["dashboard"]["utilidad_bruta"],
            "total_gastos_op": data["dashboard"]["total_gastos_op"],
            "pasivo_pct": data["dashboard"]["pasivo_pct"],
            "capital_pct": data["dashboard"]["capital_pct"],
        },
        "resultados": data["resultados"],
        "balance": {
            k: v for k, v in data["balance"].items()
        },
        "balanza": [],
    }

    # Balanza
    for acct in data["cuentas_ordenadas"]:
        d = data["ledger"][acct]
        info = CATALOGO.get(acct, {})
        result["balanza"].append({
            "cuenta": acct,
            "tipo": info.get("tipo", "Otro"),
            "total_debe": d["total_debe"],
            "total_haber": d["total_haber"],
            "saldo_d": d["saldo_d"],
            "saldo_a": d["saldo_a"],
        })

    # Mayor
    result["mayor"] = []
    for acct in data["cuentas_ordenadas"]:
        d = data["ledger"][acct]
        result["mayor"].append({
            "nombre": acct,
            "debe_entries": d["debe_entries"],
            "haber_entries": d["haber_entries"],
            "total_debe": d["total_debe"],
            "total_haber": d["total_haber"],
            "saldo_d": d["saldo_d"],
            "saldo_a": d["saldo_a"],
        })

    return jsonify(result)


@app.route("/api/exportar_csv")
def exportar_csv():
    """Exporta el libro diario como CSV."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Fecha", "Cuenta", "Parcial", "Debe", "Haber"])
    for entry in motor.diario:
        writer.writerow([
            entry["fecha"],
            entry["cuenta"],
            entry.get("parcial", ""),
            entry.get("debe", ""),
            entry.get("haber", ""),
        ])
    csv_content = output.getvalue()
    return Response(
        "\ufeff" + csv_content,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=ATHLEX_LibroDiario.csv"},
    )


# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("\n  ============================================")
    print("   ATHLEX S.A - Sistema Contable v2.0 (Python)")
    print("   -> http://127.0.0.1:5000")
    print("  ============================================\n")
    app.run(debug=True, port=5000)
