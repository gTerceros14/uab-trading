import requests
from bs4 import BeautifulSoup
from typing import List
from ..core.interfaces import DataExtractor
from ..core.models import StockData, ExtractionResult
from ..utils.config import Config

class YahooFinanceTrendingExtractor(DataExtractor):
    def __init__(self):
        self.url = "https://finance.yahoo.com/markets/stocks/trending/"
        self.headers = {
            "User-Agent": Config.USER_AGENT
        }

    def extract(self) -> ExtractionResult:
        try:
            response = requests.get(self.url, headers=self.headers, timeout=Config.HTTP_TIMEOUT)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            stocks = []
            
            rows = soup.find_all('tr', {'data-testid': 'data-table-v2-row'})
            
            for row in rows:
                data = self._parse_row(row)
                if data:
                    stocks.append(data)
            
            return ExtractionResult(
                module_name="yahoo_trending",
                data=stocks
            )
            
        except Exception as e:
            return ExtractionResult(
                module_name="yahoo_trending",
                status="error",
                error_message=str(e)
            )

    def _parse_row(self, row) -> StockData:
        try:
            symbol = row.find('td', {'data-testid-cell': 'ticker'}).find('span', class_='symbol').text.strip()
            name = row.find('td', {'data-testid-cell': 'companyshortname.raw'}).get_text(strip=True)
            price = self._to_float(row.find('td', {'data-testid-cell': 'intradayprice'}).find('span', {'data-testid': 'change'}).text)
            change = self._to_float(row.find('td', {'data-testid-cell': 'intradaypricechange'}).find('span').text)
            percent_change = row.find('td', {'data-testid-cell': 'percentchange'}).find('span').text.strip()
            volume = row.find('td', {'data-testid-cell': 'dayvolume'}).find('span').text.strip()
            avg_vol_3m = row.find('td', {'data-testid-cell': 'avgdailyvol3m'}).get_text(strip=True)
            market_cap = row.find('td', {'data-testid-cell': 'intradaymarketcap'}).find('span').text.strip()
            
            pe_cell = row.find('td', {'data-testid-cell': 'peratio.lasttwelvemonths'})
            pe_ratio = pe_cell.get_text(strip=True) if pe_cell else "--"
            
            fifty_two_wk_cell = row.find('td', {'data-testid-cell': 'fiftytwowkpercentchange'})
            fifty_two_wk_change = fifty_two_wk_cell.find('span').text.strip() if fifty_two_wk_cell and fifty_two_wk_cell.find('span') else "--"

            return StockData(
                symbol=symbol,
                name=name,
                price=price,
                change=change,
                percent_change=percent_change,
                volume=volume,
                avg_vol_3m=avg_vol_3m,
                market_cap=market_cap,
                pe_ratio=pe_ratio,
                fifty_two_wk_change=fifty_two_wk_change
            )
        except Exception:
            return None

    def _to_float(self, value: str) -> float:
        try:
            return float(value.replace(',', '').replace('+', ''))
        except ValueError:
            return 0.0

class YahooFinanceQuoteExtractor:
    """
    Extractor para los detalles individuales de una acción.
    Extrae información profunda de https://finance.yahoo.com/quote/{symbol}/
    """
    def __init__(self):
        self.base_url = "https://finance.yahoo.com/quote/"
        self.headers = {
            "User-Agent": Config.USER_AGENT
        }

    def extract_details(self, stock: StockData):
        url = f"{self.base_url}{stock.symbol}/"
        try:
            response = requests.get(url, headers=self.headers, timeout=Config.HTTP_TIMEOUT)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Buscar la lista de detalles (ul)
            # El usuario proporcionó una estructura con clases dinámicas como yf-6myrf1
            # Buscaremos por las etiquetas span con título o texto
            
            details = {}
            list_items = soup.find_all('li', class_='yf-6myrf1')
            
            for li in list_items:
                label_span = li.find('span', class_='label')
                value_span = li.find('span', class_='value')
                
                if label_span and value_span:
                    label = label_span.text.strip()
                    value = value_span.get_text(strip=True)
                    details[label] = value
            
            # Mapear los campos extraídos a StockData
            stock.previous_close = details.get("Previous Close")
            stock.open_price = details.get("Open")
            stock.bid = details.get("Bid")
            stock.ask = details.get("Ask")
            stock.day_range = details.get("Day's Range")
            stock.fifty_two_week_range = details.get("52 Week Range")
            stock.detailed_volume = details.get("Volume")
            stock.avg_volume = details.get("Avg. Volume")
            stock.market_cap_detailed = details.get("Market Cap (intraday)")
            stock.beta_5y_monthly = details.get("Beta (5Y Monthly)")
            stock.pe_ratio_ttm = details.get("PE Ratio (TTM)")
            stock.eps_ttm = details.get("EPS (TTM)")
            stock.earnings_date = details.get("Earnings Date")
            stock.forward_dividend_yield = details.get("Forward Dividend & Yield")
            stock.ex_dividend_date = details.get("Ex-Dividend Date")
            stock.one_year_target_est = details.get("1y Target Est")

        except Exception as e:
            print(f"Error extrayendo detalles para {stock.symbol}: {e}")
