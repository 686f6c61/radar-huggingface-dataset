# synaptex/Qwen3.8-27B-AWQ-GPTQ-W4A8-INT8

## Resumen

Qwen3.8-27B-AWQ-GPTQ-W4A8-INT8 es una cuantización de 4 bits del modelo denso Qwen/Qwen3.8-27B, publicada por el usuario synaptex bajo licencia Apache 2.0. No se trata de un modelo nuevo, sino de una compilación de pesos optimizada para inferencia con entrada de 8 bits en las capas int4, empleando el kernel Marlin W4A8 de vLLM. El objetivo es reducir el coste de memoria y acelerar la lectura de contexto largo manteniendo la calidad del modelo original.

La compilación combina dos técnicas secuenciales: suavizado AWQ seguido de GPTQ, cada una con su propia pasada completa de calibración sobre 391 secuencias de 2048 tokens (800.768 tokens en total), con predominio de textos en ruso, diálogos y wikis en inglés, imágenes de documentos con prompt OCR y llamadas a herramientas. La cabeza de salida se cuantiza a int8 por canal y el borrador MTP (multi-token prediction) a int8 por grupos de 128, mientras que las proyecciones in_proj_a/b de las capas GDN, los embeddings y la torre de visión permanecen en bf16.

El resultado es un checkpoint de 15.617.946.352 parámetros reales en safetensors (17,8 GB de repositorio) que, según el autor, ofrece una perplejidad de 6,319 con entrada int8 y 6,262 con entrada fp8, y una velocidad de lectura de 16.000 tokens de 4.584 tok/s con entrada int8 en una GPU de 48 GB. Es relevante para quienes necesitan desplegar un modelo multimodal de ~27B en hardware de gama alta con vLLM 0.33 y decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas GDN (gated delta network), torre de visión y cabeza MTP para decodificación especulativa; cuantización W4A8 con kernel Marlin |
| Parametros totales | 15.617.946.352 (según safetensors del repo cuantizado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada; el autor prueba lectura de 16.000 y 56.000 tokens |
| Tipos de cuantizacion | int4 simétrico grupo 128 en pesos (GPTQ), entrada int8 o fp8 seleccionable en runtime, cabeza int8 por canal, MTP int8 grupo 128, bf16 en embeddings, in_proj_a/b y torre de visión |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (WNA16), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen con capas GDN (gated delta network) además de atención estándar, torre de visión para entrada image-text-to-text y una cabeza MTP que actúa como borrador para decodificación especulativa. La cuantización se realizó con llm-compressor 0.15: primero un suavizado AWQ con rejilla de 20 puntos y doble escalado sobre toda la muestra, y después GPTQ con matrices de Hessian calculadas sobre la entrada ya suavizada. GPTQ usa int4 simétrico, grupo 128, escalas bf16, orden de columnas por peso, damping 0,01 y observador MSE.

La calibración emplea 391 secuencias de 2048 tokens: textos predominantemente en ruso, diálogos y wikis en inglés, imágenes de documentos con prompt OCR, llamadas a herramientas y respuestas según esquema JSON, con parte del texto en modo razonamiento. Los cálculos de precisión (multiplicador 1+w de las normalizaciones y pérdida de la rejilla AWQ) se hacen en float32, y el redondeo al empaquetar usa round(w/s) en float32. La cabeza se cuantiza a int8 por canal con recorte de canal elegido por rejilla de paso 0,5 % sobre el error cuadrático ponderado por la media cuadrática de la entrada de la cabeza (imatrix). Tras el ensamblado se realizó una auditoría de esquemas, disposición y tipos de tensores contra el modelo de referencia.

## Capacidades

- Generación de texto y razonamiento en ruso e inglés, con soporte de modo de razonamiento (etiquetas think) heredado del modelo base.
- Procesamiento image-text-to-text: la torre de visión se mantiene en bf16, por lo que conserva la capacidad multimodal del modelo original.
- Llamada a herramientas y function calling, con calibración específica sobre invocaciones de habilidades y respuestas según esquema JSON.
- Razonamiento agéntico multi-paso: el autor evalúa cadenas de llamadas a herramientas en ruso (97/156 aciertos en el conjunto principal).
- Recuperación aumentada (RAG) sobre ventanas largas: probado con 20 preguntas sobre un archivo ficticio en una ventana de 56.000 tokens, con 20/20 en el conjunto normal y 76/80 en el difícil.
- Extracción de coordenadas y búsqueda de campos en documentos (58/72 en el conjunto de coordenadas con entrada int8).
- Decodificación especulativa mediante la cabeza MTP integrada (3 tokens especulativos en la configuración recomendada).
- Matemáticas y conocimiento general: evaluado en GSM8K, MMLU, ruMMLU, ARC y mgsm_ru.

## Casos de uso

- Atención al cliente multilingüe en ruso e inglés: el modelo mantiene conversaciones multi-turno con contexto largo y puede consultar un archivo documental mediante RAG; el autor valida 20/20 en preguntas sobre un archivo ficticio dentro de una ventana de 56.000 tokens.
- Extracción de datos de documentos con OCR: al conservar la torre de visión en bf16 y calibrar con imágenes de documentos y prompt OCR, es adecuado para digitalizar facturas y contratos y devolver campos estructurados en JSON.
- Automatización agéntica de flujos internos: las cadenas de llamadas a herramientas en ruso (97/156 en el conjunto principal) lo hacen viable para asistentes que encadenan APIs, aunque conviene validar cada flujo con datos propios.
- Generación de código y respuestas estructuradas: la calibración incluye respuestas según esquema JSON y llamadas a funciones, lo que permite integrarlo en pipelines que exigen salida parseable.
- Búsqueda y respuesta sobre corpus documentales largos: con 4.584 tok/s de lectura de 16.000 tokens con entrada int8, es apto para servir consultas RAG con latencia baja en una sola GPU de 48 GB.
- Despliegue de un modelo multimodal de ~27B en una única GPU profesional: la cuantización W4A8 reduce el peso a 17,8 GB y permite servir con vLLM 0.33, caché KV fp8 y MTP 3 en tarjetas de 48 GB (sm89).
- Evaluación comparativa de técnicas de cuantización: sirve como referencia reproducible frente a AutoRound, ya que el autor publica recetas, muestras y métricas de perplejidad y benchmarks.

## Benchmarks y rendimiento

Datos publicados por el autor en una GPU de 48 GB (sm89), vLLM 0.33, caché KV fp8 y MTP 3. Los benchmarks con respuesta exacta se expresan como aciertos sobre el total.

| Compilación | Entrada | tok/s 1 flujo | tok/s 16 flujos | Lectura 16k (tok/s) | Perplejidad | ruMMLU | MMLU | ARC | GSM8K | mgsm_ru | Agénticas | Agénticas otro mundo | Coordenadas | RAG normal · difícil |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Esta (AWQ+GPTQ) | int8 | 127 | 1.280 | 4.584 | 6,319 | 1561/2000 | 404/500 | 485/500 | 479/500 | 228/250 | 97/156 | 193/312 | 58/72 | 20/20 · 76/80 |
| Esta (AWQ+GPTQ) | mixta | 128 | 1.292 | 4.248 | 6,266 | 1568/2000 | 401/500 | 485/500 | 481/500 | 228/250 | 90/156 | 186/312 | 59/72 | 20/20 · 75/80 |
| Esta (AWQ+GPTQ) | fp8 | 130 | 1.310 | 3.828 | 6,262 | 1570/2000 | 406/500 | 486/500 | 482/500 | 227/250 | 90/156 | 185/312 | 60/72 | 20/20 · 77/80 |
| AutoRound entrada int8 | int8 | 126 | 1.294 | 4.601 | 6,405 | 1546/2000 | 400/500 | 486/500 | 480/500 | 229/250 | 90/156 | 184/312 | 51/72 | 19/20 · 79/80 |
| AutoRound int4 simétrico | fp8 | 128 | 1.298 | 3.839 | 6,251 | 1574/2000 | 404/500 | 482/500 | 478/500 | 229/250 | 93/156 | 187/312 | 50/72 | 20/20 · no disponible |

El autor aplica la prueba exacta de McNemar sobre las mismas tareas: frente a AutoRound con entrada int8, la perplejidad es menor (6,319 frente a 6,405) y el resto queda dentro de la variabilidad; las tareas agénticas suben (97 frente a 90 y 193 frente a 184), pero casi toda la ventaja se concentra en un único tipo de tarea (sumar mentalmente totales de facturas de proveedores), con 89 frente a 88 y 180 frente a 179 en el resto. Frente a AutoRound con entrada fp8, las coordenadas en documentos mejoran (60 frente a 50, p = 0,006). Entre las dos entradas de esta compilación, int8 lee el contexto largo un 20 % más rápido y fp8 obtiene menor perplejidad (6,262 frente a 6,319). No se han publicado resultados de benchmarks adicionales fuera de los recogidos en la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,8 GB en safetensors; con caché KV fp8 y overhead de vLLM, el autor ejecuta la configuración de referencia en una GPU de 48 GB.
- GPU recomendadas: una sola tarjeta de 48 GB con arquitectura sm89 (por ejemplo, L40S o RTX 6000 Ada) es el entorno validado por el autor; no se documentan pruebas en A100 ni H100.
- GPU de consumo: no hay datos publicados sobre RTX 4090 (24 GB) ni tarjetas de 16 GB; el peso de 17,8 GB más caché KV y activaciones hace improbable el ajuste en 24 GB con esta configuración, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM 0.33 con `--trust-remote-code`, `VLLM_MARLIN_INPUT_DTYPE=int8` o `fp8`, `--kv-cache-dtype fp8` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127 tok/s con 1 flujo y 1.280 tok/s con 16 flujos (entrada int8); lectura de 16.000 tokens a 4.584 tok/s con entrada int8 y 3.828 tok/s con fp8.
- Nota de despliegue: el plugin Santify ru_guard mantiene la entrada bf16 en la cabeza int8 y en el borrador MTP, ya que el vLLM estándar aplica `VLLM_MARLIN_INPUT_DTYPE` a todas las capas WNA16. La selección de entrada mixta por capa requiere la función `get_marlin_input_dtype(layer_name)` y no puede configurarse desde config.json.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-AWQ-GPTQ-W4A8-INT8 (esta) | 15,6B reales en safetensors | no disponible | W4A8 int4/int8, entrada int8 o fp8 | Apache 2.0 | Hugging Face, 132 descargas |
| Qwen3.8-27B-AutoRound entrada int8 | mismo modelo base | no disponible | int4 con entrada int8 | Apache 2.0 | compilación del mismo autor |
| Qwen3.8-27B-AutoRound int4 simétrico | mismo modelo base | no disponible | int4 simétrico con entrada fp8 | Apache 2.0 | compilación del mismo autor |
| Qwen/Qwen3.8-27B (original) | ~27B (según nombre) | no disponible | bf16 | Apache 2.0 | Hugging Face |

Las tres compilaciones comparten el modelo base, la muestra de calibración y el entorno de evaluación, por lo que la comparación es directa en perplejidad y benchmarks; las diferencias se resumen en la sección anterior. No se dispone de datos para comparar con alternativas de otros desarrolladores del mismo tamaño.

## Limitaciones y advertencias

- Solo se declaran los idiomas ruso e inglés; el rendimiento en castellano u otras lenguas no está evaluado y podría degradarse respecto al modelo base.
- La cuantización introduce error adicional: la perplejidad sube a 6,319 con entrada int8 frente a 6,262 con fp8, y las capas down_proj, out_proj y k_proj muestran un error de salida del 7,0 %, 6,9 % y 5,0 % respectivamente solo por el uso de entrada int8, frente al 2,0 %, 2,3 % y 2,0 % con fp8.
- La ventaja en tareas agénticas frente a AutoRound se concentra en un único tipo de tarea, por lo que no debe extrapolarse a otros flujos sin validación propia.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad factual ni de sesgos.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El despliegue requiere vLLM 0.33 con `--trust-remote-code` y, para el modo mixto, código adicional de selección de entrada por capa; no es una configuración estándar de un solo comando.
- El checkpoint depende de la cabeza MTP y del kernel Marlin W4A8; otros runtimes o versiones de vLLM pueden no soportar esta combinación.
- No se han publicado datos sobre latencia en GPUs de consumo ni sobre comportamiento con contextos superiores a 56.000 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/synaptex/Qwen3.8-27B-AWQ-GPTQ-W4A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llm-compressor (herramienta de cuantización): no disponible enlace directo en la información proporcionada
- vLLM (runtime recomendado, versión 0.33): no disponible enlace directo en la información proporcionada
- Plugin Santify ru_guard: no disponible enlace directo en la información proporcionada
