# SLM-Records/LT-services__Tilia-Bractea-3M

## Resumen

Tilia Bractea-3M es un modelo de lenguaje base de 2,82 millones de parametros (2.821.056, con embeddings atados) entrenado desde cero por LT Services. Se trata del miembro mas pequeno de la familia Tilia y su proposito es explorar el limite de capacidad de modelos con apenas unos pocos millones de parametros, sirviendo como banco de pruebas para investigacion sobre escalado, tokenizacion y regimen de entrenamiento.

Arquitectura decoder-only con el layout de Qwen3 (GQA, QK-norm, RoPE y SwiGLU), 9 capas, anchura de 128 y FFN de 384, con una ventana de contexto de 1.024 tokens. Se entreno con 2,87 mil millones de tokens en precision mixta fp16 (pesos almacenados en fp32), un ratio de tokens por parametro de aproximadamente 1.017, lo que lo situa en la categoria de modelos fuertemente sobrentrenados para su tamano.

Su relevancia es metodologica mas que practica: es un ejemplo reproducible de pipeline completo "from scratch" (tokenizer BPE byte-level de 8.192 tokens, mezcla de datos educativa y web filtrada, optimizador Muon combinado con AdamW y schedule warmup-stable-decay). No es un modelo apto para produccion, ya que carece de instruction tuning y de safety tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo transformer, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 2.821.056 (embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, almacenados en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 9 capas, anchura 128, FFN 384, 4 cabezas de consulta y 2 key-value. Tokenizer BPE byte-level de 8.192 tokens entrenado desde cero. Precision de entrenamiento fp16 en modo mixto.

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder-only con group query attention (GQA), normalizacion de queries y keys (QK-norm), embeddings posicionales rotatorios (RoPE) y activacion SwiGLU en la FFN. Con 9 capas y una anchura de 128, el cuello de botella esta claramente en la profundidad y en la dimension del modelo: el ratio entre FFN (384) y anchura (128) es de 3x, habitual en modelos modernos. Las embeddings estan atadas entre entrada y salida, lo que reduce el numero de parametros efectivos.

El entrenamiento se realizo con 2,87 B de tokens en fp16 de precision mixta. La mezcla de datos comprende ClimbMix (nvidia/Nemotron-ClimbMix), un mix de web en ingles de alta calidad agrupado por cluster, junto con conjuntos educativos filtrados: FineWeb-Edu, DCLM-Edu, FineWeb-HQ, Cosmopedia v2 y similares, ademas de aritmetica sintetica generada localmente. El optimizador combina Muon para las matrices y AdamW para el resto de parametros, con un schedule warmup-stable-decay: el 27% final de los pasos consiste en un decaimiento lineal sobre una particion de datos mantenida aparte (held-out). No se menciona uso de RLHF, DPO ni instruction tuning; es un modelo estrictamente base.

## Capacidades

- Generacion de texto en ingles a partir de un prompt, en modo completado (modelo base sin formatos de conversacion).
- Capacidad aritmetica basica inducida por datos sinteticos locales, reflejada en las tareas ArithMark-2 y ArithMark-3.
- Razonamiento elemental de sentido comun y comprension lectora sencilla (evaluado con HellaSwag, ARC-Easy y PIQA).
- Sin soporte de tool calling ni function calling: no hay evidencia de entrenamiento especifico para ello.
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Monolingue en ingles; no se declaran capacidades multilingues.
- Sin capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre escalado y sobrentrenamiento: permite estudiar la relacion entre tokens por parametro y calidad de completado con un coste computacional minimo, comparando el regimen de 2,87 B tokens sobre 2,82 M de parametros frente a modelos del mismo orden.
- Banco de pruebas de tokenizacion: el tokenizer BPE byte-level de 8.192 vocabulario entrenado desde cero permite evaluar el impacto del vocabulario en tareas cortas como ArithMark, sin coste de infraestructura relevante.
- Validacion de pipelines de entrenamiento from scratch: sirve para depurar la combinacion Muon + AdamW con warmup-stable-decay y la mezcla ClimbMix/FineWeb-Edu a escala tiny antes de lanzar runs mayores.
- Docencia y formacion tecnica: es un ejemplo reproducible de extremo a extremo (tokenizer, dataset, entrenamiento, evaluacion con lm-evaluation-harness 0.4.12) que cabe en una sola GPU de consumo.
- Evaluacion de tecnicas de cuantizacion y compresion: con 2,82 M de parametros y contexto de 1.024 tokens, permite medir degradacion de precision en tareas de completado sin esperas ni infraestructura de cluster.
- Generacion de texto de baja latencia en entornos embebidos o CPU: por su tamano cabe en dispositivos muy restringidos, siendo adecuado para prototipos de completado de frases cortas donde no se exija correccion factual.
- Estudio de sesgos y alucinacion en modelos pequenos: util como caso base para cuantificar hasta que punto un modelo de este tamano produce texto fluido pero incorrecto a partir de un prompt en ingles.

## Benchmarks y rendimiento

Resultados zero-shot reportados por el autor con lm-evaluation-harness 0.4.12, metrica `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 26,60 |
| ARC-Easy | 31,36 |
| ARC-Challenge | 22,18 |
| PIQA | 54,62 |
| ArithMark-3 | 30,70 |
| ArithMark-2 | 29,16 |

Nota: no se aportan en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ni comparativas con otros modelos. Los resultados de ArithMark se obtuvieron con los scripts oficiales de ArithMark-3.0 y ArithMark-2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; 2.821.056 parametros en fp32 equivalen a unos 11,3 MB de pesos, por debajo de 15 MB con activaciones y buffers de KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU, incluida consumer; el modelo es del orden de megabytes, no de gigabytes, por lo que incluso una CPU prejudicial lo ejecuta.
- Cabe en consumer GPU: si, en cualquier GPU de consumo actual y practicamente en cualquier portatil, asi como en CPU y dispositivos embebidos.
- Opciones de despliegue: transformers (ruta oficial mostrada en la model card), text-generation-inference y endpoints compatibles (segun los tags del repo). No se confirma soporte de llama.cpp u Ollama en los metadatos del modelo, aunque la arquitectura Qwen3 seria plausiblemente convertible.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

Nota: el tamano del repositorio en el Hub figura como 0.0 GB, coherente con el peso real de los archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Renedimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Tilia Bractea-3M | 2,82 M | 1.024 | Apache 2.0 | HellaSwag 26,60; ARC-Easy 31,36; PIQA 54,62 | Hub de Hugging Face |
| Modelos de 2-10 M de arquitectura comparable | No disponible | No disponible | No disponible | No disponible | No disponible |
| SmolLM (familia de referencia por corpus) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| Qwen3 (referencia arquitectonica) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas en la informacion proporcionada; los nombres de familia (SmolLM, Qwen3) se citan solo porque aparecen en los tags y en la descripcion de la arquitectura del modelo. Los benchmarks solo son interpretables de forma absoluta frente a baselines aleatorios y no hay cifras de modelos alternativos para construir la tabla.

## Limitaciones y advertencias

- El modelo es base, sin instruction tuning ni safety tuning; responde a formato de completado y no a instrucciones conversacionales.
- Produce texto fluido pero con frecuencia incorrecto: con 2,82 M de parametros, la correccion factual y el razonamiento multi-paso quedan fuera de su alcance (el propio autor lo advierte).
- Ventana de contexto de solo 1.024 tokens, inadecuada para documentos, multi-turno largo o prompts con few-shot extensos.
- Monolingue en ingles; no se garantiza comportamiento razonable en castellano ni en otras lenguas.
- Riesgo de alucinacion alto y sesgos heredados de los corpus web (ClimbMix, FineWeb, DCLM): contenido sesgado, estereotipos y datos de baja calidad no filtrados especificamente por el autor.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, la ausencia de safety tuning desaconseja exponerlo a usuarios finales.
- No hay garantia de soporte en runtimes no transformers (llama.cpp, Ollama, vLLM) sin conversiones manuales.
- Los numeros de benchmarking son de un unico punto de evaluacion (zero-shot, `acc_norm`) y no cubren tareas de codigo o matematicas simbolicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SLM-Records/LT-services__Tilia-Bractea-3M
- Modelo en Hub (ruta citada en la model card): https://huggingface.co/LT-services/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-2.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
