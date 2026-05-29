from Producto import Producto
from ErroresPersonalizados import *


class Pedido:

    def __init__(self):
        pass

# Si poníamos deposito : Deposito en los atributos dentro del método, nos tiraba error.
# Creemos que es que ya que dentro del archivo InventarioyDeposito llamamos a Pedido
# Y después acá volvemos a referenciar a la clase de donde viene el programa, por lo cual se buggea
# Acá aparece que la función añadirUnidades no existe pero el programa sí funciona, porque la clase InventarioYDeposito le pasa el atributo necesario.

# Por lo que estuvimos buscando en el Campus, esto se llama 'Duck Typing' (Guía 6) y es un tipo de poliformismo.
# El programa funciona ya que, cuando llamamos a la función de Pedido, le pasamos un atributo de la clase correspondiente a las funciones que queremos usar.
# Esto también se podría solucionar poniendo from __future__ import annotations si Depósito y Pedido estuviesen en la misma clase.
# El método 'Duck Typing' no se considera 100% seguro, pero nuestro programa, por ahora, funciona.

    def actualizarStock(self, producto: Producto, cantidad: int, deposito):

        try:
            if cantidad >= 0:
                self.__producto = producto
                self.__cantidad = cantidad
                self.__deposito = deposito

                deposito.añadirUnidades(producto, cantidad)

                # print(f"[Pedido] Se ha generado el pedido para el Proveedor de actualizar el stock de {self.__producto.get_Nombre()}.\n")
                # print('Transfiriendo dinero al proveedor...')
            else:
                raise CantidadNegativaError
        except CantidadNegativaError as e:
            print('[Pedido] Error. Cantidad negativa.\n', e)
            raise
