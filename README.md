# ATHLEX S.A - Sistema Contable

Sistema contable completo para la empresa **ATHLEX S.A**, desarrollado con **Python (Flask)** y un frontend premium con diseño dark-mode.

## Caracteristicas

- **Dashboard General** con KPIs dinamicos (Activo Total, Ventas Netas, Utilidad, Capital Social)
- **Libro Diario** — Registro de asientos contables con busqueda y filtro por fecha
- **Libro Mayor** — Cuentas T con movimientos deudores/acreedores y saldos
- **Balanza de Comprobacion** — Movimientos y saldos de todas las cuentas
- **Estado de Resultados** — Ventas, costo de ventas, utilidad bruta/operacional
- **Estado de Situacion Financiera** — Balance general con verificacion de ecuacion contable

## Motor Contable

Todo el sistema esta interconectado: al agregar o eliminar un asiento contable, **todos los modulos se recalculan automaticamente** desde el Libro Diario como fuente unica de verdad.

## Como ejecutar

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python app.py

# Abrir en el navegador
# http://127.0.0.1:5000
```

## Estructura del proyecto

```
ATHLEX-Contabilidad/
├── app.py                  # Servidor Flask con rutas y API REST
├── motor_contable.py       # Motor contable (catalogo, mayor, balanza, resultados, balance)
├── requirements.txt        # Dependencias
├── .gitignore
├── templates/
│   └── index.html          # Template Jinja2 con diseno premium dark-mode
└── ATHLEX_Contabilidad.html  # Version standalone (HTML puro, no requiere servidor)
```

## Tecnologias

- **Backend:** Python 3.11+, Flask
- **Frontend:** HTML5, CSS3 (dark-mode premium), JavaScript (fetch API)
- **Fuentes:** DM Serif Display, DM Mono, Syne (Google Fonts)
