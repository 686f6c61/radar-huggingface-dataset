# ray0rf1re/highsaber-preview-player

## Resumen

HighSaber preview player es un modelo orientado a la generación de movimiento para mapas de Beat Saber, desarrollado por el usuario ray0rf1re y publicado en Hugging Face bajo licencia GPL 3.0. No es un modelo de lenguaje ni un transformer generativo convencional: combina código procedimental determinista con una red neuronal pequeña que produce la trayectoria de la cabeza y de los dos sables de un jugador virtual a lo largo de un mapa, dado un conjunto de notas, bombas y muros.

El sistema se divide en dos componentes. El primero, denominado "habits", es código JavaScript (`src/human.js`) con 68 parámetros numéricos que fijan velocidad de swing, anticipación, puntos de espera y su variabilidad, y que además decide los cortes y las trayectorias para esquivar bombas y muros. El segundo, `src/instinct.js`, es una red neuronal de tres capas con aproximadamente 56.000 pesos y sesgos que ajusta el movimiento de manos y sables entre cortes para acercarlo al de jugadores reales. El modelo se publica en formato safetensors en precisión de dobles, con un tamaño de repositorio de 0,0 GB.

Su relevancia es acotada pero clara: permite generar previsualizaciones reproducibles de mapas de Beat Saber (misma entrada, mismo resultado) sin depender de un motor de física ni de paquetes externos, y sirve como base para herramientas de análisis, validación de mapas y visualización en realidad virtual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa de 3 capas (71 → 167 → 247 → 10) combinada con un módulo procedimental determinista ("habits") |
| Parametros totales | 56.021 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de movimiento, no de texto) |
| Tipos de cuantizacion | No disponible (pesos almacenados en dobles; el runtime JavaScript no documenta cuantización) |
| Idiomas soportados | No disponibles |
| Licencia | GPL 3.0 |
| Formato de pesos | safetensors (con `config.json`, `model.mjs` y `src/` en JavaScript) |

## Arquitectura y entrenamiento

La red neuronal tiene tres capas completamente conectadas con dimensiones 71 → 167 → 247 → 10 y un total de 56.021 pesos y sesgos. Recibe como entrada información sobre los últimos y próximos cortes de ambas manos y sobre la posición de sable, mano y cabeza que produce el módulo de hábitos; como salida estima cuánto deben desplazarse esas posiciones respecto a las del jugador real y cuánta variación existe entre jugadores en ese punto. La mano izquierda se trata por espejo de la derecha. Se añaden cinco valores adicionales (`amounts`) que reintroducen la variabilidad entre jugadores, calibrados sobre los mapas de entrenamiento para que los tiempos de espera varíen de forma comparable a la de jugadores reales.

El entrenamiento se realizó con 406 partidas sobre 142 mapas clasificados, equivalentes a 1,9 millones de instantes extraídos de repeticiones públicas de BeatLeader con más del 76,4 % de precisión, sin modificadores. Una sexta parte de esos mapas incluía información sobre cuándo detenerse. El módulo de hábitos procede de la versión anterior y se ajustó con 187 partidas sobre 70 de esos mismos mapas. No se incluyen repeticiones ni nombres de jugadores en los archivos publicados.

## Capacidades

- Generación de trayectoria de cabeza y de ambos sables en coordenadas de Unity (x derecha, y arriba, z adelante), en metros y con ojos a 1,7 m, con rotaciones expresadas como cuaterniones (x, y, z, w).
- Consulta de pose en cualquier instante del mapa mediante la API `player.at(t)`, que devuelve `{ head, left, right }` con posición y rotación.
- Corte de notas a partir de su tiempo, lado (0 izquierda, 1 derecha), posición y orientación de la flecha (o `null` para notas de punto).
- Esquiva de bombas y muros, con detección de trayectorias alternativas alrededor de bombas y muros.
- Reproducción determinista: el mismo mapa se juega siempre de la misma forma.
- Ejecución sin dependencias externas en JavaScript (`model.mjs`, `src/`), con ejemplo ejecutable mediante `node example.mjs`.
- Variabilidad entre jugadores simulada mediante los parámetros `amounts`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Previsualización automática de mapas personalizados de Beat Saber: el modelo recibe las notas, bombas y muros y devuelve la pose de cabeza y sables en cualquier instante, lo que permite generar vídeos o animaciones de vista previa sin un jugador humano ni un motor de física.
- Validación de trazado de mapas: al calcular los cortes y las rutas de esquiva de bombas y muros, el modelo puede señalar patrones problemáticos (por ejemplo, muros con poco margen) antes de publicar el mapa.
- Análisis de dificultad comparativa: el modelo corta todas las notas que puede y produce una puntuación de referencia por nota (110,9 puntos por nota en los datos publicados), útil como línea base reproducible para comparar versiones de un mismo mapa.
- Integración en herramientas de autoría en JavaScript: al no requerir paquetes externos, `model.mjs` puede embeberse directamente en un editor web o en una utilidad Node.js para mostrar la reproducción del mapa mientras se edita.
- Generación de datos sintéticos de movimiento para investigación: las poses generadas sirven como dados de partida para modelos de generación de movimiento o para tareas de realidad virtual.
- Simulación de jugador en pruebas de regresión de visores o reproductores de Beat Saber: la naturaleza determinista permite comprobar de forma consistente que un visor renderiza correctamente notas, muros y bombas a lo largo de un mapa.
- Investigación sobre modelado de comportamiento humano en tareas rítmicas: la separación entre hábitos procedimentales y ajuste neuronal facilita estudiar cuánto aporta cada componente.

