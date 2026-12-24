# tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental de Qwen/Qwen2.5-0.5B en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por un módulo denominado `svd_llm_v2_attention` (clase `SVDLLMV2Attention`), perteneciente al registro `ATTENTION_REGISTRY` del framework NeuralOps. El autor es `tahamajs` (Hoosha AI, colectivo de investigación de ML open source), y el checkpoint forma parte de la Attention Surgery Zoo de Hoosha AI, un banco de pruebas controlado para comparar arquitecturas de atención.

El modelo no busca ser un asistente generalista, sino servir como punto de medida en un experimento reproducible sobre atención subcuadrática con descomposición SVD: la atención se factoriza en buffers explícitos U, Sigma y V^H con adaptadores LoRA de recuperación entrenables. Tras el reemplazo, la perplejidad en WikiText-2 era de 242.621,87; la destilación de conocimiento en dos fases la reduce a 185,32, un resultado que sigue siendo muy superior (peor) que el del modelo base y que debe interpretarse como telemetría del experimento, no como rendimiento pareado.

Es relevante ahora por su valor metodológico: publica pesos de atención aislados (89,03 MB en safetensors), configuración de la cirugía, métricas de entrenamiento y un leaderboard comparativo de variantes, todo bajo licencia MIT, lo que permite reproducir la cirugía sobre el modelo base con `transformers` y alojar el experimento en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con atención híbrida: 18/24 capas con `svd_llm_v2_attention` (factorización SVD con adaptadores LoRA) y 6/24 capas de atención cuadrática completa en los índices 3, 7, 11, 15, 19 y 23 (patrón `hybrid_3_1`) |
| Parametros totales | No disponible en la información proporcionada; el modelo base Qwen2.5-0.5B dispone de 0,49 mil millones (dato del modelo base, no declarado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento de destilación usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible; los artefactos se publican en FP16 con parámetros maestros en FP32 durante el entrenamiento |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (89,03 MB), más `config.json`, `tokenizer.json` y `training_metrics.json`; requiere aplicar la cirugía sobre Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El checkpoint conserva el esqueleto de Qwen/Qwen2.5-0.5B (hidden_size 896, 14 cabezas de consulta, 2 cabezas KV, head_dim 64, GQA) y sustituye el módulo de atención en 18 de sus 24 capas mediante `QwenAttentionAdapter`, que aplica una expansión 7x de cabezas KV cuando es necesario y mantiene el contrato de proyección única `o_proj`. El módulo `SVDLLMV2Attention` declara soporte causal autorregresivo, bidireccional, cross-attention y GQA nativo; el operador de atención es personalizado (`is_custom_attention: Yes`).

El entrenamiento es una destilación de conocimiento en dos fases desde el modelo base: una primera fase de alineación con backbone congelado (120 pasos, 54,5 s; `lm_head` omitido, pérdida MSE y coseno sobre estados ocultos por capa con peso 0,25) y una segunda de destilación multi-capa (273 pasos, 125,5 s; MSE y coseno por capa con peso 0,50). En total, 393 pasos de optimización en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parámetros maestros FP32 y un pico de VRAM de 18.045 MB. No se informa de RLHF, DPO ni de volumen de tokens propiedad; los datos declarados son WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) y el registro de métricas `Hooshaai/neuralops-results`.

## Capacidades

- Generación de texto causal autorregresiva en inglés (pipeline `text-generation`), limitada por la calidad del checkpoint destilado.
- Soporte de atención bidireccional y cross-attention a nivel de módulo, útil para experimentos de arquitectura más allá del uso generativo.
- Soporte nativo de GQA y de operador de atención personalizado.
- No se documenta soporte de tool calling, function calling, agentes, modo razonamiento ni visión.
- Capacidad multilingüe no disponible: el checkpoint declara únicamente inglés.
- Etiquetas think: la model card no las menciona ni documenta un modo de razonamiento explícito.

## Casos de uso

