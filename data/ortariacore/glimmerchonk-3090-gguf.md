# OrtariaCore/GlimmerChonk-3090-GGUF

## Resumen

GlimmerChonk-3090-GGUF es un paquete de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B (meta-models), publicado por OrtariaCore para ejecutar el modelo completo en una única GPU RTX 3090. El repositorio no contiene pesos cuantizados propios: los dos ficheros GGUF son copias sin modificar de unsloth/Muse-Glimmer-1.5-30B-GGUF, alojadas aquí para garantizar la disponibilidad de los artefactos usados en las pruebas. El valor añadido del proyecto reside en el motor de inferencia (GlimmerChonk), alojado en GitHub, que aplica decodificación especulativa con un drafter DFlash2 y kernels CUDA optimizados para ampliar el rendimiento en una GPU consumer de 24 GB.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,85 mil millones) y se distribuye en dos ficheros: el modelo principal en cuantización UD-Q4_K_XL (15,69 GB) y un drafter DFlash2 en Q4_K_M (1,88 GB). La licencia es Apache 2.0, heredada del modelo original, con la política de uso adicional de Meta. El proyecto es relevante ahora porque demuestra que un modelo de ~28B puede servirse en una RTX 3090 con ventanas de contexto de hasta 128K (y 1M en modo experimental) manteniendo velocidades de generación superiores a 100 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; el repositorio solo documenta el formato GGUF) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K documentado en benchmarks; 1M en modo experimental |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo principal), Q4_K_M (drafter DFlash2); KV cache Q4_1 en capas globales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso de Meta) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sus datos de entrenamiento; la model card se centra exclusivamente en el motor de inferencia y en las mediciones de rendimiento. Lo que sí se detalla es el esquema de despliegue: el modelo principal se ejecuta en cuantización UD-Q4_K_XL y se acompaña de un drafter DFlash2 en Q4_K_M para decodificación especulativa, técnica que propone varios tokens por paso y los verifica con el modelo grande para reducir el coste por token generado.

La innovación técnica destacable está en el motor GlimmerChonk: usa una KV cache cuantizada a Q4_1 en las capas globales, atención INT8 aproximada y un micro-batch (`-ub`) de 2048 frente a los 512 de la configuración base de llama.cpp. Estas decisiones explican buena parte de las ganancias de prefill y generación, aunque el propio autor advierte que la comparación no es totalmente homogénea porque ambos lados usan ajustes distintos. No se especifica si el modelo base recibió RLHF, DPO u otro tipo de alineamiento.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Ventanas de contexto largas: 32K y 128K medidas en benchmarks; 1M en modo experimental con kernels específicos.
- Procesamiento de código, prosa, JSON y matemáticas, según los conjuntos de prueba descritos (12 textos que cubren esas categorías).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en una única RTX 3090: el paquete permite cargar el modelo principal (15,69 GB) y el drafter (1,88 GB) en 24 GB de VRAM, con KV cache cuantizada, para atender conversaciones multi-turno con contexto de hasta 128K sin infraestructura de datacenter.
- Análisis de documentos largos: con ventana de 128K y velocidades de prefill de hasta 1.982 tok/s, el modelo puede ingerir contratos, informes o expedientes extensos en una sola pasada y responder preguntas sobre ellos.
- Generación de código asistida en local: los benchmarks cubren textos de código y el motor acelera la generación a más de 100 tok/s, lo que hace viable un asistente de programación en estación de trabajo con una sola GPU.
- Extracción y transformación de JSON: aunque la ganancia del motor en JSON es menor (-1 % a 512, +8 % a 8K, +12 % a 32K), el modelo sigue siendo apto para pipelines de extracción estructurada en entornos con recursos limitados.
- Prototipado e investigación de decodificación especulativa: el repositorio y su motor sirven como banco de pruebas reproducible para medir el impacto de drafter DFlash2, KV cache cuantizada y micro-batch amplio sobre llama.cpp.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en una GPU local con licencia Apache 2.0, encaja en escenarios donde no se permite enviar datos a APIs externas.
- Evaluación de modelos de ~28B antes de escalar a infraestructura mayor: permite caracterizar calidad y latencia reales en hardware consumer antes de comprometer clústeres.

