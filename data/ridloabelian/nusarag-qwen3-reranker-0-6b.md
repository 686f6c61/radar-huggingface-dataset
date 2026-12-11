# ridloabelian/nusarag-qwen3-reranker-0.6b

## Resumen

NusaRAG-Qwen3-Reranker-0.6B es un cross-encoder de reranking especializado en recuperación aumentada por generación (RAG) para indonesio y lenguas regionales del archipiélago, desarrollado por el usuario ridloabelian. Se construye mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3-Reranker-0.6B, un transformer decoder de aproximadamente 596 millones de parámetros. El modelo resuelve un problema concreto: la segunda etapa de un pipeline retrieve-then-rerank en dominios donde el indonesio coloquial, la mezcla de código regional y los documentos largos degradan el rendimiento de los rerankers genéricos.

La propuesta diferencial es su ventana de contexto de hasta 32.000 tokens combinada con un entrenamiento orientado a instrucciones y un conjunto de pares negativos difíciles que incluyen trampas regulatorias de longitud media y consultas con jerga asimétrica. El modelo se distribuye con pesos fusionados en FP16, un adaptador LoRA independiente y scaffolding compatible con SentenceTransformers v5 mediante la función de puntuación LogitScore.

Es relevante ahora porque la mayoría de rerankers disponibles para indonesio están limitados a 512 tokens y rinden mal en consultas coloquiales o code-mixed. Esta ficha recoge las métricas declaradas por el autor, que muestran mejoras sustanciales frente a madebyaris/rerank-indonesia en slang y mezcla regional, aunque con un compromiso explícito frente al modelo base sin ajustar en pares cortos coloquiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) como cross-encoder con cabeza de puntuación yes/no |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (presupuesto de evaluación de 1.536 tokens para Qwen3) |
| Tipos de cuantizacion | FP16 (pesos fusionados), LoRA en FP16; no se documentan GGUF ni INT8 |
| Idiomas soportados | id, jv, su, ms, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1,19 GB), adaptador PEFT LoRA (~40,4 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-0.6B, un transformer decoder de 0,6 mil millones de parámetros adaptado como cross-encoder. El ajuste fino se realizó con LoRA nativo en FP16 con r=16 y lora_alpha=32, aplicado sobre todas las proyecciones lineales de atención y MLP. La función de pérdida combina un margen por pares (Pairwise Margin) con entropía cruzada calibrada sobre la decisión yes/no del modelo, lo que aprovecha el formato de instrucción nativo del modelo base.

El conjunto de entrenamiento consta de 3.200 pares con negativos difíciles: 2.200 procedentes de ridloabelian/nusarag-bench, incluyendo trampas regulatorias de contexto largo, y 1.000 de TyDiQA-ID con fuga cero. El adaptador se fusionó sin pérdida en FP32 sobre CPU mediante merge_and_unload(), y el autor verifica una diferencia absoluta máxima de 0,001239 entre el scaffolding LogitScore de SentenceTransformers y las probabilidades softmax crudas de la cabeza causal yes/no. No se documenta una fase de RLHF o DPO; el ajuste es supervisado sobre pares de ranking.

## Capacidades

- Reranking de pares consulta-documento en modo cross-encoder con puntuación calibrada mediante sigmoide.
- Manejo de contexto largo de hasta 32.000 tokens, adecuado para documentos regulatorios y pasajes extensos.
- Comprensión de indonesio coloquial, jerga asimétrica (estilo WhatsApp) y mezcla de código regional (javanés, sundanés, malayo).
- Soporte de instrucciones (instruction-aware): el prompt puede condicionar el criterio de relevancia.
- Integración directa con SentenceTransformers v5 mediante CrossEncoder y LogitScore.
- Modo dual de inferencia: CrossEncoder o transformers puro con logits_to_keep=1.
- Capacidades multilingües en id, jv, su, ms y en.
- No se documentan capacidades de tool calling, agentes, visión ni audio; es un modelo exclusivamente de ranking.

## Casos de uso

- RAG empresarial en indonesio: el modelo actúa como segunda etapa tras un bi-encoder, reordenando los 20 candidatos recuperados y elevando el recall top-10 al 91,4 % en consultas coloquiales, según las métricas del autor.
- Atención al cliente sobre normativa sanitaria: la ventana de 32.000 tokens permite rerankear pasajes regulatorios largos y resolver consultas con jerga tipo WhatsApp, como el ejemplo de BPJS incluido en la model card.
- Búsqueda en documentación legal y regulatoria: el ajuste sobre trampas de contexto largo mejora la localización de agujas en documentos extensos, útil para compliance y seguros.
- Sistemas de preguntas y respuestas multilingües en el sudeste asiático: cubre indonesio, javanés, sundanés y malayo, lo que permite un único reranker para varias audiencias regionales.
- Filtrado de resultados en motores de búsqueda internos: al ser un cross-encoder de 0,6 B, puede desplegarse en CPU/GPU modesta para reordenar resultados de un índice híbrido.
- Evaluación de pipelines RAG: sirve como componente de referencia en benchmarks NusaRAG-Bench y TyDiQA-ID para medir la calidad de la etapa de recuperación.
- Fusión de rankings: el autor recomienda combinar sus puntuaciones con las del bi-encoder de etapa 1 mediante Reciprocal Rank Fusion o interpolación ponderada para documentos largos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre los mismos pools top-20 de etapa 1:

| Reranker | Asymmetric Slang nDCG@10 (n=500) | Regional Code-Mix nDCG@10 (n=500) | Long-Context Traps nDCG@10 (n=300) | TyDiQA-ID nDCG@10 (n=565) | TyDiQA-ID Recall@10 |
|---|---|---|---|---|---|
| Etapa 1 ONNX 384d (sin rerank) | 0,8190 | 0,8240 | 0,6952 | 0,9396 | no disponible |
| madebyaris/rerank-indonesia (512) | 0,5774 | 0,3599 | 0,4465 | 0,9703 | no disponible |
| Qwen3-Reranker-0.6B sin ajustar | 0,9039 | 0,8921 | 0,3644 | 0,9757 | 0,9823 |
| NusaRAG-Qwen3-Reranker-0.6B | 0,8534 | 0,8553 | 0,4433 | 0,9759 | 0,9841 |

El modelo supera a madebyaris/rerank-indonesia en +0,2760 nDCG@10 en slang y +0,4954 en mezcla regional, y eleva el recall top-10 del 63,0 % al 91,4 %. Frente al Qwen3 sin ajustar, gana +0,0789 nDCG@10 en trampas de contexto largo y recupera el 100 % del techo de recall de etapa 1 en TyDiQA-ID, pero cede entre 0,0368 y 0,0505 nDCG@10 en pares cortos coloquiales con la instrucción por defecto en inglés.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en FP16 para los pesos; con overhead de activaciones y contexto largo, se recomienda un mínimo de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB, como RTX 3060, RTX 4060, RTX 4090; en servidor, A100 o H100 para alto throughput.
- Cabe en GPU de consumo: sí, en FP16 en tarjetas de 8 GB o superiores.
- Opciones de despliegue: SentenceTransformers CrossEncoder, transformers puro, y potencialmente vLLM o TGI con soporte de clasificación; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| NusaRAG-Qwen3-Reranker-0.6B | 0,6 B | 32.000 | Apache 2.0 | Cross-encoder indonesio con LoRA | 0,9759 nDCG@10 en TyDiQA-ID; 0,8534 en slang |
| Qwen/Qwen3-Reranker-0.6B | 0,6 B | 32.000 | Apache 2.0 | Cross-encoder general | 0,9039 en slang; 0,3644 en contexto largo |
| madebyaris/rerank-indonesia | no disponible | 512 | no disponible | Cross-encoder indonesio | 0,5774 en slang; 0,3599 en code-mix |
| Bi-encoder nusarag-mmbert-embed-onnx | no disponible | no disponible | no disponible | Embedding denso 384d | 0,6952 en contexto largo (d256: 0,7163) |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (verified: false en el model-index); deben tratarse como indicativos.
- Compromiso explícito: cede entre 0,0368 y 0,0505 nDCG@10 frente al Qwen3 sin ajustar en pares cortos coloquiales bajo la instrucción por defecto en inglés; conviene ajustar el prompt de instrucción.
- En trampas de contexto largo, el bi-encoder de etapa 1 rinde mejor en solitario que el cross-encoder; el autor recomienda fusionar puntuaciones en lugar de sustituir la etapa 1.
- Cobertura idiomática limitada a id, jv, su, ms y en; no se documenta rendimiento en otras lenguas.
- Riesgo de alucinación no aplica directamente al ser un modelo de ranking, pero las puntuaciones pueden sobrevalorar pasajes superficialmente similares en dominios no vistos.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento se apoya en TyDiQA y en un benchmark propio, lo que puede introducir sesgo de dominio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento en el dominio propio antes de producción.
- No se ofrecen pesos cuantizados (GGUF/INT8) ni métricas de latencia, lo que dificulta planificar despliegues de alto throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Dataset NusaRAG-Bench: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Bi-encoder de etapa 1: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Reranker comparado: https://huggingface.co/madebyaris/rerank-indonesia
