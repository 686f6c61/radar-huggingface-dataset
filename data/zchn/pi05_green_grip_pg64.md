# zchn/pi05_green_grip_PG64

## Resumen

PG64 es un checkpoint de politica robotica basado en pi0.5 (pi05), el modelo vision-language-action (VLA) de Physical Intelligence, afinado por el usuario zchn sobre el modelo base `lerobot/pi05_base`. El modelo resuelve una tarea de manipulacion muy concreta: controlar un brazo robotico SO-101 para agarrar un arco rojo y una caja verde. Se trata de un fine-tune de 5.000 pasos sobre el dataset `zchn/so101_green_grip_DG36` (406 episodios de entrenamiento y 54 de validacion).

La relevancia de este checkpoint es acotada pero clara para la comunidad de robotica open source: demuestra el flujo completo de LeRobot 0.6.2 para adaptar un VLA de ~4.140 millones de parametros a un hardware de bajo coste (SO-101) con un unico A100 de 80 GB y unas 3,8 horas de entrenamiento. No es un modelo de proposito general: es una politica de investigacion especializada en un setup fisico concreto.

Arquitectura VLA (transformer con vision encoder SigLIP y tokenizador PaliGemma), 4.143.404.816 parametros totales, salida en chunks de 50 acciones con 6 grados de libertad por accion. Licencia Gemma, derivada de los componentes de PaliGemma presentes en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en pi0.5: vision encoder SigLIP + transformer con tokenizador PaliGemma |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (longitud maxima de tokenizer: 200 tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Entradas | 2 camaras RGB 480x640 (frontal `base_0_rgb`, muneca `left_wrist_0_rgb`) + estado de 24 valores (posiciones, cargas, corrientes y velocidades de 6 articulaciones) |
| Salidas | chunks de 50 acciones, 6 objetivos articulares por accion |
| Libreria | LeRobot 0.6.2 (policy type `pi05`) |
| Tamano del repo | 9,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` (revision `22c30e5b34f9e7ab738b1b34fc2fc5ecfe2d28f0`), un VLA pi0.5 de Physical Intelligence adaptado a LeRobot. La politica recibe dos camaras (frontal y de muneca) y un vector de estado de 24 valores que codifica posiciones, cargas, corrientes y velocidades de las 6 articulaciones del SO-101. El vision encoder es SigLIP y el tokenizador es PaliGemma (`google/paligemma-3b-pt-224`), con longitud maxima de 200 tokens. Las imagenes se redimensionan a 224x224 con padding y se normalizan con estadisticas de ImageNet; estado y acciones se normalizan por cuantiles a partir de `meta/stats.json` del dataset.

El fine-tune se realizo durante 5.000 pasos con batch size 24, semilla 3500, pesos en bfloat16 sin AMP, gradient checkpointing activado en cada capa SigLIP y AdamW fusionado en CUDA. Se entrenaron todas las partes (vision encoder no congelado). El learning rate fue 2,5e-5 con betas (0,9, 0,95), weight decay 0,01, gradient clip norm 1,0 y schedule cosine con 250 pasos de warmup y decaimiento hasta 2,5e-6 en 5.000 pasos. El entrenamiento consumio unos 37,7 GB de VRAM en un A100 SXM de 80 GB, a 2,74 s por paso, 3,8 horas en total, y termino con una perdida de entrenamiento de aproximadamente 0,007. El chunk size es 50 con `n_action_steps` 20.

## Capacidades

- Control de un brazo robotico SO-101 para dos tareas especificas: "grip the red arch" y "grip the green box".
- Percepcion visual multimodal mediante dos camaras (frontal y de muneca) a 480x640.
- Fusion de vision con estado propioceptivo de 24 valores (posicion, carga, corriente y velocidad de 6 articulaciones).
- Generacion de trayectorias de accion en chunks de 50 pasos con 6 objetivos articulares por accion.
- Ejecucion de politicas de imitacion entrenadas por comportamiento (behavior cloning) sobre demostraciones.
- No dispone de tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM de proposito general.
- Capacidades multilingues no disponibles: el texto se limita al tokenizador PaliGemma y no se documenta uso linguistico.
- No dispone de thinking mode, vision general, audio ni otras capacidades fuera del control robotico.

## Casos de uso

- Investigacion en manipulacion robotica de bajo coste: permite reproducir el pipeline completo de LeRobot 0.6.2 con un SO-101 y un unico A100, sirviendo como referencia para adaptar pi0.5 a otros brazos economicos.
- Agarre de objetos especificos en linea de montaje: el modelo esta entrenado para "grip the red arch" y "grip the green box", por lo que puede integrarse en una celda de pick-and-place donde esos objetos aparezcan en posiciones similares a las del dataset.
- Generacion de datos sinteticos de politica: al ser un checkpoint reproducible (scripts y `constraints.txt` incluidos), se puede usar como punto de partida para estudiar sensibilidad a semilla, batch size o pasos de entrenamiento.
- Benchmark de VLA en hardware consumer: con 4.140 millones de parametros y pesos bfloat16, sirve para medir latencia y throughput de pi0.5 en GPUs de gama alta frente a configuraciones mas pequenas.
- Docencia y formacion en robotica: el repo incluye `train_pi05.py`, scripts de setup y listas de episodios, lo que facilita explicar el flujo completo de fine-tuning de un VLA con datos propios.
- Evaluacion de generalizacion limitada: el split de validacion de 54 episodios permite medir el sobreajuste al setup fisico concreto y documentar la brecha entre entrenamiento y holdout.
- Prototipado de tareas de agarre con camara de muneca: la entrada `left_wrist_0_rgb` demuestra como combinar vista global y vista cercana para tareas de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento final (aproximadamente 0,007) y el tiempo de entrenamiento (2,74 s por paso, 3,8 h en total en un A100 SXM de 80 GB). No hay datos de exito en tareas, MMLU, HumanEval, GSM8K ni metricas de robotica como tasa de exito por episodio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso unos 37,7 GB en un A100 SXM de 80 GB con gradient checkpointing. La inferencia en bfloat16 deberia requerir bastante menos, pero no se documenta la cifra exacta.
- GPU recomendadas: NVIDIA A100 SXM 80 GB (configuracion usada para entrenar). Para inferencia no se especifican modelos alternativos.
- Cabe en GPU consumer: no disponible. Con 4.140 millones de parametros en bfloat16 (unos 8,3 GB solo de pesos) podria caber en GPUs de 16-24 GB, pero no se confirma ni se documenta.
- Opciones de despliegue: LeRobot 0.6.2 con la policy type `pi05`; el repo incluye scripts de entrenamiento pero no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplicables a un VLA de robotica).
- Latencia y throughput: no disponibles. Solo se conoce el coste de entrenamiento (2,74 s por paso con batch 24).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zchn/pi05_green_grip_PG64 | 4.143.404.816 | no disponible | Agarre SO-101 (2 tareas) | gemma | Hugging Face, 71 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base pi0.5 | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de pi0.5 en LeRobot | no disponible | no disponible | Robotica diversa | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta probado para seguridad.
- Funciona unicamente en el setup fisico para el que fue entrenado (SO-101, dos camaras concretas, objetos "red arch" y "green box").
- No se documentan sesgos, pero al ser un modelo de robotica entrenado con 406 episodios de un unico operador y entorno, el riesgo de sobreajuste al setup es alto.
- Riesgo de alucinacion en el sentido de acciones no validas: al ser una politica de imitacion, puede generar trayectorias fuera de distribucion ante cambios de iluminacion, posicion de camara u objetos distintos.
- Limitaciones de idioma y contexto: no es un modelo de texto general; el tokenizador PaliGemma esta limitado a 200 tokens y no se documenta soporte multilingue.
- Restricciones de licencia: el modelo incluye componentes de PaliGemma (tokenizador y pesos del modelo base), por lo que su uso y distribucion se rigen por los Gemma Terms of Use. El tokenizador es un repo con acceso restringido en el Hub; el repo incluye una copia local.
- Reproducibilidad no bit a bit: el autor advierte que entrenar en otra GPU o con otro numero de workers no produce los mismos pesos, ya que la secuencia de datos y el ruido dependen de la semilla.
- El modelo base `lerobot/pi05_base` esta fijado a una revision concreta; cambios en esa revision pueden romper la reproducibilidad.
- No hay datos publicos de tasa de exito en las tareas, por lo que no se puede evaluar su rendimiento real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zchn/pi05_green_grip_PG64
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zchn/so101_green_grip_DG36
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Tokenizador PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
