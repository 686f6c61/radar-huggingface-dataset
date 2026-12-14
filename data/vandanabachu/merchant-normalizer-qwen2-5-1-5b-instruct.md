# vandanabachu/merchant-normalizer-qwen2.5-1.5b-instruct

## Resumen

merchant-normalizer es un ajuste fino por LoRA del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario vandanabachu, que convierte descriptores brutos de transacciones con tarjeta (cadenas como "PAYPAL *NETFLIX.COM 4029357733") en una salida JSON con el nombre limpio del comercio y una de 22 categorías de gasto predefinidas. Resuelve un problema concreto y recurrente en el dominio fintech: la normalización de nombres de comercio en extractos y sistemas de agregación financiera, donde los descriptores llegan sucios, truncados y con identificadores incrustados.

El modelo se apoya en la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.500 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (heredada del modelo base), y se distribuye como checkpoint completo en safetensors con los pesos LoRA ya fusionados. El entrenamiento se realizó con mlx-lm sobre un Apple M3 Pro, con 3.654 descriptores sintéticos de 97 comercios y 39 comercios adicionales reservados para validación y test.

Su relevancia es acotada pero clara: es un ejemplo de adaptación de bajo coste de un modelo pequeño a una tarea de extracción estructurada muy específica, con evaluación honesta que separa comercios vistos de no vistos. No obstante, la brecha entre ambos escenarios (97,4 % frente a 54,9 % de acierto conjunto) delimita estrictamente su utilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), ajuste fino por LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en safetensors sin cuantizar; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar, y aplica un ajuste fino por LoRA con mlx-lm sobre 16 capas, tasa de aprendizaje 1e-4, tamaño de lote 8 y enmascaramiento de los tokens del prompt (solo se entrena la pérdida sobre la respuesta). El entrenamiento se ejecutó durante 1.000 iteraciones con checkpoints cada 100 pasos en una Apple M3 Pro, y los pesos publicados corresponden al checkpoint de la iteración 900, seleccionado sobre un conjunto separado de 12 comercios no vistos (`valid_unseen`) y nunca sobre el conjunto de test.

Los datos de entrenamiento son 3.654 descriptores sintéticos generados sobre 97 comercios, provenientes del dataset `vandanabachu/synthetic-card-descriptors`. Además, 39 comercios quedaron completamente fuera del entrenamiento: 12 para selección de checkpoint y 27 para evaluación final. No se documenta el uso de RLHF ni DPO, ni el volumen de tokens de entrenamiento. La innovación técnica es modesta: se trata de una adaptación de dominio con prompt de sistema fijo (definido en `src/mnorm/prompt.py` del repositorio de GitHub) y salida JSON restringida a 22 categorías.

## Capacidades

- Normalización de descriptores de transacciones: extrae el nombre limpio del comercio y lo asigna a una de 22 categorías de gasto.
- Generación de salida estructurada en JSON con el formato `{"merchant": ..., "category": ...}`; alcanza un 98,7-100 % de JSON válido según el split evaluado.
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct, aunque el ajuste está orientado a una tarea de un solo turno.
- Comprensión de descriptores con ruido: prefijos de pasarela de pago (PAYPAL, SQ, etc.), sufijos numéricos, truncamientos y variaciones de formato.
- Capacidades generales del modelo base (generación de texto, razonamiento básico, código) potencialmente degradadas por el ajuste fino de dominio; no se documenta su conservación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Normalización de extractos bancarios: procesar en lote los descriptores crudos de las líneas de un extracto y producir pares comercio-categoría listos para agregación y análisis de gasto. Adecuado por su salida JSON y su latencia de ~600 ms por petición en hardware Apple.
- Categorización automática de transacciones para apps de finanzas personales: asignar cada movimiento a una de las 22 categorías para construir informes de gasto por categoría sin intervención manual.
- Enriquecimiento de datos en pipelines ETL financieros: insertar el modelo como paso de transformación que limpia y etiqueta registros antes de cargarlos en un almacén de datos, siempre que el catálogo de comercios esté cubierto por el entrenamiento.
- Detección de comercios duplicados o mal escritos: usar el nombre normalizado como clave canónica para agrupar transacciones del mismo comercio que llegan con descriptores distintos.
- Preprocesamiento para sistemas de alertas de gasto: clasificar transacciones en tiempo casi real (con latencia de ~600 ms en M3 Pro con MLX) para disparar notificaciones por categoría.
- Prototipado y validación de producto: servir como referencia funcional de bajo coste en un MVP de gestión de gastos antes de invertir en un sistema basado en reglas o en un modelo mayor.
- Extracción estructurada en entornos con GPU de consumo: al ser un modelo de 1,5B parámetros, cabe en GPUs consumer y permite despliegues locales sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card. "Both" indica que tanto el nombre del comercio como la categoría son correctos. La latencia p50 se midió en un Apple M3 Pro con MLX.

