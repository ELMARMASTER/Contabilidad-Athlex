"""
ATHLEX S.A — Motor Contable
Toda la lógica de contabilidad: catálogo de cuentas, libro mayor,
balanza de comprobación, estado de resultados y balance general.
"""


# ═══════════════════════════════════════════════════════════════
# CATÁLOGO DE CUENTAS
# tipo: Activo, Pasivo, Capital, Ingreso, Contra-Ingreso, Costo,
#       Contra-Costo, Gasto, Contra-Activo
# nat:  D=deudora, A=acreedora
# clasif: clasificación para Balance General
# ═══════════════════════════════════════════════════════════════
CATALOGO = {
    "Caja":                            {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "Bancos":                          {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "Clientes":                        {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "Inventarios":                     {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "Papelería y útiles":              {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "IVA Acreditable":                 {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "IVA por Acreditar":               {"tipo": "Activo",          "nat": "D", "clasif": "circulante"},
    "Terrenos":                        {"tipo": "Activo",          "nat": "D", "clasif": "no_circulante"},
    "Edificios":                       {"tipo": "Activo",          "nat": "D", "clasif": "no_circulante"},
    "Mobiliario y Equipo":             {"tipo": "Activo",          "nat": "D", "clasif": "no_circulante"},
    "Equipo de Cómputo":               {"tipo": "Activo",          "nat": "D", "clasif": "no_circulante"},
    "Equipo de Transporte":            {"tipo": "Activo",          "nat": "D", "clasif": "no_circulante"},
    "Gastos de Constitución":          {"tipo": "Activo",          "nat": "D", "clasif": "diferido"},
    "Gastos de Instalación":           {"tipo": "Activo",          "nat": "D", "clasif": "diferido"},
    "Rentas pagadas por anticipado":   {"tipo": "Activo",          "nat": "D", "clasif": "diferido"},
    "Proveedores":                     {"tipo": "Pasivo",          "nat": "A", "clasif": "corto_plazo"},
    "Acreedores Diversos":             {"tipo": "Pasivo",          "nat": "A", "clasif": "corto_plazo"},
    "Anticipo de Clientes":            {"tipo": "Pasivo",          "nat": "A", "clasif": "corto_plazo"},
    "IVA Trasladado":                  {"tipo": "Pasivo",          "nat": "A", "clasif": "corto_plazo"},
    "IVA por Trasladar":               {"tipo": "Pasivo",          "nat": "A", "clasif": "corto_plazo"},
    "Capital Social":                  {"tipo": "Capital",         "nat": "A", "clasif": "capital"},
    "Ventas":                          {"tipo": "Ingreso",         "nat": "A", "clasif": "ingreso"},
    "Dev. sobre Ventas":               {"tipo": "Contra-Ingreso",  "nat": "D", "clasif": "contra_ingreso"},
    "Desc. sobre Ventas":              {"tipo": "Contra-Ingreso",  "nat": "D", "clasif": "contra_ingreso"},
    "Compras":                         {"tipo": "Costo",           "nat": "D", "clasif": "costo"},
    "Gastos de Compra":                {"tipo": "Costo",           "nat": "D", "clasif": "costo"},
    "Desc. sobre Compras":             {"tipo": "Contra-Costo",    "nat": "A", "clasif": "contra_costo"},
    "Dev. sobre Compras":              {"tipo": "Contra-Costo",    "nat": "A", "clasif": "contra_costo"},
    "Gastos de Venta":                 {"tipo": "Gasto",           "nat": "D", "clasif": "gasto_venta"},
    "Gastos de Administración":        {"tipo": "Gasto",           "nat": "D", "clasif": "gasto_admin"},
    "Dep. Acum. Edificios":            {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_no_circulante", "contra": "Edificios"},
    "Dep. Acum. Mobiliario":           {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_no_circulante", "contra": "Mobiliario y Equipo"},
    "Dep. Acum. Eq. Cómputo":          {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_no_circulante", "contra": "Equipo de Cómputo"},
    "Dep. Acum. Eq. Transporte":       {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_no_circulante", "contra": "Equipo de Transporte"},
    "Amort. Acum. Gtos. Instalación":  {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_diferido", "contra": "Gastos de Instalación"},
    "Amort. Acum. Gtos. Constitución": {"tipo": "Contra-Activo",   "nat": "A", "clasif": "dep_diferido", "contra": "Gastos de Constitución"},
}

# Mapeo de abreviaturas/variantes → nombre canónico
_ALIAS_MAP = {
    "Equipo de cómputo":          "Equipo de Cómputo",
    "Equipo de transporte":       "Equipo de Transporte",
    "Mobiliario y equipo":        "Mobiliario y Equipo",
    "Capital social":             "Capital Social",
    "IVA acreditable":            "IVA Acreditable",
    "IVA Por acreditar":          "IVA por Acreditar",
    "IVA X Acreditar":            "IVA por Acreditar",
    "IVA por acreditar":          "IVA por Acreditar",
    "Acreedores":                 "Acreedores Diversos",
    "Anticipo Clientes":          "Anticipo de Clientes",
    "Anticipo de clientes":       "Anticipo de Clientes",
    "IVA trasladado":             "IVA Trasladado",
    "IVA X trasladar":            "IVA por Trasladar",
    "IVA X Trasladar":            "IVA por Trasladar",
    "IVA por trasladar":          "IVA por Trasladar",
    "Gastos de ventas":           "Gastos de Venta",
    "Gastos de venta":            "Gastos de Venta",
    "Rentas pag. por ant.":       "Rentas pagadas por anticipado",
    "Rentas pagadas por ant.":    "Rentas pagadas por anticipado",
    "Gastos de Admon.":           "Gastos de Administración",
    "Gastos de admon.":           "Gastos de Administración",
    "Gastos de instalación":      "Gastos de Instalación",
    "Dep. Acum de Mob.":          "Dep. Acum. Mobiliario",
    "Dep. Acum Mob.":             "Dep. Acum. Mobiliario",
    "Dep. Acum. Mob.":            "Dep. Acum. Mobiliario",
    "Dep. Acum de Eq. T":         "Dep. Acum. Eq. Transporte",
    "Dep. Acum Eq. T":            "Dep. Acum. Eq. Transporte",
    "Dep. Acum Eq. Cómp.":        "Dep. Acum. Eq. Cómputo",
    "Dep. Acum. Eq. Cómp.":       "Dep. Acum. Eq. Cómputo",
    "Dep. Acum Edificios":        "Dep. Acum. Edificios",
    "Amort. Acum Gtos Ins.":      "Amort. Acum. Gtos. Instalación",
    "Amort. Acum. Gtos Ins.":     "Amort. Acum. Gtos. Instalación",
    "Amort. Acum. Gtos. Ins.":    "Amort. Acum. Gtos. Instalación",
    "Dev. s/vtas":                "Dev. sobre Ventas",
    "Dev. s/Vtas":                "Dev. sobre Ventas",
    "Desc/vtas":                  "Desc. sobre Ventas",
    "Desc/Vtas":                  "Desc. sobre Ventas",
    "Desc/compras":               "Desc. sobre Compras",
    "Desc/Compras":               "Desc. sobre Compras",
}


def normalizar_cuenta(nombre: str) -> str | None:
    """Devuelve el nombre canónico de la cuenta, o None si es detalle parcial."""
    n = nombre.strip()
    if n in _ALIAS_MAP:
        return _ALIAS_MAP[n]
    if n in CATALOGO:
        return n
    # Búsqueda case-insensitive
    for key in CATALOGO:
        if key.lower() == n.lower():
            return key
    # Detalles parciales que no son cuentas
    if n.lower() in ("sueldo", "internet"):
        return None
    return n  # cuenta nueva / no encontrada


def parse_money(s: str) -> float:
    """Convierte '$1,234.56' → 1234.56"""
    if not s:
        return 0.0
    return float(s.replace("$", "").replace(",", "")) if s else 0.0


def fmt_money(n: float) -> str:
    """1234.56 → '$1,234.56'"""
    return f"${abs(n):,.2f}"


def fmt_money_short(n: float) -> str:
    """Versión abreviada: $1.2M, $350K, etc."""
    a = abs(n)
    if a >= 1_000_000:
        return f"${a/1_000_000:.1f}M"
    if a >= 1_000:
        return f"${a/1_000:.0f}K"
    return fmt_money(n)


# ═══════════════════════════════════════════════════════════════
# ASIENTOS INICIALES (Libro Diario)
# ═══════════════════════════════════════════════════════════════
ASIENTOS_INICIALES = [
    # Asiento 1 – Apertura
    {"fecha": "2026-01-23", "cuenta": "Caja",                          "parcial": "", "debe": "$50,000.00",     "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Bancos",                        "parcial": "", "debe": "$750,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Inventarios",                   "parcial": "", "debe": "$3,000,000.00",  "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Papelería y útiles",            "parcial": "", "debe": "$5,000.00",      "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Gastos de Constitución",        "parcial": "", "debe": "$100,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Gastos de Instalación",         "parcial": "", "debe": "$300,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Rentas pagadas por anticipado", "parcial": "", "debe": "$20,000.00",     "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Terrenos",                      "parcial": "", "debe": "$3,000,000.00",  "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Edificios",                     "parcial": "", "debe": "$5,000,000.00",  "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Mobiliario y Equipo",           "parcial": "", "debe": "$500,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Equipo de Cómputo",             "parcial": "", "debe": "$800,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Equipo de Transporte",          "parcial": "", "debe": "$3,000,000.00",  "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Capital Social",                "parcial": "", "debe": "",               "haber": "$16,525,000.00"},
    # Asiento 2
    {"fecha": "2026-01-23", "cuenta": "Equipo de Cómputo",             "parcial": "", "debe": "$250,000.00",    "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "IVA Acreditable",               "parcial": "", "debe": "$40,000.00",     "haber": ""},
    {"fecha": "2026-01-23", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$290,000.00"},
    # Asiento 3
    {"fecha": "2026-01-30", "cuenta": "Inventarios",                   "parcial": "", "debe": "$500,000.00",    "haber": ""},
    {"fecha": "2026-01-30", "cuenta": "IVA por Acreditar",             "parcial": "", "debe": "$80,000.00",     "haber": ""},
    {"fecha": "2026-01-30", "cuenta": "Acreedores Diversos",           "parcial": "", "debe": "",               "haber": "$580,000.00"},
    # Asiento 4 — Compra Eq. Cómputo (30% contado, 70% crédito)
    {"fecha": "2026-02-03", "cuenta": "Equipo de Cómputo",             "parcial": "", "debe": "$400,000.00",    "haber": ""},
    {"fecha": "2026-02-03", "cuenta": "IVA Acreditable",               "parcial": "", "debe": "$19,200.00",     "haber": ""},
    {"fecha": "2026-02-03", "cuenta": "IVA por Acreditar",             "parcial": "", "debe": "$44,800.00",     "haber": ""},
    {"fecha": "2026-02-03", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$139,200.00"},
    {"fecha": "2026-02-03", "cuenta": "Acreedores Diversos",           "parcial": "", "debe": "",               "haber": "$324,800.00"},
    # Asiento 5
    {"fecha": "2026-02-06", "cuenta": "Bancos",                        "parcial": "", "debe": "$371,200.00",    "haber": ""},
    {"fecha": "2026-02-06", "cuenta": "Anticipo de Clientes",          "parcial": "", "debe": "",               "haber": "$320,000.00"},
    {"fecha": "2026-02-06", "cuenta": "IVA Trasladado",                "parcial": "", "debe": "",               "haber": "$51,200.00"},
    # Asiento 6
    {"fecha": "2026-02-27", "cuenta": "Gastos de Venta",               "parcial": "", "debe": "$10,000.00",     "haber": ""},
    {"fecha": "2026-02-27", "cuenta": "Rentas pagadas por anticipado", "parcial": "", "debe": "",               "haber": "$10,000.00"},
    {"fecha": "2026-02-27", "cuenta": "Gastos de Administración",      "parcial": "", "debe": "$2,000.00",      "haber": ""},
    {"fecha": "2026-02-27", "cuenta": "Papelería y útiles",            "parcial": "", "debe": "",               "haber": "$2,000.00"},
    # Asiento 7
    {"fecha": "2026-03-04", "cuenta": "Clientes",                      "parcial": "", "debe": "$556,800.00",    "haber": ""},
    {"fecha": "2026-03-04", "cuenta": "Anticipo de Clientes",          "parcial": "", "debe": "$320,000.00",    "haber": ""},
    {"fecha": "2026-03-04", "cuenta": "IVA Trasladado",                "parcial": "", "debe": "$51,200.00",     "haber": ""},
    {"fecha": "2026-03-04", "cuenta": "Ventas",                        "parcial": "", "debe": "",               "haber": "$800,000.00"},
    {"fecha": "2026-03-04", "cuenta": "IVA por Trasladar",             "parcial": "", "debe": "",               "haber": "$128,000.00"},
    # Asiento 8 – Depreciaciones
    {"fecha": "2026-03-06", "cuenta": "Gastos de Administración",      "parcial": "", "debe": "$68,966.00",     "haber": ""},
    {"fecha": "2026-03-06", "cuenta": "Gastos de Venta",               "parcial": "", "debe": "$58,333.00",     "haber": ""},
    {"fecha": "2026-03-06", "cuenta": "Dep. Acum. Edificios",          "parcial": "", "debe": "",               "haber": "$20,833.00"},
    {"fecha": "2026-03-06", "cuenta": "Dep. Acum. Mobiliario",         "parcial": "", "debe": "",               "haber": "$4,166.00"},
    {"fecha": "2026-03-06", "cuenta": "Dep. Acum. Eq. Transporte",     "parcial": "", "debe": "",               "haber": "$62,300.00"},
    {"fecha": "2026-03-06", "cuenta": "Amort. Acum. Gtos. Instalación","parcial": "", "debe": "",               "haber": "$2,500.00"},
    {"fecha": "2026-03-06", "cuenta": "Dep. Acum. Eq. Cómputo",        "parcial": "", "debe": "",               "haber": "$37,500.00"},
    # Asiento 9
    {"fecha": "2026-03-13", "cuenta": "Compras",                       "parcial": "", "debe": "$100,000.00",    "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "IVA Acreditable",               "parcial": "", "debe": "$16,000.00",     "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$116,000.00"},
    # Asiento 10
    {"fecha": "2026-03-13", "cuenta": "Compras",                       "parcial": "", "debe": "$10,000.00",     "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "IVA por Acreditar",             "parcial": "", "debe": "$1,600.00",      "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Proveedores",                   "parcial": "", "debe": "",               "haber": "$11,600.00"},
    # Asiento 11
    {"fecha": "2026-03-13", "cuenta": "Clientes",                      "parcial": "", "debe": "$115,000.00",    "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Ventas",                        "parcial": "", "debe": "",               "haber": "$99,137.94"},
    {"fecha": "2026-03-13", "cuenta": "IVA por Trasladar",             "parcial": "", "debe": "",               "haber": "$15,862.06"},
    # Asiento 12
    {"fecha": "2026-03-13", "cuenta": "Gastos de Compra",              "parcial": "", "debe": "$15,000.00",     "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "IVA Acreditable",               "parcial": "", "debe": "$2,400.00",      "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$10,000.00"},
    {"fecha": "2026-03-13", "cuenta": "Proveedores",                   "parcial": "", "debe": "",               "haber": "$7,400.00"},
    # Asiento 13
    {"fecha": "2026-03-13", "cuenta": "Dev. sobre Ventas",             "parcial": "", "debe": "$1,293.10",      "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "IVA por Trasladar",             "parcial": "", "debe": "$206.90",        "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$1,500.00"},
    # Asiento 14
    {"fecha": "2026-03-13", "cuenta": "Desc. sobre Ventas",            "parcial": "", "debe": "$1,000.00",      "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "IVA Trasladado",                "parcial": "", "debe": "$160.00",        "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$1,160.00"},
    # Asiento 15
    {"fecha": "2026-03-13", "cuenta": "Gastos de Venta",               "parcial": "", "debe": "$10,000.00",     "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "",               "haber": "$10,000.00"},
    # Asiento 16
    {"fecha": "2026-03-13", "cuenta": "Bancos",                        "parcial": "", "debe": "$2,000.00",      "haber": ""},
    {"fecha": "2026-03-13", "cuenta": "Desc. sobre Compras",           "parcial": "", "debe": "",               "haber": "$1,724.14"},
    {"fecha": "2026-03-13", "cuenta": "IVA Acreditable",               "parcial": "", "debe": "",               "haber": "$275.86"},
]


# ═══════════════════════════════════════════════════════════════
# MOTOR CONTABLE
# ═══════════════════════════════════════════════════════════════

class MotorContable:
    """Motor central del sistema contable. Mantiene el diario y recalcula todo."""

    INV_INICIAL = 3_500_000.00
    INV_FINAL = 3_200_000.00

    def __init__(self):
        self.diario: list[dict] = list(ASIENTOS_INICIALES)

    # ── Gestión del Diario ──────────────────────────────────
    def agregar_asiento(self, lineas: list[dict]) -> None:
        """Agrega un asiento compuesto (lista de líneas)."""
        self.diario.extend(lineas)

    def eliminar_linea(self, idx: int) -> bool:
        """Elimina una línea por índice."""
        if 0 <= idx < len(self.diario):
            self.diario.pop(idx)
            return True
        return False

    def get_fechas_unicas(self) -> list[str]:
        """Devuelve lista de fechas únicas, ordenadas."""
        return sorted(set(e["fecha"] for e in self.diario))

    # ── Libro Mayor ─────────────────────────────────────────
    def calcular_mayor(self) -> dict:
        """
        Calcula el libro mayor desde el diario.
        Retorna dict: { cuenta: { debe_entries, haber_entries,
                                   total_debe, total_haber,
                                   saldo_d, saldo_a } }
        """
        ledger = {}
        for idx, entry in enumerate(self.diario):
            acct = normalizar_cuenta(entry["cuenta"])
            if acct is None:
                continue

            if acct not in ledger:
                ledger[acct] = {
                    "debe_entries": [],
                    "haber_entries": [],
                    "total_debe": 0.0,
                    "total_haber": 0.0,
                }

            d = parse_money(entry.get("debe", ""))
            h = parse_money(entry.get("haber", ""))

            if d > 0:
                ledger[acct]["debe_entries"].append({"amount": d, "idx": idx + 1})
                ledger[acct]["total_debe"] += d
            if h > 0:
                ledger[acct]["haber_entries"].append({"amount": h, "idx": idx + 1})
                ledger[acct]["total_haber"] += h

        # Calcular saldos por naturaleza
        for acct, data in ledger.items():
            info = CATALOGO.get(acct)
            diff = data["total_debe"] - data["total_haber"]
            if not info or info["nat"] == "D":
                data["saldo_d"] = max(diff, 0)
                data["saldo_a"] = max(-diff, 0)
            else:
                diff2 = data["total_haber"] - data["total_debe"]
                data["saldo_d"] = max(-diff2, 0)
                data["saldo_a"] = max(diff2, 0)

        return ledger

    # ── Estado de Resultados ────────────────────────────────
    def calcular_resultados(self, ledger: dict) -> dict:
        """Calcula el estado de resultados a partir del libro mayor."""

        def saldo(acct):
            if acct not in ledger:
                return 0.0
            d = ledger[acct]
            return d["saldo_d"] + d["saldo_a"]

        ventas = saldo("Ventas")
        dev_ventas = saldo("Dev. sobre Ventas")
        desc_ventas = saldo("Desc. sobre Ventas")
        total_deducciones = dev_ventas + desc_ventas
        ventas_netas = ventas - total_deducciones

        compras = saldo("Compras")
        gastos_compra = saldo("Gastos de Compra")
        desc_compras = saldo("Desc. sobre Compras")
        dev_compras = saldo("Dev. sobre Compras")
        compras_totales = compras + gastos_compra
        compras_netas = compras_totales - desc_compras - dev_compras

        total_mercancias = self.INV_INICIAL + compras_netas
        costo_ventas = total_mercancias - self.INV_FINAL

        utilidad_bruta = ventas_netas - costo_ventas

        gastos_venta = saldo("Gastos de Venta")
        gastos_admin = saldo("Gastos de Administración")
        total_gastos_op = gastos_venta + gastos_admin

        utilidad_operacion = utilidad_bruta - total_gastos_op

        return {
            "ventas": ventas,
            "dev_ventas": dev_ventas,
            "desc_ventas": desc_ventas,
            "total_deducciones": total_deducciones,
            "ventas_netas": ventas_netas,
            "inv_inicial": self.INV_INICIAL,
            "inv_final": self.INV_FINAL,
            "compras": compras,
            "gastos_compra": gastos_compra,
            "desc_compras": desc_compras,
            "dev_compras": dev_compras,
            "compras_totales": compras_totales,
            "compras_netas": compras_netas,
            "total_mercancias": total_mercancias,
            "costo_ventas": costo_ventas,
            "utilidad_bruta": utilidad_bruta,
            "gastos_venta": gastos_venta,
            "gastos_admin": gastos_admin,
            "total_gastos_op": total_gastos_op,
            "utilidad_operacion": utilidad_operacion,
        }

    # ── Balance General ─────────────────────────────────────
    def calcular_balance(self, ledger: dict, resultados: dict) -> dict:
        """Calcula el estado de situación financiera."""

        def get(acct):
            if acct not in ledger:
                return 0.0
            info = CATALOGO.get(acct)
            if not info or info["nat"] == "D":
                return ledger[acct]["saldo_d"]
            return ledger[acct]["saldo_a"]

        # Activo circulante
        circ_cuentas = [
            "Caja", "Bancos", "Clientes", "Inventarios",
            "Papelería y útiles", "IVA Acreditable", "IVA por Acreditar",
        ]
        circulante = []
        suma_circ = 0.0
        for acct in circ_cuentas:
            val = get(acct)
            if val > 0 or acct in ledger:
                circulante.append({"cuenta": acct, "valor": val})
                suma_circ += val

        # Activo no circulante (con depreciaciones)
        no_circ_config = [
            {"acct": "Terrenos",              "dep": None},
            {"acct": "Edificios",             "dep": "Dep. Acum. Edificios"},
            {"acct": "Mobiliario y Equipo",    "dep": "Dep. Acum. Mobiliario"},
            {"acct": "Equipo de Cómputo",      "dep": "Dep. Acum. Eq. Cómputo"},
            {"acct": "Equipo de Transporte",   "dep": "Dep. Acum. Eq. Transporte"},
        ]
        no_circulante = []
        suma_no_circ = 0.0
        for item in no_circ_config:
            val = get(item["acct"])
            if val > 0 or item["acct"] in ledger:
                entry = {"cuenta": item["acct"], "valor": val, "dep": None, "neto": val}
                if item["dep"] and item["dep"] in ledger:
                    dep_val = get(item["dep"])
                    neto = val - dep_val
                    entry["dep"] = {"cuenta": item["dep"], "valor": dep_val}
                    entry["neto"] = neto
                    suma_no_circ += neto
                else:
                    suma_no_circ += val
                no_circulante.append(entry)

        # Diferido
        dif_config = [
            {"acct": "Gastos de Constitución",          "dep": "Amort. Acum. Gtos. Constitución"},
            {"acct": "Gastos de Instalación",           "dep": "Amort. Acum. Gtos. Instalación"},
            {"acct": "Rentas pagadas por anticipado",   "dep": None},
        ]
        diferido = []
        for item in dif_config:
            val = get(item["acct"])
            if val > 0 or item["acct"] in ledger:
                entry = {"cuenta": item["acct"], "valor": val, "dep": None, "neto": val}
                if item["dep"] and item["dep"] in ledger:
                    dep_val = get(item["dep"])
                    neto = val - dep_val
                    entry["dep"] = {"cuenta": item["dep"], "valor": dep_val}
                    entry["neto"] = neto
                    suma_no_circ += neto
                else:
                    suma_no_circ += val
                diferido.append(entry)

        total_activo = suma_circ + suma_no_circ

        # Pasivo
        pasivo_cuentas = [
            "Proveedores", "Acreedores Diversos", "Anticipo de Clientes",
            "IVA Trasladado", "IVA por Trasladar",
        ]
        pasivo = []
        suma_pasivo = 0.0
        for acct in pasivo_cuentas:
            val = get(acct)
            if val > 0 or acct in ledger:
                pasivo.append({"cuenta": acct, "valor": val})
                suma_pasivo += val

        # Capital
        capital_social = get("Capital Social")
        utilidad = resultados["utilidad_operacion"]
        suma_capital = capital_social + utilidad
        total_pasivo_capital = suma_pasivo + suma_capital

        balanced = abs(total_activo - total_pasivo_capital) < 1.0

        return {
            "circulante": circulante,
            "suma_circulante": suma_circ,
            "no_circulante": no_circulante,
            "diferido": diferido,
            "suma_no_circulante": suma_no_circ,
            "total_activo": total_activo,
            "pasivo": pasivo,
            "suma_pasivo": suma_pasivo,
            "capital_social": capital_social,
            "utilidad": utilidad,
            "suma_capital": suma_capital,
            "total_pasivo_capital": total_pasivo_capital,
            "balanced": balanced,
        }

    # ── Totales del Diario ──────────────────────────────────
    def totales_diario(self) -> dict:
        total_d = sum(parse_money(e.get("debe", "")) for e in self.diario)
        total_h = sum(parse_money(e.get("haber", "")) for e in self.diario)
        return {
            "total_debe": total_d,
            "total_haber": total_h,
            "num_asientos": len(self.diario),
            "balanceado": abs(total_d - total_h) < 0.01,
        }

    # ── Dashboard KPIs ──────────────────────────────────────
    def calcular_dashboard(self, ledger: dict, resultados: dict) -> dict:
        total_activo = 0.0
        for acct, data in ledger.items():
            info = CATALOGO.get(acct)
            if info and info["tipo"] == "Activo":
                total_activo += data["saldo_d"]
            if info and info["tipo"] == "Contra-Activo":
                total_activo -= data["saldo_a"]

        total_pasivo = 0.0
        for acct, data in ledger.items():
            info = CATALOGO.get(acct)
            if info and info["tipo"] == "Pasivo":
                total_pasivo += data["saldo_a"]

        capital_social = ledger.get("Capital Social", {}).get("saldo_a", 0)
        capital_contable = capital_social + resultados["utilidad_operacion"]
        pasivo_pct = (total_pasivo / total_activo * 100) if total_activo > 0 else 0
        capital_pct = (capital_contable / total_activo * 100) if total_activo > 0 else 0
        margen = (
            (resultados["utilidad_operacion"] / resultados["ventas_netas"] * 100)
            if resultados["ventas_netas"] > 0
            else 0
        )

        # Top 10 cuentas por saldo
        top = sorted(
            [(a, d) for a, d in ledger.items() if a in CATALOGO],
            key=lambda x: x[1]["saldo_d"] + x[1]["saldo_a"],
            reverse=True,
        )[:10]

        return {
            "total_activo": total_activo,
            "total_pasivo": total_pasivo,
            "capital_social": capital_social,
            "capital_contable": capital_contable,
            "pasivo_pct": pasivo_pct,
            "capital_pct": capital_pct,
            "margen": round(margen, 1),
            "ventas_netas": resultados["ventas_netas"],
            "utilidad_op": resultados["utilidad_operacion"],
            "costo_ventas": resultados["costo_ventas"],
            "utilidad_bruta": resultados["utilidad_bruta"],
            "total_gastos_op": resultados["total_gastos_op"],
            "top_cuentas": top,
        }

    # ── Recalcular todo ─────────────────────────────────────
    def recalcular(self) -> dict:
        """Recalcula todo y devuelve un diccionario con todos los datos."""
        ledger = self.calcular_mayor()
        resultados = self.calcular_resultados(ledger)
        balance = self.calcular_balance(ledger, resultados)
        dashboard = self.calcular_dashboard(ledger, resultados)
        totales = self.totales_diario()

        # Ordenar cuentas del mayor para presentación
        order = {
            "Activo": 0, "Contra-Activo": 1, "Pasivo": 2, "Capital": 3,
            "Ingreso": 4, "Contra-Ingreso": 5, "Costo": 6,
            "Contra-Costo": 7, "Gasto": 8,
        }
        cuentas_ordenadas = sorted(
            ledger.keys(),
            key=lambda a: order.get(CATALOGO.get(a, {}).get("tipo", ""), 9),
        )

        return {
            "diario": self.diario,
            "ledger": ledger,
            "cuentas_ordenadas": cuentas_ordenadas,
            "resultados": resultados,
            "balance": balance,
            "dashboard": dashboard,
            "totales": totales,
            "fechas": self.get_fechas_unicas(),
            "catalogo": CATALOGO,
        }
