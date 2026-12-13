# SopranoMC/Cadence-1

## Resumen

Cadence-1 es un modelo de control de movimiento para Soprano, un agente automatizado que juega a Minecraft Java 26.4. Lo desarrolla SopranoMC y no es un modelo de lenguaje: es una red neuronal de política de movimiento que, dado un destino y una ruta calculada por A*, decide en cada tick donde despegar, como encarar el salto y como aterrizar para recorrer el trayecto lo mas rapido posible. Se distribuye como pesos binarios en formato propietario SNM1/SNM2 que se cargan directamente desde el runtime de Java del mod.

La familia incluye seis variantes con distintos tamanos: desde el modelo destilado de 3,90M de parametros (15 MiB) que viene incluido en el mod, hasta el teacher completo de 102,59M de parametros (391 MiB). Todas las variantes ejecutan la inferencia en CPU, sin GPU ni Python, con tiempos de 3,4 ms a 36,2 ms en el percentil 95 medidos sobre un Core i3-13100TE con 16 GiB de RAM.

Su relevancia es practica: demuestra que la destilacion de conocimiento y el aprendizaje por imitacion sobre un planificador clasico pueden mejorar la navegacion de un agente de juego sin incrementar el coste de inferencia. En rutas seleccionadas de crestas amplias, Cadence-1 Distilled completa el recorrido en 169 ticks frente a los 230 del Soprano original, una mejora de 3,05 segundos a 20 ticks por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica de movimiento (multi-cabeza con cinco redes compartidas para despegue, aproximaciones cortas o deslizantes, esquinas, eleccion de ruta y saltos junto a muros); no es un transformer |
| Parametros totales | 3,90M (Distilled, Takeoff); 5,15M (Baseline); 26,13M (Medium); 102,59M (Full, Takeoff-Full) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa 448 entradas por tick que describen jugador, geometria y ruta |
| Tipos de cuantizacion | No disponible; pesos binarios propietarios sin variantes cuantizadas publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | SNM1 / SNM2 (binario propietario de Soprano, con checksum embebido); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo de lenguaje. Es una politica de control que recibe 448 entradas por tick (estado del jugador, geometria del entorno y ruta planificada) y puntua 15 opciones de movimiento. Cinco redes compartidas especializan la decision en despegue, aproximaciones cortas o deslizantes, esquinas, eleccion de ruta y saltos alrededor de muros. El controlador simula el movimiento antes de aplicar los controles, verifica el aterrizaje y actualiza su previsualizacion con la posicion real del jugador en el tick siguiente. Soprano aporta las redes compartidas y el simulador; los ficheros exportados solo contienen la red de caminata y su checksum.

El entrenamiento combina aprendizaje por imitacion, destilacion de conocimiento y aprendizaje por refuerzo. Full se entreno primero sobre 96 familias de circuitos procedurales y despues sobre terreno de cuevas natural. Distilled aprendio que acciones preferia Full y las puntuaciones que asignaba al resto de opciones. Takeoff-Full comparo movimientos iniciales alternativos en simulacion para aprender a elegir el momento de despegue. La variante Baseline reproduce el comportamiento del modelo anterior.

## Capacidades

- Navegacion sobre terreno de Minecraft Java 26.4: recibe un destino y sigue la ruta de A* decidiendo despegues, aterrizajes y esquinas.
- Desviacion planificada de hasta 15 bloques respecto a la ruta original para mantener velocidad en colinas, cortar esquinas o buscar mejores aproximaciones.
- Decision de salto y temporizacion de despegue (variantes Takeoff y Takeoff-Full entrenadas especificamente para comparar despegues).
- Simulacion interna del movimiento antes de aplicar controles y verificacion del aterrizaje.
- Actualizacion de la previsualizacion con la posicion real del jugador en cada tick.
- Inferencia local en CPU sin GPU, Python ni descargas adicionales.
- Integracion con comandos de Soprano: `#goto`, `#cadenceModel`, `#cadencePreview`, `#cadenceMovement`.
- Previsualizacion visual de la siguiente accion mediante flecha cian.
- No soporta tool calling, agentes multi-paso, vision, audio ni generacion de texto: es exclusivamente un controlador de movimiento.

## Casos de uso

- Automatizacion de trayectos en modpacks: el agente recorre distancias largas con `#goto` manteniendo velocidad en colinas y terrenos irregulares, gracias a la desviacion de hasta 15 bloques que le permite trazar lineas mas eficientes que el planificador clasico.
- Servidores y entornos de prueba sin GPU: la variante Distilled (3,4 ms en CPU) permite ejecutar el agente en portatiles y maquinas modestas sin hardware dedicado.
- Comparacion de estrategias de navegacion en investigacion: las seis variantes (Baseline, Distilled, Takeoff, Medium, Full, Takeoff-Full) permiten aislar el efecto del tamano del estudiante y del entrenamiento de despegue sobre el mismo conjunto de rutas.
- Evaluacion de destilacion de conocimiento en agentes de juego: la diferencia de 26 ticks a favor de Full frente a Distilled sobre 221 rutas reales sirve como caso de estudio del coste de comprimir un teacher.
- Reproduccion de comportamiento de un modelo anterior: la variante Baseline (5,15M, 4,0 ms) permite comparar el comportamiento del agente previo contra las versiones nuevas en el mismo cliente 26.4.
- Desarrollo de mods y plugins sobre Soprano: los ficheros SNM1/SNM2 se cargan directamente desde el runtime de Java, lo que facilita empaquetar variantes en un modpack o perfil.
- Pruebas de rendimiento en rutas de cuevas y terrazas: el modelo esta entrenado tambien sobre terreno de cuevas natural, lo que permite validar navegacion en entornos cerrados y giros estrechos.

