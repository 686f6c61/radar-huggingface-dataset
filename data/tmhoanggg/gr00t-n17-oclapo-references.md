# tmhoanggg/gr00t-n17-oclapo-references

## Resumen

`tmhoanggg/gr00t-n17-oclapo-references` es una colección de políticas de referencia para robótica obtenidas mediante fine-tuning de `nvidia/GR00T-N1.7-3B`, un modelo visión-lenguaje-acción (VLA) de 3.000 millones de parámetros desarrollado por NVIDIA. El autor, tmhoanggg, publica los pesos resultantes de ocho ejecuciones independientes sobre los benchmarks LIBERO (cuatro suites completas y cuatro variantes con solo el 20 % de los datos) y una ejecución sobre ocho tareas de RoboTwin 2.0.

El interés del repositorio es doble. Por un lado, ofrece recetas reproducibles y resultados de éxito medidos con intervalos de confianza del 95 %, lo que permite comparar el efecto del volumen de datos de demostración en el rendimiento de un VLA. Por otro lado, sirve como referencia práctica de ajuste con parámetros congelados: durante el entrenamiento solo se actualizan el proyector y la cabeza de acción, mientras que el LLM y el codificador visual permanecen congelados.

El repositorio ocupa 62,2 GB e incluye únicamente pesos, configuraciones y estadísticas de normalización, sin estado del optimizador. La licencia es "other", heredada del modelo base, y no se declaran idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) derivado de GR00T N1.7; proyector y cabeza de acción entrenables, LLM y visión congelados |
| Parametros totales | 3B (según el modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio entrega pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (más configuraciones y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B` (código Isaac-GR00T, commit 83485ee, con un parche para aplicar correctamente los overrides de `crop_fraction` y `shortest_image_edge`). La arquitectura es un VLA que combina un LLM con un codificador visual y una cabeza de acción que produce chunks de 16 acciones en espacio absoluto de efector final (xyz + rotación 6D + gripper). Durante el fine-tuning solo se entrenan el proyector y la cabeza de acción; el LLM y el módulo de visión quedan congelados.

La receta es idéntica en todas las ejecuciones: una sola fase, AdamW con learning rate 1e-4, weight decay 1e-3, 1.000 pasos de warmup y decaimiento coseno hasta 0, grad clip 1.0, batch 128 en 2 GPU, semilla 42, chunk de 16 acciones, state dropout 0, aumento de datos con color jitter (brillo 0.3, contraste 0.4, saturación 0.5, hue 0.08), sin recorte y resolución de imagen 256. Los runs completos de LIBERO se entrenan 40.000 pasos con el 100 % de las demostraciones; las variantes al 20 % se entrenan 10.000 pasos. El run de RoboTwin 2.0 se entrena 60.000 pasos.

## Capacidades

- Generación de políticas de manipulación robótica a partir de observaciones visuales y estado del robot.
- Producción de chunks de 16 acciones en espacio absoluto de efector final (xyz + rotación 6D + gripper).
- Control de brazo robótico en tareas de manipulación de objetos, apilado, apertura de portátiles, pulsación de grapadoras, colocación de zapatos, accionamiento de interruptores, traslado de latas y recogida de botellas.
- Evaluación en los benchmarks LIBERO (spatial, object, goal, libero_10) y RoboTwin 2.0 (ocho tareas).
- Fine-tuning con conjuntos reducidos de demostraciones: las variantes al 20 % muestran el comportamiento con pocos datos.
- Servido mediante el servidor de evaluación de Isaac-GR00T (`run_gr00t_server.py`) con `--embodiment-tag new_embodiment`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Reproducción de resultados de LIBERO: cargar cada carpeta (`libero_spatial`, `libero_object`, `libero_goal`, `libero_10`) con el servidor de Isaac-GR00T y ejecutar las 500 episodios (10 tareas × 50 ensayos, semilla 7) para verificar las tasas de éxito publicadas.
- Estudio del efecto del volumen de datos: comparar los runs al 100 % con los runs al 20 % para cuantificar cuánto cae el éxito al reducir las demostraciones (por ejemplo, `libero_10` pasa de 74,4 % a 37,6 %).
- Línea base para nuevos fine-tunings: usar los pesos como punto de partida en tareas propias de manipulación, sabiendo que solo se ajustan proyector y cabeza de acción.
- Evaluación en RoboTwin 2.0: ejecutar el run `robotwin8` sobre las ocho tareas (stack_bowls_two, open_laptop, press_stapler, place_shoe, turn_switch, move_can_pot, place_object_basket, pick_dual_bottles) en escenas limpias y aleatorizadas.
- Referencia para calibración de chunk de acciones: el autor documenta que con 8 acciones por llamada el gripper no alcanza el umbral de apertura y que son necesarias 16, lo que sirve para fijar parámetros de despliegue.
- Comparación de protocolos de evaluación: los ficheros `eval/summary.{txt,json}` de cada carpeta permiten auditar métricas y reproducir el protocolo con semilla 0 en RoboTwin y semilla 7 en LIBERO.
- Integración en pipelines de simulación: el servidor de Isaac-GR00T expone la política para entornos simulados, lo que facilita pruebas de regresión antes de llevar una política a hardware.

## Benchmarks y rendimiento

LIBERO (500 episodios por suite, semilla 7, 8 de 16 acciones ejecutadas por llamada):

| Carpeta | Datos | Pasos | Éxito | IC 95 % |
|---|---|---|---|---|
| libero_spatial | 100 % (436 demos) | 40k | 97,6 % | 95,9-98,6 |
| libero_object | 100 % (456) | 40k | 96,0 % | 93,9-97,4 |
| libero_goal | 100 % (437) | 40k | 97,4 % | 95,6-98,5 |
| libero_10 | 100 % (392) | 40k | 74,4 % | 70,4-78,0 |
| libero_spatial_20pct | 20 % (90) | 10k | 85,8 % | 82,5-88,6 |
| libero_object_20pct | 20 % (90) | 10k | 90,2 % | 87,3-92,5 |
| libero_goal_20pct | 20 % (90) | 10k | 81,6 % | 78,0-84,8 |
| libero_10_20pct | 20 % (80) | 10k | 37,6 % | 33,5-41,9 |

RoboTwin 2.0 (`robotwin8`, 60.000 pasos, 800 episodios limpios + aleatorizados, 100 episodios por tarea y escena, semilla 0, 16 acciones ejecutadas por llamada):

| Escena | Éxito | IC 95 % |
|---|---|---|
| Clean | 56,1 % | 52,7-59,5 |
| Randomized | 58,9 % | 55,4-62,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 3B parámetros; en fp16 rondaría los 6 GB de pesos, pero no se confirma el formato de inferencia ni el consumo real del pipeline VLA.
- GPU recomendadas: no disponible. El entrenamiento se realizó con batch 128 en 2 GPU, sin especificar el modelo.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: servidor de evaluación de Isaac-GR00T (`gr00t/eval/run_gr00t_server.py --model-path <folder> --embodiment-tag new_embodiment`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmhoanggg/gr00t-n17-oclapo-references | 3B (base) | no disponible | LIBERO hasta 97,6 %; RoboTwin clean 56,1 % | other | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en la información | no disponible | Hugging Face (modelo base) |
| Otros VLA de la categoría (p. ej. OpenVLA, π0) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye datos de otros VLA.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los términos del modelo base `nvidia/GR00T-N1.7-3B` antes de cualquier uso comercial; no se detallan restricciones concretas en la información disponible.
- El repositorio contiene solo pesos, configuraciones y estadísticas de normalización; no incluye estado del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- Los resultados de LIBERO y RoboTwin corresponden a protocolos concretos (semillas 7 y 0, número de acciones por llamada); cambiar esos parámetros altera las métricas. En particular, con 8 acciones por llamada en RoboTwin el gripper no alcanza el umbral de apertura.
- `libero_10` es la suite con peor rendimiento (74,4 % con datos completos y 37,6 % con el 20 %), lo que indica menor robustez en tareas de horizonte largo.
- No se declaran idiomas soportados ni se documentan sesgos; al ser un modelo de robótica, el riesgo de alucinación se traslada a acciones físicas incorrectas en el robot.
- El modelo requiere el código Isaac-GR00T con el parche de `crop_fraction`/`shortest_image_edge` para reproducir los resultados; sin él, las métricas pueden diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tmhoanggg/gr00t-n17-oclapo-references
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código Isaac-GR00T (commit 83485ee): no disponible como enlace directo en la información proporcionada
