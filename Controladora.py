from Producto import *
from Inventario import *
from Deposito import *
from ErroresPersonalizados import *
from Carniceria import *


class Controladora_Central:

    def __init__(self, inventario: Inventario):

        self.__inventario = inventario
        # Creamos un diccionario que tenga el código y el precio del producto

        self.__diccionario_de_precios = {}

    def obtener_peso_real(self, producto: Carniceria):

        # En el main ya le pedimos que pese el corte de carne y lo guardamos como atributo al producto.
        peso_real = producto.getPesoReal()
        return peso_real

    def obtenerPrecio(self, producto: Producto, precio_real: float | int):

        # El precio puede ser int o float, entonces Python permite poniendo '|' que sea cualquiera de ambas.
        try:
            # Evitamos alguna referencia nula y nos aseguramos que el precio no sea negativo
            if producto is not None:
                if precio_real >= 0 or precio_real >= 0.0:

                    # El diccionario solo contiene el código del producto y su respectivo precio. En el main cada ítem tiene un código distinto.
                    self.__diccionario_de_precios[producto.get_Codigo(
                    )] = producto.get_Precio()

                    if producto.clase.lower() in ["galletitas", "papeleria", "perfumeria", "facturas", "fiambre", "corteporunidad", "panaderia", "verduleria", "liquidos", "suplemento vitaminas"]:
                        precioUnitario = producto.get_Precio()
                        return precioUnitario

                    # En el main pedimos que lo pesen:
                    elif producto.clase.lower() in ["carniceria"]:
                        peso = self.obtener_peso_real(producto)
                        precio_medida = producto.get_Precio()*peso
                        return precio_medida

                    # Si llega a haber algún error en lo de ver la clase, hacemos que el precio del producto sea 0.
                    else:
                        print(
                            '[Controladora Central] Error en intentar obtener el precio. Se devolverá 0 pesos.\n')
                        return 0
                else:
                    raise CantidadNegativaError
            else:
                raise ObjetooClaseVaciaError

        except CantidadNegativaError as e:
            print('[Controladora Central] Error en intentar obtener el precio.\n', e)
            raise
        except ObjetooClaseVaciaError as e:
            print('[Controladora Central] Error en intentar obtener el precio.\n', e)
            raise
