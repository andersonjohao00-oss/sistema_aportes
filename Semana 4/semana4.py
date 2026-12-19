class RegistroAporte:
    def __init__(self, cedula: str, nombres: str, cargo: str, mes: int, valor: float, al_dia: bool):
        self.__cedula = str(cedula).strip()
        self.__nombres = str(nombres).strip()
        self.__cargo = str(cargo).strip()
        self.__mes = int(mes)
        self.__valor = float(valor)
        self.__al_dia = bool(al_dia)
        self.__codigo_estado = 'A' if self.__al_dia else 'P'

    def obtener_cedula(self) -> str:
        return self.__cedula

    def obtener_nombres(self) -> str:
        return self.__nombres

    def obtener_cargo(self) -> str:
        return self.__cargo

    def obtener_mes(self) -> int:
        return self.__mes

    def obtener_valor(self) -> float:
        return self.__valor

    def esta_al_dia(self) -> bool:
        return self.__al_dia

    def obtener_codigo_estado(self) -> str:
        return self.__codigo_estado

    def actualizar_aporte(self, mes: int, valor: float, al_dia: bool):
        self.__mes = int(mes)
        self.__valor = float(valor)
        self.__al_dia = bool(al_dia)
        self.__codigo_estado = 'A' if self.__al_dia else 'P'

    def mostrar_detalle(self) -> str:
        estado_texto = "Al dia" if self.__al_dia else "Pendiente"
        return (
            f"Cedula: {self.__cedula} | Nombres: {self.__nombres} | "
            f"Cargo: {self.__cargo} | Mes: {self.__mes} | "
            f"Valor: ${self.__valor:.2f} | Estado: {estado_texto} ({self.__codigo_estado})"
        )


class AsociacionEmpleados:
    def __init__(self, max_empleados: int = 50, total_meses: int = 12):
        self.__max_empleados = int(max_empleados)
        self.__total_meses = int(total_meses)
        self.__cedulas_empleados = [None] * self.__max_empleados
        self.__nombres_empleados = [None] * self.__max_empleados
        self.__total_empleados = 0
        self.__registros = [None] * (self.__max_empleados * self.__total_meses)
        self.__total_registros = 0
        self.__matriz_aportes = [[0.0 for _ in range(self.__total_meses)] for _ in range(self.__max_empleados)]
        self.__meses = (
            "Ene", "Feb", "Mar", "Abr", "May", "Jun",
            "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"
        )

    def __buscar_indice_empleado(self, cedula: str) -> int:
        for i in range(self.__total_empleados):
            if self.__cedulas_empleados[i] == cedula:
                return i
        return -1

    def registrar_aporte(self, cedula: str, nombres: str, cargo: str, mes: int, valor: float, al_dia: bool) -> bool:
        indice_emp = self.__buscar_indice_empleado(cedula)
        if indice_emp == -1:
            if self.__total_empleados >= self.__max_empleados:
                print("Error: Se alcanzo el limite maximo de empleados.")
                return False
            indice_emp = self.__total_empleados
            self.__cedulas_empleados[indice_emp] = cedula
            self.__nombres_empleados[indice_emp] = nombres
            self.__total_empleados += 1

        if self.__total_registros >= len(self.__registros):
            print("Error: No hay espacio disponible para mas registros.")
            return False

        registro = RegistroAporte(cedula, self.__nombres_empleados[indice_emp], cargo, mes, valor, al_dia)
        self.__registros[self.__total_registros] = registro
        self.__total_registros += 1
        self.__matriz_aportes[indice_emp][mes - 1] += float(valor)
        return True

    def visualizar_todos(self):
        if self.__total_registros == 0:
            print("\nNo existen aportes registrados.")
            return
        print("\n--- LISTADO GENERAL DE APORTES ---")
        for i in range(self.__total_registros):
            print(f"{i + 1}. {self.__registros[i].mostrar_detalle()}")

    def consultar_por_criterio(self, criterio: str, valor_busqueda: str):
        if self.__total_registros == 0:
            print("\nNo existen aportes registrados.")
            return
        encontrados = 0
        print("\n--- RESULTADOS DE LA CONSULTA ---")
        for i in range(self.__total_registros):
            reg = self.__registros[i]
            coincide = False
            if criterio == "1" and reg.obtener_cedula() == valor_busqueda.strip():
                coincide = True
            elif criterio == "2" and str(reg.obtener_mes()) == valor_busqueda.strip():
                coincide = True
            elif criterio == "3" and reg.obtener_codigo_estado() == valor_busqueda.strip().upper():
                coincide = True

            if coincide:
                print(reg.mostrar_detalle())
                encontrados += 1

        if encontrados == 0:
            print("No se encontraron registros que coincidan con el criterio.")

    def mostrar_reporte_resumen(self):
        if self.__total_empleados == 0:
            print("\nNo hay datos suficientes para generar el reporte.")
            return

        print("\n--- REPORTE DE RESUMEN (MATRIZ DE APORTES POR INTEGRANTE Y MES) ---")
        encabezado = f"{'Empleado':<20}"
        for mes in self.__meses:
            encabezado += f"{mes:>8}"
        encabezado += f"{'Total':>10}{'Prom.':>9}"
        print(encabezado)
        print("-" * len(encabezado))

        totales_mes = [0.0] * self.__total_meses
        gran_total = 0.0

        for i in range(self.__total_empleados):
            nombre = str(self.__nombres_empleados[i])[:19]
            fila = f"{nombre:<20}"
            total_empleado = 0.0
            for m in range(self.__total_meses):
                monto = float(self.__matriz_aportes[i][m])
                fila += f"{monto:>8.2f}"
                total_empleado += monto
                totales_mes[m] += monto
            promedio_empleado = total_empleado / float(self.__total_meses)
            gran_total += total_empleado
            fila += f"{total_empleado:>10.2f}{promedio_empleado:>9.2f}"
            print(fila)

        print("-" * len(encabezado))
        fila_totales = f"{'TOTAL MES':<20}"
        fila_promedios = f"{'PROMEDIO MES':<20}"
        for m in range(self.__total_meses):
            fila_totales += f"{totales_mes[m]:>8.2f}"
            prom_mes = totales_mes[m] / float(self.__total_empleados)
            fila_promedios += f"{prom_mes:>8.2f}"
        fila_totales += f"{gran_total:>10.2f}{(gran_total / float(self.__total_meses)):>9.2f}"
        fila_promedios += f"{(gran_total / float(self.__total_empleados)):>10.2f}{'':>9}"
        print(fila_totales)
        print(fila_promedios)


