#Funcion para imprimir tablero
def imprimir_tablero(imp_tablero):

    for col in imp_tablero:
        for elemento in col:
            print(elemento, end = "   ")
        print()

# Funcion para cargar el tablero con puntos
def cargar_tablero(filas, columnas):
    tablero_cargado = []
    for f in range(filas):
        colum_cerada = []
        for col in range(columnas):
            colum_cerada.append(".")
        tablero_cargado.append(colum_cerada)
    return tablero_cargado

#funcion para calcular la distancia entre el gato y el raton
def distancia_manhattan(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

tablero = []
cant_filas = int(input("Ingrese la cantidad de filas (menor a 15 ): "))
cant_colum = int(input("Ingrese la cantidad de columnas (menor a 15 ): "))

while (cant_filas < 1 or cant_filas > 15 or cant_colum < 1 or cant_colum > 15):
    print("Maximo hasta 15 filas o 15 columas")
    cant_filas = int(input("Ingrese la cantidad de filas: "))
    cant_colum = int(input("Ingrese la cantidad de columnas: "))
tablero = cargar_tablero(cant_filas, cant_colum)

pos_gato =[0,0]
pos_raton = [cant_filas-1,cant_colum-1]

tablero[pos_gato[0]][pos_gato[1]] = "G"
tablero[pos_raton[0]][pos_raton[1]] = "R"

def movimientos_posibles(): # me indica las direcciones a donde quiero mover al gato o al raton
    nuevo_movimiento = [] # en esta variable voy a almacenar la intencion de movimiento
    mov = input("Presione W para mover hacia arriba, S para mover hacia abajo, A para mover hacia la izquierda y D para mover hacia la derecha: ").lower()
    while mov not in ["w", "a", "s", "d"]:
        print("Movimiento inválido.")
        mov = input("Presione W para mover hacia arriba, S para mover hacia abajo, A para mover hacia la izquierda y D para mover hacia la derecha: ").lower()
    if mov == "w":
        nuevo_movimiento = [-1, 0]
    elif mov == "s":
        nuevo_movimiento = [1, 0]
    elif mov == "a":
        nuevo_movimiento = [0, -1]
    elif mov == "d":
        nuevo_movimiento = [0, 1]
    return nuevo_movimiento


def validacion_de_posicion(tablero_nueva_pos, val_pos, validar_movimiento):
    #validar movimiento es lo que va a recibir de la funcion movimientos_posibles
    # val_pos es la posicion del gato o raton que va a validar
    pos_nueva = [val_pos[0] + validar_movimiento[0], val_pos[1] + validar_movimiento[1]]

    if(pos_nueva[0] < 0 or # Condicional para que no vaya fuera de los límites de la matriz
        pos_nueva[0] >= len(tablero_nueva_pos) or #este me da el limite de filas
        pos_nueva[1] < 0 or 
        pos_nueva[1] >= len(tablero_nueva_pos[0])): #este el limite de columnas
        
        print("Posicion Invalida")
        nuevo_movimiento = movimientos_posibles()
        return validacion_de_posicion(tablero_nueva_pos, val_pos, nuevo_movimiento)
    
    return pos_nueva


def minimax(tablero_mini, profundidad, pos_gato_mini, pos_raton_mini, turno_minimax):
    # Caso base: si profundidad es 0 o el gato atrapó al ratón
    if profundidad == 0 or pos_gato_mini == pos_raton_mini:
        distancia = distancia_manhattan(pos_gato_mini, pos_raton_mini)

        # SOLO multiplicar cuando es turno del gato
        if not turno_minimax:  # si es False = turno del gato
            return distancia * 20, None
        else:  # turno del ratón
            return distancia, None  # retorna distancia y None porque no hay movimiento
    
    # Movimientos posibles: arriba, abajo, izquierda, derecha
    movimientos = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    
    if turno_minimax == True:  # Turno del ratón (maximiza)
        mejor_valor = -999
        mejor_posicion = None
        
        # Probar todos los movimientos posibles del ratón
        for mov in movimientos:
            nueva_fila = pos_raton_mini[0] + mov[0]
            nueva_col = pos_raton_mini[1] + mov[1]
            
            # Validar que el movimiento sea válido
            if (0 <= nueva_fila < len(tablero_mini) and 
                0 <= nueva_col < len(tablero_mini[0])):
                
                nueva_pos_raton = [nueva_fila, nueva_col]
                
                # aplicamos recursividad para el turno del gato
                valor, _ = minimax(tablero_mini, profundidad - 1, pos_gato_mini, nueva_pos_raton, False)
                
                # Quedarse con el valor máximo
                if valor > mejor_valor:
                    mejor_valor = valor
                    mejor_posicion = nueva_pos_raton
        
        return mejor_valor, mejor_posicion
    
    else:  # Turno del gato (minimiza)
        mejor_valor = 999
        mejor_posicion = None
        
        # Probar todos los movimientos posibles del gato
        for mov in movimientos:
            nueva_fila = pos_gato_mini[0] + mov[0]
            nueva_col = pos_gato_mini[1] + mov[1]
            
            # Validar que el movimiento sea válido
            if (0 <= nueva_fila < len(tablero_mini) and 
                0 <= nueva_col < len(tablero_mini[0])):
                
                nueva_pos_gato = [nueva_fila, nueva_col]
                
                # aplicamos recursividad para el turno del ratón
                valor, _ = minimax(tablero_mini, profundidad - 1, nueva_pos_gato, pos_raton_mini, True)
                
                # Quedarse con el valor mínimo
                if valor < mejor_valor:
                    mejor_valor = valor
                    mejor_posicion = nueva_pos_gato
        
        return mejor_valor, mejor_posicion 
    
mov_jugador = [] #acá quiero traer el movimiento del jugador de mi funcion
selec_jugador = input("Presione G para jugar con el gato y R para jugar con el ratón: ").lower()
while selec_jugador != "g" and selec_jugador != "r":
    print("Selección inválida.")
    selec_jugador = input("Presione G para jugar con el gato y R para jugar con el ratón: ").lower()

imprimir_tablero(tablero)

turnos = 0
max_turnos = 10

while(turnos < max_turnos and pos_gato != pos_raton):

    if(selec_jugador == "g"):
        
        print("\nJuega el gato\n")
        mov_jugador = movimientos_posibles ()   #funcion que condiciona las teclas para el movimiento del jugador

        pos_gato = validacion_de_posicion(tablero, pos_gato, mov_jugador) #funcion que valida la posicion elegida
        
        # Actualizar tablero
        tablero = cargar_tablero(cant_filas, cant_colum)
        tablero [pos_gato [0]][pos_gato[1]] = "G"
        tablero [pos_raton [0]][pos_raton[1]] = "R"
        imprimir_tablero(tablero)
        if pos_gato == pos_raton:
            print("El gato atrapó al ratón! Ganaste!")
            break

        print("\nTurno del Ratón...")
        _, mejor_pos_raton = minimax(tablero, 3, pos_gato, pos_raton, True)

        if mejor_pos_raton: # para chequear que mejor_pos_raton no sea None
            pos_raton = mejor_pos_raton
    
         # Actualizar tablero
        tablero = cargar_tablero(cant_filas, cant_colum)
        tablero[pos_gato[0]][pos_gato[1]] = "G"
        tablero[pos_raton[0]][pos_raton[1]] = "R"
        imprimir_tablero(tablero)
    else:
        # Turno de la ia-raton - usa minimax
        print("\nJuega el raton\n")
        mov_jugador = movimientos_posibles () # lo mismo con el raton
        pos_raton = validacion_de_posicion(tablero, pos_raton, mov_jugador)

        # Actualizar tablero
        tablero = cargar_tablero(cant_filas, cant_colum)
        tablero[pos_gato[0]][pos_gato[1]] = "G"
        tablero[pos_raton[0]][pos_raton[1]] = "R"
        imprimir_tablero(tablero)
        
        # Verificar si el gato atrapó al ratón
        if pos_gato == pos_raton:
            print("El gato atrapó al ratón! Perdiste!")
            break

        # Turno de la ia-gato - usa minimax
        print("\nTurno del Gato...")

        _, mejor_pos_gato = minimax(tablero, 3, pos_gato, pos_raton, False)
        if mejor_pos_gato:
            pos_gato = mejor_pos_gato

        if pos_gato == pos_raton:
            print("El gato atrapó al ratón! Perdiste!")
            break

        tablero = cargar_tablero(cant_filas, cant_colum)
        tablero[pos_gato[0]][pos_gato[1]] = "G"
        tablero[pos_raton[0]][pos_raton[1]] = "R"
        imprimir_tablero(tablero)
    
    turnos = turnos + 1
    if (max_turnos - turnos != 0):
        print(f"\nTe quedan {max_turnos - turnos} turnos")
    if (turnos >= max_turnos):
        print("\nSe acabaron los turnos! El ratón escapó.")