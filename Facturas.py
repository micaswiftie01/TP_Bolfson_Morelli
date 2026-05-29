from Producto import Producto
from ErroresPersonalizados import *


class Facturas (Producto):

    def __init__(self, codigoBarras, marca, nombre, precio, stockGondola, stockDeposito, umbralMinimoGondola, umbralMinDeposito, tipoFactura, unidadesEnVenta):
        super().__init__("facturas", codigoBarras, marca, nombre, precio,
                         stockGondola, stockDeposito, umbralMinimoGondola, umbralMinDeposito)

        try:
            if unidadesEnVenta >= 0:
                self.__tipoFactura = tipoFactura
                self.__unidadesVenta = unidadesEnVenta
            else:
                raise CantidadNegativaError
        except CantidadNegativaError as e:
            print('[Producto-Facturas] Error. Cantidades negativas.\n', e)
            raise

        try:
            tipo_entero = type(1)

            if type(stockGondola) == tipo_entero and type(stockDeposito) == tipo_entero and type(umbralMinimoGondola) == tipo_entero and type(umbralMinDeposito) == tipo_entero:
                if stockGondola >= 0 and stockDeposito >= 0 and umbralMinimoGondola >= 0 and umbralMinDeposito >= 0:
                    self.__codigo = codigoBarras

                    self.clase = "facturas"
                    # Esto va a determinar a qué clase se va a especializar el producto.

                    self.__marca = marca

                    self.__nombre = nombre

                    self.__precio = precio

                    self.__stockGondola = stockGondola

                    self.__stockDeposito = stockDeposito

                    self.__umbralMinGondola = umbralMinimoGondola

                    self.__umbralMinDeposito = umbralMinDeposito
                else:
                    raise CantidadNegativaError
            else:
                raise ProductoNoEnteroError

        except CantidadNegativaError as e:
            print('[Producto] Error en el paso de datos.\n', e)

        except ProductoNoEnteroError as e:
            print('[Producto] Error en el paso de datos.\n', e)

    def get_Codigo(self):

        return self.__codigo

    def get_Marca(self):
        return self.__marca

    def get_Nombre(self):
        return self.__nombre

    def get_Precio(self):
        return self.__precio

    def get_StockGondola(self):
        return self.__stockGondola

    def set_StockGondola(self, cantidad):
        try:
            if cantidad >= 0:
                self.__stockGondola = int(cantidad)
            else:
                raise CantidadNegativaError
        except CantidadNegativaError as e:
            print('[Producto] Error, cantidad negativa.', e)

    def get_StockDeposito(self):
        return self.__stockDeposito

    def set_StockDeposito(self, cantidad):
        try:
            if cantidad >= 0:
                self.__stockDeposito = int(cantidad)
            else:
                raise CantidadNegativaError
        except CantidadNegativaError as e:
            print('[Producto] Error, cantidad negativa.', e)

    def get_UmbralMinimoGondola(self):
        return self.__umbralMinGondola

    def get_UmbralMinDeposito(self):
        return self.__umbralMinDeposito

    def getTipoFactura(self):
        return self.__tipoFactura

    def getCantidadFactura(self):
        return self.__unidadesVenta
