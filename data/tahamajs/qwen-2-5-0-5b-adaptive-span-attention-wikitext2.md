# tahamajs/qwen-2.5-0.5b-adaptive-span-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adaptive-span-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` publicado por el autor tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo aplica una "cirugía de atención": sustituye 18 de las 24 capas de atención del decoder original (75%) por el operador `AdaptiveSpanAttention` de la librería NeuralOps, manteniendo 6 capas con la atención GQA nativa de Qwen2 como anclas de recuperación contextual. El resultado se somete después a una destilación de conocimiento en dos etapas sobre WikiText-2.

El objetivo del experimento es evaluar si una topología híbrida de atención subcuadrática/adaptativa puede preservar la calidad de un modelo causal compacto de 0,5B parámetros tras la sustitución de sus bloques de atención. El modelo base tiene 494 millones de parámetros, 24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 cabezas KV (GQA), con RoPE. El checkpoint resultante declara 535.364.476 parámetros en los metadatos del Hub y un tamaño de repositorio de 1,3 GB.

Es relevante como referencia metodológica para investigadores que trabajan en atención eficiente, destilación de representaciones y cirugía de arquitecturas, no como modelo listo para producción: la perplejidad declarada en WikiText-2 (291,76) sigue muy por encima de la del profesor (15,38), lo que indica que la recuperación es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con topología híbrida: 18/24 capas con `AdaptiveSpanAttention` y 6/24 capas con GQA softmax nativa (ratio 3:1) |
| Parametros totales | 535.364.476 (metadatos del Hub); modelo base declarado con 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques de decoder, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta 1.000.000). La cirugía reemplaza las capas de índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `AdaptiveSpanAttention` envuelto en `QwenAttentionAdapter`, y conserva las capas [3, 7, 11, 15, 19, 23] con GQA softmax original. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única `o_proj` y expansión de cabezas KV de 2 a 14, para evitar el colapso de proyecciones no inicializadas. El operador soporta causalidad autoregresiva, GQA, RoPE y despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), realizada con la arquitectura de caché offline de representaciones de NeuralOps en una RTX 3090 de 24 GB, sin VRAM de profesor en GPU. La etapa 1 (30% del presupuesto, 107 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr 2.0e-4, weight decay 0.01, clipping 1.0), AMP FP16 con GradScaler y pesos maestros FP32, minimizando MSE por capa más 0,25 veces (1 menos coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70% del presupuesto, 245 pasos) realiza destilación de representaciones extremo a extremo. La información disponible no detalla el número total de tokens de entrenamiento ni la composición del dataset más allá de WikiText-2.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno (etiqueta `conversational` en el Hub), supeditada a la degradación de calidad observada tras la cirugía y la destilación.
- Atención causal con soporte de GQA y RoPE en las capas trasplantadas.
- Despacho de kernel en tres niveles (CUDA, Triton, PyTorch) para el operador `AdaptiveSpanAttention`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no documentadas; la model card solo declara inglés.

## Casos de uso

- Investigación en atención eficiente: el checkpoint sirve como banco de pruebas para medir el impacto de sustituir atención softmax por atención adaptativa de span en un modelo causal pequeño, comparando perplejidad antes y después de la destilación.
- Estudio de destilación de representaciones: la telemetría publicada (PPL de 12.019,39 tras la cirugía a 291,76 tras la destilación) permite reproducir y analizar protocolos de destilación en dos etapas con caché offline de representaciones.
- Evaluación de topologías híbridas: el ratio 3:1 (18 capas adaptativas y 6 anclas GQA) es un caso concreto para estudiar cuántas capas de atención nativa hacen falta para mantener la recuperación contextual en modelos de 0,5B.
- Desarrollo de la librería NeuralOps: el modelo valida el operador `AdaptiveSpanAttention`, el adaptador `QwenAttentionAdapter` y el despacho de kernels CUDA/Triton/PyTorch en un checkpoint real.
- Experimentos de cirugía de arquitectura reproducibles: al publicarse pesos FP16 completos más adaptador y con licencia MIT, se puede reutilizar como punto de partida para nuevas cirugías o destilaciones sobre Qwen2.5-0.5B.
- Docencia y divulgación técnica: ilustra con números medibles el coste de calidad de reemplazar bloques de atención y el efecto de la destilación posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card, medidos en la partición de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size 8 y grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB. El valor de perplejidad del model-index figura como no verificado (`verified: false`).

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante antes de destilación (zero-shot) | 12.019,39 | Inmediatamente después del trasplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 291,76 | Tras destilación de estados ocultos en dos etapas |
| Delta absoluto de perplejidad | -11.727,63 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 97,57% | Recuperación respecto al pico posterior a la cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB declarados) más memoria de activaciones y caché KV; el tamaño del repositorio es de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 a longitudes moderadas; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; no se han publicado requisitos mínimos oficiales.
- Opciones de despliegue: la librería declarada es `neuralops`, necesaria para cargar el operador `AdaptiveSpanAttention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors con operador personalizado dificulta su uso en runtimes estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-adaptive-span-attention-wikitext2` | 535.364.476 (metadatos Hub) | No disponible | 291,76 (declarada, no verificada) | MIT | Hugging Face, requiere librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | No disponible en la información proporcionada | 15,38 (referencia declarada por el autor) | No disponible en la información proporcionada | Hugging Face |
| Alternativas de 0,5B con atención estándar (por ejemplo, familias Llama o SmolLM de tamaño similar) | ~0,5B | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La comparación directa solo es posible con el modelo base: el checkpoint quirúrgico multiplica por unas 19 veces la perplejidad del profesor en WikiText-2, lo que refleja que la sustitución de atención y la destilación no recuperan la calidad original. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad tras destilación (291,76) es muy superior a la del profesor (15,38); el modelo no es adecuado para tareas de generación en producción sin una evaluación adicional.
- El resultado de perplejidad está marcado como no verificado en el model-index; procede del propio autor.
- La destilación se realizó únicamente sobre WikiText-2, por lo que el dominio de entrenamiento es muy estrecho y el comportamiento fuera de ese dominio es incierto.
- Requiere la librería `neuralops` y el operador `AdaptiveSpanAttention` para cargarse; no se documenta compatibilidad con runtimes de inferencia estándar, lo que limita su despliegue.
- Idiomas: solo se declara inglés; no hay evaluación multilingüe.
- Longitud de contexto: no documentada; la evaluación se hizo a 512 tokens y no hay garantías de comportamiento a longitudes mayores con la atención adaptativa.
- Riesgo de alucinación: no evaluado; dado el nivel de perplejidad, el riesgo es presumiblemente alto.
- Sesgos: no documentados; al derivar de Qwen2.5-0.5B y entrenarse sobre WikiText-2, puede heredar sesgos del modelo base y del corpus.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que conviene revisar antes de reutilizar el checkpoint.
- Los pesos se publican en FP16 completo (1021,18 MB) más adaptador; no se ofrecen versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adaptive-span-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `AdaptiveSpanAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/adaptive_span_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
