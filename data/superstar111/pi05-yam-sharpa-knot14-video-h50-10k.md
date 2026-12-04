# Superstar111/pi05-yam-sharpa-knot14-video-h50-10k

## Resumen

π0.5 two-arm knot student es un checkpoint de politica vision-language-action (VLA) derivado de π0.5 y ajustado con el framework openpi de Physical Intelligence. Lo publica el usuario Superstar111 en Hugging Face y su proposito es controlar dos brazos roboticos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total), para anudar una cuerda en un nudo corredizo simple a partir de un arco sobre la mesa. La tarea se ejecuta bajo una unica instruccion para todo el episodio: "tie an overhand knot in the rope".

El modelo parte de la base `pi05_base` de openpi y se ha entrenado exclusivamente en simulacion con 300 trayectorias exitosas generadas por un agente autonomo de codigo. El repositorio contiene el checkpoint tras 10.000 pasos de entrenamiento (final de la segunda etapa, paso 3.999 de 4.000) con la tasa de aprendizaje ya decaida. El resultado en simulacion es modesto: 2 nudos reales de 50 intentos (1 de los primeros 16), segun el protocolo descrito en la model card a fecha de 4 de diciembre de 2026.

Es relevante como ejemplo de investigacion abierta en manipulacion bimanual con VLA, y por documentar de forma transparente el proceso de entrenamiento por etapas y la evaluacion cerrada en MuJoCo-Warp. No obstante, es un checkpoint de investigacion, sin validacion en robot real, con licencia no especificada y con un rendimiento muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (transformer multimodal con proyecciones de accion), config openpi `pi05_knot_h50` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Entrada de estado discreto con maximo 512 tokens; horizonte de accion de 50 pasos a 10 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la unica instruccion documentada es en ingles: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | Parametros openpi (checkpoint en `checkpoint/params`, pesos EMA); no se indica safetensors ni GGUF |
| Tamano del repositorio | 12,4 GB |
| Entradas | `observation/image` (camara de cabeza), `observation/right_wrist_image`, `observation/left_wrist_image`, uint8 RGB (160, 284, 3); `observation/state` (56 angulos articulares en rad); `observation/previous_command_rad` (56 objetivos previos); `prompt` |
| Salida | `actions` (50, 56) a 10 Hz; columnas de brazo 0-5 y 28-33 son offsets respecto a `previous_command_rad`; columnas de mano son objetivos absolutos en rad |
| Ancho de accion | 56 (proyecciones del modelo base ampliadas de 32 a 56 conservando valores) |
| Hardware de entrenamiento | 4 H200 (etapa 1), 2 H200 (etapa 2) |

## Arquitectura y entrenamiento

El modelo es un π0.5 de openpi con entrada de estado discreta (maximo 512 tokens) y horizonte de accion de 50 pasos a 10 Hz. La adaptacion principal respecto a la base es la ampliacion de las proyecciones de accion de 32 a 56 dimensiones, manteniendo los valores originales, para cubrir las 28 articulaciones de cada brazo YAM con mano Sharpa Wave (6 de brazo y 22 de mano por lado). La configuracion `pi05_knot_h50` y las transformaciones de politica viven en un fork modificado de openpi (commit `cf1fba9`) que no se incluye en el repositorio.

El entrenamiento usa 300 trayectorias simuladas exitosas, re-renderizadas desde las articulaciones y la cuerda registradas: ambos robots y la trayectoria de la cuerda con path tracing sobre fotografias de la mesa del laboratorio, en tres vistas (cabeza y cada muneca), a 284 x 160 y JPEG calidad 95. En total, 259.001 filas de entrenamiento (una por instante de consulta), cada una con un chunk de 50 filas de objetivos articulares. El optimizador es AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch 64. Se entreno en dos etapas: la primera de 6.000 pasos desde `pi05_base` con tasa 5e-5 a 5e-6 y warm-up de 500 pasos en 4 H200; la segunda de 4.000 pasos desde el paso 5.999 con tasa 3e-5 a 3e-6 y warm-up de 200 pasos en 2 H200. La variante "video" se genero con un agente de codigo que dispuso de videos humanos de anudado; la variante "clean" se entreno sin esos videos.

## Capacidades

