# sosa-the-builder/weight-space-walk

## Resumen
Trailhead es un conjunto de redes neuronales dedicadas a la búsqueda de caminos (pathfinding) sobre una rejilla 25 × 17, creado por sosa-the-builder para la competición PokéBench de Andrew Orobator. El modelo aprende a elegir movimientos hacia un objetivo mediante programación directa del espacio de pesos (weight-space programming): el autor escribió las matrices enteras a mano y las iteró contra casos de desarrollo, sin entrenamiento por gradiente. Hay dos especialistas: uno de caminar (`model_ws_walk.npz`) y otro combinado de caminar y correr (`model_ws_foot.npz`).

La relevancia del artefacto es conceptual más que de escala: demuestra que se puede construir un planificador funcional con 23 762 pesos no nulos y matrices enteras interpretables neurona a neurona, sin descenso de gradiente. El especialista de caminar usa 96 canales por casilla; la red de caminar y correr añade un flag de "zapatillas de correr" (canal 24) que cambia la ruta óptima según el coste en fotogramas del movimiento.

El modelo se distribuye como pesos NumPy (`.npz`) y se ejecuta en local, tanto en Python como en una demo web. No es un modelo de lenguaje: sus únicas entradas son capas de mapa (suelo, muros, terreno transitable) y su salida es una secuencia de movimientos. La longitud de contexto no aplica en el sentido habitual; la representación de distancia finita limita las rutas a 251 pasos de caminata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal iterativa sobre rejilla (capas de mapa + capa principal recurrente hasta convergencia de valores); neuronas con suma ponderada, lectura espacial, sesgo, ReLU y escritura en canales de salida |
| Parámetros totales | 23 762 pesos no nulos en el especialista de caminar; no disponible para el especialista de caminar y correr |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto textual; rejilla de 25 × 17 casillas y rutas limitadas a 251 pasos de caminata por la representación finita de distancias |
| Tipos de cuantización | no disponible; los pesos son matrices enteras almacenadas en `.npz` |
| Idiomas soportados | inglés (documentación y etiquetas; el modelo no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.npz` (NumPy); exportación dispersa para la demo web |

## Arquitectura y entrenamiento
La arquitectura separa dos preguntas: las capas de mapa ("static") calculan propiedades por casilla, como `t_can_run` (canal 0) o la transitabilidad, y la capa principal combina esas propiedades con el estado del viajero (por ejemplo, `q_has_run`, canal 24). Cada unidad aplica una suma ponderada de sus entradas tras lecturas espaciales, añade un sesgo, recorta los negativos a cero y contribuye a los canales de salida listados. Cada casilla mantiene una estimación del coste para alcanzar el objetivo, que se propaga iterativamente comparando ofertas de vecinos; el proceso se repite hasta que los valores dejan de cambiar y la salida elige un movimiento por casilla visitada.

El entrenamiento no existe como tal: no hubo gradiente ni RLHF/DPO. El autor programó directamente las matrices enteras, con una intervención puntual en los casos de desarrollo. Un ejemplo verificable es la unidad 36 de la capa principal 1 del especialista de caminar y correr: sus únicas entradas no nulas son +1 desde el canal 0 y +1 desde el canal 24, con sesgo −1, y su única salida es +1 al canal temporal 125 (`sc_79`). Eso implementa una puerta AND que combina "¿se puede correr aquí?" y "¿tiene zapatillas el viajero?", usada después para tasar el coste de un paso.

El coste se expresa en fotogramas de juego: 8 por paso corriendo y 16 caminando, más 8 por girar al inicio. En el mapa `S~~~G / .....` con zapatillas activas la ruta es DRRRRU (6 pasos, 56 fotogramas); sin zapatillas es RRRR (4 pasos, 72 fotogramas).

## Capacidades
- Planificación de rutas en rejilla con un punto de inicio S y un objetivo G.
- Distinción de terreno: suelo transitable, muros (`#`), terreno solo a pie (`~`), agua, lava, rocas, árboles y casas como bloqueos en la demo.
- Coste diferenciado caminar/correr y desvíos para evitar terreno incómodo cuando correr compensa.
- Operación en 25 × 17 casillas, tanto en Python (NumPy) como en el navegador con exportación dispersa.
- Inspección completa de pesos y trazas por neurona mediante `wiring.py` y `trace_route.py`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni agentes multi-paso en el sentido de un LLM.

## Casos de uso
- Enseñanza de interpretabilidad: recorrer una neurona concreta (unidad 36, capa principal 1) con `wiring.py` y verificar a mano una puerta AND dentro de una red entrenada sin gradiente, útil en cursos de redes neuronales y en divulgación técnica.
- Investigación sobre programación del espacio de pesos: usar los datos de este modelo como línea base frente a enfoques de entrenamiento por gradiente en tareas de pathfinding de juguete.
- Prototipado de IA para videojuegos: integrar el especialista de caminar y correr en un prototipo de rejilla para evaluar el coste en fotogramas de decisiones de ruta según habilidades del personaje.
- Benchmarks de pathfinding en rejilla: generar casos con mapas rectangulares y comparar la ruta del modelo con un buscador convencional (A*, BFS) para caracterizar fallos y límites.
- Demostración educativa sin GPU: ejecutar la demo HTML o `walk.py` en portátiles sin acelerador, ya que la inferencia se hace con NumPy y el modelo pesa 23 762 pesos no nulos.
- Análisis de circuitos internos: auditar los canales de coste tras convergencia (`fs_hi`, `fs_lo`, `fs_p`, `act_FS`) para documentar cómo se descompone el coste en unidades de 64 fotogramas y qué canal actúa como desempate.
- Validación de ingeniería de exportación: comparar la versión `.npz` completa con la exportación dispersa del navegador para comprobar que la decisión no cambia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato medido es el coste simulado de movimiento en fotogramas del juego en el ejemplo `S~~~G / .....`: 56 fotogramas con zapatillas y 72 sin ellas, con rutas de 6 y 4 pasos respectivamente.

## Requisitos de hardware
- VRAM: no aplica; el modelo ejecuta en CPU con NumPy y su tamaño es de 0,0 GB en el repositorio.
- GPU: ninguna requerida. Funciona en cualquier máquina con Python 3 y NumPy, o en un navegador moderno con la demo HTML.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y Raspberry Pi, por el número reducido de pesos no nulos.
- Despliegue: script Python (`walk.py`) o página estática `index.html` con inferencia local en el navegador. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia: milisegundos en navegador según el dispositivo del usuario y la decodificación de ruta; no se publican valores concretos de throughput.

## Comparativa con modelos similares
No disponible. No se han encontrado en la información proporcionada modelos comparables de programación del espacio de pesos publicados con este mismo formato; las alternativas habituales de pathfinding (A*, BFS) no son modelos neuronales y no se dispone de datos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- La representación finita de distancias limita las rutas a 251 pasos de caminata; una ruta ausente puede deberse a un límite del modelo y no a que no exista camino.
- No garantiza alcanzabilidad: el propio autor recomienda un buscador convencional cuando la ruta deba estar garantizada.
- Solo funciona en rejillas rectangulares con un S, un G, suelo (`.`) y muros (`#`), además de `~` para terreno solo transitable a pie.
- La demo usa terreno plano, sin natación, bicicleta ni cambios de elevación; no refleja mapas con esas mecánicas.
- Documentación únicamente en inglés; no hay model card en castellano.
- Licencia no disponible en la ficha de Hugging Face, por lo que el uso comercial no está autorizado explícitamente.
- Sin datos de sesgo ni de alucinación aplicables al no ser un modelo generativo de lenguaje; el riesgo principal es errores de planificación en mapas fuera del dominio de entrenamiento.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 27 de diciembre de 2026, sin validación externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sosa-the-builder/weight-space-walk
- Demo en vivo: https://aorobator.github.io/weight-space-walk/
- Repositorio de la demo (index.html): https://github.com/AOrobator/weight-space-walk/blob/main/index.html
- Diccionario de canales: https://huggingface.co/sosa-the-builder/weight-space-walk/resolve/main/channels.csv
- Script de inspección de neuronas: https://huggingface.co/sosa-the-builder/weight-space-walk/blob/main/wiring.py
- Script de traza de ruta: https://huggingface.co/sosa-the-builder/weight-space-walk/blob/main/trace_route.py
- Script de ejemplo en Python: https://huggingface.co/sosa-the-builder/weight-space-walk/blob/main/walk.py
- Pesos del especialista de caminar y correr: https://huggingface.co/sosa-the-builder/weight-space-walk/blob/main/model_ws_foot.npz
- Pesos del especialista de caminar: https://huggingface.co/sosa-the-builder/weight-space-walk/blob/main/model_ws_walk.npz