## Benchmarks y rendimiento

Los datos publicados son tiempos de recorrido en ticks (20 ticks por segundo) sobre rutas grabadas en un cliente y servidor reales de la version 26.4, con sprint jumping activado y Fast Mode desactivado. El cronometro arranca cuando Soprano recibe el objetivo y termina cuando el jugador se detiene.

| Ruta | Soprano (ticks) | Cadence-1 Distilled (ticks) | Saltos de sprint Soprano / Cadence |
|---|---:|---:|---:|
| Crestas amplias | 230 | 169 | 13 / 11 |
| Giro en cueva estrecha | 88 | 69 | 0 / 8 |
| Ocho escalones hacia arriba | 134 | 129 | 11 / 4 |
| Sprint en llano | 108 | 109 | 7 / 7 |
| Cuatro terrazas hacia abajo | 163 | 164 | 11 / 11 |

En llano ambos emplearon exactamente 95 ticks en llegar al objetivo. Sobre 221 rutas reales, Full ahorro 26 ticks en total frente a Distilled. No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas comparativas de recorrido.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU, Python ni descargas adicionales.
- Tiempos de inferencia en percentil 95 medidos en un Core i3-13100TE con 16 GiB de RAM: 3,4 ms (Distilled, Takeoff), 4,0 ms (Baseline), 16,1 ms (Medium), 36,2 ms (Full), 35,8 ms (Takeoff-Full).
- Minecraft dispone de 50 ms por tick completo, por lo que las variantes teacher (Full y Takeoff-Full) pueden provocar tirones; si el juego se ralentiza, se recomienda volver a Distilled.
- Tamanos de pesos: 15 MiB (Distilled, Takeoff), 20 MiB (Baseline), 100 MiB (Medium), 391 MiB (Full, Takeoff-Full).
- Despliegue: mod Soprano 26.4 Fabric, version minima 1.3.0-nightly.6; los ficheros se colocan en `baritone/cadence` dentro de la carpeta del perfil.
- No hay soporte de vLLM, llama.cpp, Ollama ni TGI: el modelo se carga a traves del runtime de Java del mod.
- Latencia y throughput: ver tabla de CPU time en la seccion de especificaciones; no se publican mas metricas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | CPU (p95) | Pesos | Funcion | Licencia |
|---|---:|---:|---:|---|---|
| Cadence-1 Distilled | 3,90M | 3,4 ms | 15 MiB | Navegacion Minecraft (estudiante) | No disponible |
| Cadence-1 Medium | 26,13M | 16,1 ms | 100 MiB | Navegacion Minecraft (estudiante ampliado) | No disponible |
| Cadence-1 Full | 102,59M | 36,2 ms | 391 MiB | Navegacion Minecraft (teacher) | No disponible |
| Cadence-1 Baseline | 5,15M | 4,0 ms | 20 MiB | Reproduccion del modelo anterior | No disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada. La comparativa interna entre variantes es la unica disponible.

## Limitaciones y advertencias

- Ambito restringido: solo funciona con Soprano 26.4 Fabric (version minima 1.3.0-nightly.6) y Minecraft Java 26.4; no es reutilizable fuera de ese entorno.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling ni agentes multi-paso.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de distribuirlo en productos.
- Riesgo de tirones con las variantes teacher: Full y Takeoff-Full consumen 36,2 y 35,8 ms por inferencia frente a los 50 ms de un tick, lo que puede degradar la experiencia en equipos lentos.
- Desviacion limitada: el modelo puede separarse hasta 15 bloques de la ruta planificada; no se documenta el comportamiento fuera de ese margen.
- Entrenamiento sobre circuitos procedurales y cuevas naturales: no hay datos publicados sobre rendimiento en otros biomas, dimensiones (Nether, End) o mods que alteren la fisica.
- Idiomas: solo se declara ingles; los comandos y la interfaz estan en ese idioma.
- Solo se declaran rutas seleccionadas en los ejemplos; los resultados pueden no generalizar a todos los terrenos.
- Formato binario propietario sin checksum verificable externamente mas alla del fichero SHA256SUMS publicado.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento adversarial; al ser un agente de control, el riesgo principal es de navegacion erronea o bloqueo, no de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SopranoMC/Cadence-1
- Descarga de Soprano: https://soprano.jusjcb.xyz/#download
- Video de ejemplo (sprint jumps): https://huggingface.co/SopranoMC/Cadence-1/resolve/main/examples/sprint-jumps.mp4
- Video comparativo de crestas: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/examples/ridge-race.mp4
- Imagen comparativa de crestas: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/examples/ridge-race.webp
- Video de sprint en llano: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/examples/flat.mp4
- Pesos Distilled: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Distilled.bin?download=true
- Pesos Takeoff: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Takeoff.bin?download=true
- Pesos Medium: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Medium.bin?download=true
- Pesos Full: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Full.bin?download=true
- Pesos Takeoff-Full: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Takeoff-Full.bin?download=true
- Pesos Baseline: https://huggingface.co/SopranoMC/Cadence-1/resolve/main/Cadence-1-Baseline.bin?download=true
- Hashes SHA256: https://huggingface.co/SopranoMC/Cadence-1/blob/main/SHA256SUMS
- Lista de ficheros en JSON: https://huggingface.co/SopranoMC/Cadence-1/blob/main/models.json
