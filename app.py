# Programa principal
import modules.messages as mg
import modules.crud as c
import modules.core as cr
import modules.utils as ut

if __name__ == "__main__":
    print("Bienvenido al programa de gestion de video juegos")

    # Variable para almacenar los datos
    videogames = {} # Variable para almacenar los datos
    cr.MY_DATABASE = "data/videogames.json" # Ruta del archivo de la base de datos
    cr.CheckFile(videogames) # Verifica si el archivo de la base de datos existe, si no, lo crea

    is_active = True

    while is_active:
        try:
            ut.clear_screen()
            option = int(input(mg.menu))
            match option:
                case 1:
                    c.create_videogame(videogames)
                case 2:
                    c.view_videogames(videogames)
                case 3:
                    c.mark_as_completed(videogames)
                case 4:
                    c.stats(videogames)
                case 0:
                    print(mg.exit_message)
                    is_active = False
                case _:
                    print(mg.invalid_option)
        except ValueError:
            print(mg.invalid_data)