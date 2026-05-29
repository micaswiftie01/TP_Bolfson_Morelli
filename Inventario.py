from Producto import Producto
from Pedido import Pedido
from Proveedor import Proveedor
from ErroresPersonalizados import CantidadNegativaError
from ErroresPersonalizados import ObjetooClaseVaciaError
from Deposito import *

# En esta clase había muchos print (ahora los pusimos en comentarios) que nos ayudaron para ver errores y la secuencia del programa.
# Pero decidimos que el usuario no los debería ver.


class Inventario:

    def __init__(self, deposito: Deposito, proveedor: Proveedor, pedido: Pedido):

        # En nuestro UML establecimos que la clase Inventario tiene un vínculo con el Deposito.
        self.__deposito = deposito
        self.__proveedor = proveedor
        self.__pedido = pedido

    def monitorearStock(self, producto: Producto):
        # Esta función solo monitorea el stock del depósito ya que usamos el método faltaProductoenGondola para chequear el stock de esta sección.

        # Nuevamente no hacemos 'try' y 'except' porque podemos devolver el boolean Flase.
        if producto is None:
            print('[Inventario] Error. El producto está vacío.\n')
            return False

        # El TP nos dice que el stock total tiene que ser mayor al umbral mínimo para evitar problemas.
        stock_deposito = producto.get_StockDeposito()
        # Esto está conectado a los atributos y métodos de la clase Producto

        if stock_deposito < producto.get_UmbralMinDeposito():
            # print(f"[Inventario] El stock total de {stock_deposito} unidades en el depósito es menor al umbral mínimo {producto.get_UmbralMinDeposito()} establecido del producto {producto.get_Nombre()}.\n")

            # print(f'[Inventario] A raíz de este problema, se ha generado un pedido al proveedor.\n')

            # Como el Stock es insuficiente, la clase Inventario va a generar un pedido.
            self.generarPedido(producto)

            return False

        return True
        # El True muestra que el stock del depósito está por arriba del umbral mínimo.
        # Los returns nos sirven para la clase Controlodora Central.

    def faltaProductoenGondola(self, producto: Producto):

        try:
            if producto is not None:
                # print(f"[Inventario] No hay stock en la Góndola para el producto {producto.get_Nombre()}. Se buscará en el Depósito.\n")

                # Seguimos el razonamiento que la góndola debe tener el umbral mínimo + alguna cantidad pequeña para estar seguras
                # Ahora, tal vez ya tiene algo de stock la góndola, entonces tenemos que ver cuánto falta para llegar al umbral mínimo
                # Y a ese cálculo matemático le agregamos 2 unidades para estar seguras e inmediatamente no tener que reponer.
                #  Antes pusimos de agregar 13 unidades más, pero nos parecía una exageración.

                if producto.get_StockGondola() < producto.get_UmbralMinimoGondola():
                    unidades_a_añadir = (
                        producto.get_UmbralMinimoGondola() - producto.get_StockGondola()) + 2

                    # Como hay falta de producto en la Góndola, tenemos que conectarnos con el Depósito:

                    if self.__deposito.hayStock(producto):

                        # print (f'[Inventario] Buscando las {unidades_a_añadir} unidades en el Depósito...\n')

                        # Esta función nos devuelve un boolean. Si es True:

                        unidades_añadidas = self.__deposito.extraerUnidades(
                            producto, unidades_a_añadir)

                        # Extraemos las unidades del depósito y se las sumamos al stock viejo. Así cuando volvemos a 'settear' el stock no eliminamos las unidades que ya estaban.
                        nuevostock_gondola = producto.get_StockGondola() + unidades_añadidas

                        # Este no recordamos que nos haya traído algún problema cuando corrimos el main, pero, por si acaso, le agregamos ese int.
                        producto.set_StockGondola(int(nuevostock_gondola))

                        # Actualizamos la cantidad de unidades recibidas del Depósito en el stock ya presente de la Góndola.

                        # print(f"[Inventario] Se han repuesto {unidades_añadidas} unidades a la Góndola. El stock actual de este producto en la Góndola es: {producto.get_StockGondola()}.\n")

                        codigo = producto.get_Codigo()
                        # Tenemos que acceder al nuevo valor del diccionario. Si no encuentra un código, Pyhton devuelve 0.

                        # Como lo pusimos como atributo privado tuvimos que aprneder cómo acceder a él:
                        # Nuevamente usamos la función get que explicamos anteriormente

                        stock_restante_deposito = self.__deposito._Deposito__stockReserva.get(
                            codigo, 0)

                        # Si con toda esta movida de productos se bajo la cantidad mínima de ítems en el Depósito:
                        if stock_restante_deposito < producto.get_UmbralMinDeposito():
                            self.generarPedido(producto)

                        self.monitorearStock(producto)
                        # Acá volvemos a revisar el stock para ver si todo se repuso bien

                        # Si el boolean es False:
                    else:
                        # print(f"[Inventario] Cantidad de unidades menores al umbral mínimo del producto {producto.get_Nombre()} en el Depósito . Se contactará al Proveedor.\n")
                        self.generarPedido(producto)

                else:
                    pass

            else:
                raise ObjetooClaseVaciaError

        except ObjetooClaseVaciaError as e:
            print('[Inventario] Error. Producto Vacío.\n', e)
            raise

    def generarPedido(self, producto: Producto):

        try:
            if producto is not None:
                cantidad_a_pedir = producto.get_UmbralMinDeposito() + 2
                # Nuevamente pedimos la cantidad de umbral mínimo + 2 unidades para estar seguras.

                # print(f"[Inventario] Se ha solicitado el producto {producto.get_Marca()} - {producto.get_Nombre()}, por {cantidad_a_pedir} unidades al Proveedor.\n")

                # Hacemos el Pedido llamando a las clases correspondientes:
                pedido_0 = Pedido()
                pedido_0.actualizarStock(
                    producto, cantidad_a_pedir, self.__deposito)
                self.__proveedor.recibirPedido(pedido_0)

            else:
                raise ObjetooClaseVaciaError

        except ObjetooClaseVaciaError as e:
            print('[Inventario] Error. El producto está vacío.\n', e)
            raise

    def darOk(self):
        self.__pedido.actualizarStock(self.__deposito)
