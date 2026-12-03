from animal import Animal
from sistema import SistemaMonitoreo
from bitacora_patrulla import BitacoraPatrulla

print("Guardianes del Petén — Bryan Alexander Arita García · G2\n")

sistema = SistemaMonitoreo()

print("=== ZONAS ===")
sistema.registrar_zona("Laguna del Tigre", "núcleo")
sistema.registrar_zona("Mirador-Río Azul", "núcleo")
sistema.registrar_zona("Amortiguamiento Norte", "amortiguamiento")
sistema.registrar_zona("Uaxactún", "uso múltiple")
sistema.registrar_zona("Zona Misteriosa", "turística")  # RECHAZO 1: tipo inexistente

print("\n=== GUARDARRECURSOS ===")
sistema.registrar_guardarrecursos("GR-07", "Mateo Chayax")
sistema.registrar_guardarrecursos("gr07", "Código Malo")  # RECHAZO 2: código inválido
sistema.definir_turno("GR-07")

print("\n=== ANIMALES ===")
sistema.registrar_animal("JAG-001", "Balam", "jaguar", True, 70)
sistema.registrar_animal("TAP-001", "Tziquin", "tapir", True, 220)
sistema.registrar_animal("GUA-001", "Kinich", "guacamaya roja", True)
sistema.registrar_animal("COC-001", "Chaac", "cocodrilo de pantano", False, 4)
sistema.registrar_animal("VEN-001", "Ceh", "venado cola blanca", False, 10)
sistema.registrar_animal("jag001", "Balam", "jaguar", True)   # RECHAZO 3: formato inválido
sistema.registrar_animal("JAG-001", "Otro", "jaguar", True)   # RECHAZO 4: código repetido
sistema.registrar_animal("TAP-002", "Falso", "tapir", False)  # RECHAZO 5: peligro no coincide

print("\n=== COLLARES ===")
sistema.registrar_collar("COL-01", 80)
sistema.registrar_collar("COL-02", 8)
sistema.registrar_collar("COL-03", 55)
sistema.registrar_collar("COL-04", 60)   # queda libre para probar el artículo 4
sistema.registrar_collar("COL-01", 90)   # RECHAZO 6: código de collar repetido (artículo 10)
sistema.registrar_collar("COL-05", 150)  # RECHAZO 7: batería fuera de rango

print("\n=== ASIGNAR COLLAR ===")
sistema.asignar_collar("COL-01", "JAG-001")
sistema.asignar_collar("COL-02", "TAP-001")
sistema.asignar_collar("COL-03", "VEN-001")
sistema.asignar_collar("COL-01", "GUA-001")  # RECHAZO 8: el collar ya está asignado
sistema.asignar_collar("COL-04", "JAG-001")  # RECHAZO 9: el animal ya lleva otro collar
sistema.asignar_collar("COL-99", "JAG-001")  # RECHAZO 10: el collar no existe

print("\n=== REPORTAR POSICIÓN ===")
sistema.reportar_posicion("COL-01", "Laguna del Tigre", "06:30")
sistema.reportar_posicion("COL-01", "Uaxactún", "18:30")       # animal en peligro: alerta alta y SMS
sistema.reportar_posicion("COL-03", "Uaxactún", "19:00")       # no está en peligro: sin alerta
sistema.reportar_posicion("COL-02", "Mirador-Río Azul", "07:00")  # RECHAZO 11: batería baja
sistema.reportar_posicion("COL-01", "Río Desconocido", "20:00")   # RECHAZO 12: zona no registrada

print("\n=== REGISTRAR AVISTAMIENTO ===")
sistema.registrar_avistamiento("GR-07", "COC-001", "Laguna del Tigre", "09:15")
sistema.registrar_avistamiento("GR7", "COC-001", "Laguna del Tigre", "09:20")  # RECHAZO 13: código inválido

print("\n=== ATENDER ALERTA ===")
sistema.listar_alertas_pendientes()
sistema.atender_alerta(1, "GR-07")
sistema.atender_alerta(1, "GR-07")  # RECHAZO 14: ya fue atendida
sistema.listar_alertas_pendientes()

print("\n=== CAMBIO DE BATERÍA ===")
sistema.registrar_cambio_bateria("GR-07", "COL-02", 90)
sistema.registrar_cambio_bateria("GR-07", "COL-02", 120)  # RECHAZO 15: nivel fuera de rango
sistema.reportar_posicion("COL-02", "Mirador-Río Azul", "08:00")  # ahora sí puede reportar

print("\n=== CONSULTAR MOVIMIENTOS ===")
sistema.consultar_movimientos("JAG-001")
sistema.consultar_movimientos("TAP-001")
sistema.consultar_movimientos("XXX-000")  # el animal no existe