- Generacion de acciones motoras bimanuales: produce chunks de 50 pasos a 10 Hz para 56 articulaciones (dos brazos YAM con manos Sharpa Wave).
- Percepcion multimodal: procesa tres vistas RGB simultaneas (camara de cabeza y dos de muneca) a 284 x 160.
- Condicionamiento por lenguaje: acepta una instruccion textual de tarea, aunque en la practica solo se ha entrenado y evaluado con "tie an overhand knot in the rope".
- Control en bucle cerrado: consulta cada 50 pasos y ejecuta las 50 filas predichas (10 Hz), hasta un maximo de 2.000 pasos por episodio.
- Mezcla de acciones relativas y absolutas: las columnas de brazo son offsets respecto al comando previo; las de mano son objetivos absolutos en radianes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, thinking mode, vision general, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en manipulacion bimanual con VLA: sirve como punto de partida para estudiar el ajuste de π0.5 a tareas de destreza con dos brazos y manos de 22 articulaciones, reutilizando la configuracion `pi05_knot_h50`.
- Reproduccion de experimentos de anudado en simulacion: el checkpoint permite replicar el protocolo de evaluacion cerrada en MuJoCo-Warp con las 50 posiciones iniciales de cuerda descritas.
- Estudio de entrenamiento por etapas con decaimiento coseno: la model card documenta tasas, warm-up y reinicios por etapa, util para analizar estrategias de continuacion de entrenamiento.
- Comparacion de datos "video" frente a "clean": existen checkpoints paralelos entrenados sin videos humanos, lo que permite aislar el efecto de esa fuente de datos en el rendimiento.
- Generacion de datos sinteticos de demostracion: las 300 trayectorias y sus re-renderizados pueden servir como base para aumentar datasets de tareas de cuerdas y nudos.
- Docencia y divulgacion sobre VLA: ejemplo realista y documentado de las limitaciones de un politica entrenada solo en simulacion, con metricas de exito explicitas (2 de 50 nudos).
- No es adecuado para produccion ni para control de robots reales sin un reentrenamiento y validacion adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica es la tasa de exito en simulacion:

| Modelo | Pasos | Nudos reales en simulacion (4 dic 2026) |
|---|---|---|
| video | 6.000 | 0 de 8 |
| video | 10.000 (este repositorio) | 2 de 50 (1 de los primeros 16) |
| video | 15.000 | 4 de 16 (evaluacion de los otros 34 en curso) |
| video | 20.000 | En evaluacion |
| video | 25.000 | En evaluacion |
| clean | 6.000 | 0 de 8 |
| clean | 10.000 | 0 de 1 |

Protocolo: bucle cerrado en MuJoCo-Warp desde 50 posiciones iniciales de cuerda no vistas en entrenamiento; consulta cada 50 pasos ejecutando las 50 filas predichas sin recorte, hasta 2.000 pasos (200 s). Se cuenta nudo real si la cuerda mantiene un nudo corredizo en cada uno de los ultimos 10 pasos, hay al menos 3 cruces vistos desde arriba al final, ninguna mano sujeta la cuerda y la posicion inicial no era ya un nudo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 12,4 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: el entrenamiento se hizo con H200; no se documentan requisitos de inferencia.
- GPU de consumo: no confirmado. Un checkpoint de ~12 GB podria caber en GPUs de 16-24 GB, pero no hay datos publicados de latencia ni de viabilidad.
- Opciones de despliegue: openpi (con la configuracion `pi05_knot_h50` del fork commit `cf1fba9`), que no se incluye en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La politica se consulta a 10 Hz en simulacion, pero no se publican tiempos de inferencia por consulta.
- Entorno de evaluacion: MuJoCo-Warp con renderizado de las tres camaras desde el estado simulado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | 512 tokens de estado; horizonte 50 a 10 Hz | 2 de 50 nudos en simulacion | no disponible | Hugging Face, 12,4 GB |
| π0.5 base (openpi) | no disponible | no disponible | no disponible para esta tarea | openpi (consultar) | Repositorio openpi de Physical Intelligence |
| Variantes "clean" del mismo autor | no disponible | 512 tokens; horizonte 50 | 0 de 8 (6k), 0 de 1 (10k) | no disponible | Hugging Face |
| Otras politicas VLA bimanuales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulacion; no se ha ejecutado en un robot real.
- Rendimiento muy bajo: 2 nudos reales de 50 intentos (4 % de exito) en el checkpoint de 10.000 pasos.
- La camara de muneca izquierda se coloco en la imagen especular de la derecha y no se ha medido en un robot real, lo que introduce incertidumbre en la transferencia.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no especificados; la unica instruccion documentada esta en ingles y el modelo no ha sido entrenado para variaciones de prompt.
- Dependencia de un fork de openpi (commit `cf1fba9`) que no se incluye en el repositorio; sin el, la configuracion y las transformaciones de politica no son reproducibles directamente.
- Riesgo de sobreajuste a las 50 posiciones iniciales de evaluacion y a las condiciones de renderizado de la simulacion.
- No se documentan sesgos, riesgos de alucinacion en el sentido de los LLM, ni capacidades de tool calling o agentes.
- Los datos de entrenamiento provienen de un agente autonomo de codigo, con posible sesgo hacia las estrategias que ese controlador descubrio.
- No apto para produccion: requiere validacion en hardware real, analisis de seguridad y un reentrenamiento sustancial.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint 6k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint 15k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint 20k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint 25k (video): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint 6k (clean): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Checkpoint 10k (clean): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
