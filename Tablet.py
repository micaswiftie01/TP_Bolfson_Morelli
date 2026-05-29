from Producto import Producto
from Producto import *
from ErroresPersonalizados import *
from Liquidos import *
from CortePorUnidad import *
from Facturas import *
from Suplementos_de_Vitaminas import *
from Carniceria import *
from Panaderia import *
from Galletitas import *


class Tablet:

    def __init__(self, gondolaID: str):

        self.__gondolaID = gondolaID

        self.__listaPromociones = []

        self.__cantidadPromociones = 0

    def get_GondolaID(self):
        return self.__gondolaID

    def set_GondolaID(self, nuevo_ID: str):
        self.__gondolaID = nuevo_ID

    def get_CantidadPromociones(self):
        return self.__cantidadPromociones

    def mostrarInformacion(self, producto: Producto):

        # Agregamos '[Tablet]' a los print para que, cuando corramos el programa, podamos saber qué clase está trabajando en ese instante.

        try:
            if producto is not None:
                print('\n')
                print(f"[Tablet] Mini Góndola ID: {self.__gondolaID}\n")

                print(f"[Tablet] Información del producto: ")
                print(f"[Tablet] Nombre: {producto.get_Nombre()}")
                print(f"[Tablet] Marca: {producto.get_Marca()}")
                print(f"[Tablet] Precio: {producto.get_Precio()}")

                print(f"[Tablet] Stock Góndola: {producto.get_StockGondola()}")
                print(
                    f"[Tablet] Stock Depósito: {producto.get_StockDeposito()}")

                # Al usuario verdaderamente no le debería interesar los umbrales mínimos.
                # Sí imprimimos el stock para que cuando lo corramos en clase podamos verificar que se actualizan correctamente.

                # print( f"[Tablet] Umbral Mínimo Góndola: {producto.get_UmbralMinimoGondola()}")
                # print(f"[Tablet] Umbral Mínimo Góndola: {producto.get_UmbralMinimoGondola()}")

                # Llamamos a las funciones necesarias para imprimir los atributos específicos de cada clase hija de Producto.

                if producto.clase.lower() == "liquidos":
                    self.mostrarCantidadLiquidos(producto)

                if producto.clase.lower() == "carniceria":
                    self.mostrarPesoRealyCorte(producto)

                if producto.clase.lower() == "facturas":
                    self.mostrarPrecioPorUnidadFactura(producto)

                if producto.clase.lower() == "corteporunidad":
                    self.mostrarPrecioUnidadCorte(producto)

                if producto.clase.lower() == "suplementos vitaminas":
                    self.mostrarVitaminas(producto)

                if producto.clase.lower() == "panaderia":
                    self.mostrarCantidadBolsones(producto)

                if producto.clase.lower() == "galletitas":
                    self.mostrarTipoGalletita(producto)

                print('\n')
            else:
                raise ObjetooClaseVaciaError

        except ObjetooClaseVaciaError as e:
            print('[Tablet] Error. Producto vacío.\n', e)
            raise

    def mostrarCantidadLiquidos(self, producto: Liquidos):
        cantidad = producto.getCantidadLitros()
        print(f"[Tablet] Contenido (litros): {cantidad}")

    def mostrarPrecioUnidadCorte(self, producto: CortePorUnidad):
        print(
            f"[Tablet] Cantidad de unidades en un paquete: {producto.getUnidades()}")
        print(F"[Tablet] Precio por unidad: {producto.CalcularPrecioUnidad()}")

    def mostrarPrecioPorUnidadFactura(self, producto: Facturas):
        # La anterior (Corte por Unidad) tenía la función en su clase, acá la establecemos ahora pero no hay diferencia alguna:

        precio_unidad = producto.get_Precio()/producto.getCantidadFactura()
        precio = round(precio_unidad, 2)
        print(f'[Tablet] Unidades: {producto.getCantidadFactura()}')
        print(
            f"[Tablet] El precio por unidad es: {precio}.\n")

    def mostrarVitaminas(self, producto: Suplementos_de_Vitaminas):
        print(
            f"[Tablet] Cantidad de suplementos: {producto.getCantidadUnidad()}")
        print(f"[Tablet] Tipo de Vitamina: {producto.getTipoVitamina()}")

    def mostrarPesoRealyCorte(self, producto: Carniceria):
        peso_real = producto.getPesoReal()
        print(f"[Tablet] Peso real: {peso_real} kg")

        corte = producto.getCorte()
        print(f"[Tablet] Corte de carne: {corte}")

        # El TP pide indicar precio por Kilo: Ya lo pasamos nosotras como dato en el main, pero es por si cometimos algún error.
        precio_1kg = (producto.get_Precio())/producto.getPesoReal()

        # Lo redondeamos por estética aunque sabemos que en la vida real esto no sucede.
        precio_2 = round(precio_1kg, 2)
        print(
            f"[Tablet] Precio 1kg del corte de {producto.getPesoReal()} kg: {precio_2} pesos")

    def mostrarCantidadBolsones(self, producto: Panaderia):
        print(
            f'[Tablet] Cantidad de bolsones: {producto.getCantidadBolsones()}')
        print(f'[Tablet] Tipo de pan: {producto.getTipoPan()}')

    def mostrarTipoGalletita(self, producto: Galletitas):
        print(f'[Tablet] Tipo de galletita: {producto.getTipoGalletita()}')
# En el UML habíamos agregado métodos como agregarNuevaPromocion(), pero la consigna del TP no lo pide.
# Además, decidimos que por estética imprimir un único mensaje cuando se visualice el carrito de las promociones aplicadas.
