
# Tal como vimos la última clase, generamos una Clase con los errores personalizados:

# Cuando corrimos el programa con errores forzados, nos dimos cuenta que los print no se imprimían, y que debajo de estos hay que poner un raise.
class CantidadNegativaError(Exception):
    pass


class ProductoNoEnteroError(Exception):
    pass

# Lo que sucede es que tenemos muchas clases interectuando entre sí, entonces nos conviene evitar que entre todos los atributos que pasemos no haya alguno mal formado (ej: vacío, inexistente, etc.)


class ObjetooClaseVaciaError (Exception):
    pass


class OpcionInvalidaError (Exception):
    pass
