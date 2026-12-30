# ray0rf1re/highsaber-preview-player

## Resumen

HighSaber preview player es un modelo de generación de movimiento para realidad virtual centrado en Beat Saber, publicado por el usuario ray0rf1re. No es una red neuronal: se trata de un controlador procedural escrito en JavaScript (`src/human.js`) que reproduce cómo un jugador humano mueve la cabeza y dos sables a lo largo de un mapa de Beat Saber, dados los bloques, bombas y muros del nivel. El comportamiento depende de 68 parámetros numéricos ("habits") almacenados en el archivo `model.safetensors`, de los cuales 52 son entrenables a partir de repeticiones reales y 16 (inclinaciones y giros para cada dirección de corte) permanecen fijos.

El modelo resuelve un problema concreto de herramientas de previsualización: generar un autoplay verosímil de un mapa sin necesidad de ejecutar un agente de IA ni disponer de un reproductor humano. Se entrenó con 187 partidas sobre 70 mapas clasificados, procedentes de repeticiones públicas de BeatLeader con precisión superior al 76,4% y sin modificadores (64 de ellas añadidas en esta versión), y se validó con 67 partidas sobre 24 mapas distintos. Su relevancia radica en que produce movimientos deterministas y ajustados estadísticamente a métricas humanas de velocidad, pausas y reinicios, y se distribuye como código JavaScript sin dependencias más un archivo de parámetros legible con `safetensors`. No es un modelo de lenguaje ni de visión: su pipeline y sus idiomas no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador procedural en JavaScript (no es una red neuronal); movimiento definido por código en `src/human.js` guiado por 68 parámetros numéricos |
| Parametros totales | 68 parámetros numéricos ("habits") en dobles; no disponible el recuento de parámetros en filas o pesos de tensor |
| Parametros activos | no disponible (no aplica; no es MoE) |
| Longitud de contexto | no disponible (no aplica; el horizonte de simulación es la secuencia de eventos del mapa) |
| Tipos de cuantizacion | no disponible; los parámetros se almacenan en dobles dentro de `model.safetensors` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | `safetensors` (parámetros por nombre en dobles); implementación en JavaScript (`model.mjs`, `src/`), sin versión en Python |

## Arquitectura y entrenamiento

El modelo no emplea transformer, MoE ni SSM: es un generador procedural determinista. La trayectoria de cabeza y sables se calcula a partir de las reglas de `src/human.js`, y 68 hábitos numéricos controlan la velocidad de swing, la amplitud del armado, dónde espera el jugador y cuánta variación aplica. 52 hábitos son ajustables mediante búsqueda sobre repeticiones reales; los otros 16 (inclinaciones y giros para cada dirección de corte) son fijos por diseño. Las posiciones se expresan en metros con ejes de Unity (x derecha, y arriba, z delante) para un jugador con ojos a 1,7 m, y las rotaciones en cuaterniones (x, y, z, w).

El entrenamiento modifica un hábito cada vez y lo conserva cuando el jugador generado se acerca a los humanos en dos criterios combinados: distancia entre hoja/mano generadas y reales desde la primera nota, y variabilidad de los tiempos de espera (que difieran entre sí y en movimiento como lo hacen los jugadores). Sin el segundo criterio, el modelo tiende a esperar en un único punto central. Datos de entrenamiento: 187 partidas en 70 mapas clasificados, de repeticiones públicas de BeatLeader con más de 76,4% de precisión y sin modificadores (64 partidas añadidas en esta versión), evaluados sobre los primeros 70 segundos desde la primera nota. Validación: 67 partidas en 24 mapas distintos, donde puede aparecer otra dificultad de una canción de entrenamiento. Los parámetros `againTurn` y `againAt`, que regulan la diferencia en el regreso hacia un corte repetido, se fijaron a mano para ajustar 629 pares de cortes repetidos de los mapas de entrenamiento. Los archivos no contienen repeticiones ni nombres de jugadores.

## Capacidades

- Generación de movimiento de cuerpo superior: devuelve posición y rotación (cuaternión) de cabeza, sable izquierdo y sable derecho en cualquier instante consultado mediante `player.at(t)`.
- Interpretación de eventos de Beat Saber: notas con tiempo, lado, posición y dirección de flecha (`way`, o `null` para punto), bombas con tiempo, posición y velocidad, y muros con intervalo, extensión lateral y altura.
- Reproducción determinista: el mismo mapa produce siempre la misma secuencia de movimientos.
- Modelado de hábitos humanos: velocidad del sable en reposo, distancia de la mano en reposo, variación entre pausas y entre reinicios (con y sin bombas).
- Soporte de execución en Node.js sin paquetes externos (`node example.mjs`).
- No incluye: generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Previsualización de mapas en el visor HighSaber: el modelo sustituye a un reproductor humano para mostrar cómo se juega un mapa, con cabeza, sable izquierdo y derecho posicionados en cada instante.
- Evaluación de dificultad y ergonomía: al medir velocidades en reposo (0,538 rad/s de sable y 0,237 m/s de mano) y amplitud de reinicios, los creadores pueden detectar secciones con demandas atípicas antes de publicar un mapa.
- Generación de animaciones de referencia: integrable en herramientas que necesiten un avatar con movimiento plausible para demostraciones, tráilers o tutoriales de beatmaps.
- Investigación sobre comportamiento motor: las métricas de espera y reinicio (por ejemplo, 0,456 rad de sable entre dos reposos para el mismo corte) sirven como línea base estadística de jugadores reales.
- Pruebas automatizadas de mapas: como la API es determinista y sin dependencias, se puede insertar en pipelines de validación que comprueben si un mapa provoca movimientos fuera de rangos humanos.
- Herramientas de VR en navegador o Node: al no depender de Python ni de modelos pesados, puede ejecutarse en entornos ligeros para sincronizar visualizaciones con el audio de un mapa.
- Análisis de reinicios alrededor de bombas: el modelo expone explícitamente el comportamiento entre reposos con bombas, útil para estudiar cómo los jugadores recolocan la mano en secciones de alta densidad.