# La lista para poder usar las funciones tiene que tener los atributos de cualquier clase hija de Productos:

    def calcular_precio_final(self, lista_productos: list[Producto]):

        lista_gall = []
        lista_liq = []
        lista_per = []

        # Las promociones se aplican a tres clases: Galletitas, Líquidos y Pefumería. Creamos 3 listas distintas.
        precio_no_final = 0

        for producto in lista_productos:
            clase_actual = producto.clase.lower()

            if clase_actual == 'galletitas':
                lista_gall.append(producto)

            elif clase_actual == 'liquidos':
                lista_liq.append(producto)

            elif clase_actual == 'perfumeria':
                lista_per.append(producto)

            precio_no_final += producto.get_Precio()

        promo1 = self.calcular_promocion_gall(lista_gall)
        promo2 = self.calcular_promocion_liq(lista_liq)
        promo3 = self.calcular_promocion_perfumeria(lista_per)

        # El precio total va a ser el precio - la suma de todas las promociones (plata ahorrada)
        precio_total = precio_no_final - (promo1 + promo2 + promo3)
        return precio_total

    def calcular_promocion_gall(self, lista_gall: list[Producto]):

        # En una de las clases prácticas habíamos acordado que o hacíamos esta promoción con la misma galletita (código) o con cualquier galletita pero la más cara.
        # Optamos por la primera opción:

        # La función de promoción de galletitas recorre la lista que le pasamos y genera otra lista pero con los códigos.
        # Después creamos un diccionario que va a tener el código y todos los productos que compartan este atributo; o sea, la misma galletita (sabor, marca, etc.).
        # Para el 2x1 claramente necesitamos que haya al menos dos unidades, por eso hacemos lo de >= 2.
        # Usamos la función de Python de división entera. Con los productos impares, ejemplo: 3//2 = 1, esto significa que solo hay 1 promoción.
        # Después tomamos el precio de la primera galletita de la lista y hacemos los cálculos.

        lista_codigos = []
        lista_ = {}
        descuento_ = 0

        for producto in lista_gall:
            if producto.get_Codigo() not in lista_codigos:
                lista_codigos.append(producto.get_Codigo())

        for cod in lista_codigos:
            lista_[cod] = []

            for product in lista_gall:

                if cod == product.get_Codigo():
                    lista_[cod].append(product)

        precio_promocion = {}

        for codig in lista_codigos:

            if len(lista_[codig]) >= 2:

                cantidad_productos = len(lista_[codig])

                if cantidad_productos >= 2:

                    unidades_desc = cantidad_productos // 2

                    precio_producto = lista_[codig][0].get_Precio()

                    promo = precio_producto * unidades_desc

                    descuento_ += promo

        return descuento_

    def calcular_promocion_liq(self, lista_liq: list[Producto]):

        lista_marcas = []

        lista_ = {}
        promo = 0

        for liquido in lista_liq:
            if liquido.get_Marca() not in lista_marcas:
                lista_marcas.append(liquido.get_Marca())

        for marca in lista_marcas:
            lista_[marca] = []

            for product_1 in lista_liq:

                if marca == product_1.get_Marca():
                    lista_[marca].append(product_1)

        promo = 0

        for marca in lista_marcas:
            cantidad_productos = len(lista_[marca])
            unidades_con_descuento = cantidad_productos // 2

            if unidades_con_descuento > 0:

                lista_precios = []
                for p in lista_[marca]:
                    p: Producto
                    lista_precios.append(p.get_Precio())

                #  ordenamos de menor a mayor
                lista_precios.sort()

                # ordenamos los productos usando esos precios
                lista_ordenada = []
                for precio in lista_precios:
                    for p in lista_[marca]:
                        if p.get_Precio() == precio and p not in lista_ordenada:
                            lista_ordenada.append(p)
                            break

                lista_[marca] = lista_ordenada

                # usamos la mitad más barata para calcular eldescuento
                lista_menor = lista_[marca][:unidades_con_descuento]

                for producto_a_descontar in lista_menor:
                    producto_a_descontar: Producto
                    precio_desc = producto_a_descontar.get_Precio() * 0.3
                    promo += precio_desc

        return promo

    def calcular_promocion_perfumeria(self, lista_per: list[Producto]):

        tot_desc = 0

        for producto in lista_per:
            _precio = producto.get_Precio() / 2
            tot_desc += _precio

        return tot_desc

    def imprimir_prints(self, lista_productos: list[Producto]):

        # Queremos que el anuncio de promoción se imprima una única vez. O sea que no se repita cada vez que agregamos un producto.
        # Entonces tuvimos que crear toda una nueva función y, como la vamos a llamar desde Carrito, solo le vamos a poder pasar la lista de ítems escaneados.
        galletitas_1 = 0
        liquidos_1 = 0
        perfumeria = False

        for item in lista_productos:
            clase_actual = item.clase.lower()
            if clase_actual == "galletitas":
                galletitas_1 += 1
            if clase_actual == "liquidos":
                liquidos_1 += 1
            if clase_actual == "perfumeria":
                perfumeria = True

        if galletitas_1 >= 2:
            print(
                'PROMOCIÓN: ¡Se ha aplicado la promoción 2x1 en la Góndola GALLETITAS!\n')

        if liquidos_1 >= 2:
            print(
                'PROMOCIÓN: ¡Se ha aplicado la promoción de 30 porciento de descuento en la segunda unidad en la Góndola LÍQUIDOS!\n')

        if perfumeria:
            print(
                'PROMOCIÓN: ¡Se ha aplicado la promoción de 50 porciento en la Góndola PERFUMERÍA!\n')
