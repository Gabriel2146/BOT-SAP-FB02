# BOT SAP FB02 - Automatizador con Interfaz Web

## 📋 Descripción

Bot automático que ejecuta la transacción **FB02** en SAP (Borrar Fecha Base - ZFBDT) con:
- ✅ **Interfaz web amigable** - Sube tu Excel sin tocar código
- ✅ **Validación inteligente** - Detecta errores en formato antes de ejecutar
- ✅ **Ejecución automática** - Procesa múltiples documentos en SAP
- ✅ **Reportes visuales** - Tabla con éxitos, fallos y omisiones

---

## 🚀 Inicio Rápido

### 1. Instala dependencias

```bash
pip install -r requirements.txt
```

### 2. Inicia la aplicación web

```bash
python run_web.py
```

Verás algo como:
```
=============================================================
  BOT SAP FB02 - Aplicación Web
=============================================================

✓ Servidor iniciando en: http://127.0.0.1:5000

💡 Abre tu navegador y accede a la URL anterior.
💡 Presiona Ctrl+C para detener el servidor.
```

### 3. Abre en tu navegador

Accede a: **http://127.0.0.1:5000**

---

## 📁 Estructura del Proyecto

```
BOT SAP FB02/
├── run_web.py              # Lanzador de la app web
├── requirements.txt        # Dependencias Python
├── scripts/
│   ├── fb02_bot.py        # Motor del bot
│   ├── web_app.py         # Backend Flask
│   └── vbs/
│       └── Fb02.vbs       # Script original grabado
├── templates/
│   └── index.html         # Interfaz web
├── static/
│   ├── style.css          # Estilos
│   └── app.js             # Lógica JavaScript
├── input/
│   └── documentos.csv     # Archivo de entrada (ejemplo)
├── output/
│   └── resultados.csv     # Resultados de ejecución
├── tests/                 # Carpeta para pruebas
└── uploads/               # Archivos subidos temporales
```

---

## 📊 Formato del Archivo Excel

El archivo debe tener 3 columnas (cualquier nombre es válido):

### Opción 1: Nombres amigables
| N Documento | Sociedad | Ejercicio |
|---|---|---|
| 4200000287 | RHOR | 2026 |
| 4200000288 | RHOR | 2026 |
| 4200000289 | RHOR | 2026 |

### Opción 2: Nombres técnicos SAP
| BELNR | BUKRS | GJAHR |
|---|---|---|
| 4200000287 | RHOR | 2026 |
| 4200000288 | RHOR | 2026 |
| 4200000289 | RHOR | 2026 |

**Nota:** Los nombres pueden tener acentos, mayúsculas o espacios extras. El bot normaliza automáticamente.

---

## 🎯 Cómo Usar

1. **Sube tu Excel**
   - Arrastra y suelta o haz clic para seleccionar

2. **Valida el formato**
   - Clic en "Validar Archivo"
   - Si hay errores, el bot te indicará qué corregir

3. **Verifica SAP GUI**
   - Abre SAP GUI
   - Inicia sesión
   - Navega a cualquier transacción o pantalla inicial de FB02

4. **Ejecuta el bot**
   - Clic en "Procesar Documentos"
   - El bot abrirá cada documento, borrará la fecha base y grabará

5. **Revisa resultados**
   - Tabla con estado de cada documento
   - Detalle de errores y omisiones
   - Opción para descargar reporte

---

## ⚠️ Requisitos Previos

- ✅ **SAP GUI** instalado y abierto
- ✅ **Sesión activa** en SAP
- ✅ **Python 3.8+** instalado
- ✅ **pywin32** requiere Visual C++ (incluido en la instalación)

---

## 📈 Estados de Ejecución

| Estado | Significado | Acción |
|---|---|---|
| ✓ **SUCCESS** | Documento procesado y grabado correctamente | ✅ Sin acción |
| ✗ **SAP_ERROR** | SAP devolvió error (documento no existe, bloqueado, etc.) | 🔍 Revisar documento en SAP |
| ⊘ **SKIP** | Fila incompleta o error del script | 🔧 Corregir datos en Excel |

---

## 🐛 Solución de Problemas

### "No se pudo conectar a SAP GUI"
- Abre SAP GUI
- Verifica que tengas una sesión activa
- Confirma que pywin32 esté instalado correctamente

### "El archivo está vacío"
- Asegúrate de que el Excel tenga datos debajo del encabezado
- Verifica que no haya filas completamente vacías

### "Encabezados no reconocidos"
- Usa: **N Documento, Sociedad, Ejercicio** o
- Usa: **BELNR, BUKRS, GJAHR**

### El bot se congela
- Presiona **Ctrl+C** en la terminal
- Verifica que SAP no esté en un diálogo bloqueante
- Intenta nuevamente con menos documentos

---

## 📝 Ejemplo Completo

**1. Crear archivo `documentos.xlsx`:**

| N Documento | Sociedad | Ejercicio |
|---|---|---|
| 4200000001 | RHOR | 2026 |
| 4200000002 | RHOR | 2026 |
| 4200000003 | RHOR | 2026 |

**2. Ejecutar:**
```bash
python run_web.py
```

**3. Abrir navegador:**
```
http://127.0.0.1:5000
```

**4. Subir archivo y procesar**

**5. Revisar resultados en tabla visual**

---

## 🔒 Notas de Seguridad

- Los archivos subidos se guardan temporalmente en `uploads/`
- Se eliminan automáticamente al reiniciar la app
- No se envía información a servidores externos
- La conexión a SAP es local únicamente

---

## 📞 Soporte

- Verifica que tengas las últimas versiones de dependencias
- Consulta los logs en consola para detalles de errores
- Revisa los documentos fallidos en la tabla de resultados

---

**Última actualización:** Abril 2026  
**Autor:** Gabriel Padilla  
**Versión:** 1.0 Web
