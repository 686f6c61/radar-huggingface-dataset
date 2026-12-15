# SlayerLab/SlayerQ-1B-SFT

## Resumen

SlayerQ-1B-SFT es un modelo de generacion de texto bilingue (polaco e ingles) afinado con instrucciones mediante SFT sobre el modelo base SlayerLab/SlayerQ-1B-Base. Lo desarrolla SlayerLab y esta orientado a tareas conversacionales e instrucciones, con una ventana de contexto nativa de 16.384 tokens y licencia Apache-2.0.

El modelo combina un cuerpo transformer de 1.007B parametros con embeddings ligados de 508.6M procedentes del tokenizador Qwen 3.5, lo que da un total de 1.515.363.347 parametros. Su relevancia radica en ofrecer un modelo pequeno, de codigo abierto y con contexto largo, entrenado especificamente para seguir instrucciones en polaco e ingles, un nicho con menos oferta que el ingles.

La arquitectura es un transformer denso con SwiGLU, RMSNorm, QK-Norm y Value Residual, con 20 capas, dimension de embedding 2048 y 16 cabezas de atencion. El formato de chat es ChatML de Qwen 3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SwiGLU, RMSNorm, QK-Norm, Value Residual, MHA nativa) |
| Parametros totales | 1.515.363.347 (1.007B cuerpo + 508.6M embeddings ligados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (RoPE θ = 2.000.000) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con dimension de embedding 2048, 16 cabezas de atencion y atencion multi-cabeza nativa. Incorpora SwiGLU en las capas feed-forward, RMSNorm, QK-Norm y Value Residual. El tokenizador es el de Qwen 3.5 (ByteLevel BPE, vocab_size = 248.320), con embeddings ligados de 508.6M parametros. La ventana de contexto nativa es de 16.384 tokens con RoPE θ = 2.000.000.

El afinado SFT se realizo en precision FP32 para los pesos maestros con autocast BF16 y LigerFusedLinearCrossEntropyLoss sobre 8 GPU H200. El dataset consta de 340.788 conversaciones empaquetadas en 51.262 secuencias de longitud 4096 (210M tokens unicos, 2 epocas, 420M tokens en total). Las fuentes son allenai/tulu-3-sft-mixture (220k), argilla/ifeval-like-data (56.3k), NousResearch/Hermes-3-Dataset (60k) y CohereForAI/aya_dataset (polaco, sobremuestreado x3). El entrenamiento fue de 800 pasos con batch global de 128 secuencias empaquetadas (524k tokens/paso), enmascaramiento de perdida solo en el asistente (-100 en prompts) y LR coseno de 2e-5 a 2e-6 con 5% de warmup.

## Capacidades

- Generacion de texto conversacional multi-turno en polaco e ingles.
- Seguimiento de instrucciones estrictas (datos IFEval).
- Razonamiento basico y matematicas (datos de MathQA y reasoning del dataset Tulu).
- Generacion de codigo (datos de code del dataset Tulu).
- Tool calling y salida JSON estructurada (datos de Hermes-3).
- Ventana de contexto de 16.384 tokens para conversaciones y documentos largos.
- Formato de chat ChatML de Qwen 3.5 con tokens `<|im_start|>` y `<|im_end|>`.
- Capacidades multilingues limitadas a polaco e ingles.

## Casos de uso

- Atencion al cliente en polaco: el modelo gestiona conversaciones multi-turno con hasta 16.384 tokens de contexto, suficiente para historiales largos de cliente y politicas de empresa, con la ventaja de un modelo pequeno desplegable en hardware modesto.
- Asistentes de soporte en ingles y polaco: el formato ChatML y el entrenamiento con instrucciones permiten integrarlo en interfaces conversacionales con prompts de sistema.
- Generacion de codigo en pipelines: los datos de codigo del dataset Tulu y la capacidad de tool calling permiten usarlo en tareas de autocompletado o generacion de fragmentos dentro de editores y CI/CD.
- Extraccion de datos estructurados: el entrenamiento con Hermes-3 (JSON estructurado) lo hace adecuado para convertir texto en JSON o rellenar formularios en flujos de automatizacion.
- Clasificacion y resumen de documentos en polaco: con 16k tokens de contexto puede procesar articulos o informes completos y devolver resumenes o etiquetas.
- Prototipado y experimentacion academica: al ser un modelo pequeno con licencia Apache-2.0 y pesos safetensors, es util para investigacion en SFT, evaluacion bilingue o ajuste fino adicional.
- Traduccion asistida polaco-ingles: aunque no es su tarea principal, el entrenamiento bilingue permite tareas basicas de traduccion en entornos de bajo coste.

## Benchmarks y rendimiento

Resultados 0-shot publicados por el autor (CodeSOTA). La columna "SlayerQ-1B-Instruct" corresponde al modelo evaluado, comparado con Slayer 1B (1.09) y Bielik 1.5B:

| Benchmark | SlayerQ-1B-Instruct | Slayer 1B (1.09) | Bielik 1.5B |
|---|---:|---:|---:|
| MultiBLiMP (polaco) | 96.2 | 98.2 | 94.5 |
| ARC-Easy | 68.7 | 66.2 | 54.6 |
| ARC-Challenge | 38.1 | 35.4 | 36.1 |
| MathQA | 23.9 | 22.0 | 32.4 |
| HellaSwag | 53.9 | 55.3 | 63.7 |
| PIQA | 70.2 | 72.7 | 71.9 |
| Social IQa | 41.2 | 41.8 | 43.6 |
| MedMCQA | 23.5 | 27.9 | 39.1 |
| PubMedQA | 58.6 | 55.2 | 62.4 |
| WikiText-2 (bpb ↓) | 1.782 | 1.714 | 1.674 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache; en torno a 4-5 GB en la practica para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 1.6 GB de pesos; a 4 bits: alrededor de 0.8-1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para BF16; RTX 3060/4060 (8-12 GB), RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas con 4-6 GB cuantizado.
- Opciones de despliegue: Transformers (safetensors), llama.cpp/GGUF tras conversion, Ollama tras conversion, vLLM y TGI si se soporta la arquitectura en la version correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| SlayerQ-1B-SFT | 1.515B | 16.384 | Apache-2.0 | pl, en | SFT sobre SlayerQ-1B-Base; benchmarks propios |
| Slayer 1B (1.09) | ~1.09B | no disponible | no disponible | no disponible | Referencia en benchmarks del autor |
| Bielik 1.5B | ~1.5B | no disponible | no disponible | pl, en | Modelo polaco comparable; mejor en HellaSwag, MedMCQA y MathQA segun la tabla |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datasets generales (Tulu, Hermes, Aya) puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.5B; los benchmarks de conocimiento (ARC-Challenge 38.1, MedMCQA 23.5) sugieren fiabilidad limitada en dominios especializados.
- Limitaciones de contexto o idioma: solo polaco e ingles; el rendimiento fuera de esos idiomas no esta garantizado. El contexto es de 16.384 tokens, inferior a modelos de 32k o 128k.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria; los benchmarks son 0-shot y del propio autor; no hay datos de cuantizacion ni de latencia publicados.
- El nombre del modelo en la tabla de benchmarks aparece como "SlayerQ-1B-Instruct", mientras que el ID del repositorio es SlayerQ-1B-SFT; conviene verificar que los resultados corresponden a esta version.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/SlayerQ-1B-SFT
- Modelo base: https://huggingface.co/SlayerLab/SlayerQ-1B-Base
- Dataset Tulu 3 SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset IFEval-like: https://huggingface.co/datasets/argilla/ifeval-like-data
- Dataset Hermes-3: https://huggingface.co/datasets/NousResearch/Hermes-3-Dataset
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