## Benchmarks y rendimiento

Los datos publicados comparan llama.cpp baseline (commit `79513e8`, KV cache F16, `-ub 512`) frente a GlimmerChonk (KV cache Q4_1 en capas globales, `-ub 2048`), ambos con DFlash2 y los mismos ficheros GGUF, en una RTX 3090 bajo Linux. Muestreo de Meta: temperature 1, top_p 0.95, top_k 64.

| Generacion (tok/s) | llama.cpp baseline | GlimmerChonk | Ganancia mediana |
|---|---:|---:|---:|
| 512 | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 muestras) | 108,7 | 124,4 | +14 % |

| Prefill (tok/s) | llama.cpp baseline | GlimmerChonk | Ganancia |
|---|---:|---:|---:|
| 512 | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

Hasta 32K se usaron 12 textos (código, prosa, JSON, matemáticas), 2 muestras cada uno y 384 tokens generados; GlimmerChonk fue más rápido en 68 de 72 ejecuciones. En 128K las cifras son medias de 2 muestras. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo principal UD-Q4_K_XL ocupa 15,69 GB y el drafter 1,88 GB, unos 17,6 GB en pesos; con KV cache cuantizada Q4_1 y contexto de 128K el conjunto cabe en los 24 GB de una RTX 3090.
- GPU recomendadas: RTX 3090 (configuración validada por el autor). Otras GPU, Windows, visión y peticiones paralelas no han sido probadas.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB; no hay datos para otras consumer.
- Opciones de despliegue: llama.cpp con el motor GlimmerChonk (instrucciones en el GitHub del proyecto); el formato GGUF es compatible con el ecosistema llama.cpp, aunque el autor solo ha validado su configuración específica.
- Latencia y throughput: generación de 107,9 a 124,4 tok/s según contexto y prefill de 1.982 a 2.408 tok/s en la configuración GlimmerChonk sobre RTX 3090.
- Ajustes relevantes: para usar los kernels antiguos por encima de 262.144 tokens, definir `GGML_CUDA_G256_MAX_KV=262144` y `GGML_CUDA_FATTN_INT8_MAX_KV=262144`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GlimmerChonk-3090 (Muse-Glimmer-1.5-30B GGUF) | ~27,85B | 128K (1M experimental) | Apache 2.0 | GGUF en este repo + motor en GitHub | Copias sin modificar de unsloth; rendimiento medido en RTX 3090 |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF en Hugging Face | Origen de los ficheros; sin el motor GlimmerChonk |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B | no disponible | Apache 2.0 + política de uso de Meta | Pesos originales en Hugging Face | Modelo base sin cuantizar |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El contexto de 1M es experimental: en una prueba el recall bajó a 14/16 frente a 15/16 con ajustes anteriores, y en otra se perdió 1 código de 6 con `--spec-draft-n-max 7` (ninguno con 15). La causa no se conoce.
- El motor no es lossless: la KV cache está cuantizada y la atención INT8 es aproximada. A 128K, la divergencia KL frente a atención exacta pasó de 0,0715 a 0,0553 en un documento; todos los códigos se recuperaron en ambos lados.
- La ganancia en JSON es escasa: -1 % a 512, +8 % a 8K y +12 % a 32K.
- Solo probado en una RTX 3090 bajo Linux; otras GPU, Windows, visión y peticiones paralelas no están testeadas.
- La comparación de rendimiento no usa ajustes idénticos en ambos lados (KV cache F16 vs Q4_1, `-ub 512` vs `-ub 2048`), por lo que parte de la ganancia de prefill procede del micro-batch mayor.
- Los ficheros GGUF no han sido cuantizados por el autor: son copias de unsloth, por lo que la calidad de cuantización es la del proyecto original.
- Licencia Apache 2.0 con política de uso adicional de Meta; conviene revisar esa política antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/GlimmerChonk-3090-GGUF
- Motor GlimmerChonk (GitHub): https://github.com/OrtariaCore/GlimmerChonk-3090
- Instrucciones de compilación y arranque: https://github.com/OrtariaCore/GlimmerChonk-3090#quick-start
- Cuantizaciones originales (unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Proyecto Strata: https://github.com/Niko1221/Strata
