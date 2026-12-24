# x-square-robot/wall-wm-2.0

## Resumen

WALL-WM 2.0 es una familia de cuatro modelos del mundo (world models) de vídeo-acción orientados a robótica, publicada por x-square-robot el 15 de diciembre de 2026 en Hugging Face bajo la librería `wm-infer`. Dada una instrucción de tarea y las vistas de cámara frontal, de muñeca izquierda y de muñeca derecha, los modelos predicen una secuencia de 32 pasos de acción; las cuatro variantes (Uni, VAP, VGA y VGA-35B) se diferencian en cómo emplean la predicción de vídeo para generar esas acciones.

La variante principal, VGA-35B, combina MiniMax-H3 (un modelo fundacional de vídeo de 33B parámetros abiertos) con un «action expert» de 2B parámetros que lee capa a capa las claves y valores (K/V) del modelo de vídeo, dando un total de 35B parámetros. En una sola llamada predice primero un vídeo de 64 fotogramas y después 126 pasos de acción. Uni y VGA reutilizan los 14,2 GB de ficheros de Wan2.2-TI2V-5B, y VAP utiliza Qwen3.5-9B para codificar la instrucción.

El interés de la publicación reside en que ofrece pesos y código de inferencia de modelos del mundo vídeo-acción a escala de decenas de miles de millones de parámetros para manipulación bimanual, un nicho donde la mayoría de las alternativas publicadas son de menor tamaño o no liberan los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos del mundo de vídeo-acción basados en difusión (difusion video-action world models); VGA-35B acopla un modelo de vídeo de 33B con un action expert de 2B que lee K/V por capas |
| Parametros totales | 35B en VGA-35B (33B MiniMax-H3 + 2B action expert); no disponible para Uni, VAP y VGA |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las ventanas de observación son configurables; los ejemplos usan de 1 a 4 ventanas) |
| Tipos de cuantizacion | no disponible (los ejemplos de la model card usan BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería wm-infer); la variante Uni requiere ficheros de Wan2.2-TI2V-5B en formato `.pth` para el VAE y el encoder T5 |

Tamaños de descarga por variante (modelo y ficheros acompañantes, sin entorno Python):

| Variante | Tamaño de descarga | Descripción |
|---|---:|---|
| Uni | 38,3 GB | Predice un vídeo de nueve fotogramas y acciones a la vez, con redes de vídeo y acción separadas |
| VAP | 43,5 GB | Atención conjunta sobre instrucción, historial visual y acciones; una segunda observación actualiza la predicción |
| VGA | 39,2 GB | Predice cómo cambiará la escena, usa ese plan de vídeo para tres predicciones de acción y genera un nuevo plan |
| VGA-35B | 152,3 GB | Predice un evento por observación: primero un vídeo de 64 fotogramas y luego 126 pasos de acción |

## Arquitectura y entrenamiento

WALL-WM 2.0 agrupa cuatro aproximaciones distintas al problema de predecir acciones robóticas a partir de vídeo. Uni mantiene redes separadas para la predicción de vídeo y de acción, generando conjuntamente nueve fotogramas y las acciones. VAP aplica atención conjunta sobre la instrucción, el historial visual y las acciones, y permite una segunda observación que actualiza la predicción incorporando imágenes nuevas y posiciones de brazo medidas. VGA separa explícitamente la planificación visual de la acción: primero predice la evolución de la escena, usa ese plan para tres predicciones de acción y luego reconstruye el plan.

VGA-35B extiende la idea de VGA incorporando un action expert que lee las claves y valores del modelo de vídeo MiniMax-H3 capa por capa. El modelo base de vídeo tiene 33B parámetros y el action expert 2B. MiniMax-H3 incluye un encoder de texto Qwen3-VL-32B, y los ficheros FL2VA asociados ocupan 144,1 GB dentro del repositorio de VGA-35B. VAP emplea Qwen3.5-9B como encoder de instrucciones; Uni y VGA comparten los 14,2 GB de ficheros de Wan2.2-TI2V-5B (VAE y encoder T5 umt5-xxl).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La inferencia se realiza en Python 3.10 o superior con GPU CUDA mediante el paquete `wm-infer`; la variante Uni exige soporte hardware para BF16.