## Benchmarks y rendimiento

Resultados sobre mapas no vistos durante el entrenamiento (valor mayor es peor en las filas de reposo; se comparan con los jugadores reales y con la versión anterior):

| Métrica | Jugadores | Antes | Esta versión |
|---|---|---|---|
| Sable en reposo (rad/s) | 0,536 | 0,394 | 0,538 |
| Sable en reposo, cuartil más lento (rad/s) | 0,283 | 0,037 | 0,284 |
| Mano en reposo (m/s) | 0,177 | 0,225 | 0,237 |
| Mano en reposo, cuartil más lento (m/s) | 0,102 | 0,022 | 0,105 |
| Sable entre dos reposos para el mismo corte (rad) | 0,368 | 0,534 | 0,456 |
| Mano entre dos reposos para el mismo corte (m) | 0,116 | 0,115 | 0,134 |
| Sable entre dos reinicios alrededor de bombas (rad) | 0,386 | 0,335 | 0,321 |
| Mano entre dos reinicios alrededor de bombas (m) | 0,127 | 0,163 | 0,200 |
| Sable entre dos reinicios sin bombas (rad) | 0,513 | 0,286 | 0,328 |
| Mano entre dos reinicios sin bombas (m) | 0,078 | 0,066 | 0,137 |
| Sable alejado del del jugador (rad) | no disponible | 0,626 | 0,606 |
| Mano alejada de la del jugador (m) | no disponible | 0,250 | 0,251 |

Nota: medianas, salvo los cuartiles más lentos y las dos últimas filas, que son medias. Los reposos y distancias se miden en los primeros 70 segundos del mapa; los reinicios, en el mapa completo. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. El modelo no ejecuta pesos en GPU; se ejecuta en CPU como código JavaScript. El archivo de parámetros contiene 68 valores numéricos y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible ni necesaria; funciona en cualquier CPU moderna.
- GPU de consumo: sí, no requiere ninguna GPU, ni integrada ni dedicada.
- Opciones de despliegue: Node.js directamente (`import { load } from './model.mjs'`), con `safetensors` en Python solo para leer los parámetros; no hay soporte en vLLM, llama.cpp, Ollama ni TGI porque no es una inferencia de red neuronal.
- Latencia y throughput: no disponibles. La evaluación es por consulta temporal (`player.at(t)`), con coste dependiente del número de eventos del mapa procesados.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de generación procedural de movimiento para Beat Saber, y las alternativas habituales (reproducciones humanas grabadas o agentes de IA entrenados con aprendizaje por refuerzo) no se documentan en la información disponible. Frente a la versión anterior del propio HighSaber preview player, las mejoras aparecen en la tabla de benchmarks: el sable en reposo pasa de 0,394 a 0,538 rad/s (referencia humana 0,536), lo que alinea el modelo con los jugadores reales.

## Limitaciones y advertencias

- Es un jugador inventado, no una copia de una persona concreta, y corta todas las notas que puede; su puntuación dice poco sobre la dificultad real de un mapa.
- Antes de la primera nota mantiene los sables en alto, valor fijado a mano; los jugadores reales varían mucho más en ese tramo.
- Los reinicios son la parte menos fiable: en los mapas no vistos había 200 pares alrededor de bombas y solo 36 sin bombas; ahí la mano varía más que en los jugadores reales y el sable menos.
- Entrenado en mapas Standard sin Noodle ni Mapping Extensions, con un único tempo y con jugadores diestros; el comportamiento con otros modos, tempos o jugadores zurdos no está cubierto.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero la extrapolación a configuraciones fuera de las condiciones de entrenamiento puede producir movimientos implausibles.
- Licencia GPL-3.0: las obligaciones de copyleft se aplican al código, incluido el reproductor u otras obras derivadas que lo enlacen o lo redistribuyan.
- Para producción: no existe versión en Python del controlador; solo el archivo de parámetros puede leerse en Python mediante `safetensors`, mientras que el movimiento requiere JavaScript. No hay pipeline declarado ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/highsaber-preview-player
- Repositorio y archivos en la misma página: `model.safetensors`, `config.json`, `model.mjs`, `src/` (no se enlazan URL separadas en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios externos o demos) en la información disponible.
