galones = float(input("Ingrese la cantidad de galones o 0 para finalizar: "))
if galones == 0.0:
    print("no sirve el dato")
else:
    total_km = 0.0
    total_gal = 0.0
    best_rendimiento = 0.0
    tanqueos_validos = 0
    tanqueos_oct90 = 0

    while galones != 0.0:
        kilometros = float(input("Ingrese la cantidad de kilometros  o 0 para finalizar: "))
        if kilometros == 0.0:
            break
        octanaje = int(input("Ingrese el octanaje  o 0 para finalizar: "))
        while not (81 <= octanaje <= 98):
            print("OCTANAJE INVALIDO")
            octanaje = int(input("Ingrese el octanaje  o 0 para finalizar: "))

        rendimiento = kilometros / galones
        total_km += kilometros
        total_gal += galones
        tanqueos_validos += 1
        if octanaje >= 90:
            tanqueos_oct90 += 1
        if tanqueos_validos == 1 or rendimiento > best_rendimiento:
            best_rendimiento = rendimiento

        galones = float(input("Ingrese la cantidad de galones  o 0 para finalizar: "))

    promedio = total_km / total_gal
    porcentaje_extra = tanqueos_oct90 / tanqueos_validos * 100.0

    print("promedio:")
    print(best_rendimiento)
    print("porcentaje de tanqueos con octanaje 90 o superior:")
    print(porcentaje_extra)

    