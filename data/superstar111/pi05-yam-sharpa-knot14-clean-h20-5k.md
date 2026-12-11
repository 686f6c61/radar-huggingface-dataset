# Superstar111/pi05-yam-sharpa-knot14-clean-h20-5k

## Resumen

Este repositorio contiene un checkpoint de política robótica π0.5 ajustado con openpi (Physical Intelligence) para una tarea muy concreta: atar un nudo corredizo en una cuerda que parte como arco sobre la mesa, usando dos brazos YAM, cada uno con una mano Sharpa Wave (56 articulaciones en total). El modelo es un vision-language-action (VLA) que recibe tres cámaras (cabeza y dos muñecas) más el estado articular y el comando previo, y devuelve un chunk de 20 acciones a 10 Hz.

El entrenamiento se hizo íntegramente en simulación: 300 trayectorias exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos (de ahí la etiqueta "clean"). Cada trayectoria se re-renderizó con path tracing sobre fotografías del banco del laboratorio, en tres vistas de 284 x 160 píxeles, produciendo 290.180 filas de entrenamiento.

Es relevante como ejemplo de fine-tuning de π0.5 sobre una morfología bimanual con manos de muchos grados de libertad (acción de anchura 56), y por el proceso de generación de datos sintéticos mediante agentes. No obstante, no hay ninguna evaluación registrada de este checkpoint, ni en simulación ni en robot real, y el propio autor lo señala. El checkpoint corresponde al paso 5.000 de una pierna de 6.000 pasos, antes de completar el decaimiento de learning rate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (transformer VLA, base `pi05_base` de openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreto limitada a 512 tokens; horizonte de acción 20) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompt de entrenamiento en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base) |
| Formato de pesos | parámetros de openpi (checkpoint `checkpoint/params/`, pesos EMA); no se indica safetensors ni GGUF explícitamente |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h20`. La entrada de estado es discreta (máximo 512 tokens), el horizonte de acción es 20 a 10 Hz y la anchura de acción es 56: las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores. El entrenamiento usa AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64.

Los datos son 300 trayectorias simuladas exitosas (290.180 filas, una por instante de consulta, cada una con un chunk de 20 filas de objetivos articulares). Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas, con path tracing sobre fotografías del banco, en tres vistas: cámara de cabeza y una por muñeca (la izquierda en la posición espejo de la derecha, sin medir en robot). Imágenes de 284 x 160 en JPEG calidad 95. La pierna de entrenamiento 1 consta de 6.000 pasos partiendo de `pi05_base`, con learning rate coseno de 5e-5 a 5e-6, 500 pasos de warm-up y 4 GPU H200; este checkpoint es el paso 5.000, antes de terminar el decaimiento. No se documenta RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas bimanuales: devuelve `actions` de forma (20, 56) a 10 Hz para dos brazos YAM con manos Sharpa Wave.
- Percepción visual multi-cámara: consume imagen de cabeza y de ambas muñecas (uint8 RGB, 160 x 284 x 3).
- Condicionamiento por lenguaje: acepta un prompt de tarea; en entrenamiento fue siempre "tie an overhand knot in the rope".
- Entrada de estado articular: 56 ángulos en radianes (28 del robot derecho, 6 de brazo y 22 de mano, seguidos de 28 del izquierdo).
- Uso de comando previo: `observation/previous_command_rad` permite calcular las columnas de brazo como offsets respecto al comando anterior; las columnas de mano son objetivos absolutos.
- Ejecución de horizonte fijo: produce chunks de 20 pasos de acción.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión generalista fuera del dominio de la tarea.

## Casos de uso

- Investigación en manipulación bimanual con manos de muchos grados de libertad: sirve como punto de partida para estudiar políticas VLA con acción de anchura 56 sobre dos brazos y manos Sharpa Wave en simulación.
- Reproducción de experimentos de fine-tuning de π0.5 con openpi: el checkpoint, `RUN_INFO.txt` y las estadísticas de normalización permiten auditar la configuración y reanudar el entrenamiento.
- Generación de datos sintéticos con agentes: el pipeline de 300 trayectorias creadas por un agente de código a partir de una frase es un caso de estudio para evaluar la calidad de datos simulados sin vídeos humanos.
- Comparación "clean" frente a "video": al existir modelos entrenados con trayectorias de un segundo agente con vídeos humanos, permite contrastar el efecto de la fuente de datos en la política.
- Base para evaluación en simulación de tareas de atado de nudos: útil para montar un banco de pruebas de éxito/fracaso antes de transferir a hardware.
- Estudio de re-renderizado y dominio visual: las tres vistas path-traced sobre fotografías del banco permiten analizar la brecha sim-a-real en percepción.
- Docencia y prototipado de políticas VLA: por su tamaño de repo (12,4 GB) y su interfaz bien definida, sirve para experimentar con el formato de observación/acción de openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluación registrada de este checkpoint, ni en simulación ni en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 12,4 GB, lo que da una cota inferior del espacio en disco de los pesos, pero no se detalla el consumo en memoria.
- GPU recomendadas: el entrenamiento usó 4 GPU H200; para inferencia no se especifican modelos.
- Cabe en GPU de consumo: no disponible; sin datos de parámetros ni cuantizaciones no puede confirmarse.
- Opciones de despliegue: openpi (commit modificado `cf1fba9`, no incluido en el repo); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política opera a 10 Hz con horizonte de 20, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (π0.5 knot h20) | no disponible | no disponible | Atado de nudo bimanual, 56 acciones | no disponible | Hugging Face, 0 descargas |
| `Superstar111/pi05-yam-sharpa-knot14-clean-h20-6k` | no disponible | no disponible | Misma tarea, paso 5.999 | no disponible | Hugging Face |
| `pi05_base` (openpi) | no disponible | no disponible | VLA generalista base | términos de openpi | openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación: no hay resultados registrados de éxito en simulación ni en robot real; no debe asumirse que la política funciona.
- Entrenado solo en simulación y nunca ejecutado en un robot físico.
- Checkpoint intermedio: paso 5.000 de 6.000, con el decaimiento de learning rate sin completar; puede no ser el estado óptimo de la pierna.
- Dominio estrecho: una única tarea y un único prompt de entrenamiento; no generaliza a otras tareas ni instrucciones.
- Cámara de muñeca izquierda colocada por espejo de la derecha y no medida en robot: posible desalineación en despliegue real.
- Dependencia de código no incluido: la configuración `pi05_knot_h20` y las transformaciones viven en un fork de openpi (commit `cf1fba9`) que no está en el repositorio.
- Licencia no disponible: no puede confirmarse el uso comercial; rigen los términos de openpi y del modelo base.
- Riesgo de alucinación y sesgos: no evaluados; al ser una política de acciones, el riesgo se traduce en comandos articulares incorrectos o inseguros.
- Idiomas: no documentados; el prompt de entrenamiento está en inglés y no se ha probado otro.
- `RUN_INFO.txt` contiene rutas del clúster de entrenamiento, sin utilidad fuera de él.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h20-5k
- Checkpoint hermano (paso 5.999): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h20-6k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
