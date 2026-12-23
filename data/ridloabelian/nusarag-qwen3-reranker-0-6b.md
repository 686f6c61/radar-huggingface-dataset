# ridloabelian/nusarag-qwen3-reranker-0.6b

## Resumen

NusaRAG-Qwen3-Reranker-0.6B es un modelo cross-encoder de reordenamiento (reranker) para pipelines RAG en indonesio, desarrollado por ridloabelian como un fine-tuning con LoRA del modelo base Qwen/Qwen3-Reranker-0.6B. Su proposito es reordenar los 20 mejores candidatos recuperados en una primera etapa (bi-encoder) en escenarios de recuperacion aumentada con generacion en indonesio, incluyendo jerga asimetrica, mezcla de codigos regional y documentos largos con trampas de aguja en pajar.

El modelo se distingue por su enfoque en "RAG indonesio asimetrico": combina 3.200 pares de negativos duros (2.200 de NusaRAG-Bench con trampas regulatorias largas y 1.000 de TyDiQA-ID con fuga cero) y aplica una perdida de margen por pares combinada con entropia cruzada Yes/No calibrada. Se distribuye tanto en pesos fusionados FP16 (1,19 GB) como en adaptador LoRA independiente (~40,4 MB), con integracion directa en SentenceTransformers v5 mediante `CrossEncoder` y `LogitScore`.

