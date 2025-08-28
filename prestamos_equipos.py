# **Sistema de Préstamos de Equipos**
# Proyecto de clase - Gestión de inventario y préstamos

# Diccionario principal que almacena todos los equipos
# Estructura: {nombre_equipo: {'disponible': bool, 'prestamos': list}}
inventario = {
    'Laptop Dell XPS': {'disponible': True, 'prestamos': []},
    'Monitor Samsung 24"': {'disponible': True, 'prestamos': []},
    'Teclado Mecánico': {'disponible': True, 'prestamos': []},
    'Mouse Inalámbrico': {'disponible': True, 'prestamos': []},
    'Tablet iPad Pro': {'disponible': True, 'prestamos': []}
}

def mostrar_equipos():
    """Muestra todos los equipos registrados y su estado actual"""
    print("\n" + "="*50)
    print("INVENTARIO DE EQUIPOS")
    print("="*50)
    
    if not inventario:
        print("No hay equipos registrados en el sistema.")
        return
    
    for equipo, datos in inventario.items():
        estado = "DISPONIBLE" if datos['disponible'] else "❌ PRESTADO"
        print(f"- {equipo}: {estado}")
    
    print(f"\nTotal de equipos: {len(inventario)}")

def registrar_prestamo():
    """Registra un nuevo préstamo de equipo"""
    print("\n" + "="*50)
    print("REGISTRAR NUEVO PRÉSTAMO")
    print("="*50)
    
    # Mostrar equipos disponibles
    print("Equipos disponibles:")
    disponibles = False
    for equipo, datos in inventario.items():
        if datos['disponible']:
            print(f"- {equipo}")
            disponibles = True
    
    if not disponibles:
        print("No hay equipos disponibles para préstamo.")
        return
    
    # Solicitar datos del préstamo
    equipo_prestar = input("\nIngrese el nombre exacto del equipo a prestar: ").strip()
    
    # Validar que el equipo existe
    if equipo_prestar not in inventario:
        print(f"❌ Error: El equipo '{equipo_prestar}' no existe en el sistema.")
        return
    
    # Validar que el equipo está disponible
    if not inventario[equipo_prestar]['disponible']:
        print(f"❌ Error: El equipo '{equipo_prestar}' ya está prestado.")
        return
    
    # Solicitar datos del usuario
    usuario = input("Ingrese el nombre del usuario: ").strip()
    if not usuario:
        print("❌ Error: Debe ingresar un nombre de usuario.")
        return
    
    fecha = input("Ingrese la fecha del préstamo (DD/MM/AAAA): ").strip()
    if not fecha:
        print("❌ Error: Debe ingresar una fecha.")
        return
    
    # Crear tupla inmutable para el préstamo
    prestamo = (usuario, fecha)
    
    # Registrar el préstamo
    inventario[equipo_prestar]['prestamos'].append(prestamo)
    inventario[equipo_prestar]['disponible'] = False
    
    print(f"\nPréstamo registrado exitosamente:")
    print(f"   Equipo: {equipo_prestar}")
    print(f"   Usuario: {usuario}")
    print(f"   Fecha: {fecha}")

def devolver_equipo():
    """Marca un equipo como devuelto"""
    print("\n" + "="*50)
    print("DEVOLUCIÓN DE EQUIPO")
    print("="*50)
    
    # Mostrar equipos prestados
    print("Equipos actualmente prestados:")
    prestados = False
    for equipo, datos in inventario.items():
        if not datos['disponible']:
            print(f"- {equipo}")
            prestados = True
    
    if not prestados:
        print("No hay equipos prestados actualmente.")
        return
    
    # Solicitar equipo a devolver
    equipo_devolver = input("\nIngrese el nombre exacto del equipo a devolver: ").strip()
    
    # Validar que el equipo existe
    if equipo_devolver not in inventario:
        print(f"❌ Error: El equipo '{equipo_devolver}' no existe en el sistema.")
        return
    
    # Validar que el equipo está prestado
    if inventario[equipo_devolver]['disponible']:
        print(f"❌ Error: El equipo '{equipo_devolver}' ya está disponible.")
        return
    
    # Marcar como disponible
    inventario[equipo_devolver]['disponible'] = True
    
    print(f"\nDevolución registrada exitosamente:")
    print(f"   Equipo '{equipo_devolver}' ahora está disponible.")

def ver_historial():
    """Muestra el historial completo de préstamos"""
    print("\n" + "="*50)
    print("HISTORIAL DE PRÉSTAMOS")
    print("="*50)
    
    if not inventario:
        print("No hay equipos registrados en el sistema.")
        return
    
    for equipo, datos in inventario.items():
        print(f"\n🔧 {equipo}:")
        if datos['prestamos']:
            for i, prestamo in enumerate(datos['prestamos'], 1):
                usuario, fecha = prestamo
                print(f"   {i}. Usuario: {usuario}, Fecha: {fecha}")
        else:
            print("   Sin préstamos registrados")
    
    # Estadísticas
    total_prestamos = sum(len(datos['prestamos']) for datos in inventario.values())
    print(f"\n📊 Total de préstamos registrados: {total_prestamos}")

def agregar_equipo():
    """Agrega un nuevo equipo al sistema"""
    print("\n" + "="*50)
    print("AGREGAR NUEVO EQUIPO")
    print("="*50)
    
    nuevo_equipo = input("Ingrese el nombre del nuevo equipo: ").strip()
    
    if not nuevo_equipo:
        print("❌ Error: Debe ingresar un nombre para el equipo.")
        return
    
    # Validar que el equipo no existe
    if nuevo_equipo in inventario:
        print(f"❌ Error: El equipo '{nuevo_equipo}' ya existe en el sistema.")
        return
    
    # Agregar el nuevo equipo
    inventario[nuevo_equipo] = {
        'disponible': True,
        'prestamos': []
    }
    
    print(f"\nEquipo '{nuevo_equipo}' agregado exitosamente al inventario.")

def menu():
    """Función principal que muestra el menú interactivo"""
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE PRÉSTAMOS DE EQUIPOS")
        print("="*50)
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir del programa")
        print("="*50)
        
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == '1':
            mostrar_equipos()
        elif opcion == '2':
            registrar_prestamo()
        elif opcion == '3':
            devolver_equipo()
        elif opcion == '4':
            ver_historial()
        elif opcion == '5':
            agregar_equipo()
        elif opcion == '6':
            print("\n¡Gracias por usar el Sistema de Préstamos de Equipos!")
            print("Hasta pronto!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
        
        # Pausa para que el usuario pueda ver los resultados
        input("\nPresione Enter para continuar...")

# Ejecutar el programa
if __name__ == "__main__":
    print("Bienvenido al Sistema de Préstamos de Equipos")
    menu()