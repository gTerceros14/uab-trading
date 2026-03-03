from abc import ABC, abstractmethod
from typing import List, Any
from .models import ExtractionResult

class DataExtractor(ABC):
    """
    Interface base para todos los extractores de datos.
    Sigue el principio de Inversión de Dependencia (SOLID).
    """
    
    @abstractmethod
    def extract(self) -> ExtractionResult:
        """
        Realiza la extracción de datos y devuelve un objeto ExtractionResult.
        """
        pass

class DataExporter(ABC):
    """
    Interface base para todos los exportadores de datos.
    Permite escalar a diferentes formatos (Excel, JSON, etc.) sin modificar el nucleo.
    """
    
    @abstractmethod
    def export(self, data: List[Any], module_name: str, base_path: str):
        """
        Exporta los datos proporcionados al formato específico.
        """
        pass