Es relevante ahora porque demuestra hasta donde llega un modelo de 0,6B parametros cuando se especializa en un dominio linguistico concreto: en TyDiQA-ID alcanza 0,9759 de nDCG@10 y recupera el 100 % del techo de Recall@20 de la etapa 1, mientras que en jerga de WhatsApp y mezcla regional supera en +0,2760 y +0,4954 de nDCG@10 al reranker indonesio popular `madebyaris/rerank-indonesia`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer Qwen3 (causal LM adaptado a ranking) |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-Reranker-0.6B; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32K tokens (presupuesto de evaluacion: 1.536 tokens) |
| Tipos de cuantizacion | FP16 (pesos fusionados); adaptador LoRA en FP16 |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), ms (malayo), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1,19 GB) + adaptador PEFT LoRA (~40,4 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Reranker-0.6B, un transformer causal de 0,6B parametros adaptado a tareas de reordenamiento mediante una cabeza de clasificacion Yes/No. El fine-tuning se realizo con LoRA nativo en FP16 (`r=16`, `lora_alpha=32`) aplicado a todas las proyecciones lineales de atencion y MLP, y posteriormente se fusiono sin perdida en FP32 sobre CPU mediante `merge_and_unload()`. La verificacion de la fusion reporta una diferencia maxima absoluta de 0,001239 frente a las probabilidades softmax Yes/No del CausalLM sin fusionar.

El entrenamiento emplea una perdida combinada de margen por pares y entropia cruzada Yes/No calibrada sobre 3.200 pares de negativos duros: 2.200 procedentes de NusaRAG-Bench (que incluye trampas regulatorias de documento largo) y 1.000 de TyDiQA-ID con fuga cero. Se trata de un entrenamiento de 2 epocas orientado a la segunda etapa de un pipeline retrieve-then-rerank, donde la etapa 1 es un bi-encoder (nusarag-mmbert-embed-onnx, INT8 ONNX 384d) que produce los pools Top-20 que este modelo reordena.

## Capacidades

- Reordenamiento de documentos (text-ranking) mediante puntuacion cross-encoder de pares consulta-documento.
- Manejo de jerga indonesia asimetrica (estilo WhatsApp) y mezcla de codigos regional (indonesio-javanés, indonesio-sundanés, indonesio-malayo).
- Razonamiento sobre contextos largos con trampas de aguja en pajar (hasta 32K tokens de ventana, evaluado con presupuesto de 1.536 tokens).
- Puntuacion calibrada Yes/No con integracion en SentenceTransformers v5 (`CrossEncoder` + `LogitScore`) y en `transformers` puro con `logits_to_keep=1`.
- Multilingue limitado a los cinco idiomas declarados (id, jv, su, ms, en); no se declara soporte para otros idiomas.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Segunda etapa de RAG en indonesio: dado un pool Top-20 de un bi-encoder, el modelo reordena los candidatos con puntuacion cross-encoder y mejora el nDCG@10 en consultas coloquiales y mezcladas; su ventana de 32K permite incluir pasajes largos sin truncar.
- Atencion al cliente sobre normativa sanitaria: las trampas regulatorias de NusaRAG-Bench (por ejemplo, cobertura de BPJS en urgencias) se benefician del entrenamiento con negativos duros, aunque conviene fusionar puntuaciones con la etapa 1 segun el autor.
- Busqueda empresarial en documentos largos: el modelo puede puntuar pasajes extensos dentro de un presupuesto de 1.536 tokens, adecuado para manuales y politicas internas.
- Sistemas de preguntas y respuestas sobre TyDiQA-ID: con 0,9759 de nDCG@10 y 0,9841 de Recall@10, es util como reranker final en tareas de QA extractiva en indonesio.
- Pipelines de recuperacion multilingue regional: cubre consultas en javanés, sundanés y malayo, lo que permite un unico reranker para varios mercados del sudeste asiatico.
- Evaluacion y benchmarking de RAG: el modelo y su dataset asociado (NusaRAG-Bench) sirven como referencia para medir la calidad de la etapa 2 en escenarios indonesios.
- Despliegue en entornos con recursos limitados: al ser de 0,6B parametros y disponer de adaptador LoRA de ~40 MB, puede integrarse en servicios existentes sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index (no verificados). Todos los rerankers re-puntuan exactamente los mismos pools Top-20 de la etapa 1 (nusarag-mmbert-embed-onnx, INT8 ONNX 384d); presupuesto de 1.536 tokens para Qwen3 y techo de 512 tokens para `madebyaris/rerank-indonesia`.

| Stage-2 Reranker | test_asymmetric_slang (n=500, R@20=0,968) | test_regional_codemix (n=500, R@20=0,968) | test_long_context_traps (n=300, R@20=0,8667) | tydiqa_id_validation (n=565, R@20=0,9841) |
| :--- | :---: | :---: | :---: | :---: |
| Stage-1 ONNX 384d (sin rerank) | 0,8190 nDCG@10 (0,6820 R@1) | 0,8240 nDCG@10 (0,6840 R@1) | 0,6952 nDCG@10 (0,7163 d256) | 0,9396 nDCG@10 (0,8903 R@1) |
| madebyaris/rerank-indonesia (512 cap) | 0,5774 nDCG@10 (0,4220 R@1) | 0,3599 nDCG@10 (0,2000 R@1) | 0,4465 nDCG@10 (0,1600 R@1 / 0,8000 R@10) | 0,9703 nDCG@10 (0,9522 R@1) |
| Qwen/Qwen3-Reranker-0.6B sin ajustar | 0,9039 nDCG@10 (0,8420 R@1 / 0,9540 R@10) | 0,8921 nDCG@10 (0,8180 R@1 / 0,9560 R@10) | 0,3644 nDCG@10 (0,0833 R@1 / 0,7367 R@10) | 0,9757 nDCG@10 (0,9664 R@1 / 0,9823 R@10) |
| NusaRAG-Qwen3-Reranker-0.6B (FP16 fusionado) | 0,8534 nDCG@10 (0,7980 R@1 / 0,9140 R@10) | 0,8553 nDCG@10 (0,8000 R@1 / 0,9140 R@10) | 0,4433 nDCG@10 (+0,0789 vs sin ajustar, 0,8433 R@10) | 0,9759 nDCG@10 (0,9646 R@1 / 0,9841 R@10 = techo 100 %) |

Resumen de la comparativa declarada por el autor: frente a `madebyaris/rerank-indonesia` gana +0,2760 de nDCG@10 en jerga de WhatsApp y +0,4954 en consultas regionales/mezcladas, elevando el Recall@10 de 63,0 % a 91,4 %. Frente a Qwen3-Reranker sin ajustar, recupera +0,0789 de nDCG@10 en trampas de contexto largo y alcanza el techo de Recall@20 en TyDiQA-ID, pero cede entre 0,0368 y 0,0505 de nDCG@10 en pares coloquiales cortos con la instruccion inglesa por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fusionados FP16 ocupan 1,19 GB en disco; con activaciones y overhead de sentence-transformers se estiman aproximadamente 2-3 GB de VRAM en FP16 (estimacion propia, no declarada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 4090, A100 o H100 no son necesarios para el tamano del modelo, pero aceleran el throughput en lotes grandes.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060 o superiores con 4 GB o mas; tambien en CPU con latencia mayor.
- Opciones de despliegue: SentenceTransformers v5 (`CrossEncoder` con `LogitScore`), `transformers` puro con `logits_to_keep=1`, y el adaptador PEFT LoRA (~40,4 MB) sobre el modelo base. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (slang / codemix / trampas / TyDiQA-ID) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaRAG-Qwen3-Reranker-0.6B | 0,6B | 32K (evaluado a 1.536) | 0,8534 / 0,8553 / 0,4433 / 0,9759 | Apache 2.0 | Hugging Face (ridloabelian) |
| Qwen/Qwen3-Reranker-0.6B (base sin ajustar) | 0,6B | 32K (evaluado a 1.536) | 0,9039 / 0,8921 / 0,3644 / 0,9757 | Apache 2.0 | Hugging Face (Qwen) |
| madebyaris/rerank-indonesia | No disponible | 512 tokens | 0,5774 / 0,3599 / 0,4465 / 0,9703 | No disponible | Hugging Face (madebyaris) |
| Stage-1 nusarag-mmbert-embed-onnx (bi-encoder) | No disponible | No disponible | 0,8190 / 0,8240 / 0,6952 / 0,9396 | No disponible | Hugging Face (ridloabelian) |

## Limitaciones y advertencias

- El autor declara explicitamente un compromiso: frente a Qwen3-Reranker sin ajustar, el modelo pierde entre 0,0368 y 0,0505 de nDCG@10 en pares coloquiales cortos cuando se usa la instruccion inglesa por defecto.
- En documentos largos con trampas de aguja en pajar, la etapa 1 (bi-encoder) obtiene mejor nDCG@10 (0,6952) que el cross-encoder (0,4433); el autor recomienda fusionar puntuaciones de etapa 1 y etapa 2 (Reciprocal Rank Fusion o interpolacion ponderada) en despliegues empresariales con documentos largos.
- El soporte linguistico se limita a id, jv, su, ms y en; no se declara cobertura de otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo es exclusivamente un reranker de texto.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y los creditos del modelo base Qwen.
- El tamano de parametros (0,6B) procede del nombre del modelo base y no de un recuento verificado; no debe inferirse VRAM exacta a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Dataset NusaRAG-Bench: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Bi-encoder de etapa 1: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Reranker indonesio comparado: https://huggingface.co/madebyaris/rerank-indonesia
- Paper referenciado en los tags: arxiv:2612.31735 (no se proporciona URL directa)
- Script de inferencia: inference_example.py (referenciado en la model card del repositorio)
