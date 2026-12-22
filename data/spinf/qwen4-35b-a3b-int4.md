# Spinf/qwen4-35b-a3b-int4

## Resumen

Spinf/qwen4-35b-a3b-int4 es una copia cuantizada del modelo Qwen/Qwen4-35B-A3B, preparada por el proyecto spinf para inferencia de decisión: una única lectura de la entrada a partir de la cual se puntúan cientos de preguntas usando las log-probabilidades del modelo. La cuantización es mixta: los 256 expertos enrutados por capa del bloque MoE se almacenan en GPTQ int4 (grupo 64, simétrico, sin act-order), todas las proyecciones densas (gated delta-net, atención dispersa y experto compartido) se mantienen en int8 (grupo 128) y la tabla de embeddings n-grama (PLE) de 160M filas se guarda en fp8 e4m3 con una única escala global. El resultado ocupa unos 45 GB en disco (24 GB de transformer más 20,5 GB de tabla) frente a los 111 GB del original en bf16, de modo que el transformer cabe en una única GPU de 24 GB y la tabla reside en RAM del host.

El modelo conserva la arquitectura híbrida del original (atención dispersa combinada con gated delta-net y un bloque MoE con 256 expertos enrutados), el tokenizador, la plantilla de chat y la cabeza MTP sin cambios, y mantiene la torre de visión en bf16 para procesar imagen y vídeo. Su relevancia radica en que ofrece una degradación mínima frente al original en FP8 (media de 79,99 frente a 80,28 en once benchmarks de decisión) mientras reduce el requisito de memoria a una fracción, lo que permite servir el modelo en GPUs de consumo como la RTX 4090.

La ficha se basa en la información publicada en la model card del repositorio; los datos no presentes en ella se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloques MoE (256 expertos enrutados por capa), atención dispersa, gated delta-net y experto compartido; torre de visión en bf16; cabeza MTP |
| Parámetros totales | No disponible (el recuento de parámetros del repo figura como no verificado; el original bf16 ocupa 111 GB en disco) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card (el ejemplo de despliegue con vLLM usa `--max-model-len 12288`) |
| Tipos de cuantización | Mixta: GPTQ int4 (grupo 64, simétrico, sin act-order) en expertos enrutados; int8 (grupo 128) en proyecciones densas; fp8 e4m3 con escala global en la tabla n-grama (PLE); bf16 en torre de visión y cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint GPTQ compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención dispersa con capas gated delta-net y un bloque MoE de 256 expertos enrutados por capa más un experto compartido. La cuantización de esta copia respeta esa estructura: solo los expertos enrutados se comprimen a int4, mientras que el camino denso (atención, gated delta-net y experto compartido) permanece en int8, y la tabla de embeddings n-grama (PLE) de 160M filas se almacena en fp8 e4m3 con una única escala global. La torre de visión y los pesos de la cabeza MTP se conservan en bf16.

