# funciones del menu del programa
import modules.core as cr
import modules.utils as ut

def create_videogame(videogames):
    ut.clear_screen()
    print('Crear un nuevo videojuego')
    name = input('Nombre del videojuego: ')
    genre = input('Genero del videojuego: ')
    status = False

    game = [name, genre, status]

    videogames[name] = game

    cr.AddData(videogames)

    print(f'Videojuego {name} creado exitosamente')
    ut.pause_screen()

def view_videogames(videogames):
    ut.clear_screen()
    print('Lista de coleccion de videojuegos')
    
    for i, game, details in enumerate(videogames.items()):
        print(f'{i+1}. {game} - {details[1]} - {"Completado" if details[2] == True else "No completado"}')

    input('Presione enter para continuar...')

def mark_as_completed():
    pass

def stats():
    pass