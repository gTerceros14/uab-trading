import json
import os
from typing import List
from dataclasses import asdict
from datetime import datetime
from ..core.interfaces import DataExporter
from ..core.models import StockData

class JSONExporter(DataExporter):
    def export(self, data: List[StockData], module_name: str, base_path: str):
        if not data:
            return
            
        # Convertir dataclasses a diccionarios
        json_data = [asdict(d) for d in data]
        
        # Generar nombre de archivo
        filename = f"extraccion_{module_name}.json"
        full_path = os.path.join(base_path, filename)
        
        # Guardar a JSON
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=4, ensure_ascii=False)
            
        print(f"Datos exportados a JSON: {full_path}")
