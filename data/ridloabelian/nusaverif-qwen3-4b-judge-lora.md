# ridloabelian/nusaverif-qwen3-4b-judge-lora

## Resumen

NusaVerif-Qwen3-4B-Judge-LoRA es un adaptador LoRA (QLoRA de 4 bits) publicado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion especifica es actuar como juez de fidelidad (groundedness judge) a nivel de afirmacion y como reescritor de respuestas fundamentadas dentro de un pipeline RAG para bahasa indonesio. Forma parte de la Stage 2 de la pipeline NusaVerif, integrada en la llamada NusaStack Trilogy (TamengNusa, NusaRAG y NusaVerif).

El modelo recibe un contexto de referencia (Konteks Rujukan) junto con una respuesta generada y emite un objeto JSON estricto con un veredicto de fidelidad, una puntuacion numerica, los fragmentos alucinados con su tipologia de error y una reescritura corregida. Resuelve el problema de la deteccion fina de alucinaciones en sistemas RAG en indonesio y lenguas regionales, donde los jueces genericos tienden a producir veredictos poco estructurados y a dejar pasar distorsiones numericas o temporales sutiles.

El adaptador tiene un tamano de repositorio de 0,1 GB, se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia en modo no-thinking. Su relevancia actual radica en que convierte un modelo denso de 4B en un verificador con esquema tipado y alta exhaustividad en la deteccion de alucinaciones, sin necesidad de un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4-bit NF4) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 sobre proyecciones q/k/v/o/gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; entrenado con ejemplos de hasta 3.052 tokens y prompt max_length=2800 en evaluacion |
| Tipos de cuantizacion | base en 4-bit NF4 durante el entrenamiento QLoRA; cuantizaciones de inferencia no especificadas en la model card |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA de 4 bits en formato NF4 con rango r=16, lora_alpha=32, lora_dropout=0.05 y aplicacion sobre todas las proyecciones lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El modelo base es un transformer decoder-only denso de 4B parametros de la familia Qwen3-Instruct-2507. La inferencia se realiza con enable_thinking=False y mascara de perdida solo sobre el turno del asistente (assistant-only loss masking).

El entrenamiento utilizo el 100% de llm_sft_train.jsonl, con 2.400 filas (1.600 de contexto estandar y 800 de contexto largo de hasta 3.052 tokens), sin descartar ejemplos por longitud (skipped_too_long = 0). Se ejecuto en una unica GPU NVIDIA L4 durante 5.282,7 segundos, con 150 pasos de optimizador y una perdida media final de 0,1404. No se documentan fases de RLHF o DPO; el ajuste es supervisado sobre el dataset ridloabelian/nusaverif-bench.

## Capacidades

- Deteccion de alucinaciones a nivel de afirmacion en respuestas RAG, con veredicto entre faithful, numeric_or_temporal_hallucination, contradiction_negation y unsupported_fabrication.
- Emision de un objeto JSON estricto con los campos verdict, faithfulness_score, hallucinated_spans y corrected_answer.
- Atribucion tipada de errores en seis categorias: numeric_distortion, temporal_error, legal_citation_fabrication, negation_inversion, entity_swap y unsupported_extrinsic.
- Localizacion de fragmentos alucinados con texto literal y justificacion breve en indonesio fundamentada en el contexto de referencia.
- Reescritura de respuestas (grounded answer rewriter) limitada estrictamente a lo soportado por el contexto.
- Capacidad multilingue limitada a indonesio, javanés, sundanés e ingles.
- No soporta vision, audio ni modo thinking (se entrena y evalua con enable_thinking=False).
- Soporte de tool calling o function calling: no disponible en la model card.

## Casos de uso