- Estudio comparativo de atención subcuadrática: cargar el checkpoint con `load_surgeried_model` de NeuralOps y evaluar su perplejidad frente a las demás variantes del Attention-Zoo Leaderboard con el mismo protocolo (WikiText-2, split de validación).
- Investigación académica sobre factorización SVD en capas de atención: el módulo expone buffers U, Sigma y V^H, lo que permite analizar el espectro singular efectivo y la recuperación vía adaptadores LoRA.
- Reproducción de experimentos de destilación de conocimiento: los hiperparámetros, pasos y tiempo de cada fase están publicados, lo que facilita replicar el pipeline de dos etapas sobre pequeños modelos.
- Virola para pruebas de integración de framework: al pesar 89 MB en safetensors de atención, sirve para validar pipelines de carga quirúrgica, checkpoints parciales y `strict=False` en entornos CI.
- Prototipado con presupuesto de memoria muy reducido: junto con el base de 0,5B cabe en GPUs de consumo y permite generar texto de prueba en línea de comandos para demostraciones internas.
- Punto de partida para fine-tuning de operadores de atención: su licencia MIT y la separación entre pesos de atención y del modelo base facilitan experimentar con variantes híbridas (por ejemplo, cambiar el patrón `hybrid_3_1` a otros ratios).
- Auditoría de métricas y telemetría: servir el repo junto a `training_metrics.json` para revisar reproducibilidad y comparar deltas de perplejidad pre- y post-destilación en informes internos.

## Benchmarks y rendimiento

| Benchmark | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Causal Language Modeling | wikitext-2-raw-v1 (validación) | Perplejidad | 185,32 | No |
| Causal Language Modeling (baseline pre-KD, Stage 0) | wikitext-2-raw-v1 (validación) | Perplejidad | 242.621,87 | No |
| Delta de perplejidad (Stage 0 → final) | wikitext-2-raw-v1 (validación) | Perplejidad | -242.436,55 | No |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible. Las cifras anteriores proceden del `model-index` y de la telemetría del autor y están marcadas como no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; durante el entrenamiento de destilación con FP16 y maestros FP32 el pico fue de 18.045 MB, con `seq_len=512`.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento cupo en una GPU de aproximadamente 24 GB con los ajustes indicados (`grad_accum=4`, `seq_len=512`).
- GPU de consumo: no confirmado; los artefactos de atención suman 89,03 MB, aunque la inferencia requiere cargar además el modelo base Qwen/Qwen2.5-0.5B.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` (API universal del hub) y el flujo manual con `AutoModelForCausalLM.from_pretrained` sobre Qwen/Qwen2.5-0.5B más `apply_qwen_attention_surgery(model, attn_key="svd_llm_v2_attention", pattern="hybrid_3_1")` y carga de `attention_weights.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Perplejidad WikiText-2 (validación) | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | Transformer causal, atención cuadrática | No disponible en esta ficha | No disponible en esta ficha | Licencia de Qwen2.5 (no es MIT) | Publicado |
| tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2 | Atención híbrida 18 capas SVD + 6 cuadráticas | No disponible | 185,32 (no verificado) | MIT | Publicado |
| Otras variantes de Attention Zoo | Varios operadores de atención sobre Qwen2.5-0.5B | No disponible | Consultar leaderboard | MIT (según el repo) | Publicado en el leaderboard |
| Modelos comparables con atención lineal tipo Mamba/S4 | SSM o híbridos | No disponible | No disponible | Varias | No disponible en esta búsqueda |

## Limitaciones y advertencias

- La perplejidad de 185,32 en WikiText-2 es muy elevada para un modelo de 0,5B y es un valor declarado sin verificar; el uso principal es experimental y no de producción.
- El reemplazo de atención provoca una degradación severa (pre-KD PPL de 242.621,87), lo que evidencia que la recuperación mediante LoRA y destilación es limitada.
- Los metadatos del autor admiten distinto tratamiento (`supports_rope: N/A` frente a la arquitectura Qwen2 con RoPE del base), por lo que la integración puede requerir indicadores de posición externos y no está garantizada la paridad con el modelo original.
- No hay evaluación de sesgos, alucinación ni seguridad; el entrenamiento se limita a WikiText-2 y a la destilación desde el base.
- Cobertura de idiomas limitada a inglés; el modelo no documenta soporte multilingüe.
- No se documenta compatibilidad con servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que impide su despliegue directo como servicio HTTP.
- El tokenizador (`tokenizer.json`, 10,89 MB) y la configuración se publican en el repo, pero el modelo base y las capas no reemplazadas deben obtenerse por separado de Qwen/Qwen2.5-0.5B, sujetas a la licencia del modelo base.
- La licencia MIT aplica al repo publicado; conviene revisar la licencia del modelo base antes de redistribuir un modelo combinado.
- La documentación indica que el core humano cubre diseño experimental, arquitectura y evaluación, mientras que la documentación y el formato son fruto de asistencia por IA (AIP-2); revisar con cautela afirmaciones técnicas no verificadas.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones directas con modelos equivalentes publicadas en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de métricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
