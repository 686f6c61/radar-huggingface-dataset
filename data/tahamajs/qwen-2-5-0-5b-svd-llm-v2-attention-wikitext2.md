# tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención del decodificador por una capa de atención factorizada mediante SVD (`svd_llm_v2_attention`), extraída del registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo no es tanto ofrecer un modelo de producción como validar una técnica de cirugía arquitectónica: reemplazar atención cuadrática por una variante subcuadrática factorizada en matrices U, Sigma y V^H con adaptadores LoRA entrenables, y comprobar si un proceso de destilación de conocimiento en dos etapas recupera la perplejidad.

El modelo mantiene el tokenizador y la configuración base de Qwen2.5-0.5B (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, 24 capas), pero solo 18 de las 24 capas usan la atención SVD; las 6 restantes (índices 3, 7, 11, 15, 19 y 23) conservan atención cuadrática completa como anclas. El repositorio pesa 0,1 GB y contiene únicamente los pesos de atención (`attention_weights.safetensors`, 89,03 MB), no un modelo completo listo para cargar con `transformers`.

Su relevancia es metodológica: documenta de forma transparente la telemetría de recuperación tras la cirugía (perplejidad de 242.621,87 antes de destilación y 185,32 después en WikiText-2) y publica el código de aplicación de la cirugía, lo que permite reproducir el experimento y evaluar variantes de atención subcuadrática sobre un backbone pequeño y asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida: 18/24 capas con `svd_llm_v2_attention` (SVD factorizada + LoRA) y 6/24 capas con atención cuadrática completa |
| Parametros totales | No disponible (el repo solo contiene pesos de atención de 89,03 MB; el backbone base es Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; el contexto nativo del backbone Qwen2.5-0.5B no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de carga usa FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 89,03 MB), más `config.json`, `tokenizer.json` y `training_metrics.json` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B, un transformer decoder-only con GQA (14 cabezas de consulta y 2 de clave/valor, `head_dim=64`, `hidden_size=896`, 24 capas). La modificación consiste en una "cirugía" de atención con patrón `hybrid_3_1`: se sustituyen 18 de las 24 capas por `SVDLLMV2Attention`, una capa que factoriza las proyecciones de atención en buffers explícitos U, Sigma y V^H y añade adaptadores LoRA entrenables para recuperar capacidad. Las capas en los índices 3, 7, 11, 15, 19 y 23 se mantienen con atención cuadrática completa como anclas. El `QwenAttentionAdapter` mapea las proyecciones de `Qwen2Attention` con expansión automática 7x de cabezas KV cuando es necesario y respeta el contrato de un único `o_proj`.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 0 (post-cirugía, sin entrenar) arroja una perplejidad causal de 242.621,87. La etapa 1 (alineamiento con backbone congelado) ejecuta 120 pasos en 54,5 s con `lm_head` bypassado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación multi-capa de representaciones) ejecuta 273 pasos en 125,5 s con MSE + coseno por capa con peso 0,50. En total, 393 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando una perplejidad final de 185,32. El pico de VRAM fue de 18.045 MB con autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades

- Generación de texto autoregresiva causal en inglés, heredada del backbone Qwen2.5-0.5B.
- Soporte declarado de atención causal, bidireccional y cross-attention en la capa `SVDLLMV2Attention`.
- Soporte nativo de GQA en la capa de atención factorizada.
- Operador de atención personalizado (`is_custom_attention`).
- Capacidad de tool calling, agentes y razonamiento multi-paso: no verificada en esta ficha; el modelo es un experimento de atención sobre un backbone de 0,5B y no se documentan estas capacidades.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: el modelo sirve como banco de pruebas reproducible para medir cómo afecta la sustitución de atención cuadrática por SVD factorizada a la perplejidad, comparando el patrón `hybrid_3_1` con otras configuraciones del registro `ATTENTION_REGISTRY`.
- Validación de técnicas de destilación de conocimiento: la telemetría de dos etapas (alineamiento con backbone congelado y destilación multi-capa) permite estudiar qué estrategia de recuperación funciona mejor tras una cirugía arquitectónica agresiva.
- Experimentos de eficiencia de memoria en GPUs pequeñas: con 89 MB de pesos de atención y un backbone de 0,5B, el modelo cabe en GPUs de consumo y permite iterar rápidamente sobre variantes de atención.
- Docencia y divulgación sobre cirugía de modelos: el código de `apply_qwen_attention_surgery` y el patrón `hybrid_3_1` son un ejemplo didáctico de cómo reemplazar módulos internos de un transformer sin reentrenar desde cero.
- Evaluación de adaptadores LoRA para recuperación de capacidad: los adaptadores entrenables de la capa SVD permiten estudiar cuánta capacidad se recupera con pocos parámetros adicionales.
- Base para prototipos de generación de texto en inglés de bajo coste: aunque la perplejidad de 185,32 es alta, el modelo puede usarse en demos internas de generación de texto donde el objetivo sea validar el pipeline NeuralOps, no la calidad final.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| `qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` | WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 185,32 |
| Mismo modelo, etapa 0 (post-cirugía, sin destilar) | WikiText-2 (`wikitext-2-raw-v1`, validation) | Perplejidad | 242.621,87 |

El autor declara únicamente la perplejidad de validación en WikiText-2 (185,32) y la perplejidad previa a la destilación (242.621,87). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó un pico de 18.045 MB con FP16 y parámetros maestros en FP32, lo que sugiere que la inferencia en FP16 cabe holgadamente en GPUs de 16-24 GB.
- GPU recomendadas: no disponibles en la ficha; por el tamaño del backbone (0,5B) y los 89 MB de pesos de atención, cabría en RTX 4090, A100 o H100, aunque no se documenta ningún requisito concreto.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 8-16 GB en FP16, aunque no se confirma en la información disponible.
- Opciones de despliegue: la carga documentada es mediante `transformers` + `apply_qwen_attention_surgery` + `safetensors`, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento tardó 180,4 s en 393 pasos con `seq_len=512`, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` | No disponible (backbone 0,5B) | No disponible | PPL WikiText-2: 185,32 | MIT | Hugging Face, 271 descargas |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otras variantes del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (según el repo) | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La perplejidad de 185,32 en WikiText-2 es muy alta para un modelo de 0,5B, lo que indica que la cirugía y la destilación solo recuperan parcialmente la capacidad del backbone original; no es un modelo apto para producción sin una evaluación adicional.
- El repositorio contiene únicamente pesos de atención (`attention_weights.safetensors`), no un modelo completo; es obligatorio aplicar la cirugía con `apply_qwen_attention_surgery` sobre `Qwen/Qwen2.5-0.5B` antes de cargar los pesos.
- El modelo está entrenado y etiquetado solo en inglés; no hay evidencia de capacidades multilingües.
- El contexto de entrenamiento fue de 512 tokens; no se documenta el contexto efectivo de inferencia ni su comportamiento con secuencias más largas.
- Riesgo de alucinación: no evaluado en la información disponible; dado el tamaño del backbone y la perplejidad, es previsible un riesgo alto.
- Sesgos conocidos: no documentados en la ficha.
- Licencia MIT: permite uso comercial, pero el modelo es un experimento de investigación y no se ofrece ninguna garantía de calidad.
- El modelo está vinculado a la librería `neuralops`, poco extendida; la integración con ecosistemas estándar (vLLM, llama.cpp, Ollama) no está documentada.
- La fecha de creación (2026-11-11) y actualización (2026-12-19) son posteriores a la fecha habitual de publicación de Qwen2.5; conviene verificar la procedencia y reproducibilidad del checkpoint antes de usarlo en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