print("\n=== HERENCIA ===")
# Para cada especie: un método heredado sin cambios, uno sobrescrito y uno propio
jaguar = sistema.buscar_animal("JAG-001")
print("Jaguar    | heredado  tiene_collar():", jaguar.tiene_collar())
print("Jaguar    | sobrescrito descripcion():", jaguar.descripcion())
print("Jaguar    | propio    tipo_de_territorio():", jaguar.tipo_de_territorio())

tapir = sistema.buscar_animal("TAP-001")
print("Tapir     | heredado  tiene_collar():", tapir.tiene_collar())
print("Tapir     | sobrescrito descripcion():", tapir.descripcion())
print("Tapir     | propio    es_adulto():", tapir.es_adulto())

guacamaya = sistema.buscar_animal("GUA-001")
print("Guacamaya | heredado  tiene_collar():", guacamaya.tiene_collar())
print("Guacamaya | sobrescrito descripcion():", guacamaya.descripcion())
print("Guacamaya | propio    puede_volar_lejos():", guacamaya.puede_volar_lejos())

cocodrilo = sistema.buscar_animal("COC-001")
print("Cocodrilo | heredado  tiene_collar():", cocodrilo.tiene_collar())
print("Cocodrilo | sobrescrito descripcion():", cocodrilo.descripcion())
print("Cocodrilo | propio    riesgo_para_personas():", cocodrilo.riesgo_para_personas())

venado = sistema.buscar_animal("VEN-001")
print("Venado    | heredado  tiene_collar():", venado.tiene_collar())
print("Venado    | sobrescrito descripcion():", venado.descripcion())
print("Venado    | propio    es_macho():", venado.es_macho())

print("\n=== POLIMORFISMO ===")
# Un solo ciclo recorre a todos los animales, sin preguntar de qué especie es cada uno
for animal in sistema.animales:
    print("-", animal.describir())

print("\n=== ORDENAR ALERTAS ===")
# Cinco alertas nuevas, a propósito en desorden (altas y medias, con horas distintas)
sistema.crear_alerta("batería baja", "media", "Collar COL-04 con 7 % de batería", "14:20")
sistema.crear_alerta("acercamiento a comunidad", "alta", "Balam (JAG-001) en Uaxactún", "16:45")
sistema.crear_alerta("batería baja", "media", "Collar COL-05 con 5 % de batería", "05:10")
sistema.crear_alerta("acercamiento a comunidad", "alta", "Tziquin (TAP-001) en Uaxactún", "09:30")
sistema.crear_alerta("acercamiento a comunidad", "alta", "Kinich (GUA-001) en Uaxactún", "06:15")

print("\nLista ANTES de ordenar:")
for alerta in sistema.alertas:
    print(f"  #{alerta.numero} [{alerta.prioridad}] {alerta.hora} - {alerta.detalle}")

sistema.ordenar_alertas()

print("\nLista DESPUÉS de ordenar (altas primero; entre iguales, la hora más temprana):")
for alerta in sistema.alertas:
    print(f"  #{alerta.numero} [{alerta.prioridad}] {alerta.hora} - {alerta.detalle}")

print("\n=== BUSCAR ANIMAL POR CÓDIGO ===")
# buscar_animal ordena la lista por código y luego busca partiéndola a la mitad
primero = sistema.buscar_animal("COC-001")   # el primero de la lista ordenada
ultimo = sistema.buscar_animal("VEN-001")    # el último de la lista ordenada
no_existe = sistema.buscar_animal("XXX-000") # no existe

print("Animales ordenados por código:")
for animal in sistema.animales:
    print("  ", animal.codigo)
print("Buscar COC-001 (el primero):", primero.descripcion())
print("Buscar VEN-001 (el último):", ultimo.descripcion())
print("Buscar XXX-000 (no existe):", no_existe)

print("\n=== ZONAS DENTRO DE ZONAS ===")
# Mapa de tres niveles: zona -> sector -> aguada
laguna = sistema.buscar_zona("Laguna del Tigre")
mirador = sistema.buscar_zona("Mirador-Río Azul")
uaxactun = sistema.buscar_zona("Uaxactún")
sector_norte = sistema.registrar_zona("Sector Norte", "núcleo", laguna)
aguada_alta = sistema.registrar_zona("Aguada Alta", "núcleo", sector_norte)
sistema.registrar_zona("Aguada Baja", "núcleo", sector_norte)
sistema.registrar_zona("Sector Sur", "núcleo", laguna)
sector_cuenca = sistema.registrar_zona("Sector Cuenca", "núcleo", mirador)
aguada_chica = sistema.registrar_zona("Aguada Chica", "núcleo", sector_cuenca)
sector_aldea = sistema.registrar_zona("Sector Aldea", "uso múltiple", uaxactun)
sistema.registrar_zona("Sector Fantasma", "turística", laguna)  # RECHAZO 16: tipo inexistente en una subzona

