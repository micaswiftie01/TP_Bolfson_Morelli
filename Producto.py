from abc import ABC
from ErroresPersonalizados import *
from abc import abstractmethod


class Producto (ABC):

    @abstractmethod
    def __init__(self, clase, codigoBarras, marca, nombre, precio, stockGondola, stockDeposito, umbralMinimoGondola, umbralMinDeposito):

        pass

    @abstractmethod
    def get_Codigo(self):

        pass

    @abstractmethod
    def get_Marca(self):
        pass

    @abstractmethod
    def get_Nombre(self):
        pass

    @abstractmethod
    def get_Precio(self):
        pass

    @abstractmethod
    def get_StockGondola(self):
        pass

    @abstractmethod
    def set_StockGondola(self, cantidad):
        pass

    @abstractmethod
    def get_StockDeposito(self):
        pass

    @abstractmethod
    def set_StockDeposito(self, cantidad):
        pass

    @abstractmethod
    def get_UmbralMinimoGondola(self):
        pass

    @abstractmethod
    def get_UmbralMinDeposito(self):
        pass
