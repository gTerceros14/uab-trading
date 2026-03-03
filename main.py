import argparse
import os
import time
from datetime import datetime
from src.extractors.yahoo_finance import YahooFinanceTrendingExtractor, YahooFinanceQuoteExtractor
from src.exporters.excel_exporter import ExcelExporter
from src.exporters.json_exporter import JSONExporter

def main():
    parser = argparse.ArgumentParser(description="Sistema Robusto de Extracción de Datos Web")
    parser.add_argument("--module", type=str, required=True, choices=["yahoo_trending"], help="Módulo de extracción a ejecutar")
    parser.add_argument("--format", type=str, default="excel", choices=["excel", "json"], help="Formato de salida")
    parser.add_argument("--deep", action="store_true", default=True, help="Extraer detalles profundos de cada acción (Paso 2)")
    
    args = parser.parse_args()
    
    # 1. Selección del extractor
    extractors = {
        "yahoo_trending": YahooFinanceTrendingExtractor()
    }
    
    extractor = extractors.get(args.module)
    if not extractor:
        print(f"Error: Módulo {args.module} no encontrado.")
        return

    # 2. Selección del exportador
    exporters = {
        "excel": ExcelExporter(),
        "json": JSONExporter()
    }
    
    exporter = exporters.get(args.format)

    # 3. Ejecutar extracción de lista
    print(f"Iniciando extracción para el módulo: {args.module}...")
    result = extractor.extract()
    
    if result.status == "error":
        print(f"Error durante la extracción: {result.error_message}")
        return

    # 4. Extracción Profunda (Paso 2)
    if args.deep and result.data:
        print(f"Iniciando extracción profunda para {len(result.data)} acciones...")
        detail_extractor = YahooFinanceQuoteExtractor()
        
        for i, stock in enumerate(result.data):
            print(f"[{i+1}/{len(result.data)}] Extrayendo detalles para {stock.symbol}...")
            detail_extractor.extract_details(stock)
            # Pequeña pausa para evitar bloqueos
            time.sleep(1)

    # 5. Gestionar carpetas de salida
    # Estructura: datos/{modulo}/{fecha}/{hora}/
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H-%M-%S")
    
    base_output_path = os.path.join("datos", args.module, date_str, time_str)
    os.makedirs(base_output_path, exist_ok=True)

    # 5. Exportar resultados
    exporter.export(result.data, args.module, base_output_path)
    
    print("¡Proceso completado exitosamente!")

if __name__ == "__main__":
    main()
