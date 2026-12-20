# rohan21s/hintweave

## Resumen

HintWeave es un encoder de consultas conversacionales desarrollado por rohan21s, un fine-tuning de `sentence-transformers/all-MiniLM-L6-v2` orientado a recuperacion de pasajes en conversaciones multi-turno. Su propuesta central es resolver la ambiguedad de preguntas de seguimiento (por ejemplo, "How do I clear it?") sin necesidad de reescribir la consulta con un LLM: el modelo codifica el historial de la conversacion junto con la pregunta final en un unico vector de 384 dimensiones, directamente comparable contra un indice de pasajes ya construido con el encoder original de MiniLM.

La version v0.4.0 anade una cascada de reranking (R12) que lee la conversacion junto a cada candidato recuperado, sin ningun LLM en el bucle. Sobre el conjunto completo TopiOCQA (2.514 turnos de desarrollo frente a 25,7 millones de pasajes de Wikipedia), el sistema completo alcanza 83,81 % de Recall@10 y 49,28 % de Hits@1, frente a los 60,46 % y 25,34 % del encoder aislado. El modelo tiene 22,7 millones de parametros de pesos (la model card cita 63M en el sistema completo) y se distribuye en formato ONNX con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (fine-tuning de all-MiniLM-L6-v2) |
| Parametros totales | 22.713.216 (pesos del encoder); 63M en el sistema completo con reranker |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncando por el final en caso de desbordamiento) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors; tokenizer.json incluido |

## Arquitectura y entrenamiento

HintWeave parte de `sentence-transformers/all-MiniLM-L6-v2`, un transformer BERT de 6 capas y 384 dimensiones de embedding, y lo fine-tunea como query encoder conversacional. El procedimiento de inferencia concatena los turnos del historial separados por ` [SEP] `, anade la pregunta final, promedia los hidden states de los tokens de la pregunta y los tokens especiales, y aplica normalizacion L2. El vector resultante se compara por producto escalar contra los vectores de pasaje generados con el encoder MiniLM original (mean pooling y L2), lo que permite reutilizar indices existentes sin reindexar.

La v0.4.0 incorpora una cascada de reranking de tres etapas: los candidatos del encoder dentro de 0,20 de coseno respecto al primero, mas vecinos del mismo articulo, pasan a un pre-screen de 3 capas que retiene 24 candidatos mas los 8 primeros del encoder para el reranker final. Cada etapa suma `14 * cosine + 1.75 * bonus`, donde el bonus marca el articulo sobre el que versaba la conversacion. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Codificacion de consultas conversacionales: transforma historial mas pregunta final en un vector de 384 dimensiones compatible con indices MiniLM existentes.
- Recuperacion de pasajes en conversaciones multi-turno, incluyendo cambios de tema y retornos a temas anteriores.
- Reranking de candidatos con contexto conversacional mediante la cascada R12 (v0.4.0), sin LLM en el bucle.
- Busqueda conversacional sobre indices ya construidos con all-MiniLM-L6-v2, sin reindexacion.
- Exportacion ONNX (FP32 e INT8) para inferencia en CPU y GPU.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda conversacional sobre documentacion tecnica: el modelo resuelve referencias ambiguas ("it", "that setting") usando el historial, de modo que un asistente de soporte puede encadenar preguntas de seguimiento contra un indice MiniLM ya desplegado sin reescribir consultas con un LLM.
- Recuperacion en asistentes de atencion al cliente: con 256 tokens de contexto conversacional, el encoder mantiene el hilo de la conversacion y recupera el pasaje correcto en el 60,46 % de los turnos (Recall@10) frente al 8,55 % si solo se usa la pregunta final.
- Reutilizacion de infraestructura de busqueda existente: cualquier sistema que ya indexe pasajes con all-MiniLM-L6-v2 puede sustituir su query encoder por HintWeave sin regenerar embeddings, reduciendo el coste de migracion a cero en reindexacion.
- Sistemas de preguntas y respuestas sobre Wikipedia o corpus documentales: el sistema completo (encoder mas cascada R12) alcanza 83,81 % de Recall@10 sobre 25,7 millones de pasajes, adecuado para pipelines de QA abierto.
- Busqueda en entornos con recursos limitados: la inferencia del encoder tarda unos 10 ms y la busqueda completa 261 ms en GPU de portatil (PyTorch, fp16) o 437 ms en CPU (5 hilos), lo que permite despliegues sin GPU dedicada.
- Evaluacion y prototipado de recuperacion conversacional: el modelo sirve como baseline ligero (63M parametros en el sistema completo) frente a enfoques que requieren un LLM de 3B a 7B por turno, como ConvSearch-R1 o AdaQR.
- Filtrado previo en pipelines RAG: al no requerir LLM, puede actuar como primera etapa de recuperacion de bajo coste antes de un reranker o generador mas pesado.

## Benchmarks y rendimiento

Resultados sobre TopiOCQA completo (2.514 turnos oficiales de desarrollo frente a 25,7 millones de pasajes de Wikipedia):

