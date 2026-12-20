# tahamajs/qwen-2.5-0.5b-token-compressed-attention-wikitext2

## Resumen
`tahamajs/qwen-2.5-0.5b-token-compressed-attention-wikitext2` es un checkpoint derivado de Qwen/Qwen2.5-0.5B en el que el autor ha sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por un módulo propio denominado `TokenCompressedAttention`, integrado en el registro de atención de NeuralOps. El objetivo no es un modelo de propósito general nuevo, sino una validación empírica de que una atención subcuadrática basada en compresión de tokens por chunks puede recuperar calidad de lenguaje tras la cirugía mediante destilación de conocimiento en dos etapas.

El modelo mantiene la arquitectura base de Qwen2.5-0.5B (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) y conserva 6 capas de atención cuadrática completa como anclas en los índices `[3, 7, 11, 15, 19, 23]`. Se ha entrenado sobre WikiText-2 (`Salesforce/wikitext`, split de validación) y alcanza una perplejidad de 36,81 en validación, frente a 235,49 inmediatamente después de la cirugía y antes de la destilación.

Es relevante ahora como referencia reproducible de cómo adaptar un transformer causal estándar a mecanismos de atención subcuadráticos sin reentrenar desde cero, y como pieza dentro de los esfuerzos de la comunidad por reducir el coste cuadrático de la atención en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida: 18/24 capas con `TokenCompressedAttention` y 6/24 capas con atención cuadrática completa (patrón `hybrid_3_1`) |
| Parametros totales | 0,5B (modelo base Qwen/Qwen2.5-0.5B; no se declara el recuento exacto tras la cirugía) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors FP16; no se declaran cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 163,48 MB) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B, un transformer causal con GQA (14 cabezas de query y 2 de KV, `head_dim=64`, `hidden_size=896`). Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: se intercalan tres capas con `TokenCompressedAttention` por cada capa de atención cuadrática completa, de modo que las capas 3, 7, 11, 15, 19 y 23 actúan como anclas cuadráticas. El adaptador `QwenAttentionAdapter` gestiona las proyecciones de Qwen2, aplica una expansión automática de cabezas KV de 7x cuando es necesario y respeta el contrato de bypass de una única `o_proj`.

`TokenCompressedAttention` implementa compresión causal de tokens por chunks: la secuencia se divide en bloques de tamaño `chunk_size`; en cada bloque se conservan los `top-k` tokens según una puntuación de importancia definida como `0.5 * ||x|| + learned_score(x) + 0.5 * causal_attn_score(x)`, además del token 0 y los últimos `local_window` tokens del bloque. Los chunks futuros nunca influyen en las selecciones de chunks pasados, lo que preserva la causalidad. El módulo declara soporte para atención causal, bidireccional, cross-attention y GQA nativo, y no declara soporte RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineación con backbone congelado, `lm_head` bypassado) ejecuta 119 pasos en 54,2 s con MSE y coseno sobre estados ocultos por capa (peso 0,25). La etapa 2 (destilación de representaciones multicapa) ejecuta 277 pasos en 125,8 s con peso 0,50. En total, 396 pasos de optimización en 180,3 s, con un pico de VRAM de 15.855 MB en autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades
- Generación de texto causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno según el pipeline declarado (`text-generation`, tags `conversational`).
- Atención subcuadrática con compresión de tokens por chunks, orientada a reducir el coste de atención en secuencias largas.
- Soporte de atención bidireccional, cross-attention y GQA nativo a nivel de módulo.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües limitadas al inglés declarado.
- No se declara etiquetas think ni modo de pensamiento.

## Casos de uso
- Investigación en atención subcuadrática: punto de partida reproducible para comparar `TokenCompressedAttention` frente a atención cuadrática completa en un modelo de 0,5B, con perplejidad medida en WikiText-2 y telemetría de destilación publicada.
- Experimentos de cirugía de atención sobre modelos preentrenados: permite evaluar el coste de adaptar un transformer causal estándar a un mecanismo de atención alternativo sin reentrenar desde cero, usando los 396 pasos y 180 s documentados como referencia.
- Prototipado de modelos ligeros en inglés: el checkpoint ocupa 163,48 MB en safetensors, lo que facilita iterar en entornos de investigación con recursos limitados.
- Evaluación de destilación de conocimiento en dos etapas: los datos de telemetría (PPL pre-KD 235,49, post-KD 36,81, delta -198,67) sirven como caso de estudio para diseñar recetas de alineación con backbone congelado.
- Benchmarking de perplejidad en WikiText-2: el resultado de 36,81 en validación permite comparar directamente con otras variantes de atención del mismo ecosistema NeuralOps.
- Base para fine-tuning posterior en inglés: al mantener la licencia MIT y los pesos del modelo base, puede servir como punto de partida para tareas específicas de generación de texto en inglés dentro de investigación.

## Benchmarks y rendimiento

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-token-compressed-attention-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 36,81 |

El autor declara además la perplejidad inmediatamente posterior a la cirugía y previa a la destilación (etapa 0) en 235,49, con un delta de -198,67 tras la destilación. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de atención pesa 163,48 MB en safetensors FP16 y el modelo base es de 0,5B, por lo que la inferencia en FP16 debería situarse en torno a 1-2 GB de VRAM (estimación orientativa, no declarada por el autor).
- VRAM durante el entrenamiento: pico de 15.855 MB con autocast FP16 y parámetros maestros en FP32, `seq_len=512`, `grad_accum=4`.
- GPU recomendadas: no disponible; el pico de entrenamiento de 15.855 MB indica que el ajuste cabe en GPUs de 16 GB o superiores (por ejemplo, RTX 4090, A100, H100), aunque el autor no especifica modelo concreto.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 16 GB o más para entrenamiento y en GPUs de gama media para inferencia, según la estimación anterior.
- Opciones de despliegue: el autor documenta carga mediante `neuralops.hub.load_surgeried_model` y mediante `transformers` con `apply_qwen_attention_surgery` del repositorio NeuralOps. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-token-compressed-attention-wikitext2 | 0,5B | No disponible | 36,81 (validación) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Otras variantes del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para otras variantes de atención del mismo ecosistema ni para modelos de 0,5B alternativos.

## Limitaciones y advertencias
- El modelo está entrenado y evaluado únicamente en inglés; el soporte multilingüe no está garantizado.
- La perplejidad de 36,81 en WikiText-2 es un resultado declarado por el autor y no verificado (`verified: false` en el model-index).
- El checkpoint contiene únicamente pesos de atención (`attention_weights.safetensors`); es necesario cargar el modelo base Qwen/Qwen2.5-0.5B y aplicar la cirugía de atención antes de cargar los pesos, por lo que no es un checkpoint autónomo.
- La carga requiere código externo del repositorio NeuralOps (`apply_qwen_attention_surgery` o `load_surgeried_model`), lo que introduce dependencia de una librería no estándar.
- No se declaran datos sobre sesgos, riesgo de alucinación ni comportamiento en contextos largos más allá de `seq_len=512` durante el entrenamiento.
- La longitud máxima de contexto soportada no está documentada; el entrenamiento se realizó con `seq_len=512`.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado antes de uso en producción.
- El módulo `TokenCompressedAttention` no declara soporte RoPE, lo que puede afectar a la extrapolación de contexto más allá de la longitud vista en entrenamiento.
- El número de descargas (84) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-token-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
