
from Producto import *
from Carrito1 import Carrito
from Controladora import *
from Gondola import *
from Inventario import *
from Deposito import *
from Pedido import *
from Proveedor import *
from Tablet import *
from ErroresPersonalizados import *
from Proveedor import *
from Galletitas import *
from Carniceria import *
from CortePorUnidad import *
from Facturas import *
from Fiambreria import *
from Liquidos import *
from Panaderia import *
from Papeleria import *
from Perfumeria import *
from Suplementos_de_Vitaminas import *
from Verduleria import *


import sys

# Ya que en el main vamos a usar varias veces la línea de elegir alguna opción. Decidimos hacer funciones ya establecidas para que el main no sea tan repetitivo.


def opcion_debe_ser_entera(primer_num, ultimo_num):
    while True:
        try:
            opcion = input('Cliente, seleccione una opción númerica: ').strip()
            opcion = int(opcion)
            if primer_num <= opcion <= ultimo_num and type(opcion) == type(1):
                return opcion
            else:
                raise OpcionInvalidaError
        except OpcionInvalidaError as e:
            print('Error. Opción inválida. Reintentar.\n', e)
        except ValueError as e:
            print('Error. Opción inválida.\n', e)


def opcion_elegir_cantidad():
    while True:
        try:
            opcion = input(
                'Cliente, ¿Cuántas unidades desea agregar del producto seleccionado? ').strip()

            # Ponemos un máximo de 15 unidades que pueden ser pedidas al 'mismo instante' para que no se puedan demandar 10000 y se ralentize el programa.
            opcion = int(opcion)

            if type(opcion) == type(1):
                return opcion
            elif opcion > 15:
                print(
                    '\nCliente, el máximo de unidades que pueden ser añadidas al mismo instante es de 15 ítems.\n')
                raise OpcionInvalidaError
            else:
                raise OpcionInvalidaError

        except OpcionInvalidaError as e:
            print('[Cantidad Productos] Error. Opción inválida. Reintentar.\n', e)

        # Cuando corrimos el programa nos dimos cuenta que si ponías 17,5 te saltaba el ValueError:
        except ValueError as e:
            print(
                '[Cantidad Productos] Error. Opción inválida con coma o punto. \n', e)


def realizar_pago():

    while True:
        try:
            print('\n')
            opcion = input(
                'Cliente, por favor ingrese los 8 números de su tarjeta: ')
            opcion = opcion.strip()

            codigo = input(
                'Cliente, por favor ingrese los 3 números de su código de seguridad: ')
            codigo = codigo.strip()

            if len(opcion) == 8 and len(codigo) == 3:
                if opcion.isdigit() and codigo.isdigit():
                    opcion_int = int(opcion)
                    codigo_int = int(codigo)
                    return True
                else:
                    raise OpcionInvalidaError
            else:
                raise OpcionInvalidaError
        except OpcionInvalidaError as e:
            print('[Pago] Error. Opción inválida. Reintentar.\n', e)
        except ValueError as e:
            print('[Pago] Error. Números con coma o punto.\n', e)


def peso_real_Kg(peso):
    # Antes le pedíamos al usuario que ingrese en kg, pero como imprimimos la lista de productos en gramos es más fácil que lo haga en esta unidad:
    peso = peso*1000
    while True:
        print('\n')
        try:
            opcion = input(
                'Cliente, por favor acerquese a la balanza e ingrese el peso real en gramos del corte seleccionado (1 unidad - usar punto): ').strip()
            # Para que Python tome el float tiene que haber punto en vez de coma
            opcion = opcion.replace(',', '.')
            opcion = float(opcion)

            # En nuestros ejemplos los cortes de carne no se pasaban del kilo (1000 gramos), entonces sabemos que debe ser menor a 1kg.
            # Asimismo, sabemos que como mucho pueden variar 200 gramos.

            if type(opcion) == type(1.2) or type(opcion) == type(1):
                if 0 < opcion <= 1000 and abs(opcion-(peso)) <= 200:
                    # Lo pasamos a kilos nosotras
                    kilos = opcion/1000
                    return kilos
                else:
                    raise OpcionInvalidaError
            else:
                raise OpcionInvalidaError
        except OpcionInvalidaError as e:
            print('[Pago] Error. Opción inválida. Reintentar.\n', e)


