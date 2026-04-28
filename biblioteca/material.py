from abc import ABC, abstractmethod
from enum import Enum

class EstadoMaterial(Enum):
    DISPONIBLE = 1
    PRESTADO = 2
    RESERVADO = 3
    BAJA = 4

class Material(ABC):
    def __init__(self, titulo: str, autor: str, anio: int):
        if not titulo: raise ValueError('título requerido')
        if anio < 1400 or anio > 2100:
            raise ValueError('año inválido')
        self._titulo  = titulo
        self._autor   = autor
        self._anio    = anio
        self._estado  = EstadoMaterial.DISPONIBLE
        self._lector  = None

    @abstractmethod
    def prestar(self, dni: str, dias: int) -> str:
        """
        CONTRATO DE PRESTACIÓN (Propiedad 2.1)
        ------------------------------------
        PRE: 
            - El estado actual debe ser DISPONIBLE o RESERVADO (en este último caso, 
              el DNI debe coincidir con el que realizó la reserva).
            - El parámetro 'dni' no debe ser nulo ni vacío.
            - El parámetro 'dias' debe ser un entero mayor a cero.
        
        POST: 
            - El estado del material cambia a PRESTADO.
            - El atributo '_lector' queda vinculado al DNI provisto.
            - Se retorna una cadena de texto (comprobante) no vacía.
            
        INVARIANTE: 
            - Si el estado es PRESTADO, el atributo _lector nunca puede ser None.
        """
        pass

    @abstractmethod
    def devolver(self) -> None:
        """Contrato: PRE (Estado PRESTADO). POST (Estado DISPONIBLE)"""
        pass

    def get_estado(self) -> EstadoMaterial:
        return self._estado

    def dar_de_baja(self) -> None:
        if self._estado == EstadoMaterial.PRESTADO:
            raise PermissionError('Prestado: no se puede dar de baja')
        self._estado = EstadoMaterial.BAJA

    def reservar(self, dni: str) -> None:
        if self._estado != EstadoMaterial.DISPONIBLE:
            raise PermissionError('No disponible para reserva')
        self._estado = EstadoMaterial.RESERVADO
        self._lector = dni