def leer_texto_no_vacio(mensaje: str) -> str:
    while True:
        texto = input(mensaje).strip()
        if len(texto) > 0:
            return texto
        print("Error: El campo no puede estar vacio.")


def leer_cedula(mensaje: str) -> str:
    while True:
        cedula = input(mensaje).strip()
        if cedula.isdigit() and len(cedula) == 10:
            return cedula
        print("Error: Ingrese una cedula valida de 10 digitos numericos.")


def leer_entero_rango(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        try:
            numero = int(input(mensaje).strip())
            if minimo <= numero <= maximo:
                return numero
            print(f"Error: Ingrese un numero entero entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: Debe ingresar un numero entero valido.")


def leer_float_positivo(mensaje: str) -> float:
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor > 0.0:
                return valor
            print("Error: El valor del aporte debe ser mayor que cero.")
        except ValueError:
            print("Error: Debe ingresar un valor numerico valido (ejemplo: 25.50).")


def leer_estado_aporte(mensaje: str) -> bool:
    while True:
        opcion = input(mensaje).strip().upper()
        if opcion == 'A':
            return True
        if opcion == 'P':
            return False
        print("Error: Ingrese 'A' para Al dia o 'P' para Pendiente.")


def ejecutar_menu():
    asociacion = AsociacionEmpleados(max_empleados=50, total_meses=12)
    while True:
        print("\n=== SISTEMA C: APORTES DE ASOCIACION DE EMPLEADOS ===")
        print("1. Registrar aporte")
        print("2. Visualizar todos los aportes")
        print("3. Consultar aportes por criterio")
        print("4. Mostrar reporte de resumen (matriz, totales y promedios)")
        print("5. Salir")

        opcion = input("Seleccione una opcion (1-5): ").strip()

        if opcion == "1":
            print("\n--- REGISTRO DE APORTE ---")
            cedula = leer_cedula("Cedula (10 digitos): ")
            nombres = leer_texto_no_vacio("Nombres completos: ")
            cargo = leer_texto_no_vacio("Cargo: ")
            mes = leer_entero_rango("Mes (1-12): ", 1, 12)
            valor = leer_float_positivo("Valor del aporte ($): ")
            al_dia = leer_estado_aporte("Estado ('A' = Al dia, 'P' = Pendiente): ")
            if asociacion.registrar_aporte(cedula, nombres, cargo, mes, valor, al_dia):
                print("Aporte registrado correctamente.")

        elif opcion == "2":
            asociacion.visualizar_todos()

        elif opcion == "3":
            print("\n--- CONSULTA POR CRITERIO ---")
            print("1. Por cedula")
            print("2. Por mes (1-12)")
            print("3. Por estado ('A' = Al dia, 'P' = Pendiente)")
            criterio = input("Seleccione el criterio (1-3): ").strip()
            if criterio in ("1", "2", "3"):
                valor_busqueda = leer_texto_no_vacio("Ingrese el valor a buscar: ")
                asociacion.consultar_por_criterio(criterio, valor_busqueda)
            else:
                print("Error: Criterio no valido.")

        elif opcion == "4":
            asociacion.mostrar_reporte_resumen()

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Error: Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    ejecutar_menu()