El proceso de cuantización se realizó con GPTQModel 7.15.0 (transformers 5.27.1, torch 2.16.0) sobre una H100, con semilla 20261221 y una duración de 6 horas, a partir de la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8` del modelo original. Se usaron 512 muestras de calibración (518k tokens), de las cuales 136 eran prompts de decisión con formato de chat, el tipo de entrada para el que se sirve el modelo. Se aplicó GPTQ estándar sin trucos de compensación de error, con retroceso a round-to-nearest solo para los expertos que vieron menos de 256 tokens enrutados (el 1,4 % de las matrices). La pérdida de reconstrucción mediana de GPTQ fue de 4,7e-5 por matriz de experto y de 2,6e-7 en atención. No es un fine-tune: tokenizador, plantilla de chat y cabeza MTP son los del original.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen4.
- Procesamiento de imagen y vídeo mediante torre de visión en bf16 (pipeline `image-text-to-text`).
- Puntuación de decisiones mediante log-probabilidades exactas: una lectura de la entrada permite evaluar cientos de preguntas, que es el caso de uso principal declarado.
- Razonamiento y evaluación en dominios como juicio de respuestas (judgebench), sentido común (winogrande), tablas (tabfact), contratos (contractnli) y preguntas veraces (truthfulqa).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de respuestas en pipelines de decisión: el modelo puntúa cientos de preguntas a partir de una única lectura de la entrada usando log-probabilidades exactas, lo que lo hace adecuado para sistemas de selección y ranking de candidatos sin generar texto completo.
- Clasificación y verificación de afirmaciones: con benchmarks como truthfulqa (81,79) y tabfact (84,58), puede emplearse para comprobar la veracidad de afirmaciones o la consistencia de datos tabulares en flujos de control de calidad.
- Revisión de contratos y documentos legales: su rendimiento en contractnli (81,30) permite usarlo para tareas de implicación y extracción de cláusulas en procesos de revisión documental.
- Atención al cliente con entrada multimodal: al aceptar imagen y texto y mantener la plantilla de chat original, puede gestionar conversaciones en las que el usuario adjunta capturas o documentos escaneados.
- Despliegue en hardware de consumo: al caber el transformer en una GPU de 24 GB (RTX 4090) con la tabla en RAM del host, es viable para prototipos, demos y entornos de desarrollo con presupuesto limitado.
- Servicio de inferencia de alto rendimiento con vLLM: el ejemplo de la model card muestra un despliegue con `--max-model-len 12288`, `--max-num-seqs 16` y `--gpu-memory-utilization 0.98`, con un throughput de unos 21-23k tokens de prompt por segundo en una RTX 4090 con prefix caching.
- Evaluación de calidad de sistemas RAG: su puntuación en ragtruth (76,07) lo hace utilizable para medir la fidelidad de respuestas generadas frente a fuentes recuperadas.

## Benchmarks y rendimiento

La model card publica resultados en once benchmarks de decisión (20k ítems de test, prompts sin etiquetas de spinf, log-probabilidades exactas mediante vLLM con el frame de chat de Qwen4):

| Benchmark | Esta copia (int4/int8/fp8) |
|---|---|
| judgebench | 77,71 |
| circa | 77,60 |
| winogrande | 83,35 |
| fpb | 73,40 |
| bbh | 67,23 |
| jevbench | 80,18 |
| tabfact | 84,58 |
| contractnli | 81,30 |
| belebele | 96,67 |
| truthfulqa | 81,79 |
| ragtruth | 76,07 |
| Media | 79,99 |

Comparación agregada: 79,99 de media frente a 80,28 del original bf16/FP8 servido en H100 y 77,04 de una copia GPTQ pública todo-int4. Con la tabla n-grama en bf16 la media sería 79,89, dentro del ruido entre ejecuciones. La copia queda a menos de un punto del FP8 en nueve conjuntos y por delante en cinco; las dos pérdidas atribuibles a los expertos int4 son fpb (-2,6) y ragtruth (-2,3). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Disco: unos 45 GB en total (24 GB de transformer más 20,5 GB de tabla n-grama).
- VRAM: el transformer cabe en una GPU de 24 GB; la tabla PLE reside en RAM del host (20,5 GB fijados en memoria).
- GPU recomendadas: RTX 4090 (24 GB) para el transformer; H100 para la cuantización y como referencia del original en FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 y tarjetas con al menos 24 GB de VRAM, siempre que el host disponga de RAM suficiente para la tabla.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o build con soporte para Qwen4) con `--max-model-len 12288 --max-num-seqs 16 --max-num-batched-tokens 1024 --gpu-memory-utilization 0.98`. El soporte de spinf-serve para esta arquitectura está en curso; hasta entonces el repo es un checkpoint GPTQ estándar para otros motores.
- Throughput: unos 21-23k tokens de prompt por segundo en una RTX 4090 con prefix caching en prompts de decisión. Latencia de generación no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Media en benchmarks de decisión | Licencia |
|---|---|---|---|---|
| Spinf/qwen4-35b-a3b-int4 | Expertos int4, denso int8, tabla fp8 | ~45 GB | 79,99 | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (bf16/FP8) | bf16 / FP8 | 111 GB (bf16) | 80,28 | Apache 2.0 |
| Copia GPTQ pública todo-int4 | Todo int4 | No disponible | 77,04 | No disponible |

La ventaja de esta copia frente al original es la reducción de 111 GB a 45 GB con una pérdida media de 0,29 puntos; frente a la copia pública todo-int4, gana 2,95 puntos de media porque mantiene el camino denso en int8.

## Limitaciones y advertencias

- Los expertos enrutados en int4 penalizan de forma medible dos conjuntos: fpb (-2,6) y ragtruth (-2,3) frente al FP8.
- El 1,4 % de las matrices de experto cayeron a round-to-nearest por falta de tokens de calibración, lo que puede degradar ligeramente esas capas.
- La tabla n-grama en fp8 reside en RAM del host; el despliegue requiere configurar `text_config.ple_embedding_dtype = "float8_e4m3fn"` en vLLM y disponer de unos 20,5 GB de memoria del host.
- El soporte de spinf-serve para esta arquitectura está en curso; hasta que se complete, el despliegue debe hacerse con vLLM u otro motor compatible con GPTQ y Qwen4.
- La cuantización se calibró con 512 muestras (518k tokens), de las que 136 eran prompts de decisión; otros dominios pueden sufrir mayor degradación.
- Idiomas soportados no disponibles en la información proporcionada; el rendimiento multilingüe no está verificado para esta copia.
- Licencia Apache 2.0, que permite uso comercial; "Qwen4" y los nombres de modelo son marcas de sus propietarios y no implican respaldo.
- Riesgo de alucinación, sesgos y limitaciones de contexto: no se han publicado datos específicos para esta copia en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Spinf/qwen4-35b-a3b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto spinf-serve: https://github.com/spinfinc/spinf-serve
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
