# Xylolabs/clef-2-GSQ-RCO-GGUF

## Resumen

Clef-2-GSQ-RCO-GGUF es una cuantización mixta no uniforme publicada por Xylolabs de la backbone y los módulos de decisión de Cloudflare/clef-2, un modelo multimodal de decisión de 35.896.231.808 parámetros (35,9 B) construido sobre Qwen/Qwen4-35B-A3B en BF16. A diferencia de un modelo generativo, Clef-2 recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, un logit por cada opción permitida; la aplicación de un softmax por pregunta produce las probabilidades. No hay generación de texto libre ni parseo de salida.

La relevancia de esta release es de distribución y despliegue: traduce el checkpoint original a GGUF para llama.cpp conservando el cabezal MTP, las tablas de n-gramas cuantizadas compartidas, un proyector de visión en Q8_0 y el cabezal de decisión conjunto de Cloudflare (`joint_head.safetensors`, 0,22 GB). El repositorio ocupa 94,5 GB e incluye varias cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S) pensadas para entornos con memoria limitada, además de un esquema de asignación por tensor (`tensor-allocation/`). El repo acumula 14.266 descargas y la licencia heredada es Apache-2.0.

La publicación tiene fecha de creación del 18 de diciembre de 2026 y última actualización del 31 de diciembre de 2026, con 1 like. No se especifican idiomas soportados en los metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen/Qwen4-35B-A3B en BF16 con codificador de visión) más cabezal de esquema conjunto; MoE en el backbone |
| Parametros totales | 35.896.231.808 (35,9 B) según metadatos del Hub |
| Parametros activos | No disponible (el backbone es MoE, pero no se publica el número de parámetros activos en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta no uniforme (GSQ-RCO): IQ3_S, IQ3_XXS, Q2_K_XL, IQ2_S; proyector de visión en Q8_0; n-gramas en Q8_0 o IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Cloudflare/clef-2) |
| Formato de pesos | GGUF para llama.cpp, más `joint_head.safetensors` (0,22 GB) y `joint_schema_model.py` en la raíz del repositorio |

## Arquitectura y entrenamiento

El modelo base, Cloudflare/clef-2, emplea como backbone Qwen/Qwen4-35B-A3B en BF16, incluyendo su codificador de visión, y le añade un cabezal de esquema conjunto: un cabezal tipo transformer que lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas del esquema. La salida es un logit por opción permitida; la probabilidad se obtiene con un softmax por pregunta. El procesador de Qwen4 se emplea para imágenes y vídeo, y el tokenizador es el nativo de Qwen4 (`tiktoken.model`, `tokenization_qwen4.py`, `encoding_qwen4.py`).

La release de Xylolabs no reentrena el modelo: aplica una cuantización de precisión mixta no uniforme (denominada GSQ-RCO en el repo) con asignación por tensor documentada en `tensor-allocation/`, y añade módulos auxiliares para llama.cpp: cabezal MTP (desactivado por defecto, activable en `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 3`), tablas de n-gramas cuantizadas compartidas que se cargan con `--ple`, proyector de visión en Q8_0 (`mmproj-clef-2-Q8_0.gguf`) y el cabezal de decisión conjunta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión multimodal sobre estados: acepta texto, JSON, imágenes y vídeo como entrada y devuelve probabilidades sobre opciones tipadas definidas en un esquema.
- Evaluación conjunta de múltiples preguntas en un solo forward pass (preguntas de tipo `choice` y de tipo `noul`, según el ejemplo de la model card).
- Puntuación calibrada por pregunta mediante softmax sobre los logits de las opciones permitidas; no genera texto libre ni requiere parseo de salida.
- Inferencia de visión a través del proyector Q8_0 y el procesador de Qwen4 para imágenes y vídeo.
- Decodificación especulativa con el cabezal MTP incluido (opcional, desactivado por defecto) para acelerar la inferencia en `llama-server`.
- Soporte de n-gramas cuantizados compartidos mediante `--ple`, con variantes Q8_0 (21,76 GB) e IQ4_NL (11,52 GB).
- Interfaces Python (`load_release_model`, `encode_record`, `collate_records`, `systemone`) compatibles con las de Clef.
- No se documenta soporte de tool calling, agentes autónomos, modo thinking ni audio en la información disponible.

## Casos de uso

- Enrutamiento estructurado de tickets y solicitudes: el modelo recibe el estado en JSON y un esquema de preguntas cerradas y devuelve la distribución de probabilidad sobre las rutas permitidas, sin necesidad de parsear texto generado.
- Validación de facturas y documentos: el ejemplo de la model card procesa un estado con proveedor, importe, moneda y estado, y responde preguntas como el estado de la factura o si el total supera un umbral, con opciones predefinidas.
- Clasificación de documentos con imagen: al incluir el proyector de visión Q8_0 y el procesador de Qwen4, permite clasificar capturas, formularios escaneados o vídeo con el mismo esquema de decisión.
- Control de calidad en pipelines de datos: uso de la pregunta tipada `noul` para decisiones binarias sobre registros, lo que simplifica la integración en etapas de filtrado o etiquetado.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ3_S (16,613 GB), IQ3_XXS (15,537 GB), Q2_K_XL (14,462 GB) e IQ2_S (13,386 GB) permiten ejecutar un backbone de 35,9 B en GPU de gama alta de consumo o en servidores con memoria restringida.
- Aceleración de servidores de decisión con decodificación especulativa: activando el cabezal MTP en `llama-server` (`--spec-type draft-mtp --spec-draft-n-max 3`), el autor reporta en una H200 respuestas 1,4 y 1,5 veces más rápidas para dos prompts cortos con IQ3_S.
- Sistemas de decisión con umbral de confianza: al devolver probabilidades por opción, es posible rechazar automáticamente casos con baja confianza y escalarlos a revisión humana.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a divergencia KL frente a BF16 y acuerdo top-1 en un benchmark de decisión de 81 preguntas, medidos en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y `ngram/clef-2-ngram-Q8_0.gguf` sobre WikiText-2, chat, texto retenido y dicho benchmark.

