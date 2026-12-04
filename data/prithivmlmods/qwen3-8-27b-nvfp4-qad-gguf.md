# prithivMLmods/Qwen3.8-27B-NVFP4-QAD-GGUF

## Resumen

Qwen3.8-27B-NVFP4-QAD-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Qwen3.8-27B de Alibaba, publicada por el usuario prithivMLmods. La cuantizacion se ha realizado con NVIDIA Model Optimizer (v0.48.0) mediante Quantization-Aware Distillation (QAD) sobre 1.260 millones de tokens del dataset Nemotron-Cascade-2-SFT-Data, partiendo del checkpoint oficial nvidia/Qwen3.8-27B-NVFP4-QAD. El objetivo es reducir la huella de disco y de memoria GPU en aproximadamente 2,8 veces manteniendo una precision practicamente identica al baseline BF16.

El modelo conserva la arquitectura multimodal del Qwen3.8-27B original (clase `Qwen3_5ForConditionalGeneration`), con encoder de vision y soporte de entradas de texto, imagen y video, sobre una ventana de contexto de 262.144 tokens. Esta orientado a inferencia local y despliegue en GPUs NVIDIA Blackwell (sm120, GB202, B200, B300), donde los Tensor Cores FP4 aceleran por hardware la aritmetica NVFP4. Incluye cabeceras de Multi-Token Prediction (MTP) integradas en los pesos, lo que permite decodificacion especulativa sin un modelo draft separado.

