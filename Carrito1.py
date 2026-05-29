# Importamos todas las clases que vamos a posiblemente emplear:
from Producto import Producto
from Controladora import Controladora_Central
from Tablet import Tablet
from Inventario import *
from Deposito import *
from Gondola import Gondola
from ErroresPersonalizados import ObjetooClaseVaciaError
# En el UML el Carrito solo 'recibía' dos flechas, pero optamos por hacer uso de más clases.


class Carrito:

    def __init__(self, controladora: Controladora_Central, tablet: Tablet, inventario: Inventario, gondola: Gondola):

        self.__precioTotal = 0.0

        # Esta va a ser la lista de productos que el carrito escanee y que se use en el main.
        # Cami nos explicó que con la función que introdujimos abajo esta lista se va a ir actualizando, lo cual va a facilitar imprimirla cuando el usuario lo desee.
        self.__itemsEscaneados = []

        self.__controladora = controladora
        self.__tablet = tablet
        self.__inventario = inventario
        self.__gondola = gondola
# Hacemos los get de todos los atributos privados por si queremos emplearlos luego:

    def get_ItemsEscaneados(self):
        return self.__itemsEscaneados

    def get_PrecioTotal(self):
        return self.__precioTotal
# En el UML solo habíamos establecido  cuatro funciones y, cuando empezamos a desarrollar el main, decidimos que  necesitabamos las últimas 2:

    def elegirProducto(self, producto: Producto):

        # Agregamos '[Carrito]' a los print para que, cuando corramos el programa, podamos saber qué clase está trabajando en ese instante.

        try:
            # Por si llega a haber un error no previsto y alguna de las clases está vacía, nos ahorramos un problema en el programa:
            if self.__tablet is not None:
                if self.__inventario is not None:

                    # Sabemos que a medida que el usuario compre productos, el stock va a variar. Obtenemos la última actualización:
                    stock = producto.get_StockGondola()

                    # Como en el main llamamos a Carrito por UNA unidad, el stock debe ser 1 o mayor.
                    if stock >= 1:
                        # Como es solo UN producto, solo le restamos una unidad al stock actual.

                        # Ya teníamos un método de Góndola que hacía esto:
                        self.__gondola.actualizarCantidadDeStock(producto)

                        # Mostramos la información pedida por el TP y agregamos el producto a la lista.
                        print(
                            "[Carrito] Se ha agregado al Carrito el siguiente producto: ")

                        self.__itemsEscaneados.append(producto)
                        self.__tablet.mostrarInformacion(producto)
                        self.mostrarPrecioFinal()

                    elif stock == 0:
                        self.__inventario.faltaProductoenGondola(producto)

                        # Decidimos que si no hay stock, en vez de eliminar el producto del carrito, llamemos al inventario para solucionar la situación.
                        # De esta forma, el usuario puede comprar todo lo seleccionado.
                        # Una vez que se actualiza el stock, el producto entra al nuevo 'if' (abajo) y va a ser comprado.

                        stock = producto.get_StockGondola()
                        if stock >= 1:
                            print(
                                "[Carrito] Stock actualizado. Se ha agregado al Carrito el siguiente producto: ")

                            self.__itemsEscaneados.append(producto)
                            self.__tablet.mostrarInformacion(producto)
                            self.mostrarPrecioFinal()
                        else:
                            print(
                                '[Carrito] Error en la actualización del stock. Se eliminará el producto {producto.get_Nombre()} del carrito...\n')
                            self.deseleccionarProducto(producto)

                        # Acá ya sería el stock actualizado por la función del inventario.

                        # No nos pareció necesario que el usuario sepa estas cosas, pero estos prints fueron útiles para verificar que se actualicen los stocks.

                        # print(f'[Carrito] Estimado cliente, lastimamos informarle que no hay stock del producto {producto.get_Nombre()} en la Góndola.\n')

                        # print('[Carrito] Aguarde unos instantes...\n')

                        # print('[Carrito] ¡Ya se ha actualizado el stock de la góndola! El producto ha sido añadido al Carrito.\n')

                        # Cuando compras online en la esquina derecha siempre te muestran la cantidad de productos en tu carrito:
                        print(
                            f'[Carrito] Hay {len(self.__itemsEscaneados)} productos en el carrito.\n')

                        # Si por alguna razón el programa se corre erróneamente, evitamos propagar el error con este 'else':

                    else:
                        print(
                            f'[Carrito] Error en la actualización del stock. Se eliminará el producto {producto.get_Nombre()} del carrito...\n')
                        self.deseleccionarProducto(producto)

                else:
                    raise ObjetooClaseVaciaError
            else:
                raise ObjetooClaseVaciaError
        except ObjetooClaseVaciaError as e:
            print('[Carrito] Error. Atributo/s vacío/s.\n', e)
            raise

    def deseleccionarProducto(self, producto: Producto):

        # Hacemos uso de la función que ya viene en Python de 'remove':

        if producto in self.__itemsEscaneados:
            self.__itemsEscaneados.remove(producto)

            # Como en la función anterior solo le restamos un 1 al stock de góndola, devolvemos la unidad que le quitamos:
            stock_actualizado = producto.get_StockGondola() + 1
            producto.set_StockGondola(stock_actualizado)

            print(
                f"\n[Carrito] El Producto {producto.get_Nombre()} ha sido exitosamente eliminado del Carrito.\n")

            # También mostramos el precio:
            self.mostrarPrecioFinal()

    def calcularPrecioFinal(self):
        # Hacemos uso de la función de la Controladora Central:
        precio = self.__controladora.calcular_precio_final(
            self.__itemsEscaneados)
        return precio

    def mostrarPrecioFinal(self):
        # Recordemos que la función tiene un return:
        precio_total = self.calcularPrecioFinal()

        # Optamos por redondear el precio para que no haya decimales absolutos. Sabemos que en la realidad los precios no suelen ser redondeados.
        precio_total_1 = round(precio_total, 3)

        print(
            f'[Carrito] Cantidad de elementos en el Carrito: {len(self.__itemsEscaneados)}.\n')

        print(f'[Carrito] Precio total del Carrito: {precio_total_1} pesos.\n')

    def imprimirListaCarrito(self):
        return self.__itemsEscaneados
        # Nos explicaron lo de el 'super str' y desarrollamos lo que entendimos en el main.

    def imprimirPromociones(self):
        return Controladora_Central.imprimir_prints(Controladora_Central, self.__itemsEscaneados)