def menu():
    deposito = Deposito()
    proveedor = Proveedor()
    pedido = Pedido()
    inventario = Inventario(deposito, proveedor, pedido)
    controladora = Controladora_Central(inventario)

    # En el main al principio imprimíamos varíos mensajes de cada clase para poder identificar los errores. Ahora el usuario no lo verá.

    # Le tenemos que pasar algún string general porque sino no podemos usar la clase (el ID es atributo). Después esto se modifica.
    id_0 = "GONDOLA_General"
    tablet = Tablet(id_0)
    gondola = Gondola(tablet, id_0, inventario)

    carrito_compras = Carrito(controladora, tablet, inventario, gondola)

    # Antes teníamos los productos dentro de los if opción == oreo, pero esto hacía que los stocks se pusieran nuevamente en su valor original.
    # Así que los posicionamos antes del While True y funcionó.

    # Productos (línea 120-248): Son 3 productos por clase.

    oreo = Galletitas(1000, 'Oreo', 'Oreo Golden',
                      2937, 5, 8, 13, 17, 'Dulces')
    # Esto va al diccionario del depósito
    deposito.añadirUnidades(oreo, 8)

    chocolinas = Galletitas(
        1001, 'Chocolinas', 'Chocolinas Originales', 1909.07, 14, 7, 11, 21, 'Dulces')
    deposito.añadirUnidades(chocolinas, 7)

    tortitas = Galletitas(1002, 'Tortitas', 'Tortitas Black',
                          1468.52, 3, 11, 6, 7, 'Dulce')
    deposito.añadirUnidades(tortitas, 11)

    jamon_cocido = Fiambreria(
        2000, 'Bocatti', 'Jamón Cocido Feteado', 5660, 4, 4, 11, 12, 'Jamón')
    deposito.añadirUnidades(jamon_cocido, 4)

    jamon_vegano = Fiambreria(
        2001, 'Felices Las Vacas', 'Jamón en Fetas Vegano sin TACC', 5200.15, 5, 2, 29, 12, 'Jamón Vegano')
    deposito.añadirUnidades(jamon_vegano, 2)

    queso_vegano = Fiambreria(
        2002, 'Felices Las Vacas', 'Queso Muzzalmendra', 3540, 1, 1, 4, 4, 'Queso Vegano')
    deposito.añadirUnidades(queso_vegano, 1)

    cuaderno = Papeleria(3000, 'Avon', 'Cuaderno Avon Rayado',
                         2118.13, 3, 2, 9, 11, 'Cuaderno')
    deposito.añadirUnidades(cuaderno, 2)

    wicked = Papeleria(
        3001, 'Mooving', 'Cuaderno Mooving Wicked Rayado', 14148.29, 6, 6, 5, 5, 'Cuaderno')
    deposito.añadirUnidades(wicked, 6)

    notas = Papeleria(3002, 'Post-it', 'Notas Adhesivas Post-it Flúor',
                      4200, 1, 1, 11, 3, 'Notas Adhesivas')
    deposito.añadirUnidades(notas, 1)

    sab1 = Perfumeria(4000, 'Sweet Tooth by Sabrina Carpenter',
                      'Sweet Tooth', 74950.13, 3, 3, 5, 5, 0.075)
    deposito.añadirUnidades(sab1, 3)

    sab2 = Perfumeria(4001, 'Sweet Tooth by Sabrina Carpenter',
                      'Me Espresso', 81568.12, 2, 1, 6, 7, 0.075)
    deposito.añadirUnidades(sab2, 1)

    tay = Perfumeria(4002, 'Taylor Swift WonderStruck',
                     'WonderStruck', 28000, 13, 13, 21, 21, 0.01)
    deposito.añadirUnidades(tay, 13)

    cafe = Liquidos(5000, 'Nescafé', 'Cafe Latte', 3189, 4, 5, 9, 10, 0.27)
    deposito.añadirUnidades(cafe, 5)

    te = Liquidos(5001, 'Cuarto Creciente',
                  'Jugo Té Negro y Durazno', 2004.97, 5, 5, 3, 3, 0.5)
    deposito.añadirUnidades(te, 5)

    soda = Liquidos(5002, 'Milkis', 'Soda Cremosa de Uva',
                    3025.01, 5, 6, 2, 2, 0.25)
    deposito.añadirUnidades(soda, 6)

    vit_D = Suplementos_de_Vitaminas(
        6000, 'Natuli', 'Vitamina D', 4150, 3, 2, 5, 6, 'D', 30)
    deposito.añadirUnidades(vit_D, 2)

    vit_B12 = Suplementos_de_Vitaminas(
        6001, 'Now', 'Vitamina B12', 25563.10, 4, 4, 12, 3, 'B12', 100)
    deposito.añadirUnidades(vit_B12, 4)

    multi = Suplementos_de_Vitaminas(
        60002, 'ENA', 'Multivitaminico Mujer', 14113, 6, 3, 12, 3, 'Multivitaminico', 30)
    deposito.añadirUnidades(multi, 3)

    cho_1 = CortePorUnidad(
        7000, 'VeggieLand', 'Chorizo Vegano', 6400, 3, 3, 2, 2, 2)
    deposito.añadirUnidades(cho_1, 3)

    cho_2 = CortePorUnidad(7001, 'Happyvore Gourmet Vegetable',
                           'Chorizo Vegano', 12483.15, 5, 5, 13, 12, 1)
    deposito.añadirUnidades(cho_2, 5)

    mor = CortePorUnidad(
        7002, 'Vegantime', 'Morcilla Vegetal', 2200, 13, 13, 11, 11, 2)
    deposito.añadirUnidades(mor, 13)

    fina = Facturas(7000, 'Coratina', 'Factura Fina de Almendras',
                    6776.12, 13, 12, 13, 13, 'Fina', 3)
    deposito.añadirUnidades(fina, 12)

    cro = Facturas(7001, 'Ayulem', 'Croissant Vegana',
                   1200, 11, 2, 11, 11, 'Croissant', 2)
    deposito.añadirUnidades(cro, 2)

    fact_mem = Facturas(7002, 'Olive', 'Factura Membrillo Gluten Free',
                        2137.71, 1, 1, 3, 3, 'Factura Membrillo', 1)
    deposito.añadirUnidades(fact_mem, 1)

    inte = Panaderia(10000, 'Val Maria', 'Pan Integral Vegano',
                     4000, 11, 11, 11, 11, 'Integral', 1, 0.4)
    deposito.añadirUnidades(inte, 11)

    queso = Panaderia(10001, 'Bio', 'Pan de Queso Vegano',
                      5500, 7, 8, 9, 10, 'Pan de Queso', 1, 0.4)
    deposito.añadirUnidades(queso, 8)

    bag = Panaderia(10002, 'Schnitzer', 'Baguette Clásica Orgánica',
                    8000, 1, 2, 3, 4, 'Baguette', 1, 0.36)
    deposito.añadirUnidades(bag, 2)

    man = Verduleria(11000, 'Frutería ByM',
                     'Manzana Verde', 3200, 11, 12, 14, 12)
    deposito.añadirUnidades(man, 12)

    ceb = Verduleria(11001, 'Verdulería ByM', 'Cebolla Verde', 800, 1, 2, 3, 4)
    deposito.añadirUnidades(ceb, 2)

    broc = Verduleria(11002, 'Verdulería ByM', 'Brocolli', 2500.5, 1, 1, 4, 4)
    deposito.añadirUnidades(broc, 1)

    hamb = Carniceria(8000, 'Burganas', 'Hamburguesas Veganas de Espinaca',
                      5000, 13, 13, 11, 11, 10870, 0, 'Hamburguesas')
    deposito.añadirUnidades(hamb, 13)

    picada = Carniceria(8001, 'Leaf Co.', 'Carne Picada Vegana',
                        8042, 12, 2, 11, 11, 20105, 0, 'Picada')
    deposito.añadirUnidades(picada, 2)

    chu = Carniceria(8002, 'Green Dragon', 'Churrasco Vegano de Seitán',
                     5200.012, 3, 3, 11, 2, 10400.24, 0, 'Churrasco')
    deposito.añadirUnidades(chu, 3)

    print('\n¡BIENVENIDO/A al Supermercado Bolfson-Morelli!\n')

    while True:

        print('\nMENÚ PRINCIPAL:\n')

        print('1) Comprar')
        print('2) Ver Carrito de Compras')
        print('3) Finalizar Compra y Realizar Pago')
        print('4) Salir Sin Comprar\n')

    # Verificamos que la opción seleccionada sea coherente:
        opcion_1 = opcion_debe_ser_entera(1, 4)
        print('\n')