print("\nAnimales ubicados en cada nivel:")
# Los animales se buscan por código y se ubican en su zona
laguna.ubicar(sistema.buscar_animal("GUA-001"))
print("  Kinich (GUA-001) en Laguna del Tigre (primer nivel)")
sector_norte.ubicar(sistema.buscar_animal("TAP-001"))
print("  Tziquin (TAP-001) en Sector Norte (segundo nivel)")
aguada_alta.ubicar(sistema.buscar_animal("JAG-001"))
print("  Balam (JAG-001) en Aguada Alta (tercer nivel)")
aguada_chica.ubicar(sistema.buscar_animal("COC-001"))
print("  Chaac (COC-001) en Aguada Chica (tercer nivel)")
sector_aldea.ubicar(sistema.buscar_animal("VEN-001"))
print("  Ceh (VEN-001) en Sector Aldea (segundo nivel)")

print("\n=== MAPA DE LA RESERVA ===")
for zona in sistema.zonas:
    zona.mostrar()

print("\n=== CONTAR ANIMALES ===")
print("Animales en toda la reserva:", sistema.contar_animales())
print("Animales en Laguna del Tigre (con sus sectores):", laguna.contar_animales())

print("\n=== BUSCAR UN SECTOR ===")
profundo = sistema.buscar_sector("Aguada Alta")       # del nivel más profundo
primer_nivel = sistema.buscar_sector("Mirador-Río Azul")  # de primer nivel
no_existe = sistema.buscar_sector("Aguada Perdida")   # no existe
print("Buscar Aguada Alta (nivel más profundo):", profundo.nombre, f"({profundo.tipo})")
print("Buscar Mirador-Río Azul (primer nivel):", primer_nivel.nombre, f"({primer_nivel.tipo})")
print("Buscar Aguada Perdida (no existe):", no_existe)

print("\n=== COLA DE ALERTAS ===")
# La caseta de Uaxactún empieza con un sistema nuevo, con la cola vacía
caseta = SistemaMonitoreo()
caseta.crear_alerta("batería baja", "media", "Collar COL-04 con 7 % de batería", "05:10")
caseta.crear_alerta("acercamiento a comunidad", "alta", "Balam (JAG-001) en Uaxactún", "06:40")
caseta.crear_alerta("batería baja", "media", "Collar COL-05 con 5 % de batería", "08:15")
caseta.crear_alerta("acercamiento a comunidad", "alta", "Tziquin (TAP-001) en Uaxactún", "09:30")
print("Alertas en la cola:", caseta.cola_alertas.tamanio())
siguiente = caseta.cola_alertas.siguiente()
print(f"La siguiente en atender: #{siguiente.numero} - {siguiente.detalle}")

print("\n=== ATENDER ALERTAS EN ORDEN DE LLEGADA ===")
primera = caseta.atender_siguiente_alerta("GR-07")
print(f"Salió la alerta #{primera.numero} ({primera.hora})")
segunda = caseta.atender_siguiente_alerta("GR-07")
print(f"Salió la alerta #{segunda.numero} ({segunda.hora})")
print("Alertas que quedan en la cola:", caseta.cola_alertas.tamanio())

print("\n=== BITÁCORA DE PATRULLA ===")
caseta.bitacora.registrar("Salí de la caseta hacia el Sector Aldea")
caseta.bitacora.registrar("Revisé la aguada Los Patos")
caseta.bitacora.registrar("Vi huellas de tapir cerca del río")
caseta.bitacora.registrar("Anoté mal una hora de salida")
print("Última anotación:", caseta.bitacora.ultima())
deshecha = caseta.bitacora.deshacer()
print("Se deshizo:", deshecha)
print("Bitácora completa (de la más reciente a la más antigua):")
caseta.bitacora.mostrar()
bitacora_nueva = BitacoraPatrulla()
print("Deshacer en una bitácora vacía:", bitacora_nueva.deshacer())

print("\n=== VACIAR LA COLA ===")
caseta.atender_siguiente_alerta("GR-07")
caseta.atender_siguiente_alerta("GR-07")
print("Alertas que quedan en la cola:", caseta.cola_alertas.tamanio())
resultado = caseta.atender_siguiente_alerta("GR-07")  # la cola ya está vacía
print("Resultado:", resultado)

print("\n=== ANIMAL ABSTRACTO ===")
print("Al intentar crear un Animal directo (debe dar TypeError):")
try:
    Animal("ANI-001", "Animal a secas", False)
except TypeError as e:
    print(f"Animal es abstracta, no se puede crear directo: {e}")
