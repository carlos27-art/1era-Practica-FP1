edad = int(input('¿Cuántos años tienes?: '))
if edad < 18:
    print('Debes ser mayor de edad.')
else:
    nivel_fisico = int(input('¿Cuál es tu nivel físico del 1 al 10?: '))
    if nivel_fisico < 5:
        print('Debes estar en mejor forma.')
    else:
        print('¡Listo para despegar!')