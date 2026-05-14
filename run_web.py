#!/usr/bin/env python
"""
Lanzador de la aplicación web Flask para BOT SAP FB02.

Uso: python run_web.py

Luego abre en tu navegador: http://127.0.0.1:5000
"""

import sys
import os
from pathlib import Path

# Agregar scripts al path
scripts_dir = Path(__file__).parent / 'scripts'
sys.path.insert(0, str(scripts_dir))

try:
    from web_app import app
    
    print("=" * 60)
    print("  BOT SAP FB02 - Aplicación Web")
    print("=" * 60)
    print("\n✓ Servidor iniciando en: http://127.0.0.1:5000")
    print("\n💡 Abre tu navegador y accede a la URL anterior.")
    print("💡 Presiona Ctrl+C para detener el servidor.\n")
    
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)

except ImportError as e:
    print(f"\n[ERROR] Falta instalar dependencias:\n")
    print("  pip install -r requirements.txt\n")
    sys.exit(1)
except Exception as e:
    print(f"\n[ERROR] {e}\n")
    sys.exit(1)
