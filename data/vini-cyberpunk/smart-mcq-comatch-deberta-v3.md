# vini-cyberpunk/smart-mcq-comatch-deberta-v3

## Resumen

Smart MCQ Solver es un conjunto de checkpoints ajustados de DeBERTa-v3 (en variantes base y large) para resolver preguntas de opcion multiple sobre una base de conocimiento RAG construida a partir de Wikipedia. Lo desarrolla el usuario vini-cyberpunk y se publica en Hugging Face bajo licencia Apache 2.0. El modelo aborda un problema concreto: dado un enunciado con varias opciones de respuesta y un contexto recuperado, puntuar y ordenar las opciones para seleccionar la correcta.

La publicacion incluye deltas de pesos entrenados en FP16 (`best_delta.pt`) para la arquitectura propietaria `CoMatchingOptionContrastNet`, montada sobre DeBERTa-v3-large y DeBERTa-v3-base. El entrenamiento se realizo sobre la base de conocimiento `v4` de RAG Parent-Child de Wikipedia, con 79.300 fragmentos, recuperacion hibrida (bge-base-en-v1.5 + BM25 + RRF) y reranking con bge-reranker-v2-m3, con una cobertura media del pasaje dorado de 0,8952.

Es relevante porque combina un encoder compacto con un pipeline de recuperacion y un esquema de contraste entre opciones, y porque el autor documenta resultados out-of-fold con validacion cruzada de 5 folds y sin fuga de datos, ademas de un ensemble con modelos generativos (Gemma-4-E4B-it, Qwen3-14B, Phi-4) que eleva el Top-1 hasta el 97,5 %. El modelo esta pensado solo para ingles y para la tarea de multiple-choice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3) con cabeza propietaria `CoMatchingOptionContrastNet` |
| Parametros totales | no disponible (variantes base y large de DeBERTa-v3; el repo pesa 0,8 GB con deltas FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican deltas en FP16, `best_delta.pt`) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (deltas FP16 sobre los checkpoints base de DeBERTa-v3) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3 en variantes base y large, un encoder transformer con atencion disentangled y preentrenamiento con Replaced Token Detection. Sobre el encoder se anade la cabeza `CoMatchingOptionContrastNet`, que evalua conjuntamente el enunciado, el contexto recuperado y cada opcion, aplicando un esquema de contraste entre opciones para producir una puntuacion comparable entre alternativas. Los pesos publicados son deltas entrenados en FP16 (`best_delta.pt`), no checkpoints completos.

El entrenamiento se realizo sobre la base de conocimiento `v4` de RAG Parent-Child de Wikipedia, con 79.300 fragmentos. El pipeline de recuperacion combina embeddings de bge-base-en-v1.5, BM25 y fusion por Reciprocal Rank Fusion, seguido de reranking con bge-reranker-v2-m3; la cobertura media del pasaje dorado es de 0,8952. La evaluacion se documenta con validacion cruzada anidada de 5 folds sobre N = 200 y sin fuga de datos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Resolucion de preguntas de opcion multiple en ingles sobre contexto recuperado (pipeline multiple-choice).
- Puntuacion y ordenacion de opciones de respuesta (ranking con MAP@3 y Top-1).
- Integracion en pipelines RAG: consume el contexto recuperado por un retriever hibrido y reranker.
- Calibracion de probabilidades: se reporta NLL calibrado junto a MAP@3 y Top-1.
- Capacidad de ensemble con modelos generativos (Gemma-4-E4B-it, Qwen3-14B, Phi-4) segun los resultados del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Evaluacion automatica tipo examen: el modelo puntua cada opcion de una pregunta de ciencia o conocimiento general contra el contexto recuperado y devuelve la opcion mas probable; es adecuado por su MAP@3 de 0,9525 en la variante large.
- Componente de un pipeline RAG de question answering: se inserta tras el retriever hibrido y el reranker para seleccionar la respuesta entre candidatos, aprovechando que fue entrenado sobre la misma base de conocimiento `v4`.
- Desambiguacion de respuestas en asistentes documentales: dado un contexto de Wikipedia y varias respuestas candidatas, ordena las opciones y permite umbralizar por NLL calibrado.
- Filtrado de candidatos en sistemas de busqueda semantica: la cabeza de contraste entre opciones sirve para reordenar respuestas generadas por un LLM y descartar las menos probables.
- Ensemble con modelos generativos en produccion: combinado con Gemma-4-E4B-it en CPU alcanza Top-1 del 97,0 %, lo que permite desplegar un sistema de alta precision sin GPU dedicada para la parte del encoder.
- Benchmarking interno de recuperadores: al fijar el modelo de respuesta, se puede medir el impacto de cambios en el retriever o el reranker sobre la cobertura del pasaje dorado.
- Generacion de datasets de evaluacion: el modelo puede etiquetar y ordenar opciones en corpus de preguntas para construir conjuntos de validacion.

