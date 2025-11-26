class Empleado:
    _id_counter = 1

    def __init__(self, nombre, salario_base):
        self._nombre = nombre
        self._salario_base = salario_base
        self._id_empleado = Empleado._id_counter
        Empleado._id_counter += 1
        self.proyectos_actuales = [] 

    def calcular_salario(self):
        return self._salario_base

    def mostrar_informacion(self):
        print(f"ID: {self._id_empleado} | Nombre: {self._nombre} | Rol: {self.__class__.__name__}")
        print(f"Salario Calculado: ${self.calcular_salario():.2f}")

    def asignar_proyecto(self, proyecto):
        if proyecto in self.proyectos_actuales:
            print(f"El empleado {self._nombre} ya está en el proyecto {proyecto.nombre}.")
            return

        try:
            proyecto.agregar_empleado(self)
            self.proyectos_actuales.append(proyecto)
            print(f"-> {self._nombre} asignado a {proyecto.nombre}")
        except Exception as e:
            print(f"ERROR al asignar a {self._nombre}: {e}")

class Desarrollador(Empleado):
    def __init__(self, nombre, salario_base, lenguajes, nivel):
        super().__init__(nombre, salario_base)
        self._lenguajes = lenguajes
        self._nivel = nivel 

    def calcular_salario(self):
        bono = 0
        if self._nivel == "Junior":
            bono = 200
        elif self._nivel == "SemiSenior":
            bono = 500
        elif self._nivel == "Senior":
            bono = 1000
        return self._salario_base + bono

    def asignar_proyecto(self, proyecto):
        if len(self.proyectos_actuales) >= 3:
            raise Exception(f"El desarrollador {self._nombre} alcanzó su límite de 3 proyectos.")
        super().asignar_proyecto(proyecto)

class Disenador(Empleado):
    def __init__(self, nombre, salario_base, herramientas, especialidad):
        super().__init__(nombre, salario_base)
        self._herramientas = herramientas
        self._especialidad = especialidad 

    def calcular_salario(self):
        bono = 0
        if "Figma" in self._herramientas:
            bono += 300
        
        herramientas_set = set(self._herramientas)
        adobe_set = {"Photoshop", "Illustrator"}
        if herramientas_set.issubset(adobe_set) and len(herramientas_set) > 0:
            bono += 200
            
        if len(self._herramientas) >= 3:
            bono += 400
            
        return self._salario_base + bono

    def asignar_proyecto(self, proyecto):
        if len(self.proyectos_actuales) >= 2:
            raise Exception(f"El diseñador {self._nombre} alcanzó su límite de 2 proyectos.")
        super().asignar_proyecto(proyecto)

class Gerente(Empleado):
    def __init__(self, nombre, salario_base, departamento):
        super().__init__(nombre, salario_base)
        self._departamento = departamento
        self._equipo = [] 

    def agregar_al_equipo(self, empleado):
        if isinstance(empleado, (Desarrollador, Disenador)):
            self._equipo.append(empleado)
        else:
            print(f"Error: El gerente solo puede supervisar Desarrolladores o Diseñadores.")

    def calcular_salario(self):
        total_salarios_equipo = sum(e.calcular_salario() for e in self._equipo)
        return self._salario_base + (total_salarios_equipo * 0.15)

    def asignar_proyecto(self, proyecto):
        raise Exception("Un Gerente no puede ser asignado como miembro de un proyecto.")

class Proyecto:
    def __init__(self, nombre, presupuesto):
        self.nombre = nombre
        self.presupuesto = presupuesto
        self.empleados = [] 

    def agregar_empleado(self, empleado):
        if empleado in self.empleados:
            raise Exception(f"{empleado._nombre} ya está en este proyecto.")
        self.empleados.append(empleado)

    def costo_total(self):
        return sum(e.calcular_salario() for e in self.empleados)

    def viabilidad(self):
        return self.costo_total() <= (self.presupuesto * 0.7)

def procesar_empleados(lista_empleados):
    print("\n--- REPORTE DE EMPLEADOS ---")
    for emp in lista_empleados:
        emp.mostrar_informacion()
        print(f"Proyectos Asignados: {len(emp.proyectos_actuales)}")
        print("-" * 30)

print("=== INICIO DEL SISTEMA ===")

d1 = Desarrollador("Ana", 3000, ["Python"], "Senior")
d2 = Desarrollador("Luis", 1500, ["Java"], "Junior")
dis1 = Disenador("Carla", 2000, ["Figma"], "UX")
gerente = Gerente("Carlos", 5000, "IT")

gerente.agregar_al_equipo(d1)
gerente.agregar_al_equipo(d2)
gerente.agregar_al_equipo(dis1)

p1 = Proyecto("Web", 20000)
p2 = Proyecto("App", 5000)

d1.asignar_proyecto(p1)
d1.asignar_proyecto(p2)
d2.asignar_proyecto(p1)
dis1.asignar_proyecto(p2)

procesar_empleados([d1, d2, dis1, gerente])

print(f"\nProyecto {p1.nombre} viable: {p1.viabilidad()}")
print(f"Proyecto {p2.nombre} viable: {p2.viabilidad()}")