| Cuantizacion | Tamano GGUF | En tarjeta | Mean KL | Decision KL | Decision top-1 |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 15,70 GB | 0,154643 | 0,027059 | 91,36% |
| GSQ-RCO IQ3_XXS | 15,537 GB | 14,62 GB | 0,186956 | 0,010442 | 95,06% |
| GSQ-RCO Q2_K_XL | 14,462 GB | 13,55 GB | 0,228851 | 0,010457 | 93,83% |
| GSQ-RCO IQ2_S | 13,386 GB | 12,47 GB | 0,277169 | 0,017429 | 91,36% |

Las cuatro cuantizaciones están por debajo de 4,5 bits por peso y, según el autor, están destinadas a configuraciones con memoria limitada. La métrica "en tarjeta" corresponde al tamaño de los pesos en memoria de GPU, sin contar el contexto. Las tablas con puntuaciones completas y gráficas se encuentran en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio. No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para los pesos del backbone: 15,70 GB (IQ3_S), 14,62 GB (IQ3_XXS), 13,55 GB (Q2_K_XL) y 12,47 GB (IQ2_S), siempre sin contar el contexto.
- Memoria adicional necesaria: n-gramas cuantizados, 21,76 GB en Q8_0 o 11,52 GB en IQ4_NL; proyector de visión en Q8_0; y cabezal de decisión `joint_head.safetensors` de 0,22 GB.
- GPU de referencia: NVIDIA H200, hardware sobre el que el autor midió precisión y la aceleración con MTP (1,4 y 1,5 veces más rápido con IQ3_S en dos prompts cortos).
- GPU recomendadas: H200 o similares con 80 GB para el conjunto completo con contexto amplio; tarjetas de 24 GB (RTX 4090) pueden alojar las cuantizaciones pequeñas del backbone, pero no el conjunto de pesos y n-gramas en su totalidad.
- Opciones de despliegue: `llama-cli` para CLI, `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 3`, `llama-mtmd-cli` con `--mmproj mmproj-clef-2-Q8_0.gguf` para imagen, y la librería `ggml-org/llama.cpp` (commit `59b7165` en las mediciones); también existe una guía de despliegue en el Model Zoo de Xylolabs.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo; solo los factores de aceleración relativos con MTP en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-GSQ-RCO-GGUF (esta release) | 35,9 B | No disponible | Decisión multimodal sobre esquema | Apache-2.0 | GGUF en Hugging Face, llama.cpp |
| Cloudflare/clef-2 (BF16) | 35,9 B (backbone Qwen/Qwen4-35B-A3B) | No disponible | Decisión multimodal sobre esquema | Apache-2.0 | safetensors + cabezal conjunto |
| Cloudflare/clef | No disponible | No disponible | Decisión multimodal sobre esquema | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35 B (MoE, activos no disponibles) | No disponible | Generación multimodal | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para Clef ni para Qwen4-35B-A3B en la información proporcionada, por lo que la comparativa se limita a parámetros, enfoque, licencia y formato.

## Limitaciones y advertencias

- No es un modelo de generación: no produce texto libre ni admite salida sin esquema; las preguntas deben ser tipadas (`choice`, `noul` en el ejemplo) y sus opciones, predefinidas.
- El cabezal MTP está desactivado por defecto; activarlo cambia el rendimiento y debe validarse por caso de uso.
- Las cuantizaciones publicadas están por debajo de 4,5 bits por peso y el autor las destina a entornos con memoria limitada; la divergencia KL frente a BF16 es medible (hasta 0,277 de Mean KL en IQ2_S).
- Las tablas de n-gramas se descargan como archivos adicionales y su tamaño (hasta 21,76 GB en Q8_0) debe tenerse en cuenta al dimensionar el despliegue.
- No se especifican idiomas soportados en los metadatos, por lo que el rendimiento multilingüe no está documentado.
- La longitud de contexto no se publica en la información disponible.
- La ficha no recoge información sobre sesgos ni tasas de alucinación; al tratarse de un clasificador de decisión, el riesgo principal es la asignación incorrecta de probabilidad a opciones, no la invención de texto.
- La licencia Apache-2.0 se hereda de Cloudflare/clef-2; conviene revisar el archivo `LICENSE` del repositorio para confirmar las condiciones aplicables.
- La corrección y velocidad de la release se midieron en un H200 con un commit concreto de llama.cpp; otros entornos pueden diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Modelo previo: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de despliegue (Model Zoo de Xylolabs): https://modelzoo.xylolabs.com/m/clef-2-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de precisión y gráficas: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face
