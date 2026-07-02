def get_id(message):
    return int(get_option(message))

def get_option(message: str) -> str:
    """
    Pide un valor numérico mayor a cero y lo devuelve como texto.
    """
    while True:
        prompt = input(message).strip()
        
        try:
            if int(prompt) > 0:
                return prompt
            else:
                print('El valor debe ser mayor a cero (0)')                
        except ValueError:
            print('El valor debe ser numérico')

def get_description():
    while True:
        prompt = input("Escribe la descripción de la tarea: ")
        description = prompt.strip()

        if description:
            return description
        else:
            print('<<< La descripción no puede estar vacía >>>')