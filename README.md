# Sistema de Extracción de Datos Web (Robust Extractor)

Este proyecto es un sistema de extracción de datos (web scraping) diseñado bajo principios SOLID, con una arquitectura orientada a objetos escalable y configurable.

## Características
- **SOLID & OOP**: Arquitectura flexible que separa la lógica de extracción, modelos de datos y exportación.
- **Escalable**: Permite añadir nuevos módulos de extracción sin afectar el código existente.
- **Configurable**: Gestión de variables de entorno mediante archivos `.env`.
- **Estructura de Datos Dinámica**: Almacena resultados en carpetas organizadas por módulo y marca de tiempo (`datos/modulo/fecha/hora/`).
- **Múltiples Formatos**: Soporta exportación a Excel y JSON.

## Requisitos
- Python 3.10 o superior.
- Dependencias listadas en `requirements.txt`.

## Instalación

1. Clona el repositorio (o ubícate en la carpeta del proyecto).
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Configura las variables en el archivo `.env` (opcional, ya cuenta con valores por defecto).

## Uso

Para ejecutar una extracción, usa el script `main.py` con los parámetros deseados:

### Extraer Tendencias con Detalle Profundo (Excel) - PASO 2
Este comando extrae la lista de tendencias y luego visita cada link individual para obtener detalles como el Cierre Anterior, Bid, Ask, Beta, etc.
```bash
./venv/bin/python main.py --module yahoo_trending --format excel --deep
```

### Extraer Tendencias con Detalle Profundo (JSON)
```bash
./venv/bin/python main.py --module yahoo_trending --format json --deep
```

## Estructura del Proyecto
- `src/core/`: Interfaces base y modelos de datos.
- `src/extractors/`: Implementaciones específicas de scrappers.
- `src/exporters/`: Lógica para guardar datos en diferentes formatos.
- `src/utils/`: Configuración y utilidades.
- `datos/`: Carpeta donde se almacenan las extracciones realizadas.

## Autor
Desarrollador Experto en Python para Extracción de Datos (IA Assistant).
