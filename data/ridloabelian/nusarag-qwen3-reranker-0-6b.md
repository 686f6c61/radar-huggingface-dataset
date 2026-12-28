# ridloabelian/nusarag-qwen3-reranker-0.6b

## Resumen
`ridloabelian/nusarag-qwen3-reranker-0.6b` es un modelo de reranking de tipo cross-encoder desarrollado por el usuario de Hugging Face ridloabelian, obtenido mediante ajuste fino con LoRA sobre `Qwen/Qwen3-Reranker-0.6B`. Su función es reordenar los candidatos recuperados en la segunda etapa de un pipeline RAG (retrieve-then-rerank), evaluando pares consulta-documento con una puntuación de relevancia. Está diseñado para consultas en indonesio asimétrico, incluyendo jerga coloquial, mezcla de idiomas y trampas de contexto largo.

El ajuste se realizó con una LoRA nativa en FP16 (`r=16`, `lora_alpha=32` sobre todas las proyecciones lineales de atención y MLP) y una función de pérdida combinada de margen por pares y cross-entropy calibrada Yes/No, sobre 3.200 pares con negativos difíciles. El repositorio publica los pesos fusionados en FP16 (`model.safetensors`, 1,19 GB) con el andamiaje `LogitScore` de SentenceTransformers v5, además de un adaptador LoRA independiente de aproximadamente 40,4 MB. La relevancia actual radica en que aborda un caso poco cubierto, el reranking en indonesio con contexto largo y jerga, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (transformador causal), ajuste fino con LoRA y puntuación Yes/No |
| Parametros totales | Nombre del modelo: 0.6B; recuento exacto no disponible (recuento del repositorio sin verificar; no se infiere) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (presupuesto de evaluación de 1.536 tokens para los modelos Qwen3) |
| Tipos de cuantizacion | Peso fusionado en FP16; adaptador LoRA en FP16; no se documentan formatos GGUF u ONNX |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), ms (malayo), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1,19 GB); adaptador PEFT en `lora_adapter/` (~40,4 MB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-Reranker-0.6B`, un reranker de Qwen3 que puntúa pares consulta-documento mediante la probabilidad softmax de las etiquetas yes/no. El ajuste emplea LoRA nativa en FP16 con rango 16 y alpha 32 aplicada a todas las proyecciones lineales de atención y MLP. La pérdida combina margen por pares y cross-entropy calibrada Yes/No, entrenando 2 épocas sobre 3.200 pares con negativos difíciles: 2.200 procedentes de `ridloabelian/nusarag-bench` (incluyendo trampas regulatorias de contexto largo) y 1.000 de TyDiQA-ID con cero fugas (zero-leakage).

Tras el entrenamiento, el adaptador se fusiona sin pérdida en FP32 sobre CPU mediante `merge_and_unload()`. El repositorio incluye andamiaje oficial de SentenceTransformers v5 (`LogitScore`) para uso directo con `CrossEncoder`, con una diferencia máxima absoluta verificada de 0,001239 frente a las probabilidades yes/no del CausalLM en bruto. También se publica un script de referencia de doble modo (`inference_example.py`) que admite `CrossEncoder` y `transformers` puro con `logits_to_keep=1`.

## Capacidades
- Reranking de pares consulta-documento en segunda etapa (cross-encoder) para pipelines RAG.
- Puntuación consciente de instrucciones (instruction-aware) con etiquetas yes/no calibradas.
- Manejo de indonesio asimétrico: jerga coloquial de WhatsApp y mezcla de idiomas regional.
- Resolución de trampas de contexto largo (needle localization) en documentos extensos.
- Evaluación sobre pools Top-20 en cuatro conjuntos disjuntos de la suite NusaRAG-Bench y TyDiQA-ID.
- Multilingüe limitado a id, jv, su, ms y en.
- Integración directa con `sentence_transformers.CrossEncoder` y con `peft` para el adaptador.
- No se documentan capacidades de generación, tool calling, visión, audio ni modo de razonamiento.

## Casos de uso
- Reranking en pipelines RAG de indonesio: el modelo reordena el Top-20 recuperado por un bi-encoder (por ejemplo, `nusarag-mmbert-embed-onnx` en INT8 ONNX 384d) para mejorar la precisión de la respuesta final en Stage-2.
- Atención al cliente en indonesio coloquial: puntúa consultas con jerga de WhatsApp (por ejemplo, "bpjs pbi mati") frente a fragmentos regulatorios, un escenario donde el reranker ajustado gana 0,2760 nDCG@10 frente a `madebyaris/rerank-indonesia`.
- Búsqueda en contenido regional y con mezcla de códigos: cubre consultas en javanés, sundanés o malayo mezclado con inglés, ganando 0,4954 nDCG@10 frente al cross-encoder indonesio popular.
- Recuperación sobre documentos regulatorios extensos: gestiona ventanas de contexto de 32K y trampas de aguja en documentos largos, con 0,8433 Recall@10 en el conjunto de trampas de contexto largo.
- Evaluación y benchmark interno de RAG: sirve como referencia reproducible sobre pools Top-20 de NusaRAG-Bench y TyDiQA-ID con métricas nDCG@10 y Recall@10.
- Fusión con Stage-1 mediante Reciprocal Rank Fusion: en despliegues empresariales con documentos largos se recomienda combinar las puntuaciones del bi-encoder y del cross-encoder para superar la degradación del reranker en trampas de aguja.
- Filtrado de documentos irrelevantes antes de la generación: el reranker reduce el conjunto de fragmentos entregados al LLM, ahorrando coste de contexto.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre los mismos pools Stage-1 Top-20 (presupuesto de 1.536 tokens para los modelos Qwen3, techo de 512 tokens para `madebyaris/rerank-indonesia`):

| Reranker Stage-2 | `test_asymmetric_slang` (n=500, R@20 techo=0,968) | `test_regional_codemix` (n=500, R@20 techo=0,968) | `test_long_context_traps` (n=300, R@20 techo=0,8667) | `tydiqa_id_validation` (n=565, R@20 techo=0,9841) |
|---|---|---|---|---|
| Stage-1 ONNX 384d (antes de rerank) | 0,8190 nDCG@10 (0,6820 R@1) | 0,8240 nDCG@10 (0,6840 R@1) | 0,6952 nDCG@10 (0,7163 d256) | 0,9396 nDCG@10 (0,8903 R@1) |
| `madebyaris/rerank-indonesia` (512 cap) | 0,5774 nDCG@10 (0,4220 R@1) | 0,3599 nDCG@10 (0,2000 R@1) | 0,4465 nDCG@10 (0,1600 R@1 / 0,8000 R@10) | 0,9703 nDCG@10 (0,9522 R@1) |
| `Qwen/Qwen3-Reranker-0.6B` sin ajustar | 0,9039 nDCG@10 (0,8420 R@1 / 0,9540 R@10) | 0,8921 nDCG@10 (0,8180 R@1 / 0,9560 R@10) | 0,3644 nDCG@10 (0,0833 R@1 / 0,7367 R@10) | 0,9757 nDCG@10 (0,9664 R@1 / 0,9823 R@10) |
| NusaRAG-Qwen3-Reranker-0.6B (Merged FP16) | 0,8534 nDCG@10 (0,7980 R@1 / 0,9140 R@10) | 0,8553 nDCG@10 (0,8000 R@1 / 0,9140 R@10) | 0,4433 nDCG@10 (+0,0789 vs sin ajustar, 0,8433 R@10) | 0,9759 nDCG@10 (0,9646 R@1 / 0,9841 R@10 = 100% techo) |

Las métricas están declaradas con `verified: false` en el model-index: son resultados del autor, no verificados de forma independiente. El autor señala además una penalización de entre -0,0368 y -0,0505 nDCG@10 en pares coloquiales cortos respecto al modelo base sin ajustar con instrucción en inglés por defecto.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 1,2 GB y los pesos fusionados en FP16 son 1,19 GB, por lo que no se infiere más.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible como dato publicado (el modelo base es de 0,6B, pero el autor no lo documenta).
- Opciones de despliegue: `sentence_transformers.CrossEncoder`, `transformers` puro con `logits_to_keep=1` y `peft` para el adaptador; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaRAG-Qwen3-Reranker-0.6B | Nombre 0.6B (exacto no disponible) | 32K (eval. 1.536 tokens) | TyDiQA-ID 0,9759 nDCG@10; trampas largas 0,4433 | apache-2.0 | Hugging Face, 108 descargas |
| `Qwen/Qwen3-Reranker-0.6B` sin ajustar | Nombre 0.6B | 32K (eval. 1.536 tokens) | Slang 0,9039; trampas 0,3644; TyDiQA 0,9757 | No disponible en la información | Hugging Face (modelo base) |
| `madebyaris/rerank-indonesia` | No disponible | 512 tokens | Slang 0,5774; code-mix 0,3599; TyDiQA 0,9703 | No disponible en la información | Hugging Face |
| Stage-1 `nusarag-mmbert-embed-onnx` (bi-encoder) | No disponible | No disponible | Slang 0,8190; code-mix 0,8240; trampas 0,6952 | No disponible en la información | Hugging Face (ONNX INT8 384d) |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan explícitamente; el ajuste sobre datos de实际出发 indonesios puede heredar sesgos del dataset NusaRAG-Bench y TyDiQA.
- Riesgo de alucinación: el modelo no genera texto, solo puntuaciones de relevancia; el riesgo se traslada al generador aguas abajo.
- Limitaciones de contexto: aunque el soporte es de 32K, el autor señala que en documentos largos tipo needle el cross-encoder puede degradarse frente al Stage-1 solo (0,4433 frente a 0,6952 nDCG@10 en trampas), por lo que recomienda fusionar puntuaciones.
- Penalización en pares coloquiales cortos con instrucción por defecto en inglés (entre -0,0368 y -0,0505 nDCG@10 frente al base sin ajustar).
- Restricciones de licencia: Apache 2.0 permite uso comercial; conviene reverificar la licencia del modelo base y de los dataset de entrenamiento.
- Caveat importante: todos los resultados del model-index están marcados como no verificados; el repositorio indica "Alcance del recuento de parámetros sin verificar".

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Stage-1 bi-encoder relacionado: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Modelo comparado: https://huggingface.co/madebyaris/rerank-indonesia
- Paper referenciado por el autor (arXiv:2612.31735): no disponible como URL verificada en la información proporcionada
- Script de inferencia: `inference_example.py` en el repositorio del modelo