# Parte 4: Salir del Programa sin comprar nada
        if opcion_1 == 4:
            print(
                'Ha decidido no comprar ningún producto. ¡Lo/a esperamos para su próxima visita!')
            print('Saliendo del Supermercado Bolfson-Morelli...\n')

        # Esta función la habíamos aprendido para el TP de IRI; es útil para cerrar el programa totalmente.
            sys.exit()

# Parte 1: Comprar
        if opcion_1 == 1:
            usuario_activo = True
            while usuario_activo:
                print(
                    'Góndola de Productos del Supermercado Bolfson-Morelli: \n'.upper())

                print('1) Galletitas')
                print('2) Fiambrería')
                print('3) Papelería')
                print('4) Perfumería')
                print('5) Líquidos')
                print('6) Sumplementos de vitaminas')
                print('7) Chorizo y/o Morcilla')
                print('8) Otros Cortes de Carne')
                print('9) Facturas')
                print('10) Panadería')
                print('11) Verdulería')
                print('12) Volver hacia el Menú Principal')
                print('\n')

                producto = opcion_debe_ser_entera(1, 12)
                print('\n')

            # Si el usuario quiere volver hacia atrás
                if producto == 12:
                    usuario_activo = False
                    continue

            # Ahora le agregamos 2/3 opciones a cada góndola de productos.
            # Nosotras establecemos todos los valores de los atributos de cada objeto, menos el peso real de los cortes de Carne.

                if producto == 1:
                    galletitas_activo = True

                    while galletitas_activo:

                        print('Góndola GALLETITAS\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Galletitas Oreo: Oreo Golden - 118 gramos - 2.937 pesos')
                        print(
                            '2) Galletitas Chocolinas: Chocolinas Originales - 170 gramos - 1.909,07')
                        print(
                            '3) Galletitas Tortitas: Tortitas Black - 125 gramos - 1.468, 52')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        galletitas_1 = opcion_debe_ser_entera(1, 4)

                        print('\n')

                        if galletitas_1 == 4:
                            galletitas_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()
                        # Pusimos, como explicamos antes, un máximo de 15 unidades.

                # Ahora, dependiendo de lo seleccionado, creamos cada producto siguiendo las clases hijas de Producto.
                # Como el Carrito se maneja con unidades individuales, debemos hacer un for para poder añadirlas.

                # La formula [producto]*cantidad genera la lista que necesitamos para lo de detectar producto de la góndola.
                # O sea, cuando uno crea una lista es: por ejemplo, A = [1,2,3]. Pero para nosotras es el mismo producto, o sea A= [1,1,1]
                # Entonces la fórmula de Pyhton tiene sentido ya que es el mismo producto [Producto] multiplicado por la cantidad de veces.

                        if galletitas_1 == 1:

                            gondola.detectarProducto([oreo]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(oreo)

                        if galletitas_1 == 2:
                            gondola.detectarProducto([chocolinas]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(chocolinas)

                        if galletitas_1 == 3:
                            gondola.detectarProducto([tortitas]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(tortitas)

                if producto == 2:
                    fiambreria_activo = True

                    while fiambreria_activo:
                        print('Góndola FIAMBRERÍA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Jamón Cocido - Jamón Cocido Feteado - Marca: Bocatti - 130 gramos - 5.660 pesos')
                        print(
                            '2) Jamón Vegano - Jamón en Fetas Vegano sin TACC - Marca: Felices Las Vacas - 150 gramos - 5.200,15 pesos')
                        print(
                            '3) Queso vegano - Queso Muzzalmendra - Marca: Felices Las Vacas - 250 gramos - 3.540')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        fiambre_1 = opcion_debe_ser_entera(1, 4)

                        print('\n')

                        if fiambre_1 == 4:
                            fiambreria_activo = False
                            continue
                        cantidad = opcion_elegir_cantidad()

                        if fiambre_1 == 1:
                            gondola.detectarProducto([jamon_cocido]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(jamon_cocido)

                        if fiambre_1 == 2:
                            gondola.detectarProducto([jamon_vegano]*cantidad)
                            for i in range(cantidad):
                                carrito_compras.elegirProducto(jamon_vegano)

                        if fiambre_1 == 3:
                            gondola.detectarProducto([queso_vegano]*cantidad)
                            for i in range(cantidad):
                                carrito_compras.elegirProducto(queso_vegano)

                if producto == 3:
                    papeleria_activo = True

                    while papeleria_activo:
                        print('Góndola PAPELERIA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print('1) Cuaderno Avon Rayado - A4 - 2.118, 13 pesos')
                        print(
                            '2) Cuaderno Mooving Wicked Rayado - A5 - 14.148,29 pesos')
                        print(
                            '3) Notas Adhesivas Post-it Flúor - 400 notas - 4.200 pesos')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        papeleria_1 = opcion_debe_ser_entera(1, 4)

                        print('\n')

                        if papeleria_1 == 4:
                            papeleria_activo = False
                            continue
                        cantidad = opcion_elegir_cantidad()

                        if papeleria_1 == 1:
                            gondola.detectarProducto([cuaderno]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(cuaderno)

                        if papeleria_1 == 2:
                            gondola.detectarProducto([wicked]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(wicked)

                        if papeleria_1 == 3:
                            gondola.detectarProducto([notas]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(notas)

                if producto == 4:
                    perfumeria_activo = True

                    while perfumeria_activo:
                        print('Góndola PERFUMERÍA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Sweet Tooth by Sabrina Carpenter - 75 ml - 74.950,13 pesos')
                        print(
                            '2) Sweet Tooth by Sabrina Carpenter - Me Espresso - 75 ml - 81.567,12 pesos')
                        print('3) Taylor Swift WonderStruck - 10 ml - 28.000 pesos')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        perfumeria_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if perfumeria_1 == 4:
                            perfumeria_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()

                        if perfumeria_1 == 1:
                            gondola.detectarProducto([sab1]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(sab1)

                        if perfumeria_1 == 2:
                            gondola.detectarProducto([sab2]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(sab2)

                        if perfumeria_1 == 3:
                            gondola.detectarProducto([tay]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(tay)

                if producto == 5:

                    liquido_activo = True
                    while liquido_activo:
                        print('Góndola LÍQUIDOS\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print('1) Café Latte - Marca: Nescafé - 270 mL - 3.189 pesos')
                        print(
                            '2) Jugo Té Negro y Durazno - Marca: Cuarto Creciente - 500 ml - 2.004,97 pesos')
                        print(
                            '3) Soda Cremosa de Uva - Marca: Milkis - 250 ml - 3.025,01 pesos')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        liquidos_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if liquidos_1 == 4:
                            liquido_activo = False
                            continue
                        cantidad = opcion_elegir_cantidad()

                        if liquidos_1 == 1:
                            gondola.detectarProducto([cafe]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(cafe)

                        if liquidos_1 == 2:
                            gondola.detectarProducto([te]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(te)

                        if liquidos_1 == 3:
                            gondola.detectarProducto([soda]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(soda)

                if producto == 6:
                    vitaminas_activo = True

                    while vitaminas_activo:
                        print('Góndola VITAMINAS\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Vitamina D - Marca: Natuli - 30 comprimidos - 4.150 pesos')
                        print(
                            '2) Vitamina B12 - Marca: Now - 100 comprimidos - 25.563,10 pesos')
                        print(
                            '3) Multivitaminico Mujer - Marca: ENA - 30 comprimidos - 14.113 pesos')
                        print('4) Volver a la Gondola de Productos')
                        print('\n')

                        vitaminas_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if vitaminas_1 == 4:
                            vitaminas_activo = False
                            continue
                        cantidad = opcion_elegir_cantidad()

                        if vitaminas_1 == 1:

                            gondola.detectarProducto([vit_D]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(vit_D)

                        if vitaminas_1 == 2:
                            gondola.detectarProducto([vit_B12]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(vit_B12)

                        if vitaminas_1 == 3:
                            gondola.detectarProducto([multi]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(multi)

                if producto == 7:
                    unidad_activo = True

                    while unidad_activo:
                        print('Góndola CHORIZO - MORCILLA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Chorizo Vegano - Marca: Veggieland - Paquete contiene 2 unidades - 6.400 pesos (total)')
                        print(
                            '2) Chorizo Vegano - Marca: Happyvore Gourmet Vegetable - Paquete contiene 1 unidad - 12.483,15 pesos')
                        print(
                            '3) Morcilla Vegetal - Marca: Vegantime - Paquete contiene 2 unidades - 3.200 pesos (total)')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        unidad_1 = opcion_debe_ser_entera(1, 4)

                        print('\n')

                        if unidad_1 == 4:
                            unidad_activo = False
                            continue
                        cantidad = opcion_elegir_cantidad()

                        if unidad_1 == 1:
                            gondola.detectarProducto([cho_1]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(cho_1)

                        if unidad_1 == 2:
                            gondola.detectarProducto([cho_2]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(cho_2)

                        if unidad_1 == 3:
                            gondola.detectarProducto([mor]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(mor)

                if producto == 8:
                    carne_activo = True

                    while carne_activo:
                        print('Góndola OTROS CORTES DE CARNE\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Hamburguesas Veganas de Espinaca - Marca: Burganas - 460 gr - 5.000 pesos')
                        peso = 0.46
                        print(
                            '2) Carne Picada Vegana - Marca: Leaf Co. - 400 gr - 8.042 pesos')
                        peso_2 = 0.4
                        print(
                            '3) Churrasco Vegano de Seitán - Marca: Green Dragon - 500 gr - 5.200,12 pesos')
                        peso_3 = 0.5
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        carne_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if carne_1 == 4:
                            carne_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()

                        if carne_1 == 1:
                            peso_real = peso_real_Kg(peso)
                            hamb.setPesoReal(peso_real)
                            gondola.detectarProducto([hamb]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(hamb)

                        if carne_1 == 2:
                            peso_real_2 = peso_real_Kg(peso_2)
                            picada.setPesoReal(peso_real_2)
                            gondola.detectarProducto([picada]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(picada)

                        if carne_1 == 3:
                            peso_real_3 = peso_real_Kg(peso_3)
                            chu.setPesoReal(peso_real_3)
                            gondola.detectarProducto([chu]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(chu)

                if producto == 9:
                    factura_activo = True

                    while factura_activo:
                        print('Góndola FACTURAS\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Factura Fina de Almendras - Marca: Coratina - Paquete contiene 3 unidades - 6.776,12 pesos (total)')

                        print(
                            '2) Croissant Vegana - Marca: Ayulem - Paquete contiene 2 unidades - 2.200 pesos (total)')
                        print(
                            '3) Factura Membrillo Glutten Free - Marca: Olive - Paquete contiene 1 unidad - 2.137,71 pesos')

                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        factura_1 = opcion_debe_ser_entera(1, 4)

                        print('\n')

                        if factura_1 == 4:
                            factura_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()

                        if factura_1 == 1:
                            gondola.detectarProducto([fina]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(fina)

                        if factura_1 == 2:
                            gondola.detectarProducto([cro]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(cro)

                        if factura_1 == 3:
                            gondola.detectarProducto([fact_mem]*cantidad)
                            for i in range(cantidad):
                                carrito_compras.elegirProducto(fact_mem)

                if producto == 10:
                    pan_activo = True

                    while pan_activo:
                        print('Góndola PANADERÍA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Pan Integral Vegano - Marca: Val Maria - 400 gr - 1 bolsa - 4.000 pesos')
                        print(
                            '2) Pan de queso - Marca: Bio - 5 unidades - 1 bolsa - 400 gr - 5.500 pesos')
                        print(
                            '3) Baguette Clásica Orgánica - Marca: Schnitzer - 1 unidad - 1 bolsa - 360 gr - 8.000 pesos')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        pan_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if pan_1 == 4:
                            pan_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()

                        if pan_1 == 1:
                            gondola.detectarProducto([inte]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(inte)

                        if pan_1 == 2:
                            gondola.detectarProducto([queso]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(queso)

                        if pan_1 == 3:
                            gondola.detectarProducto([bag]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(bag)

                if producto == 11:
                    verd_activo = True

                    while verd_activo:
                        print('Góndola VERDULERÍA\n')
                        print('En Supermercado Bolfson-Morelli ofrecemos: ')

                        print(
                            '1) Manzana Verde - Marca: Frutería ByM - 1 unidad - 3.200 pesos')
                        print(
                            '2) Cebolla Verde - Marca: Verdulería ByM - 1 planta - 800 pesos')
                        print(
                            '3) Brocolli - Marca: Verdulería ByM - 1 cabeza - 2.500,5 pesos')
                        print('4) Volver a la Góndola de Productos')
                        print('\n')

                        verd_1 = opcion_debe_ser_entera(1, 4)
                        print('\n')

                        if verd_1 == 4:
                            verd_activo = False
                            continue

                        cantidad = opcion_elegir_cantidad()

                        if verd_1 == 1:
                            gondola.detectarProducto([man]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(man)

                        if verd_1 == 2:
                            gondola.detectarProducto([ceb]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(ceb)

                        if verd_1 == 3:
                            gondola.detectarProducto([broc]*cantidad)

                            for i in range(cantidad):
                                carrito_compras.elegirProducto(broc)

# Parte 2: Imprimir el Carrito y Eliminar Productos
        if opcion_1 == 2:
            productos_ca = carrito_compras.get_ItemsEscaneados()
            viendo_carrito = True
            while viendo_carrito:
                print('\nCarrito de Compras\n'.upper())
                print('1) Ver Carrito de Compras')
                print('2) Eliminar un producto')
                print('3) Volver al Menú Principal')

                print('\n')
                opcion_2 = opcion_debe_ser_entera(1, 3)

                if opcion_2 == 3:
                    viendo_carrito = False
                    continue

                if opcion_2 == 1:
                    if len(productos_ca) == 0:
                        print(
                            '\n[Main: Carrito] El Carrito de Compras está vacío.\n')
                    else:
                        print(
                            '\n[Main: Carrito] Los productos en tu Carrito de Compras son: ')
                        print('\n')
                        super_string = ""
                        contador = 1

                        for prod in productos_ca:
                            prod: Producto

                        # Decidimos imprimir algunos de los atributos de cada producto para que no sea una línea eterna.

                            super_string += (
                                f"{contador}: {prod.get_Codigo()} - {prod.get_Nombre()} - {prod.get_Marca()} - Precio: {prod.get_Precio()} pesos.\n")
                            contador += 1

                        print(super_string)

                        # Imprimimos UN único mensaje de que promociones se aplicaron, pero no la cantidad de veces para que no sea eterno.
                        carrito_compras.imprimirPromociones()
                        carrito_compras.mostrarPrecioFinal()
                        print(f'Cantidad de elementos: {len(productos_ca)}')

                if opcion_2 == 2:
                    # Evitamos que se rompa el programa asegurandonos que no se puedan borrar ítems en un carrito vacío.
                    if len(productos_ca) == 0:
                        print(
                            '\n[Main: Carrito] No hay productos en el carrito para eliminar.\n')

                    else:
                        print(
                            '\n[Main: Carrito] Seleccione el número del producto que desea eliminar:\n')

                        # Asumimos que, por ejemplo, el usuario NO imprimió el carrito de compras entonces nos conviene darle brevemente un resumen de sus productos
                        contador = 1
                        for prod in productos_ca:
                            print(
                                f"{contador}) {prod.get_Nombre()} - {prod.get_Marca()} - {prod.get_Precio()} pesos.")
                            contador += 1

                        print('\n')

                        numero_a_eliminar = opcion_debe_ser_entera(
                            1, len(productos_ca))

                        # Buscamos el objeto correspondiente recorriendo la lista con un contador manual
                        producto_encontrado = None
                        contador_busqueda = 1
                        # Cuando imprimimos el carrito, el primer número es 1.

                        # Recorremos la lista del carrito de compras
                        for prod in productos_ca:
                            # Si el contador combina con el numero que introdujo el cliente, encontramos el producto a eliminar
                            if contador_busqueda == numero_a_eliminar:
                                producto_encontrado = prod
                                break
                            # Si no cumple con el if, aumenta el contador de búsqueda
                            contador_busqueda += 1

                        if producto_encontrado is not None:
                            nombre_eliminado = producto_encontrado.get_Nombre()
                            carrito_compras.deseleccionarProducto(
                                producto_encontrado)

                            print(
                                f"[Main: Carrito] Se ha eliminado '{nombre_eliminado}' con éxito de su Carrito de Compras.\n")

# Parte 3: Finalizar compra y Realizar Pago
        if opcion_1 == 3:
            print('\nProceso de PAGO\n'.upper())
            carrito_compras.mostrarPrecioFinal()

            pago = realizar_pago()
            print('\n')
            if pago:
                print('¡Pago realizado con éxito!')
                print(
                    '¡Muchas gracias por su compra en Supermercado Bolfson-Morelli!\n')
                print('¡Esperamos verlo/a pronto!\n')
                break


if __name__ == '__main__':
    menu()