| Sistema | Hits@1 | Recall@10 | Recall@100 | MTRAG Hits@1 | MTRAG Recall@10 |
|---|---:|---:|---:|---:|---:|
| V27 + cascada R12 (v0.4.0) | 49,28 % | 83,81 % | 91,37 % | 38,10 % | 53,18 % |
| V27 encoder aislado | 25,34 % | 60,46 % | 82,62 % | 32,05 % | 47,31 % |

Comparativa del encoder aislado (Recall@10 en TopiOCQA completo):

| Sistema | Recall@10 |
|---|---:|
| HintWeave V27 (encoder aislado) | 60,46 % |
| AdaQR (LLM de 7B por turno) | 61,3 % |
| ADACQR | 58,4 % |
| QRACDR | 57,1 % |
| RETPO (reescritor de 7B) | 49,6 % |
| ConvDR | 43,5 % |
| LLM4CS (reescritura con ChatGPT) | 43,3 % |

Otros datos publicados:

| Metrica | Valor |
|---|---:|
| Recall@10 con pregunta final sola (FP32) | 8,55 % |
| Recall@10 con conversacion y pregunta (FP32) | 60,46 % |
| Recall@10 con conversacion y pregunta (INT8) | 60,58 % |
| Recall@10 en MTRAG (777 tareas, nunca vistas en entrenamiento) | 0,472 (frente a 0,430 de reescritura humana) |
| Recall@10 en primeros turnos (205) | 62,44 % |
| Recall@10 en cambios de tema (672) | 61,16 % |
| Recall@10 en retorno a tema antiguo (126) | 60,32 % |

Nota: los sistemas publicados buscan sobre sus propios indices, por lo que la comparativa es de referencia y no homogenea.

## Requisitos de hardware

- El encoder tiene 22,7 millones de parametros; en FP32 ocupa aproximadamente 91 MB de pesos y en INT8 unos 23 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- Inferencia del encoder: unos 10 ms segun la model card; la busqueda completa sobre ~130 candidatos tarda 261 ms en GPU de portatil (PyTorch, fp16), 437 ms en CPU de portatil (PyTorch, 5 hilos) y 1,04 s con la herramienta Rust del repositorio (ONNX fp32, 5 hilos).
- GPU recomendadas: no se requiere GPU dedicada; funciona en cualquier GPU consumer (por ejemplo, RTX 4090) y en CPU. No hay datos especificos para A100 o H100.
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch, y la herramienta Rust incluida en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El tamano del repositorio es de 0,8 GB, lo que incluye las exportaciones ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Recall@10 TopiOCQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HintWeave v0.4.0 (sistema completo) | 63M | 256 tokens | 83,81 % | Apache 2.0 | ONNX y safetensors en Hugging Face |
| HintWeave V27 (encoder aislado) | 22,7M | 256 tokens | 60,46 % | Apache 2.0 | ONNX y safetensors en Hugging Face |
| ConvSearch-R1 | LLM de 3B | No disponible | 72,0 % (Recall@100: 86,3 %) | No disponible | No disponible |
| AdaQR | LLM de 7B | No disponible | 61,3 % | No disponible | No disponible |
| ConvDR | No disponible | No disponible | 43,5 % | No disponible | No disponible |

HintWeave se distingue por igualar o superar a sistemas que ejecutan un LLM de 3B a 7B por turno con un encoder de 22,7M de parametros y sin LLM en el bucle, a costa de una ventana de contexto limitada a 256 tokens.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en otros idiomas.
- Ventana de contexto de 256 tokens: conversaciones largas se truncan por el final, lo que puede perder informacion relevante de turnos antiguos.
- La compatibilidad con indices existentes exige que estos se construyan con el encoder original all-MiniLM-L6-v2, mean pooling y normalizacion L2; coincidir en dimensiones de vector no garantiza compatibilidad.
- El modelo es un encoder de recuperacion, no un generador: no produce respuestas ni texto, solo vectores.
- Riesgo de alucinacion no aplica directamente al encoder, pero la calidad de la recuperacion depende de la calidad del indice de pasajes.
- En MTRAG, el Recall@10 es 0,58 puntos inferior de media respecto a la version anterior v0.2.0 (V21), aunque mejora 4,09 puntos en TopiOCQA.
- La comparativa con sistemas publicados (ConvSearch-R1, AdaQR, etc.) no es homogenea porque cada uno busca sobre su propio indice.
- El proyecto esta en versiones tempranas (v0.4.0) con pocas descargas (127) y likes (2); no hay garantia de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohan21s/hintweave
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rohan21s/hintweave
- Repositorio GitHub: https://github.com/ron2111/hintweave
- Explicador interactivo: https://rohan21s-hintweave.static.hf.space/explainer.html
- Informe de evaluacion v0.4.0: https://github.com/ron2111/hintweave/blob/v0.4.0/reports/topiocqa-full-v040.json
- Informe de evaluacion v0.3.0 (V27): https://github.com/ron2111/hintweave/blob/v0.3.0/reports/topiocqa-full-v27.json
- Ejemplo de inferencia en CPU: https://github.com/ron2111/hintweave/blob/v0.3.0/examples/query.py
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
