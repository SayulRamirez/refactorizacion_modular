# 📝 Sistema de Gestión de Tareas (Consola) - Refactorizado

Este proyecto es la solución al **Skill Challenge 1**, cuyo objetivo principal fue tomar un script monolítico de gestión de tareas (To-Do List) y refactorizarlo aplicando buenas prácticas de programación, separación de responsabilidades y Clean Architecture.

## ✨ Características Principales

* **Menú Interactivo:** Interfaz por consola amigable y fácil de usar.
* **Operaciones CRUD:** Permite agregar, visualizar, completar y eliminar tareas.
* **Manejo de Errores Robusto:** A prueba de fallos. El programa no se detiene si el usuario ingresa texto en lugar de números o si deja campos en blanco.
* **Patrón de Despacho (Dispatch Table):** Menú escalable sin uso de largas cadenas de `if/elif`.

## 🏗️ Arquitectura del Proyecto

El código pasó de ser un único archivo con variables globales a una estructura modular orientada a objetos:

* `models.py`: Contiene la clase `Task` y el Enum `Status`, definiendo la estructura de datos.
* `repository.py`: Simula la capa de persistencia (base de datos en memoria), gestionando la lista de tareas y la auto-asignación de IDs.
* `service.py`: Capa de lógica de negocio que conecta el controlador con el repositorio.
* `controller.py`: Orquesta la interacción entre la interfaz del usuario y los servicios de la aplicación.
* `utils.py`: Herramientas auxiliares para la validación y limpieza de las entradas del usuario por consola (inputs).
* `main.py`: Punto de entrada de la aplicación que renderiza el menú e inicializa el controlador.

## 🚀 Instalación y Uso

### Prerrequisitos
* Python 3.8 o superior instalado en tu sistema.

### Ejecución
1. Clona este repositorio o descarga los archivos.
2. Abre una terminal y navega hasta la carpeta del proyecto.
3. Ejecuta el archivo principal con el siguiente comando:

```bash
python main.py