## Benchmarks y rendimiento

Resultados out-of-fold canonicos con validacion cruzada de 5 folds, N = 200 y sin fuga de datos, segun la model card:

| Sistema | MAP@3 anidado OOF | Top-1 | NLL calibrado |
|---|---|---|---|
| CoMatch DeBERTa-v3-base (5 folds) | 0,9200 | 86,0 % (172/200) | 0,4421 |
| CoMatch DeBERTa-v3-large (5 folds) | 0,9525 | 92,0 % (184/200) | 0,2929 |
| Par libre en CPU (38 % DeBERTa-large + 62 % Gemma-4-E4B-it) | 0,9792 | 97,0 % (194/200) | 0,1382 |
| Campeon GPU de 4 familias (DeBERTa-lg + Gemma-4-E4B + Qwen3-14B + Phi-4) | 0,9867 | 97,5 % (195/200) | 0,0923 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,8 GB con deltas FP16, por lo que la huella en memoria depende del checkpoint base de DeBERTa-v3 cargado.
- GPU recomendadas: no especificadas por el autor; por el tamano de DeBERTa-v3 base y large, cabe en GPUs consumer de gama media y alta (por ejemplo, RTX 3060 en adelante para la variante base, y RTX 4090 o A100 para la large con lotes mayores).
- Cabe en GPU consumer: si, segun el tamano del checkpoint base; la variante base es la mas ligera.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder con cabeza propietaria, el despliegue requiere cargar los deltas sobre DeBERTa-v3 con el codigo del repositorio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart MCQ CoMatch DeBERTa-v3 (este) | no disponible (base y large) | no disponible | Encoder con cabeza de contraste entre opciones para multiple-choice | Apache 2.0 | Hugging Face |
| DeBERTa-v3-base / large (Microsoft) | 86M / 304M aprox. | 512 tokens | Encoder generalista, requiere fine-tuning para multiple-choice | MIT | Hugging Face |
| Gemma-4-E4B-it (ensemble del autor) | no disponible | no disponible | Modelo generativo instruction-tuned usado en ensemble | no disponible | no disponible |
| Qwen3-14B (ensemble del autor) | 14B | no disponible | Modelo generativo usado en ensemble | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (encoders fine-tuneados para multiple-choice) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Entrenado especificamente sobre la base de conocimiento `v4` de Wikipedia; el rendimiento puede degradarse fuera de ese dominio o con otros retrievers.
- Los benchmarks se calculan sobre N = 200, una muestra pequena; los intervalos de confianza de las metricas no se reportan.
- Se publican deltas FP16 (`best_delta.pt`), no checkpoints completos; es necesario cargar el modelo base de DeBERTa-v3 correspondiente y el codigo del autor.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de ranking de opciones, el riesgo de alucinacion es menor que en modelos generativos, pero depende del contexto recuperado.
- El uso comercial esta permitido por la licencia Apache 2.0, aunque conviene verificar la licencia de los checkpoints base de DeBERTa-v3 y de los modelos usados en el ensemble.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vini-cyberpunk/smart-mcq-comatch-deberta-v3
- Codigo y auditoria de evaluacion: https://github.com/vini-cyberpunk/smart-mcq-solver
