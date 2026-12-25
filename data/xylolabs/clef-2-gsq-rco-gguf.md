# Xylolabs/clef-2-GSQ-RCO-GGUF

## Resumen

clef-2-GSQ-RCO-GGUF es una cuantización GGUF de precisión mixta no uniforme del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs para su uso con llama.cpp. A diferencia de un modelo generativo convencional, clef-2 es un modelo de decisión: recibe un estado (texto, JSON, imágenes o vídeo) y un esquema de preguntas tipadas, y devuelve en una única pasada forward las probabilidades de cada opción permitida, sin generación libre ni parseo de salida.

El backbone procede de Qwen/Qwen4-35B-A3B en BF16 (arquitectura MoE, 35.896.231.808 parámetros totales según los metadatos del Hub), al que se añade una cabeza conjunta (joint schema head) que puntúa todas las preguntas del esquema de forma coordinada. Esta variante de Xylolabs reduce el peso del backbone a entre 13,4 y 16,6 GB (2,75-3,5 bits por peso) mediante asignación por tensor de precisión mixta (GSQ-RCO) y tablas n-gram cuantizadas compartidas, pensadas para entornos con memoria limitada.

Es relevante porque demuestra un enfoque de despliegue alternativo a la generación condicionada: decisión estructurada con probabilidades calibradas, verificables y sin necesidad de parsear texto, ejecutable en llama.cpp con proyector de visión Q8_0 y cabezas auxiliares publicadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con encoder de visión, derivada de Qwen/Qwen4-35B-A3B, más cabeza conjunta de esquema (joint schema head) |
| Parametros totales | 35.896.231.808 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta no uniforme (GSQ-RCO): IQ3_S (3,50 bpw), IQ3_XXS (3,25 bpw), Q2_K_XL (3,00 bpw), IQ2_S (2,75 bpw); tablas n-gram en Q8_0 (21,76 GB) o IQ4_NL (11,52 GB); proyector de visión en Q8_0 (0,61 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Cloudflare/clef-2) |
| Formato de pesos | GGUF para llama.cpp; cabezas auxiliares en safetensors (joint_head.safetensors, 0,22 GB) y loader Python (joint_schema_model.py) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen4-35B-A3B en BF16, incluyendo su encoder de visión. Sobre él se añade una cabeza conjunta tipo transformer que lee los estados ocultos finales del backbone y puntúa simultáneamente las opciones de todas las preguntas del esquema, produciendo un logit por opción permitida (a la que se aplica softmax por pregunta para obtener probabilidades). El modelo incluye además tablas n-gram cuantizadas compartidas que se cargan en llama.cpp mediante el parámetro `--ple` y un tokenizador nativo Qwen4 con procesadores para imagen y vídeo. Los pesos utilizable son un commit concreto del modelo base (`0fe0dd3481`).

La cuantización GSQ-RCO distribuye la precisión de forma no uniforme por tensor, con asignaciones documentadas en `tensor-allocation/`, y cifras de fidelidad frente al BF16 medidas en H200 con llama.cpp (commit `59b7165`, `-ngl 99`) sobre WikiText-2, chat, texto retenido y un benchmark de decisión de 81 preguntas. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineamiento (RLHF/DPO) en la información proporcionada.

## Capacidades

- Decisión estructurada multimodal: acepta estados en texto, JSON, imágenes y vídeo, más un esquema de preguntas tipadas (por ejemplo, `choice` y `noul`), y devuelve probabilidades por opción en una única pasada forward.
- Salida sin generación libre: un logit por opción permitida, con softmax por pregunta para obtener probabilidades calibradas; no requiere parseo de texto.
- Conjunto de preguntas evaluado de forma conjunta: la cabeza de esquema puntúa todas las preguntas simultáneamente, lo que favorece la coherencia entre respuestas.
- Procesamiento de imagen y vídeo mediante el procesador Qwen4 y el proyector de visión (`mmproj-clef-2-Q8_0.gguf`, 0,61 GB).
- Interpretación de facturas y documentos estructurados (el ejemplo de la model card evalúa estado y umbral de importe sobre un JSON de factura).
- Compatibilidad con llama.cpp y con los endpoints del Hub (etiqueta `endpoints_compatible`); la integración con SGLang está anunciada como próxima.
- Interfaces Python (`joint_schema_model.py`: `encode_record`, `collate_records`, `load_release_model`, `systemone`) y Jev/SystemOne con el mismo contrato que Clef.
- No se ofrece generación de texto libre, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Clasificación de documentos financieros: se pasa el JSON o la imagen de una factura como estado y un esquema con preguntas `choice` (estado: pagada, vencida, borrador) y `noul` (importe superior a un umbral); la salida son probabilidades directamente consumibles por un sistema de contabilidad.
- Enrutado de tickets de soporte: un esquema con preguntas de categoría, prioridad y urgencia permite obtener etiquetas junto a su confianza en una sola pasada, sin parsear texto generado, para derivar el ticket a la cola correcta.
- Triaje visual en control de calidad industrial: alimentando imágenes con un esquema binario de defectos, el modelo devuelve probabilidades por defecto y permite fijar umbrales de aceptación por línea de producción.
- Revisión de contratos y cumplimiento: preguntas tipadas del tipo "¿existe cláusula de indemnización?" con opciones fijas producen señal cuantificada que puede registrarse en auditoría, con la ventaja de no depender de formato de salida.
- Moderación de contenido: definición de categorías permitidas y evaluación conjunta de varias dimensiones (toxicidad, spam, violencia) con probabilidades por categoría en un único forward.
- Inspección de vídeo: con el preprocesador de vídeo de Qwen4, detección de eventos definidos por esquema en fragmentos de vídeo (presencia de personas, vehículos, acciones) para alertas con umbral.
- Despliegue en equipos con memoria limitada: las variantes IQ2_S e IQ3_XXS (13,4-15,5 GB de backbone) permiten ejecutar el modelo en GPUs de 24 GB reduciendo el proyector de visión y las tablas n-gram, sacrificando fidelidad (ver benchmarks).

