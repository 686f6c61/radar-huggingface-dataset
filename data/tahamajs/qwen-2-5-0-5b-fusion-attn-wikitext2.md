# tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen
`tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del transformer original por el operador `fusion_attn` (`FUSIONATTN`) de la librería NeuralOps. El modelo pertenece a la "Attention Surgery Zoo" del autor y su objetivo es explorar arquitecturas híbridas de atención subcuadrática en modelos causales compactos, manteniendo 6 capas con la atención GQA softmax original como anclas de recuperación contextual.

Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad de 176.122,80 inmediatamente después del transplante y alcanzando 6.215,12 tras la destilación. La perplejidad del profesor (Qwen2.5-0.5B original) es 15,38, por lo que la brecha respecto al modelo base sigue siendo muy grande: se trata de un artefacto de investigación, no de un modelo listo para producción. Es relevante ahora como referencia reproducible para estudiar el impacto de operadores de atención híbridos en modelos pequeños y para validar pipelines de destilación con ahorro de VRAM (0 MB de VRAM del profesor durante el entrenamiento).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `fusion_attn` (atención dispersa con block gating) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.963.552 (según metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a longitud 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16, ~1.022,33 MB) más adaptador |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B (24 capas, dimensión 896, 14 cabezas de consulta, 2 cabezas KV, dimensión de cabeza 64, RoPE con theta 1.000.000). La cirugía aplica una proporción `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `fusion_attn` envuelto en `QwenAttentionAdapter`, mientras que [3, 7, 11, 15, 19, 23] conservan la atención GQA original. `fusion_attn` es una atención híbrida con dos rutas de ejecución: atención densa cuando la secuencia es menor o igual a 128 o en atención cruzada, y atención dispersa con block gating para secuencias largas. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida sin duplicar. El operador tiene despacho de kernel en tres niveles (CUDA, Triton, PyTorch) y soporta causalidad autorregresiva y GQA.

El entrenamiento consistió en una destilación de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones del profesor (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 136 pasos) congeló embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr 2.0e-4, weight decay 0.01, clipping 1.0) y una pérdida de MSE más 0,25 por (1 - coseno) entre estados ocultos. La etapa 2 (70% del presupuesto, 323 pasos) realizó destilación extremo a extremo con una pérdida de MSE más 0,50 por (1 - coseno) y lr 6.0e-5.

## Capacidades
- Generación de texto autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención híbrida con ruta densa para secuencias cortas (N <= 128) y ruta dispersa con block gating para secuencias largas.
- Soporte de GQA y RoPE mediante adaptador.
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Investigación sobre atención subcuadrática: el checkpoint sirve como punto de comparación reproducible para medir cómo afecta sustituir el 75% de las capas de atención por un operador híbrido disperso en un modelo causal de 0,5B, usando la perplejidad en WikiText-2 como métrica.
- Validación de pipelines de destilación con caché offline: el protocolo descrito (0 MB de VRAM del profesor en una RTX 3090) es replicable para destilar modelos pequeños en hardware de consumo.
- Estudio de proporciones híbridas: la topología `hybrid_3_1` con 6 capas ancla permite analizar el papel de las capas GQA nativas como mecanismo de recuperación contextual frente a las capas dispersas.
- Experimentos de "attention surgery": el repositorio documenta la herencia de pesos `q_proj`/`k_proj`/`v_proj`/`o_proj` y la expansión de cabezas KV, útil como referencia para transplantar operadores entre arquitecturas.
- Benchmarking de kernels: el despacho CUDA/Triton/PyTorch de `fusion_attn` permite comparar rendimiento de implementaciones en GPU de gama consumer.
- Docencia y divulgación: como ejemplo didáctico de destilación de representaciones en dos etapas con pérdidas MSE y coseno sobre un modelo pequeño.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras la cirugía (zero-shot) | 176.122,80 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 6.215,12 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -169.907,68 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 96,47% | Recuperación desde el pico post-cirugía |

Evaluación en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch 8, acumulación de gradiente 4, en una RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos más overhead de activaciones; cómodo en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 3090, RTX 4090) o profesional (A100, H100) para entrenamiento o evaluación a mayor escala.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM en FP16; el modelo base de 0,5B es apto para portátiles con GPU dedicada.
- Opciones de despliegue: la librería declarada es `neuralops`, que no es un runtime de inferencia estándar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, el despliegue con llama.cpp requeriría conversión previa (no garantizada por el operador `fusion_attn`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2` | 535.963.552 | No disponible | 6.215,12 (post-KD) | MIT | Hugging Face (89 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face |
| Otros modelos de 0,5B con atención híbrida | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base muestra una brecha de perplejidad de más de dos órdenes de magnitud (6.215,12 frente a 15,38), lo que confirma que el checkpoint es un artefacto de investigación y no un sustituto funcional de Qwen2.5-0.5B.

## Limitaciones y advertencias
- La perplejidad post-destilación (6.215,12) sigue siendo muy superior a la del modelo base (15,38); la calidad de generación es previsiblemente muy degradada y no apta para producción.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documentan benchmarks de tareas downstream (razonamiento, código, matemáticas), por lo que no se puede evaluar su comportamiento fuera de WikiText-2.
- La longitud de contexto efectiva no está documentada; la evaluación se realizó a 512 tokens y el operador `fusion_attn` cambia de ruta a partir de 128 tokens.
- La librería `neuralops` no es un runtime estándar; la integración con ecosistemas como transformers, vLLM o llama.cpp no está garantizada.
- La licencia MIT del checkpoint no exime de revisar la licencia del modelo base Qwen2.5-0.5B (Apache 2.0) para uso comercial.
- Riesgo de alucinación elevado por la degradación de la perplejidad y por el dominio de entrenamiento limitado a WikiText-2.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-0.5B hereda los sesgos del corpus de entrenamiento original.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fusion-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
