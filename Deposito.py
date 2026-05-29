from Producto import Producto
from ErroresPersonalizados import CantidadNegativaError
from ErroresPersonalizados import ObjetooClaseVaciaError


class Deposito:

    def __init__(self):
        # Lo creamos en formato diccionario para poder observar más de un atributo del producto (el código y su cantidad de stock).
        # Y así facilitar la búsqueda.
        self.__stockReserva = {}

    def añadirUnidades(self, producto: Producto, cantidad: int):
        # Acá comenzamos a llenar el diccionario: Esta función la llamamos directamente desde el main cuando establecemos los productos.
        try:
            if producto is not None:
                if cantidad >= 0:
                    codigo = producto.get_Codigo()

                    # Si ya existe en el diccionario añadimos la cantidad:
                    if codigo in self.__stockReserva:
                        self.__stockReserva[codigo] += cantidad

                    else:
                        self.__stockReserva[codigo] = cantidad

                    # En el diccionario nos tomaba todo como 'str' y nos daba en el main cosas raras; nos faltaba ese 'int'.
                    producto.set_StockDeposito(
                        int(self.__stockReserva[codigo]))

                else:
                    raise CantidadNegativaError
            else:
                raise ObjetooClaseVaciaError

        except CantidadNegativaError as e:
            print('[Depósito] Eror en la pase de datos.\n', e)
            raise
        except ObjetooClaseVaciaError as e:
            print('[Depósito] Eror en la pase de datos.\n', e)
            raise

    def hayStock(self, producto: Producto):

        # Si hay algun problema y el producto es None (o sea, está vacío), evitamos que se siga corriendo la función.
        # Esto puede suceder, por ejemplo, si el código de barras no existe.
        # Como esta función retorna un boolean, ponemos que de un False.

        # Agregamos '[Depósito]' a los print para que, cuando corramos el programa, podamos saber qué clase está trabajando en ese instante.

        if producto is None:
            print('[Depósito] Error. El producto está vacío.\n')
            return False

        # Queremos verificar si el producto existe en el diccionario del depósito y si el stock es mayor a 0.
        codigo = producto.get_Codigo()

        if codigo in self.__stockReserva and self.__stockReserva[codigo] > 0:
            return True

        else:
            return False

    def extraerUnidades(self, producto: Producto, cantidad_pedida: int):

        # Acá no usamos lo de 'try' y 'except' porque directamente podemos devolver 0.
        if producto is None:
            print(
                '[Depósito] Error. El producto está vacío. Se devuelven 0 unidades a entregar.\n')
            return 0

        codigo = producto.get_Codigo()

        # Obtenemos cuánto hay actualmente en el depósito para ese producto: para esto empleamos la función de Pyhton 'get'.
        # El método 'get' devuelve el valor del código que le damos (keyname), o sea el stock.
        # Ahora si este código no existe, le pedimos a Python que nos devuelva un '0' (value) para así evitar que se rompa el programa.
        # Optamos por el 0 ya que esto no afectaría el stock en lo más mínimo, es decir, sumar o restarle 0 no lo cambia. Tal como decidimos en 'if producto is None'.

        # Fuente: https://www.w3schools.com/python/ref_dictionary_get.asp

        stock_producto = self.__stockReserva.get(codigo, 0)

        try:
            if cantidad_pedida >= 0:
                if self.hayStock(producto):
                    stock_actual = self.__stockReserva[codigo]
                    if stock_actual >= cantidad_pedida:

                        # Tenemos que actualizar el diccionario restandole las unidades pedidas:
                        self.__stockReserva[codigo] -= cantidad_pedida
                        unidades_entregadas = cantidad_pedida

                    # Ahora si no hay stock:
                    else:
                        unidades_entregadas = stock_actual
                        self.__stockReserva[codigo] = 0
                        # Entregamos lo poco que hay en la reserva y la dejamos en 0.

                    # Nuevamente agregamos el int que su falta nos molestaba antes:
                    producto.set_StockDeposito(
                        int(self.__stockReserva[codigo]))
                    return unidades_entregadas
                else:
                    return 0
            else:
                raise CantidadNegativaError

        except CantidadNegativaError as e:
            print(
                f"[Depósito] La cantidad pedida {cantidad_pedida} de reposición es negativa.\n", e)
            raise