## Benchmarks y rendimiento

Fidelidad frente a BF16 medida en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y `ngram/clef-2-ngram-Q8_0.gguf`, sobre WikiText-2, chat, texto retenido y un benchmark de decisión de 81 preguntas:

| Cuantización | Tamaño | bpw | Mean KL | Decision KL | Decision top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,154643 | 0,027059 | 91,36% | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,186956 | 0,010442 | 95,06% | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,228851 | 0,010457 | 93,83% | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,277169 | 0,017429 | 91,36% | 6/7 |

El tamaño indicado es el del backbone GGUF; debe acompañarse de `ngram/clef-2-ngram-Q8_0.gguf` (21,76 GB) o `ngram/clef-2-ngram-IQ4_NL.gguf` (11,52 GB). Todas las variantes están por debajo de 4,5 bpw y están orientadas a entornos con limitaciones de memoria. Los desglosados completos están en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM estimada para el backbone: 13,4-16,6 GB según cuantización; sumar 11,52 GB (IQ4_NL) o 21,76 GB (Q8_0) de tablas n-gram, 0,61 GB de proyector de visión y 0,22 GB de la cabeza conjunta. El total con tablas Q8_0 está en torno a 26-39 GB, por lo que la configuración completa no cabe en una GPU de 24 GB.
- En consumer GPU de 24 GB (RTX 3090, RTX 4090) la combinación viable es un backbone de 13,4-15,5 GB más tablas n-gram IQ4_NL (11,52 GB) y el proyector; incluso así el margen es escaso y conviene usar `--ple` con offload.
- GPUs de datacenter recomendadas para la configuración completa a full offload (`-ngl 99`): A100 40/80 GB, H100 y H200; el autor midió fidelidad en H200.
- Despliegue: llama.cpp (`llama-cli` con `-m`, `--ple` y `--mmproj`), y biblioteca Python con `load_release_model(path, device="cuda", offload_ngram_to_cpu=True)` que permite descargar las tablas n-gram a CPU. SGLang anunciado como "próximamente"; no ha evaluado vLLM ni Ollama con esta cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (decisión) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| clef-2-GSQ-RCO-GGUF (esta) | Cuantización GGUF del modelo de decisión clef-2 | 35.896.231.808 totales | no disponible | Decision top-1 91,36-95,06% (según cuantización) | Apache-2.0 | GGUF en Hub, llama.cpp |
| Cloudflare/clef-2 (BF16) | Modelo de decisión multimodal de referencia | 35.896.231.808 | no disponible | Referencia BF16 frente a la que se mide esta cuantización | Apache-2.0 | Safetensors en Hub, Python |
| Qwen/Qwen4-35B-A3B | Modelo base generativo MoE multimodal | 35B totales/A3B activos | no disponible | no disponible | no disponible | Safetensors en Hub |

No hay datos de benchmarks de detección de documentos comparables (MMLU, HumanEval, GSM8K) ni de otros modelos de decisión alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión, no conversacional: no genera texto libre ni reserva de herramientas; cualquier uso requiere definir un esquema de preguntas con opciones permitidas.
- Las cuatro cuantizaciones publicadas están por debajo de 4,5 bpw, con pérdida creciente de fidelidad: Mean KL de 0,277169 en IQ2_S frente a 0,154643 en IQ3_S. Las tasas de aprobación del benchmark de decisión son 6/7 en todas las variantes, no 7/7.
- Al tratarse de una cuantización, el modelo hereda los sesgos y limitaciones del modelo base Cloudflare/clef-2; no se han publicado evaluaciones de sesgo en la información disponible.
- La evaluación de decisiones tiene un sesgo de tamaño (81 preguntas) y no se han publicado resultados en benchmarks estándar de generación; la calibración de probabilidades fuera de ese conjunto no está verificada.
- El tamaño total del repositorio es de 94,1 GB, pero el uso en llama.cpp exige descargar ficheros adicionales por separado (tablas n-gram, proyector, cabeza conjunta y loader Python); omitir las tablas n-gram degrada la salida.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero los derechos sobre el modelo base y su tokenizador proceden de Cloudflare y Qwen; no se han detallado condiciones adicionales en la información disponible.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- SGLang aún no está disponible (anunciado como "coming soon") y la integración vía llama-server no la describe el autor; la compatibilidad con Ollama no ha sido probada según los enlaces proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Clef: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantización (logos y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros del repositorio: BENCHMARKS.md, accuracy-by-size.csv, accuracy-mean-kl-dark.png, accuracy-top1-dark.png, tensor-allocation/, joint_head.safetensors, joint_schema_model.py
