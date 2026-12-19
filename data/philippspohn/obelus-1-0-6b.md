# PhilippSpohn/obelus-1-0.6b

## Resumen

Obelus-1 0.6B es un modelo de clasificación de texto especializado en detección de texto generado por IA, desarrollado por PhilippSpohn. Se trata de un modelo de 596 millones de parámetros construido sobre la arquitectura BidirLM-0.6B-Base, un transformer bidireccional orientado a tareas de comprensión y clasificación en lugar de generación autorregresiva.

El modelo resuelve un problema concreto: determinar si un texto contiene contenido generado por IA y estimar qué fracción del mismo es artificial. A diferencia de los detectores binarios convencionales, expone dos logits independientes (presencia de IA y fracción de IA), lo que permite umbrales calibrados a tasas de falsos positivos específicas (1,0 % y 0,1 % FPR) mediante una temperatura de calibración fija de 2,09.

Su relevancia práctica radica en que se distribuye en múltiples formatos cuantizados listos para producción —BF16 en safetensors, FP16 e INT8 en ONNX, e INT4 con bloques de 32— con tamaños que van de 433 MB a 1,2 GB, lo que facilita el despliegue en entornos con recursos limitados. La model card lo describe como multilingüe y lo vincula a un informe técnico externo para los detalles completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BidirLM (transformer bidireccional), con código personalizado (`modeling_obelus.py`) |
| Parametros totales | 596.058.114 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), FP16 (ONNX), INT8 (ONNX), INT4 block-32 (ONNX) |
| Idiomas soportados | Multilingue (lista de idiomas no disponible) |
| Licencia | No disponible |
| Formato de pesos | safetensors, ONNX |

Tamaños de artefacto publicados: `model.safetensors` 1192,2 MB; `onnx/model_fp16.onnx` 1193,5 MB; `onnx/model_q8.onnx` 599,7 MB; `onnx/model_q4.onnx` 433,2 MB. El repositorio completo ocupa 4,0 GB.

## Arquitectura y entrenamiento

El modelo se basa en BidirLM-0.6B-Base, una arquitectura de transformer bidireccional. Este diseño es coherente con su tarea: la clasificación de texto sobre la secuencia completa se beneficia de atención bidireccional, a diferencia de los transformers causales usados en generación. El modelo requiere código personalizado (`modeling_obelus.py`), por lo que no puede cargarse únicamente con clases estándar de la librería `transformers` sin confiar en el código del repositorio.

La salida es un tensor `logits` de forma `[batch, 2]`: `logits[:, 0]` es el logit de "contiene IA" y `logits[:, 1]` el logit de fracción de IA. La probabilidad de presencia de IA se obtiene como `sigmoid(logits[:, 0] / T)` con `T = 2,09`, y la fracción de IA como `sigmoid(logits[:, 1])`. Los umbrales operativos publicados para 1,0 % y 0,1 % de FPR son 0,9040 y 0,9841 en la variante Q4, y 0,9329 y 0,9871 en Q8/FP16 respectivamente.

Los detalles de entrenamiento —número de tokens, composición del dataset, uso de datos sintéticos, técnicas de calibración o ajuste— no están disponibles en la información proporcionada; la model card remite al informe técnico externo.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA (tarea `text-classification`).
- Salida dual: probabilidad de que el texto contenga IA y estimación de la fracción de IA del texto.
- Umbrales calibrados a tasas de falsos positivos controladas (1,0 % y 0,1 % FPR), con temperatura de calibración de 2,09.
- Capacidad multilingüe declarada por el autor (idiomas concretos no especificados).
- Distribución en formatos ONNX (FP16, INT8, INT4) para inferencia optimizada sin dependencia de PyTorch.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación de plataformas de contenido: filtrar en tiempo de publicación textos sospechosos de ser generados por IA aplicando el umbral de 0,1 % FPR para minimizar falsos positivos sobre contenido humano legítimo.
- Detección en entornos educativos: evaluar trabajos o ensayos con una salida de fracción de IA que permite distinguir entre un texto íntegramente generado y uno parcialmente asistido, usando `logits[:, 1]`.
- Verificación editorial y periodística: comprobar la autoría de artículos o comunicados antes de su publicación, con el modelo ONNX INT8 (600 MB) desplegado en servidores de redacción sin GPU dedicada.
- Monitorización de reseñas y opiniones en comercio electrónico: detectar reseñas sintéticas a escala mediante la variante INT4 (433 MB) en CPU, con umbral calibrado por lote.
- Detección en pipelines de ingesta de datos para entrenamiento: marcar y descartar muestras generadas por IA en datasets recopilados de la web antes de usarlos en otros modelos.
- Integración en APIs de terceros: exponer la detección como servicio de clasificación con ONNX Runtime, aprovechando que la salida de dos logits permite devolver tanto la decisión binaria como la fracción estimada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta las curvas de umbral a 1,0 % y 0,1 % de FPR por variante cuantizada; no incluye métricas como precisión, recall, AUC o comparaciones con detectores de referencia. El autor remite al informe técnico para los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16/FP16, unos 600 MB en INT8 y unos 433 MB en INT4, más el margen de activaciones y el contexto de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; para las variantes ONNX cuantizadas basta con CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.). Las variantes INT8 e INT4 están pensadas para ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (variantes FP16, INT8, INT4), PyTorch con `transformers` y `trust_remote_code=True` para los pesos safetensors. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un modelo de 0,6 B de parámetros con clasificación de una sola pasada, se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros detectores de texto generado por IA ni con modelos de clasificación de tamaño equivalente, y no se aportan datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo bloqueante para producción hasta que el autor la especifique.
- Riesgo de falsos positivos y de evasión: los detectores de texto IA suelen degradarse ante paráfrasis, edición humana posterior o modelos generadores no vistos en entrenamiento; los umbrales publicados solo controlan el FPR, no el FNR.
- La lista de idiomas soportados no está detallada, pese a declararse multilingüe; el rendimiento por idioma es desconocido.
- La longitud de contexto no está documentada, lo que impide saber cómo se comporta con textos largos o si requiere truncado.
- Requiere código personalizado (`modeling_obelus.py`): cargar el modelo implica ejecutar código del repositorio, con el riesgo de seguridad asociado en entornos restringidos.
- La calibración de umbrales depende de la temperatura fija 2,09 y de la variante cuantizada; mezclar variantes sin ajustar el umbral correspondiente invalida la garantía de FPR.
- No se han publicado benchmarks independientes; el rendimiento real en dominios concretos debe validarse antes de confiar en las decisiones del clasificador.
- El modelo no genera texto ni ofrece explicaciones: solo devuelve logits, por lo que cualquier justificación de la decisión debe construirse externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-0.6b
- Informe técnico de Obelus-1: https://athetize.com/#obelus-1
