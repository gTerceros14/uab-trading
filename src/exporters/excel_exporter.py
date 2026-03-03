import pandas as pd
import os
from typing import List
from dataclasses import asdict
from ..core.interfaces import DataExporter
from ..core.models import StockData

class ExcelExporter(DataExporter):
    def export(self, data: List[StockData], module_name: str, base_path: str):
        if not data:
            return
            
        # Convertir lista de dataclasses a DataFrame
        df = pd.DataFrame([asdict(d) for d in data])
        
        # Mapear columnas a nombres amigables (español o requerimiento)
        mapping = {
            'symbol': 'Symbol',
            'name': 'Name',
            'price': 'Price',
            'change': 'Change',
            'percent_change': 'Change %',
            'volume': 'Volume',
            'avg_vol_3m': 'Avg Vol (3M)',
            'market_cap': 'Market Cap',
            'pe_ratio': 'P/E Ratio (TTM)',
            'fifty_two_wk_change': '52 Wk Change %',
            
            # Detalle (Paso 2)
            'previous_close': 'Previous Close',
            'open_price': 'Open',
            'bid': 'Bid',
            'ask': 'Ask',
            'day_range': "Day's Range",
            'fifty_two_week_range': '52 Week Range',
            'detailed_volume': 'Volume (Detailed)',
            'avg_volume': 'Avg. Volume',
            'market_cap_detailed': 'Market Cap (Intraday)',
            'beta_5y_monthly': 'Beta (5Y Monthly)',
            'pe_ratio_ttm': 'PE Ratio (TTM)',
            'eps_ttm': 'EPS (TTM)',
            'earnings_date': 'Earnings Date',
            'forward_dividend_yield': 'Forward Dividend & Yield',
            'ex_dividend_date': 'Ex-Dividend Date',
            'one_year_target_est': '1y Target Est'
        }
        df = df.rename(columns=mapping)
        
        # Generar nombre de archivo
        filename = f"extraccion_{module_name}.xlsx"
        full_path = os.path.join(base_path, filename)
        
        # Guardar a excel
        df.to_excel(full_path, index=False)
        print(f"Datos exportados a Excel: {full_path}")