| Split | n | Comercio exacto | Precision categoria | Both | JSON valido | Latencia p50 |
|---|---|---|---|---|---|---|
| test_seen | 854 | 97,4 % | 97,7 % | 97,4 % | 100 % | 626 ms |
| test_unseen | 395 | 57,7 % | 74,2 % | 54,9 % | 98,7 % | 603 ms |
| hard_cases | 35 | 80,0 % | 85,7 % | 80,0 % | 100 % | 609 ms |

Referencias sobre `test_unseen` aportadas por el autor: el modelo base sin ajuste fino obtiene un 32,4 % en "Both", una línea base de reglas más búsqueda difusa obtiene un 5,6 %, y la versión de 0,5B de este mismo modelo obtiene un 27,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es de 3,1 GB en safetensors; en fp16 los pesos de un modelo de 1,5B ocupan aproximadamente 3 GB, a los que hay que sumar la caché KV y el overhead del runtime. No se publican cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 son suficientes. Para despliegues en servidor, A100 o H100 funcionan pero están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas con 8 GB o más.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el repositorio), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se publican cuantizaciones GGUF oficiales).
- Latencia y throughput: latencia p50 de 603-626 ms por petición en Apple M3 Pro con MLX, según la model card. No se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merchant-normalizer-qwen2.5-1.5b-instruct | 1,5B | 32.768 tokens (heredado) | Ajuste fino de dominio para normalizacion de comercios | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen2.5-1.5B-Instruct (base sin ajuste) | 1,5B | 32.768 tokens | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face, ampliamente disponible |
| Version 0.5B de este modelo (mismo autor) | 0,5B | No disponible | Misma tarea, menor tamano | No disponible | Hugging Face |
| Linea base de reglas + busqueda difusa | No aplica | No aplica | Heuristicas sobre catalogo de comercios | No aplica | Codigo en el repositorio del autor |

En `test_unseen`, el ajuste fino supera al modelo base (54,9 % frente a 32,4 % en "Both") y a la línea base de reglas (5,6 %), y la variante de 1,5B supera a la de 0,5B (27,3 %). No se dispone de comparación con otros modelos especializados en normalización de comercios.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; el rendimiento en comercios reales fuera del catálogo puede diferir del reportado.
- Brecha acusada entre comercios vistos y no vistos: 97,4 % frente a 54,9 % de acierto conjunto. Fuera del catálogo de entrenamiento solo reconoce comercios que el modelo base aprendió en preentrenamiento.
- Algunos fallos son de convención de nombres (por ejemplo, "Lulu" frente a "Lulu Hypermarket") más que de identificación errónea del comercio, lo que complica la evaluación automática.
- Solo soporta inglés; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación en descriptores ambiguos o desconocidos: el modelo puede inventar un nombre de comercio o forzar una categoría incorrecta en lugar de abstenerse.
- No está destinado a decisiones que afecten a personas (crédito, fraude, elegibilidad), según advierte el propio autor.
- El prompt de sistema es crítico: la model card exige usar exactamente el prompt de `src/mnorm/prompt.py`; desviarse de él puede degradar la salida.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- Sin descargas ni likes en el momento de la consulta, y sin cuantizaciones oficiales publicadas; el soporte de la comunidad es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vandanabachu/merchant-normalizer-qwen2.5-1.5b-instruct
- Repositorio de codigo, evaluacion y write-up: https://github.com/vandanabachu/merchant-normalizer
- Prompt de sistema: https://github.com/vandanabachu/merchant-normalizer/blob/main/src/mnorm/prompt.py
- Dataset de entrenamiento: https://huggingface.co/datasets/vandanabachu/synthetic-card-descriptors
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
