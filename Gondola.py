from Producto import Producto
from Tablet import Tablet
from Inventario import *
from Deposito import *
from ErroresPersonalizados import ObjetooClaseVaciaError

# En el UML la Controladora estaba relacionada a la clase Góndola, pero cuando desarrollamos las funciones no nos pareció útil.


class Gondola:

    def __init__(self, tablet: Tablet, id: str, inventario: Inventario):

        self.__tablet = tablet
        self.__id = id
        self.__inventario = inventario

        self.__sensorActivado = True

# Las funciones 'get' necesarias para acceder a los atributos privados:

    def get_id(self):
        return self.__id

    def set_id(self, nuevo_ID: str):
        self.__id = nuevo_ID

    def get_tablet(self):
        return self.__tablet

    def get_inventario(self):
        return self.__inventario

    def get_sensor(self):
        return self.__sensorActivado

    def detectarProducto(self, lista: list):
        # Agregamos '[Gondola]' a los print para que, cuando corramos el programa, podamos saber qué clase está trabajando en ese instante.
        if self.get_sensor() == True:

            # Si la lista tiene elementos, significa que "hay productos encima":
            if len(lista) > 0:

                # Para ponerle el nombre a la mini góndola solo tomamos el primer producto para ayudarnos.
                # En el main cada clase de producto se titula, por ejemplo, Góndola Galletita. Acá optamos por crear 'mini góndolas' que especifican también la marca del producto.
                # Se puede pensar como las filas de la góndola: la primera fila es Oreo, la segunda Chocolinas y la tercera Tortitas.

                primer_producto = lista[0]

                # Esto es para acceder a las funciones de producto.
                primer_producto: Producto

                # Los ID van a ser por ejemplo: GALLETITAS_Oreo
                nuevo_id = (
                    f"Góndola {primer_producto.clase.upper()}_{primer_producto.get_Marca()}")

                self.set_id(nuevo_id)

                self.__tablet.set_GondolaID(nuevo_id)

                print(
                    f'\n[Góndola] El sensor detectó productos encima. Configurando Mini Góndola ID: {self.get_id()}.\n')

            else:
                print('[Góndola] El sensor no detectó ningún producto encima.\n')
                return

    def actualizarCantidadDeStock(self, producto: Producto):

        try:
            if producto is not None:
                stock = producto.get_StockGondola()

                if stock >= 1:
                    # Restamos del stock de la Góndola el único producto que fue seleccionado:
                    nuevo_stock = stock - 1

                    # Actualizamos el stock del producto:

                    # Decidimos que el usuario no vea estos prints ya que no tiene sentido que se entere cómo funciona el detrás del supermercado.
                    # Aunque fueron muy útiles en las corridas del programa para notar errores.

                    producto.set_StockGondola(nuevo_stock)
                    # print(f'[Góndola] Se ha actualizado el stock de góndola de {producto.get_Nombre()} a {producto.get_StockGondola()} unidades.\n')

                    if nuevo_stock == 0:
                        self.__inventario.faltaProductoenGondola(producto)
                        # print(f'[Góndola] Se ha solicitado reposición del producto {producto.get_Nombre()} al Inventario.\n')

                elif stock == 0:
                    producto: Producto
                    self.__inventario.faltaProductoenGondola(producto)
                    # print(f'[Góndola] Se ha solicitado reposición del producto {producto.get_Nombre()} al Inventario.\n')

            else:
                raise ObjetooClaseVaciaError

        except ObjetooClaseVaciaError as e:
            print('[Góndola] Error. Producto vacío.\n', e)
            raise

# En el UML habíamos agregado la función de mostrar promociones, pero decidimos que esto se imprima en una de las secciones del Main.