## Benchmarks y rendimiento

Resultados sobre mapas no vistos: 110 partidas en 40 mapas (otra dificultad de la misma canción puede figurar entre los mapas de entrenamiento).

| Métrica | Jugadores | Solo hábitos (versión previa) | Con la red neuronal |
|---|---|---|---|
| Sable respecto al jugador, rad | — | 0,598 | 0,557 |
| Mano respecto al jugador, m | — | 0,253 | 0,219 |
| Sable respecto al jugador en reposo, rad | — | 0,862 | 0,751 |
| Sable en reposo, rad/s | 0,565 | 0,505 | 0,520 |
| Mano en reposo, m/s | 0,169 | 0,237 | 0,164 |
| Sable entre dos reposos para el mismo corte, rad | 0,401 | 0,499 | 0,533 |
| Mano entre dos reposos para el mismo corte, m | 0,122 | 0,138 | 0,144 |
| Sable entre dos reposos alrededor de bombas, rad | 0,510 | 0,422 | 0,408 |
| Mano entre dos reposos alrededor de bombas, m | 0,126 | 0,207 | 0,207 |
| Sable entre dos reposos sin bombas, rad | 0,608 | 0,646 | 0,700 |
| Mano entre dos reposos sin bombas, m | 0,131 | 0,162 | 0,193 |
| Tiempo en reposo entre cortes | 1,1 % | 7,2 % | 4,3 % |

Las tres primeras filas son medias; el resto, medianas hasta la última. Los datos proceden de los primeros 70 segundos de cada mapa, de reposos en mapas completos y de tiempo en reposo (velocidad de la punta inferior a 0,15 m/s) en los primeros 90 segundos. La puntuación media es de 110,9 puntos por nota frente a 111,7 de la versión solo con hábitos, y no se tocó ninguna de las 611 bombas.

## Requisitos de hardware

- VRAM estimada: despreciable. Con 56.021 parámetros en dobles, el peso del modelo ocupa aproximadamente 0,45 MB; el cuello de botella es la CPU y la ejecución de JavaScript, no la memoria.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna ejecuta la inferencia; no hay implementación documentada para GPU.
- Cabe en GPU de consumo: sí, y también en dispositivos sin GPU (portátiles, Raspberry Pi y similares).
- Opciones de despliegue: runtime JavaScript propio (`model.mjs` y `src/`), sin dependencias. No hay versión en Python; los pesos pueden leerse con la librería `safetensors` en Python, pero la lógica de movimiento solo existe en JavaScript. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La consulta `player.at(t)` es una evaluación puntual de red y de código procedimental, por lo que la latencia esperada es de microsegundos a milisegundos por consulta en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación de movimiento para mapas de Beat Saber ni alternativas con las que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un jugador ficticio, no una copia de una persona real, y corta todas las notas que puede; su puntuación dice poco sobre la dificultad real de un mapa.
- Antes de la primera nota mantiene los sables en alto con una pose fijada a mano; los jugadores reales varían mucho más en ese tramo.
- La red acerca el movimiento a los jugadores de media, pero sus tiempos de espera varían ligeramente más que los de los jugadores reales y que los de los hábitos solos; alrededor de bombas no se observó mejora.
- Solo había 71 pares de reposos sin bombas en los mapas no vistos, por lo que esa métrica tiene poca base estadística.
- La red aprendió a partir del comportamiento de estos hábitos concretos; con otros hábitos habría que reentrenarla.
- Entrenado solo con mapas Standard, sin Noodle ni Mapping Extensions, con un único tempo y con jugadores diestros.
- Licencia GPL 3.0: cualquier obra derivada distribuida debe publicarse bajo la misma licencia, lo que condiciona su uso en productos propietarios.
- No hay versión en Python de la lógica de movimiento, lo que limita la integración en pipelines de entrenamiento o evaluación en ese lenguaje.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe el riesgo de que las poses generadas no sean físicamente plausibles en patrones de mapa muy atípicos.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/highsaber-preview-player
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