## Capacidades

- Predicción de secuencias de acción robótica de 32 pasos a partir de instrucción en lenguaje natural y observaciones de cámara (frontal, muñeca izquierda y muñeca derecha); en VGA-35B se predice un evento por observación con 126 pasos de acción.
- Predicción de vídeo del futuro de la escena: 9 fotogramas en Uni, 64 fotogramas en VGA-35B, y planes de vídeo reutilizables en VGA.
- Manipulación bimanual: los ejemplos de la model card usan dos brazos y vistas de ambas muñecas.
- Actualización online de predicciones con nuevas observaciones y posiciones de brazo medidas (VAP).
- Planificación jerárquica vídeo → acción → nuevo vídeo (VGA y VGA-35B).
- Salidas estructuradas: vídeo (`video.mp4`) y matrices de acción (`action.npy`; en Uni, 32 filas por 26 valores por fila).
- Soporte de offload a CPU para inferencia en GPUs de 32 GB (VGA).
- No se documentan capacidades de tool calling, function calling, agentes, visión generalista, audio ni modo de razonamiento (thinking).

## Casos de uso

- Manipulación bimanual en laboratorio: dado un instructivo como «coloca la taza en la bandeja» y las imágenes de cámara frontal y de ambas muñecas, generar 32 pasos de acción para un controlador de robot. Las cuatro variantes ofrecen distintas relaciones coste/precisión según se necesite una sola predicción (Uni) o planes de vídeo reutilizables (VGA).
- Planificación de tareas de largo horizonte: VGA-35B predice un evento completo por observación, con un vídeo de 64 fotogramas y 126 pasos de acción, adecuado para tareas que requieren más de un centenar de pasos de control antes de la siguiente realimentación visual.
- Control en bucle cerrado con realimentación: VAP acepta hasta cuatro ventanas de observación en secuencia y actualiza la predicción con imágenes nuevas y posiciones de brazo medidas, lo que permite corregir desviaciones de ejecución entre ventanas.
- Investigación en world models: los scripts `examples/generate_observations.py` de Uni, VAP y VGA generan observaciones sintéticas para comprobar la inferencia y comparar la evolución de las predicciones entre ventanas (`window-0000/action.npy` frente a `window-0001/action.npy`).
- Evaluación offline de instrucciones: sustituyendo las observaciones sintéticas por grabaciones reales con su instrucción correspondiente, el modelo predice vídeo y acciones sin tocar el robot, lo que permite comparar políticas o instrucciones antes de desplegarlas.
- Prototipado de planes visuales en entornos con GPU de 32 GB: VGA con `--cpu-offload` permite probar la construcción y reutilización de planes de vídeo en hardware de gama alta de consumo/prosumer, aunque con requisitos de memoria del sistema adicionales.
- Comprensión instrucción → escena: VAP y VGA-35B incorporan encoders de texto potentes (Qwen3.5-9B y Qwen3-VL-32B, respectivamente), lo que facilita interpretar instrucciones complejas en tareas de apilado, colocación o transporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria; Python 3.10 o superior.
- Uni: requiere soporte hardware para BF16. Descarga de 38,3 GB.
- VAP: descarga de 43,5 GB más Qwen3.5-9B para el encoder de texto y peso separado por entorno Python.
- VGA: descarga de 39,2 GB (más los 14,2 GB de Wan2.2-TI2V-5B). La model card indica que en una GPU de 32 GB hay que añadir `--cpu-offload`, con requisitos de memoria del sistema adicionales.
- VGA-35B: descarga de 152,3 GB, de los cuales 144,1 GB corresponden a los ficheros FL2VA de MiniMax-H3; no se indica GPU mínima ni se ofrecen opciones de cuantización.
- No se proporcionan estimaciones concretas de VRAM por cuantización, GPU recomendadas (A100, H100, RTX 4090) ni cifras de latencia o throughput.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el despliegue es mediante el CLI propio `wm-infer` del repositorio `wall-wm-2.0`.
- Recomendación de la model card: un entorno Python aislado por cada modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WALL-WM 2.0 Uni | no disponible | no disponible | vídeo de 9 fotogramas + 32 pasos de acción | no disponible | pesos en HF (38,3 GB) |
| WALL-WM 2.0 VAP | no disponible | no disponible | 32 pasos de acción, atualizables con nueva observación | no disponible | pesos en HF (43,5 GB) |
| WALL-WM 2.0 VGA | no disponible | no disponible | plan de vídeo + 3 predicciones de acción | no disponible | pesos en HF (39,2 GB) |
| WALL-WM 2.0 VGA-35B | 35B (33B + 2B) | no disponible | vídeo de 64 fotogramas + 126 pasos de acción | no disponible | pesos en HF (152,3 GB) |
| Wan2.2-TI2V-5B | no disponible | no disponible | generación vídeo a vídeo | no disponible en esta ficha | HF (reutilizado como componente) |
| Qwen3.5-9B y Qwen3-VL-32B | 9B y 32B | no disponible en esta ficha | texto/visión-lenguaje | no disponible en esta ficha | HF (encoders de instrucción) |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial de los pesos; hay que consultar el repositorio de GitHub antes de desplegarlos en producción.
- Idiomas no disponibles: la model card no documenta cobertura lingüística de las instrucciones; el encoder de VAP es Qwen3.5-9B y el de VGA-35B es Qwen3-VL-32B, pero no se detallan idiomas soportados.
- Las acciones salen como salida bruta del modelo (en Uni, 32 filas de 26 valores): la model card advierte explícitamente de que hay que comprobar las definiciones y unidades de acción para cada robot antes de usarlas. No incorporan garantía de seguridad ni de cinemática.
- Los ejemplos de la model card usan imágenes sintéticas y poses sintéticas de brazo salvo en Uni; sirven para comprobar que la inferencia funciona, no para evaluar tareas.
- Riesgo de alucinación visual en la predicción de fotogramas no cuantificado; no se publican benchmarks que midan la fidelidad del vídeo predicho ni la tasa de éxito de las acciones.
- Requisitos de descarga elevados (de 38,3 a 152,3 GB) y dependencia de terceros (Wan2.2-TI2V-5B, Qwen3.5-9B, MiniMax-H3), cada uno con su propia licencia.
- No se documenta soporte de cuantización, por lo que no hay ruta conocida para reducir la VRAM de VGA-35B.
- El proyecto se creó el 15 de diciembre de 2026 y se actualizó el 24 de diciembre de 2026, con 0 descargas; es una publicación muy reciente y sin validación comunitaria.
- Cualquier uso en robot real debe considerar la imposibilidad de auditar el proceso de entrenamiento a partir de la model card (sin datos de dataset, RLHF/DPO ni evaluación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x-square-robot/wall-wm-2.0
- Repositorio GitHub: https://github.com/X-Square-Robot/wall-wm-2.0
- Guía de inicio rápido: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/quickstart.md
- Documentación de entrenamiento: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/docs/training.md
- Guía de Uni: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/uni.md
- Guía de VAP: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/vap.md
- Guía de VGA: https://github.com/X-Square-Robot/wall-wm-2.0/blob/main/wm-infer/docs/vga.md
- Guía de VGA-35B: https://github.com/X-Square-Robot/wall-wm-2.0/blob/f78e3493b72dbdeb17e9a3fa73ac64673c439ce7/wm-infer/docs/vga-35b.md
- Model card en chino simplificado: https://huggingface.co/x-square-robot/wall-wm-2.0/blob/main/README.zh-CN.md
- Wan2.2-TI2V-5B (modelo de vídeo base de Uni y VGA): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Qwen3.5-9B (encoder de instrucción de VAP): https://huggingface.co/Qwen/Qwen3.5-9B
- MiniMax-H3 (base de vídeo de VGA-35B): https://huggingface.co/MiniMaxAI/MiniMax-H3
