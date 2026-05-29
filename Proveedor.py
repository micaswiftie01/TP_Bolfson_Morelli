from Pedido import Pedido

# Acá también podríamos eliminar todos los print, pero si lo hiciesemos esta clase no tendría sentido. Así que decidimos dejarlos.


class Proveedor:

    def __init__(self):
        pass

    def recibirPedido(self, pedido: Pedido):
        # Acá solo usamos la clase Pedido

        # Agregamos '[Proveedor]' a los print para que, cuando corramos el programa, podamos saber qué clase está trabajando en ese instante.
        print(
            f"\n[Proveedor] La empresa proveedora ha recibido el pedido de restock y el dinero para realizarlo.\n")

    def enviarPedido(self):
        print('[Proveedor] Se ha enviado el pedido solicitado.\n')