- Verificacion de respuestas en pipelines RAG en indonesio: el modelo se coloca como etapa posterior al generador para comprobar que cada afirmacion esta soportada por los documentos recuperados y emitir un veredicto tipado.
- Deteccion de alucinaciones numericas y temporales en dominios administrativos o legales: distingue distorsiones de cifras y fechas frente a invenciones de citas legales, lo que permite priorizar revisiones humanas.
- Reescritura automatica de respuestas no fundamentadas: el campo corrected_answer ofrece una version minima soportada por el contexto, util para regenerar la salida sin intervencion manual.
- Control de calidad en atencion al cliente automatizada: permite filtrar respuestas de un chatbot que contradigan la base de conocimiento antes de mostrarlas al usuario.
- Evaluacion offline de sistemas RAG: sirve como juez automatico para medir fidelidad de un generador sobre lotes de pares contexto-respuesta, con puntuaciones continuas y localizacion de errores.
- Auditoria de contenido multilingue en Indonesia: cubre indonesio, javanés y sundanés, adecuado para bases documentales regionales que combinan lenguas.
- Integracion en pipelines de validacion estructurada: al emitir JSON estricto en el 99,67% de los casos, encaja en sistemas que consumen la salida de forma programatica sin parseo tolerante.

## Benchmarks y rendimiento

Evaluacion sobre 300 clusters no vistos de llm_sft_eval.jsonl (100 de contexto largo y 200 estandar), con enable_thinking=False, decodificacion greedy y max_new_tokens=400.

| Metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaVerif-Qwen3-4B-Judge-LoRA | Delta |
|---|---:|---:|---:|
| Validez JSON bruta (raw_json_valid_rate) | 1,0000 | 0,9967 | -0,0033 |
| Esquema estricto y taxonomia tipada (strict_raw_json_rate) | 0,0000 | 0,9967 | +0,9967 |
| Macro-F1 de veredicto binario | 0,9095 | 0,9950 | +0,0855 |
| Macro-F1 de veredicto en 4 clases | 0,0000 | 0,9498 | +0,9498 |
| Exhaustividad de alucinaciones (hallucination_recall) | 0,8503 | 1,0000 | +0,1497 |
| Especificidad en respuestas fieles (faithful_specificity) | 0,9673 | 0,9869 | +0,0196 |
| Token-F1 de frases alucinadas (span_phrase_f1) | 0,7870 | 0,9819 | +0,1949 |
| Macro-F1 de atribucion de 6 tipos de error | 0,0000 | 0,9452 | +0,9452 |
| MAE de la puntuacion de fidelidad (menor es mejor) | 0,1348 | 0,0160 | -0,1188 (8,4x) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-4B-Instruct-2507 en precision completa requiere aproximadamente 8-9 GB de VRAM; en 4 bits, alrededor de 2,5-3 GB.
- El adaptador LoRA anade un consumo marginal (repositorio de 0,1 GB).
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se cuantice el modelo base.
- GPU recomendadas para produccion: NVIDIA L4 (usada en entrenamiento), A10G, A100 o H100 para lotes grandes.
- Despliegue posible con transformers + peft, vLLM (con soporte de adaptadores LoRA), TGI o llama.cpp si se fusiona el adaptador en un GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo requirio 5.282,7 s en una L4 para 150 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaVerif-Qwen3-4B-Judge-LoRA | 4B (base) + adaptador | hasta ~3.052 tokens en entrenamiento | Juez de fidelidad RAG tipado en indonesio | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Instruct-2507 sin ajustar | 4B | no disponible | Generacion general y JSON valido, sin taxonomia tipada | apache-2.0 | Hugging Face |
| Jueces genericos de alucinacion (p. ej. variantes de Llama o Mistral ajustadas) | 7B-8B tipicamente | variable | Deteccion binaria de alucinaciones, no especificos de indonesio | variable | Hugging Face |

La comparativa se limita a lo documentado en la model card; no se dispone de datos de benchmarks de terceros para una comparacion cuantitativa mas amplia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 como base.
- Entrenado y evaluado con enable_thinking=False; el uso con modo thinking no esta validado.
- Cobertura linguistica limitada a indonesio, javanés, sundanés e ingles; el rendimiento fuera de estas lenguas no esta documentado.
- El 0,33% de las salidas no cumple el esquema JSON estricto segun la evaluacion, por lo que en produccion conviene validar y reintentar.
- Riesgo de alucinacion residual en el propio juez: la reescritura corrected_answer puede introducir contenido no soportado si el contexto es ambiguo o incompleto.
- La evaluacion se realiza sobre 300 clusters del propio dataset nusaverif-bench, lo que puede no reflejar dominios externos.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-4B-Instruct-2507.
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-qwen3-4b-judge-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
