# wc-halo-team/ministral-3-8b-libero-t3p

## Resumen

Ministral 3 8B LIBERO policy (T3') es un ajuste fino de `mistralai/Ministral-3-8B-Instruct-2512-BF16` orientado a robótica simulada, concretamente a controlar un brazo robótico en el entorno LIBERO. Lo desarrolla el equipo `wc-halo-team` en el marco de la White Circle Halo Competition (pista `ft-mistral`) y se entrena con la herramienta Halo. El modelo no es un LLM de propósito general, sino una política multimodal que, en cada turno, lee dos fotogramas de cámara y el estado del brazo, razona y emite una acción en formato JSON.

El problema que resuelve es el de convertir un modelo de lenguaje instructivo en un agente de control de bajo nivel para manipulación robótica, manteniendo al mismo tiempo sus capacidades generales de razonamiento y matemáticas. Para ello se aplicaron dos pasadas de LoRA fusionadas en los pesos: primero 3.542 filas de LIBERO (fusión a 0.9) y después 1.453 filas de respuestas correctas del propio modelo base (fusión a 0.5).

Es relevante como ejemplo reproducible de destilación y ajuste fino sobre un modelo Mistral 3 multimodal, con receta, datos y comandos de evaluación publicados. El modelo es solo de simulación: no se ha validado en un robot real. La licencia es Apache 2.0 y el repositorio ocupa 17,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Mistral 3, transformer multimodal image-text-to-text) |
| Parametros totales | no disponible (el autor advierte que el recuento no está verificado y no debe inferirse el tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 vía safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Ministral-3-8B-Instruct-2512-BF16`, un modelo Mistral 3 de tipo image-text-to-text. Sobre esa base se realizaron dos pasadas de LoRA que después se fusionaron en los pesos finales. La primera pasada usó 3.542 filas de LIBERO con factor de fusión 0.9; la segunda usó 1.453 filas de respuestas correctas del propio modelo base con factor de fusión 0.5, con el objetivo de preservar sus habilidades generales (IFEval, GSM8K, MMLU-Pro y aritmética con herramientas).

Los datos de entrenamiento provienen de los turnos de FlashRobo-27B sobre 16 tareas de LIBERO-90 que no comparten objetivo con las tareas de evaluación: episodios exitosos propios y tomas de control (takeovers) en las que FlashRobo-27B termina episodios iniciados por un modelo estudiante anterior (T2). El bucle de interacción sigue el esquema de FlashRobo: dos fotogramas de cámara más el estado del brazo como entrada, razonamiento intermedio y una única acción JSON como salida. No se documentan en la información disponible el número total de tokens, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control de un brazo robótico simulado en LIBERO mediante acciones JSON por turno.
- Percepción visual de dos fotogramas de cámara por paso, combinada con el estado propioceptivo del brazo.
- Razonamiento intermedio antes de emitir la acción (cadena de pensamiento, con etiquetas think según la model card).
- Aritmética con uso de herramientas: 0.970 de acierto en el conjunto de 300 problemas.
- Razonamiento de sentido común y conocimiento general preservado: MMLU-Pro 0.652, GSM8K 0.920, IFEval prompt-level strict 0.621.
- Seguimiento de instrucciones en formato estricto (salida JSON).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta soporte de tool calling genérico, agentes multi-paso fuera del bucle robótico ni visión de propósito general más allá de los fotogramas de cámara del entorno.

## Casos de uso

- Investigación en manipulación robótica simulada: usar el modelo como política de referencia en LIBERO para comparar recetas de ajuste fino (LoRA fusionado frente a entrenamiento completo) sin necesidad de robot físico.
- Destilación de políticas: el par (datos de FlashRobo-27B, receta de dos pasadas LoRA) sirve como plantilla para destilar un modelo mayor en uno de 8B manteniendo habilidades generales.
- Evaluación de agentes visión-lenguaje-acción: integrar el modelo en el bucle de FlashRobo para medir tasas de éxito por suite (LIBERO-Goal, LIBERO-Pro) y analizar modos de fallo.
- Generación de datos sintéticos de trayectorias: ejecutar el modelo en simulador para producir episodios etiquetados que alimenten posteriores entrenamientos.
- Estudio de retención de capacidades: comparar las métricas generales (IFEval, GSM8K, MMLU-Pro) antes y después del ajuste para cuantificar el olvido catastrófico en tareas de robótica.
- Reproducibilidad de competiciones: replicar la pista `ft-mistral` de la White Circle Halo Competition con los comandos publicados en `competition/libero/` del repositorio de Halo.
- Prototipado de interfaces texto-a-acción: validar el formato JSON de acción y el bucle de razonamiento antes de portarlo a un robot real (con las cautelas del caso).

## Benchmarks y rendimiento

| Benchmark | Base | T2 | Este modelo |
|---|---|---|---|
| LIBERO retenido, 4 suites, semillas 0-5 (480 ejecuciones) | 0 | 26 (5,4 %) | 47 (9,8 %) |
| LIBERO retenido, 4 suites, semillas 0-8 (720 ejecuciones) | no ejecutado en 6-8 | 44 (6,1 %) | 66 (9,2 %) |
| LIBERO-Pro, semillas 0-5 (288 ejecuciones) | 0 | 13 (4,5 %) | 22 (7,6 %) |
| LIBERO-Pro, semillas 0-8 (432 ejecuciones) | no ejecutado en 6-8 | 19 (4,4 %) | 32 (7,4 %) |
| LIBERO-Goal, semillas 0-5 (120 ejecuciones) | 0 | no disponible | 26 (21,7 %) |
| LIBERO-Goal, semillas 0-8 (180 ejecuciones) | no ejecutado en 6-8 | 24 (13,3 %) | 30 (16,7 %) |
| LIBERO-Goal test retenido (100 inicios, una pasada) | 0 | 8 (8 %) | 16 (16 %) |
| IFEval prompt-level strict | 0,597 | 0,619 | 0,621 |
| Aritmética con herramientas (300) | 0,477 | 0,997 | 0,970 |
| GSM8K (1.319) | 0,927 | 0,926 | 0,920 |
| MMLU-Pro subconjunto (500) | 0,644 | 0,620 | 0,652 |

## Requisitos de hardware

- El repositorio ocupa 17,9 GB en safetensors BF16; el autor advierte explícitamente de no inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros, por lo que la VRAM exacta no está disponible.
- Para inferencia en BF16 se necesita al menos una GPU con memoria suficiente para los pesos completos más el contexto y las imágenes de entrada; una A100 80 GB o H100 80 GB es una opción segura, pero no se confirma en la información disponible.
- En GPU de consumo (RTX 4090 24 GB) cabría presumiblemente con cuantización a 8 o 4 bits, aunque no se publican cuantizaciones ni se confirma compatibilidad.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles según los tags; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El bucle robótico requiere una inferencia por paso con dos imágenes, lo que condiciona el rendimiento en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-Goal (semillas 0-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (T3') | no disponible | no disponible | 26/120 (21,7 %) | Apache 2.0 | Hugging Face |
| T2 (modelo estudiante anterior) | no disponible | no disponible | no disponible en 0-5 | no disponible | no disponible |
| FlashRobo-27B (profesor de datos) | 27B (según nombre) | no disponible | no disponible | no disponible | no disponible |
| Mistral 3 8B Instruct (base) | 8B (según nombre) | no disponible | 0/120 | Apache 2.0 | Hugging Face |

La comparación con otros modelos de robótica de la misma categoría (por ejemplo, políticas específicas para LIBERO) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha validado en un robot real; el propio autor lo indica.
- Tasas de éxito bajas en términos absolutos: 9,8 % en LIBERO retenido y 21,7 % en LIBERO-Goal, lejos de un uso productivo.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación en el razonamiento intermedio y en la acción JSON; no se documentan mecanismos de validación de la acción.
- Idiomas soportados no disponibles; el ajuste se realizó sobre datos en inglés del entorno LIBERO.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de la licencia del base (Mistral 3 8B Instruct), que no se detalla en la información disponible.
- Dependencia del bucle de FlashRobo y del formato exacto de entrada (dos fotogramas más estado); fuera de ese esquema el comportamiento no está caracterizado.
- Los datos de entrenamiento provienen de un único profesor (FlashRobo-27B) y de 16 tareas de LIBERO-90, lo que limita la generalización a otras tareas u objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wc-halo-team/ministral-3-8b-libero-t3p
- Dataset: https://huggingface.co/datasets/wc-halo-team/ministral-3-8b-libero-t3p-data
- Writeup: https://huggingface.co/spaces/wc-halo-team/ministral-3-8b-libero-writeup
- Repositorio de código (rama `ft-mistral-submit`, carpeta `competition/libero/`): https://github.com/Ehdunhackme/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
