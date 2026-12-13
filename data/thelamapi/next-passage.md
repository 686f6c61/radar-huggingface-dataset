# thelamapi/Next-Passage

## Resumen

Next Passage es un planificador de trayectorias para robots que opera sobre una rejilla discreta en la que las puertas se abren y cierran según un horario fijo y los obstáculos patrullan pasillos y se detienen de forma aleatoria. Lo desarrolla el usuario thelamapi y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje ni una red neuronal: es un algoritmo de búsqueda A* que planifica en el espacio y en el tiempo, incorporando una acción de espera para sincronizarse con la apertura de puertas o dejar pasar a un obstáculo.

El problema que resuelve es la planificación segura en entornos dinámicos con eventos programados. Los planificadores estáticos clásicos calculan la ruta más corta ignorando el tiempo y colisionan con frecuencia (61,3 % de episodios con colisión en la evaluación del autor), mientras que las variantes reactivas reducen el fallo a costa de más pasos y replanificaciones. Next Passage elimina por completo las colisiones (0 % en 600 episodios) a cambio de un coste computacional mayor: 10,9 ms por episodio en Python frente a 0,9-1,3 ms de las alternativas.

Es relevante ahora como referencia reproducible y didáctica de planificación espacio-temporal en robótica, con un espacio interactivo en el navegador que permite comparar los tres planificadores con semillas, densidades y probabilidades de parada configurables. El alcance es exclusivamente de simulación: no se ha validado en ningún robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador A* sobre espacio de estados (celda, t) con acciones {esperar, N, S, E, O} |
| Parametros totales | no disponible (no es un modelo neuronal; no tiene parametros aprendidos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (horizonte de planificacion de 160 pasos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (codigo Python y port JavaScript; sin pesos) |

## Arquitectura y entrenamiento

Next Passage no entrena ningun modelo. Es un planificador determinista basado en busqueda A* sobre el producto cartesiano de la posicion en la rejilla y el instante temporal. La heuristica es la distancia BFS estatica hasta el objetivo, que resulta admisible porque ignora las restricciones temporales. El horizonte de busqueda es de 160 pasos y el conjunto de acciones incluye esperar en la celda actual, lo que permite sincronizar la llegada a una puerta con su apertura o ceder el paso a un obstaculo.

El entorno simulado es una rejilla de 21×15 con tres muros, cada uno con un hueco abierto y una puerta programada, ademas de pilares y entre 3, 6 o 10 obstaculos en patrulla. Los obstaculos avanzan una celda por paso en un bucle de ida y vuelta y se detienen con probabilidad p; ignoran al robot. El planificador evita las celdas que predice ocupadas en t o t−1, lo que cubre intercambios de posicion y paradas de un solo paso, y solo entra en una puerta si esta abierta en el momento de llegada. Cuando la fase observada de un obstaculo difiere de la prediccion, se replanifica. El port JavaScript del Space reproduce exactamente el comportamiento de Python (paridad verificada en 6 casos con 0 discrepancias).

## Capacidades

- Planificacion de rutas en rejillas con restricciones temporales (puertas programadas, obstaculos en movimiento).
- Razonamiento espacio-temporal mediante la accion de espera, que permite sincronizar con eventos futuros.
- Replanificacion en linea cuando un obstaculo se desvia de su prediccion.
- Evitacion de colisiones con cobertura de intercambios de celdas y paradas de un solo paso.
- Ejecucion determinista y reproducible a partir de una semilla de escenario.
- Dos implementaciones con paridad funcional: Python (inferencia por linea de comandos) y JavaScript (ejecucion en navegador).
- No soporta tool calling, agentes, capacidades multilingues ni vision: no es un modelo generativo.

## Casos de uso

- Comparacion de planificadores en docencia e investigacion: el Space ejecuta los tres planificadores sobre la misma semilla, densidad y tasa de parada, lo que permite analizar el compromiso entre seguridad, longitud de ruta y coste de computo de forma controlada.
- Validacion de heuristicas de busqueda: el codigo sirve como banco de pruebas para heuristicas admisibles en planificacion espacio-temporal, con metricas de nodos expandidos y pasos por episodio ya instrumentadas.
- Desarrollo de logica de replanificacion: el mecanismo de deteccion de desviacion de fase de los obstaculos es un ejemplo concreto y aislado para probar estrategias de replanificacion antes de integrarlas en un sistema mayor.
- Generacion de datos sinteticos de navegacion: los episodios producidos (rutas, colisiones, tiempos de llegada) pueden alimentar pipelines de evaluacion de politicas de navegacion o de aprendizaje por refuerzo.
- Pruebas de regresion de simuladores de robotica: los resultados de referencia del autor (600 episodios, 0 % de colisiones) permiten detectar regresiones al modificar un simulador de rejilla con puertas y agentes moviles.
- Prototipado rapido en navegador: el port JavaScript facilita integrar la logica de planificacion en demostraciones web o herramientas de visualizacion sin dependencias de Python.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 600 episodios de test por planificador (100 semillas × 3 densidades × 2 tasas de parada):

| Planificador | Llega | Episodios con colision | Puerta cerrada sobre el robot por episodio | Pasos ÷ longitud estatica mas corta | Replanificaciones por episodio | Nodos de busqueda por episodio | ms Python por episodio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Next Passage (consciente del tiempo) | 100,0 % | 0,0 % | 0,000 | 1,13 | 19,5 | 1438 | 10,9 |
| Estatico + replanificacion reactiva | 100,0 % | 50,0 % | 0,173 | 1,26 | 1,7 | 434 | 1,3 |
| Ruta mas corta estatica | 100,0 % | 61,3 % | 0,192 | 1,10 | 0,0 | 194 | 0,9 |

En los 600 episodios en los que todos los planificadores llegaron, la media de pasos hasta la llegada fue de 30,8 (consciente del tiempo), 34,3 (reactivo) y 30,1 (estatico). Proporcion de episodios con algun evento inseguro (colision o cierre de puerta sobre el robot):

| Condicion | Consciente del tiempo | Reactivo | Estatico |
|---|---:|---:|---:|
| baja / parada=0,1 | 0 % | 36 % | 53 % |
| baja / parada=0,25 | 0 % | 41 % | 48 % |
| media / parada=0,1 | 0 % | 64 % | 74 % |
| media / parada=0,25 | 0 % | 61 % | 72 % |
| alta / parada=0,1 | 0 % | 76 % | 88 % |
| alta / parada=0,25 | 0 % | 77 % | 85 % |

## Requisitos de hardware

- No requiere GPU: es un planificador en CPU. Los tiempos declarados (10,9 ms por episodio en Python) se midieron en una NVIDIA L4, pero el calculo es de CPU.
- Memoria despreciable: el estado es una rejilla de 21×15 con un horizonte de 160 pasos; no hay pesos que cargar.
- Cabe en cualquier maquina de desarrollo, incluidos portatiles modestos y navegadores.
- Despliegue: script `inference.py` con argumentos `--seed`, `--density` y `--planner`, ademas de `--selftest`; el Space de Hugging Face ejecuta el port JavaScript en el navegador.
- Latencia: 10,9 ms por episodio en Python para el planificador consciente del tiempo; el coste crece con el horizonte y el numero de obstaculos, por lo que en un sistema real haria falta un presupuesto de tiempo por replanificacion.

## Comparativa con modelos similares

| Sistema | Tipo | Entorno | Colisiones | Coste por episodio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Next Passage | A* espacio-temporal con espera | Rejilla con puertas programadas y obstaculos que se detienen | 0,0 % | 10,9 ms, 1438 nodos | Apache 2.0 | Hugging Face (repo y Space) |
| Estatico + replanificacion reactiva | Ruta mas corta con replanificacion al detectar conflicto | Mismo entorno | 50,0 % | 1,3 ms, 434 nodos | incluido en el repo | Hugging Face |
| Ruta mas corta estatica | BFS/A* sin tiempo | Mismo entorno | 61,3 % | 0,9 ms, 194 nodos | incluido en el repo | Hugging Face |

No se dispone de comparacion con planificadores externos (por ejemplo, variantes de CBS o planificadores temporales de librerias de robotica) en la informacion proporcionada.

## Limitaciones y advertencias

- Entorno discreto con localizacion perfecta y conocimiento perfecto del horario de puertas; no hay incertidumbre en la observacion.
- Los obstaculos nunca reaccionan al robot; multitudes y vehiculos reales si lo hacen, por lo que el modelo de comportamiento es optimista.
- El esfuerzo de busqueda crece con el horizonte y el numero de obstaculos; sin un presupuesto de tiempo por replanificacion, el coste puede ser prohibitivo en tiempo real.
- Solo simulado: no se ha validado en ningun robot fisico.
- Sin resultados de benchmarks frente a planificadores de referencia de la literatura; las cifras son autoevaluadas por el autor.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso o validacion independiente.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- No es un modelo de lenguaje: no procesa texto, no genera respuestas y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Passage
- Demo interactiva (Space): https://huggingface.co/spaces/thelamapi/Next-Passage
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/67d46bc5fe6ad6f6511d6f44/2D4Y52sSLir2ICTIXeu62.png