Su relevancia actual es doble: por un lado demuestra que la cuantizacion NVFP4 con QAD puede llevar un modelo de 27.000 millones de parametros a un unico fichero de 19,1 GB con perdida de calidad marginal; por otro, el empaquetado MTP en GGUF acerca la decodificacion especulativa a llama.cpp y `llama-server` en hardware de consumo y estaciones de trabajo Blackwell. La licencia es la NVIDIA Open Model Agreement, que permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`) con encoder de vision y cabeceras MTP |
| Parametros totales | 27.320.698.658 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (entrenamiento/inferencia soportada); prueba realizada a 16.384 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de operadores lineales en bloques transformer); proyector multimodal en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Open Model Agreement (etiquetada como `other`, `nvidia-open-model-license`) |
| Formato de pesos | GGUF (fichero principal NVFP4 de 19,1 GB + mmproj BF16 de 931 MB); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 20,0 GB |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 27 de noviembre de 2026 (actualizado el 4 de diciembre de 2026) |
| Descargas / likes | 885 / 2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con encoder de vision que acepta texto, imagenes y video. La version NVFP4-QAD no reentrena el modelo desde cero: aplica Quantization-Aware Distillation sobre el checkpoint BF16, cuantizando pesos y activaciones de los operadores lineales dentro de los bloques transformer mientras actualiza los pesos subyacentes contra las probabilidades token a token del profesor BF16. El proceso consume 1.260 millones de tokens de Nemotron-Cascade-2-SFT-Data y se ejecuta con NVIDIA Model Optimizer v0.48.0.

La innovacion principal es el empaquetado MTP en GGUF. En lugar de requerir un modelo draft separado, el fichero incluye cabeceras adicionales que predicen varios tokens futuros en una sola pasada, habilitando decodificacion especulativa nativa en llama.cpp (`--spec-type draft-mtp`). Combinado con Flash Attention y offload completo a GPU, esto permite velocidades de generacion superiores a 130 tokens/s en una RTX PRO 6000 Blackwell. El formato NVFP4 esta disenado para los Tensor Cores FP4 de las arquitecturas Blackwell (sm120, GB202, B200, B300).

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento explicito (modo thinking, activable con `--reasoning on`).
- Razonamiento matematico y resolucion de problemas (los test shots incluyen problemas de cinematica, caudal, combinatoria y edades).
- Generacion de codigo, incluyendo estructuras de datos (insercion en lista enlazada simple en C).
- Comprension de imagenes mediante el proyector multimodal BF16 (image understanding, vision encoder).
- Procesamiento de video como entrada multimodal (segun la model card, soporta texto, imagen y video).
- Decodificacion especulativa mediante cabeceras MTP integradas, sin draft model externo.
- Compatible con `llama.cpp`, `llama-cli`, `llama-server`, vLLM (`--quantization modelopt`) y SGLang.
- Soporte de contexto largo: hasta 262.144 tokens.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Asistencia tecnica y atencion al cliente con contexto largo: la ventana de 262.144 tokens permite mantener historiales de conversacion extensos o adjuntar documentacion completa sin truncar; el modo thinking ayuda en consultas que requieren razonamiento sobre varias fuentes.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text y al proyector BF16, se pueden procesar capturas, diagramas o formularios escaneados junto con texto de acompanamiento en una misma peticion.
- Generacion de codigo en local: el modelo resuelve tareas de programacion (listas enlazadas, algoritmos) y puede integrarse en `llama-server` como backend compatible con la API de OpenAI para asistentes de IDE en estaciones de trabajo Blackwell.
- Razonamiento matematico y cientifico: los benchmarks GPQA Diamond (87,94) y SciCode (48,82) indican un rendimiento solido en preguntas de posgrado y generacion de codigo cientifico, adecuado para tutoria tecnica o validacion de calculos.
- Inferencia local en hardware de consumo Blackwell: con 19,1 GB de pesos NVFP4 y un pico de 17,79 GiB de VRAM en la prueba, cabe en GPUs RTX 50-series de gama alta y en RTX PRO 6000, permitiendo despliegues on-premise sin depender de la nube.
- Procesamiento de video para resumenes o QA: la entrada multimodal de video permite extraer descripciones, transcripciones o respuestas sobre clips en pipelines de analisis de contenido.
- Aceleracion de servidores de inferencia: las cabeceras MTP y `--spec-type draft-mtp` reducen la latencia de generacion en `llama-server`, util para aplicaciones interactivas con requisitos de tiempo real (132 tokens/s medidos en RTX PRO 6000).

## Benchmarks y rendimiento

Resultados publicados en la model card comparando NVFP4-QAD frente al baseline BF16:

| Benchmark | NVFP4-QAD | BF16 baseline |
|---|---|---|
| GPQA Diamond | 87,94 | 88,19 |
| IFBench | 79,04 | 79,25 |
| MMMU Pro | 75,61 | 75,78 |
| SciCode | 48,82 | 48,34 |
| Terminal-Bench 2.1 | 76,69 | 77,25 |
| AA-LCR | 79,13 | 78,63 |

Metricas de inferencia medidas en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), `llama-cli`, Flash Attention activado, contexto de 16.384 tokens, MTP con `draft_n_max=2`:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 177,89 tokens/s |
| Velocidad media de generacion | 132,12 tokens/s |
| Tiempo total de ejecucion | 41,6 s |
| VRAM pico | 17,79 GiB |
| Utilizacion GPU pico | 97% |
| Capas offloaded | 99 (`-ngl 99`) |
| KV cache (K) | bf16 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GiB con el fichero NVFP4 de 19,1 GB y contexto moderado; el pico medido fue de 17,79 GiB a 16.384 tokens con KV cache bf16.
- GPUs recomendadas: NVIDIA Blackwell con soporte nativo FP4, es decir, RTX PRO 6000 Blackwell, RTX 50-series (GB202), B200 y B300. En arquitecturas anteriores (Hopper, Ada, Ampere) no hay aceleracion FP4 por hardware y el rendimiento sera sensiblemente inferior.
- Cabe en GPU de consumo: si, en RTX 50-series con al menos 24 GB de VRAM para contexto corto; para contexto largo cercano a 262.144 tokens se requiere mas memoria o cuantizacion del KV cache.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), vLLM con `--quantization modelopt`, SGLang, y libreria `transformers` con el modelo base.
- Latencia y throughput: 132,12 tokens/s de generacion y 177,89 tokens/s de procesamiento de prompt en RTX PRO 6000 Blackwell con MTP activado. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-QAD-GGUF (este) | 27,3 B | 262.144 | GGUF NVFP4 + mmproj BF16, MTP integrado | NVIDIA Open Model Agreement | Optimizado para Blackwell; 19,1 GB en disco |
| Qwen/Qwen3.8-27B (base BF16) | 27,3 B | 262.144 | Safetensors BF16 | segun Qwen | Referencia de calidad; mayor huella de memoria (aprox. 2,8x) |
| nvidia/Qwen3.8-27B-NVFP4-QAD (oficial) | 27,3 B | 262.144 | Safetensors NVFP4 | NVIDIA Open Model Agreement | Checkpoint de origen sin empaquetado GGUF ni MTP en GGUF |

No se dispone de datos de benchmarks de terceros para establecer una comparacion adicional con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el campo `language` declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Hardware: el formato NVFP4 depende de Tensor Cores FP4 de Blackwell; en GPUs no Blackwell la ventaja de rendimiento desaparece y puede haber incompatibilidades con `llama.cpp` segun la version.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; los benchmarks publicados no miden tasas de alucinacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Contexto: aunque se declaran 262.144 tokens, la prueba de rendimiento se realizo a 16.384 tokens; el comportamiento a contextos muy largos no esta validado en la model card.
- Licencia: NVIDIA Open Model Agreement permite uso comercial, pero impone condiciones (atribucion, restricciones de uso aceptable) que deben revisarse antes de produccion; el campo de Hugging Face figura como `other`.
- Cuantizacion: aunque la perdida de calidad es marginal en los benchmarks reportados, las tareas fuera de ese conjunto pueden degradarse de forma no medida.
- Dependencia de MTP: la aceleracion por decodificacion especulativa requiere compilaciones de `llama.cpp` que soporten `--spec-type draft-mtp`; en otras versiones el modelo funciona sin esa ventaja.
- Modelo derivado: al ser una cuantizacion de terceros, la trazabilidad y el soporte dependen del autor del repositorio (prithivMLmods), no de Alibaba ni de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-NVFP4-QAD-GGUF
- Fichero GGUF principal: https://huggingface.co/prithivMLmods/Qwen3.8-27B-NVFP4-QAD-GGUF/blob/main/Qwen3.8-27B-NVFP4-QAD.gguf
- Proyector multimodal BF16: https://huggingface.co/prithivMLmods/Qwen3.8-27B-NVFP4-QAD-GGUF/blob/main/Qwen3.8-27B-NVFP4-QAD.mmproj-bf16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4-QAD oficial: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Licencia NVIDIA Open Model Agreement: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD/blob/main/LICENSE
- Dataset de destilacion: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Log de la prueba de rendimiento (HF Bucket): https://huggingface.co/buckets/prithivMLmods/qwen3-8-27b-nvfp4-qad-11-28-2026/tree/session_20261128_110618_IST
