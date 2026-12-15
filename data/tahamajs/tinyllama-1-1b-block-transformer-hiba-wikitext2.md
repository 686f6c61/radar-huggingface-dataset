# tahamajs/tinyllama-1.1b-block-transformer-hiba-wikitext2

## Resumen

TinyLlama-1.1B BlockTransformerHIBA (WikiText-2) es un checkpoint quirúrgico derivado de TinyLlama/TinyLlama_v1.1, publicado por el autor tahamajs dentro del proyecto NeuralOps (Attention Surgery Zoo). El modelo sustituye la atención densa estándar por un operador jerárquico denominado BlockTransformerHIBA en 17 de las 22 capas del decoder, manteniendo 5 capas de atención cuadrática como anclas. El objetivo es explorar mecanismos de atención subcuadrática y adaptativa sobre un transformer LLaMA de 1.1B parámetros sin reentrenar el modelo completo.

La relevancia de este checkpoint es metodológica: no busca ser un modelo de producción, sino un artefacto reproducible de investigación sobre cirugía de atención y destilación de conocimiento. El autor reporta una perplejidad de 22.01 en WikiText-2 (validación) tras un proceso de destilación de dos etapas, frente a 231.91 en el estado previo a la destilación y 8.73 del modelo profesor original. El artefacto serializado ocupa 310.80 MB en safetensors FP16, lo que supone una reducción del 85.2% respecto a los pesos FP16 completos del modelo base.

El modelo está orientado a generación de texto en inglés, se distribuye bajo licencia MIT y se carga mediante la librería `neuralops` en lugar de las librerías estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder LLaMA (22 capas, hidden_size=2048, 32Q:4KV GQA, head_dim=64, sin bias) con operador BlockTransformerHIBA en 17/22 capas |
| Parametros totales | 1.1B (modelo base TinyLlama_v1.1); el artefacto quirúrgico guarda solo 265 tensores de atención y layernorms entrenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en FP16 safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, 310.80 MB) + surgical_manifest.json |
| Libreria de carga | neuralops (no transformers) |
| Modelo base | TinyLlama/TinyLlama_v1.1 |
| Dataset de evaluacion | Salesforce/wikitext (wikitext-2-raw-v1, validation) |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama/TinyLlama_v1.1, un decoder LLaMA de 22 capas con hidden_size=2048, atención GQA con ratio 32:4 (8:1) y head_dim=64. Sobre esa base, el autor aplica una cirugía de atención que reemplaza el mecanismo denso por BlockTransformerHIBA en 17 de las 22 capas, siguiendo un patrón `hybrid_3_1`. Las 5 capas restantes ([3, 7, 11, 15, 19]) se mantienen como anclas cuadráticas. Los MLPs, `embed_tokens` y `lm_head` permanecen congelados y no se incluyen en el artefacto serializado.

BlockTransformerHIBA implementa una atención jerárquica por bloques: atención densa intra-bloque y atención dispersa top-k inter-bloque hacia bloques no locales, combinadas mediante un único softmax sobre la concatenación de puntuaciones intra e inter. El entrenamiento se realizó mediante destilación de conocimiento en dos etapas (66 pasos en la etapa 1, 155 en la etapa 2; 221 pasos totales) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 18381 MB y una duración total de 150.4 segundos. No se especifican el número de tokens de entrenamiento ni la composición del dataset de destilación.

## Capacidades

- Generación de texto autoregresiva en inglés (tarea causal language modeling).
- Razonamiento y comprensión de lenguaje básicos heredados del modelo base TinyLlama-1.1B, aunque degradados por la cirugía de atención y la destilación parcial.
- Evaluación de mecanismos de atención subcuadrática y adaptativa en un entorno reproducible.
- Carga modular mediante la API `neuralops.hub.load_surgeried_model`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar BlockTransformerHIBA frente a atención densa en un modelo LLaMA de 1.1B, dado que el autor publica el manifiesto quirúrgico y las métricas de destilación.
- Experimentos de destilación de conocimiento: el par de métricas pre-KD (231.91) y post-KD (22.01) permite estudiar la eficacia de la destilación en dos etapas sobre capas de atención modificadas.
- Benchmarking de perplejidad en WikiText-2: útil como punto de comparación para nuevas variantes del zoo de atención del proyecto NeuralOps.
- Auditoría de artefactos quirúrgicos: el `surgical_manifest.json` (schema_version=neuralops.surgery/v2, 265 tensores) permite validar pipelines de cirugía de modelos y verificar la integridad de los pesos guardados.
- Prototipado de despliegues ligeros: con 310.80 MB de pesos FP16, el artefacto cabe en GPUs de consumo y sirve para probar flujos de carga modular antes de escalar a modelos mayores.
- Docencia y formación: ejemplo práctico de cómo modificar la atención de un transformer sin reentrenar el modelo completo, con telemetría de entrenamiento publicada (221 pasos, 150.4 s, 18381 MB de VRAM pico).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (TinyLlama_v1.1) | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Perplejidad WikiText-2 (wikitext-2-raw-v1, validation) | 8.73 | 231.91 | 22.01 | -209.90 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 310.80 MB en FP16, por lo que la inferencia completa (pesos + activaciones + KV cache) es viable en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base de 1.1B en FP16; el autor entrenó en una RTX 3090 (24 GB) con 18381 MB de pico.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se publican mediciones específicas.
- Opciones de despliegue: la model card solo documenta carga mediante `neuralops.hub.load_surgeried_model`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyllama-1.1b-block-transformer-hiba-wikitext2 | 1.1B (17/22 capas modificadas) | no disponible | 22.01 (post-KD) | MIT | Hugging Face (libreria neuralops) |
| TinyLlama/TinyLlama_v1.1 (profesor) | 1.1B | 2048 | 8.73 (segun el autor) | Apache 2.0 | Hugging Face (transformers) |
| Otras variantes del zoo NeuralOps | no disponible | no disponible | no disponible | MIT (proyecto) | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad post-KD (22.01) sigue siendo muy superior a la del modelo profesor (8.73), lo que indica una degradación sustancial de la calidad del lenguaje.
- El modelo solo está entrenado y evaluado en inglés; no hay evidencia de capacidades multilingües.
- La carga requiere la librería `neuralops`, no compatible de forma estándar con `transformers`, lo que limita su integración en pipelines convencionales.
- El artefacto contiene solo pesos de atención y layernorms quirúrgicos; es necesario el modelo base TinyLlama_v1.1 para reconstruir el modelo completo.
- No hay datos publicados sobre sesgos, tasas de alucinación, longitud de contexto efectiva tras la cirugía ni comportamiento en tareas de razonamiento o código.
- El autor declara los resultados como no verificados (`verified: false` en el model-index).
- La licencia MIT permite uso comercial, pero el modelo base TinyLlama_v1.1 tiene su propia licencia (Apache 2.0) que debe respetarse.
- No se documentan opciones de cuantización ni compatibilidad con motores de inferencia de producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/tinyllama-1.1b-block-transformer-hiba-wikitext2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación BlockTransformerHIBA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama_v1.1
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
