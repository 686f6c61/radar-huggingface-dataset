# tahamajs/qwen-2.5-0.5b-wgqa-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-wgqa-attention-wikitext2` es un checkpoint experimental publicado por Mohammad Taha Majlesi (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por el módulo `wgqa_attention` (`WeightedGroupedQueryAttention`) del registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo no es ofrecer un modelo de propósito general mejorado, sino servir de banco de pruebas reproducible para arquitecturas de atención subcuadrática con pesos por cabeza KV aprendibles, LoRA, caché KV y enmascarado causal.

La intervención sigue el patrón `hybrid_3_1`: 18 de las 24 capas se reemplazan por `wgqa_attention` mediante `QwenAttentionAdapter` (expansión GQA 14:2 y contrato de `o_proj` único) y 6 capas cuadráticas completas se conservan como anclas en los índices 3, 7, 11, 15, 19 y 23. Tras la cirugía, una destilación de conocimiento en dos etapas sobre WikiText-2 reduce la perplejidad de validación de 35,45 a 11,85 en 440 pasos (180,5 s de entrenamiento). Es relevante ahora porque documenta de forma abierta el coste real de recuperación de un modelo pequeño tras reemplazar su mecanismo de atención, con telemetría de entrenamiento y artefactos de solo 86,28 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de Qwen2.5 con atención `WeightedGroupedQueryAttention` (WGQA) en 18/24 capas y atención cuadrática completa en 6/24 (patrón `hybrid_3_1`) |
| Parametros totales | No disponible en la información proporcionada (modelo base Qwen2.5-0.5B; el repo aloja únicamente pesos de atención de 86,28 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento de destilación usó `seq_len=512` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 86,28 MB) más `config.json`, `tokenizer.json` y `training_metrics.json` |

## Arquitectura y entrenamiento

El módulo `WeightedGroupedQueryAttention` añade pesos de importancia aprendibles por cabeza KV sobre Grouped-Query Attention, manteniendo soporte nativo de GQA, RoPE, atención causal, bidireccional y cruzada, además de operador de atención personalizado. El adaptador `QwenAttentionAdapter` mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con una expansión automática de 7x en cabezas KV cuando es necesario y respeta el contrato de bypass de `o_proj` único. Las capas ancla conservan la atención cuadrática original para limitar el degradado de representaciones.

El entrenamiento es una destilación de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: la etapa 1 (alineación con backbone congelado, `lm_head` en bypass, MSE y coseno por capa con peso 0,25) duró 133 pasos en 54,3 s; la etapa 2 (destilación multi-capa con peso 0,50) duró 307 pasos en 125,9 s. En total, 440 pasos en 180,5 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de 15.660 MB de VRAM en autocast FP16 y parámetros maestros FP32. La perplejidad causal pasó de 35,45 tras la cirugía a 11,85 tras la destilación (delta de -23,60).

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno según el pipeline declarado (`text-generation`, `conversational`).
- Atención causal, bidireccional y cruzada soportadas por el módulo WGQA.
- Soporte nativo de GQA y RoPE dentro del módulo de atención.
- Pesos de importancia aprendibles por cabeza KV y adaptadores LoRA integrados en el módulo.
- Caché KV compatible con decodificación autoregresiva.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir el impacto de sustituir atención cuadrática por WGQA en un modelo de 0,5B con una línea base de perplejidad conocida (35,45 pre-destilación frente a 11,85 post-destilación) y una topología híbrida reproducible.
- Evaluación de técnicas de destilación de conocimiento: la telemetría por etapas (133 y 307 pasos, pesos de MSE/coseno de 0,25 y 0,50) sirve para comparar estrategias de recuperación tras cirugía de atención.
- Desarrollo de módulos de atención en NeuralOps: el repo actúa como referencia de integración del `QwenAttentionAdapter` y del contrato de `o_proj` único para validar nuevos módulos del `ATTENTION_REGISTRY`.
- Benchmarking de perplejidad en WikiText-2: útil como punto de control para pipelines de evaluación de modelos pequeños en tareas de modelado de lenguaje causal.
- Docencia y prototipado de arquitecturas híbridas: el patrón `hybrid_3_1` con capas ancla en índices concretos permite estudiar el equilibrio entre coste computacional y calidad de representación.
- Pruebas de despliegue ligero: al requerir solo 86,28 MB de pesos de atención sobre el modelo base, es adecuado para experimentos en GPU de consumo y para validar flujos de carga con la API `load_surgeried_model` de NeuralOps.

## Benchmarks y rendimiento

| Metrica | Dataset | Split | Valor | Verificado |
|---|---|---|---|---|
| Perplejidad (WikiText-2 Validation Perplexity) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 11,85 | No |

Datos internos de entrenamiento declarados por el autor: perplejidad causal pre-KD de 35,45 (etapa 0, zero-shot tras la cirugía), delta de -23,60, 440 pasos totales en 180,5 s y pico de 15.660 MB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento de destilación alcanzó un pico de 15.660 MB con autocast FP16 y parámetros maestros FP32.
- GPU recomendadas: no disponible; el pico de entrenamiento de ~15,7 GB es compatible con GPU de 16 GB o superiores (por ejemplo, A100, H100 o RTX 4090 en configuraciones de 24 GB).
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16 GB o más para el flujo de entrenamiento documentado; para inferencia del modelo base de 0,5B no se aportan cifras.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) aplicando `apply_qwen_attention_surgery` y cargando `attention_weights.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-wgqa-attention-wikitext2` | Base 0,5B (solo pesos de atención de 86,28 MB) | No disponible (`seq_len=512` en entrenamiento) | 11,85 (validation) | MIT | Hugging Face, 78 descargas |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otras variantes del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a alternativas de la misma categoría más allá del modelo base citado.

## Limitaciones y advertencias

- El checkpoint contiene únicamente pesos de atención (`attention_weights.safetensors`); es obligatorio partir de `Qwen/Qwen2.5-0.5B` y aplicar la cirugía `hybrid_3_1` antes de cargar los pesos con `strict=False`.
- La evaluación se limita a perplejidad en WikiText-2; no hay datos de MMLU, HumanEval, GSM8K ni otras tareas, por lo que el rendimiento en uso general no está caracterizado.
- El resultado de perplejidad está marcado como no verificado (`verified: false`) en el model-index.
- Idioma soportado únicamente inglés; no hay evidencia de capacidades multilingües.
- El entrenamiento de destilación se realizó con `seq_len=512`, por lo que el comportamiento en contextos más largos no está validado.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-0.5B, no evaluados en esta ficha.
- Licencia MIT declarada en el repo, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe revisarse antes de uso comercial.
- El autor cita el repositorio como `Hooshaai/qwen-2.5-0.5b-wgqa-attention-wikitext2` en la sección de citación, mientras que el ID publicado es `tahamajs/qwen-2.5-0.5b-wgqa-attention-wikitext2`; conviene verificar cuál es la referencia canónica.
- El modelo tiene 78 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-wgqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
