# tahamajs/qwen-2.5-0.5b-sink-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-sink-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Mohammad Taha Majlesi (Hoosha AI / tahamajs) dentro del proyecto NeuralOps "Attention Zoo". El modelo parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente 18 de sus 24 capas de atención por un módulo `SinkAttention` (atención de tipo StreamingLLM con tokens sumidero y caché KV deslizante), conservando 6 capas de atención cuadrática completa como anclas. Tras la cirugía, el modelo se reentrena mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El propósito no es ofrecer un asistente conversacional de producción, sino servir como banco de pruebas reproducible para evaluar atención subcuadrática en un transformer real. El resultado medido es una perplejidad de validación de 49,65 en WikiText-2, frente a 618,03 inmediatamente después de la cirugía (sin destilación), lo que documenta tanto la degradación inicial como la recuperación lograda con 539 pasos de destilación.

Es relevante ahora porque la atención subcuadrática con sumideros es una de las líneas activas para reducir el coste de la caché KV en contextos largos, y este repositorio publica la topología exacta, las métricas intermedias y los pesos de atención (161,50 MB) de forma abierta bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida: 18/24 capas con `SinkAttention` y 6/24 capas con atención cuadrática completa (patrón `hybrid_3_1`, anclas en índices 3, 7, 11, 15, 19, 23) |
| Parámetros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atención) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento de destilación usó `seq_len=512`; la ventana de `SinkAttention` depende de `window_size` y `num_sink_tokens`, no especificados) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; FP16 en los ejemplos de uso) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (161,50 MB), más `config.json`, `tokenizer.json` y `training_metrics.json`; requiere cargar la base Qwen2.5-0.5B y aplicar la cirugía |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (GQA 14:2), con `head_dim=64` y RoPE. Sobre esa base, el adaptador `QwenAttentionAdapter` sustituye las proyecciones de atención por `SinkAttention`, que mantiene la secuencia completa de `hidden_states` para las consultas (Q) pero acumula K/V en caché y la poda a `[primeros num_sink_tokens] ++ [últimos window_size - num_sink_tokens]`, preservando las posiciones absolutas para el enmascarado causal. El módulo declara soporte para causal, bidireccional, cross-attention, GQA y RoPE, y expande automáticamente las cabezas KV 7x cuando es necesario, respetando el contrato de `o_proj` único.

El reentrenamiento es una destilación de conocimiento en dos etapas desde el modelo base, con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineamiento con backbone congelado) ejecutó 163 pasos (54,3 s) con `lm_head` desactivado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 376 pasos (125,8 s) con peso 0,50. En total, 539 pasos en 180,3 s con un pico de VRAM de 11.490 MB en FP16 autocast con parámetros maestros en FP32. La perplejidad causal pasó de 618,03 (etapa 0, sin destilación) a 49,65 en validación de `wikitext-2-raw-v1`.

## Capacidades

- Generación de texto autorregresiva en inglés, con soporte conversacional declarado en el pipeline (`text-generation`).
- Atención causal con ventana deslizante y tokens sumidero, pensada para inferencia en streaming con caché KV acotada.
- Soporte nativo de GQA y RoPE en el módulo de atención sustituido.
- Soporte de atención bidireccional y cross-attention a nivel de módulo (no ejercitado en este checkpoint decoder-only).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite reproducir la comparación entre atención cuadrática completa y `SinkAttention` con una topología híbrida 3:1 concreta, usando la perplejidad en WikiText-2 como métrica de control.
- Validación de técnicas de destilación tras cirugía de atención: las métricas por etapa (618,03 → 49,65 en 539 pasos) sirven como línea base para comparar otras recetas de recuperación (más pasos, otros pesos de pérdida, otros datasets).
- Prototipado de inferencia en streaming con memoria acotada: el mecanismo de poda de caché KV con tokens sumidero es adecuado para experimentar con generación de secuencias largas en GPU de gama baja, aunque el contexto máximo efectivo no está documentado.
- Benchmark de integración con la librería NeuralOps: el repositorio incluye una API de carga en una línea (`load_surgeried_model`) útil para probar el ecosistema de pesos modulares antes de adoptarlo en modelos mayores.
- Docencia y divulgación sobre atención eficiente: al ser un modelo de 0,5B con pesos de atención de 161,50 MB, se puede inspeccionar y modificar en una sola GPU consumer.
- Evaluación de la fidelidad de la destilación por capas: los artefactos `training_metrics.json` y la telemetría publicada permiten estudiar qué capas recuperan peor la representación del modelo original.
- No se recomienda su uso como asistente conversacional en producción: el entrenamiento se limitó a WikiText-2 y no hay evaluación de instrucciones, seguridad ni diálogo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-sink-attention-wikitext2 | wikitext-2-raw-v1 (validation) | Perplejidad | 49,65 |
| qwen-2.5-0.5b-sink-attention-wikitext2 (etapa 0, post-cirugía sin KD) | wikitext-2-raw-v1 | Perplejidad | 618,03 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni la perplejidad del Qwen2.5-0.5B original como referencia directa.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los 0,5B parámetros, más la caché KV; el módulo `SinkAttention` acota la caché a `window_size` tokens, aunque el valor concreto no está publicado.
- VRAM observada en entrenamiento: 11.490 MB de pico con FP16 autocast, parámetros maestros en FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para inferencia; el entrenamiento de destilación cabe en una GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o superior (A100, H100).
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales para inferencia.
- Opciones de despliegue: la carga requiere `transformers` más la cirugía de atención de NeuralOps (`apply_qwen_attention_surgery`) o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato publicado no es GGUF.
- Latencia y throughput: no disponibles. Solo se conocen los tiempos de entrenamiento (180,3 s para 539 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-sink-attention-wikitext2 | 0,5B | No disponible | PPL 49,65 en WikiText-2 (autor, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según especificaciones públicas de Qwen2.5) | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No hay en la información proporcionada resultados de benchmarks de los modelos comparables que permitan establecer una comparación cuantitativa de rendimiento; la única cifra disponible es la perplejidad de este checkpoint.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre WikiText-2 en inglés; no hay evidencia de calidad en otros dominios ni idiomas.
- La perplejidad de 49,65 está declarada por el autor y marcada como no verificada.
- No se especifican `window_size` ni `num_sink_tokens`, por lo que el comportamiento real en secuencias largas no está caracterizado.
- El checkpoint no contiene los pesos completos del modelo: solo `attention_weights.safetensors`; es obligatorio cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar el estado, con `strict=False`.
- Dependencia de la librería NeuralOps y de scripts del repositorio del autor (`qwen_zoo_train_mix`); no hay integración documentada con runtimes de inferencia estándar.
- Riesgo de alucinación no evaluado; el modelo no ha pasado ajuste por instrucciones ni evaluación de seguridad.
- Licencia MIT en este repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al redistribuir.
- El identificador de la cita BibTeX apunta a la organización `Hooshaai`, distinta del espacio de nombres `tahamajs` donde está publicado el repositorio.
- Uso comercial posible según MIT, pero sin garantías de calidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-sink-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
