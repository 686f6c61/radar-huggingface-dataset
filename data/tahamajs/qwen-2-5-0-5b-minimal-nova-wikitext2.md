# tahamajs/qwen-2.5-0.5b-minimal-nova-wikitext2

## Resumen

`qwen-2.5-0.5b-minimal-nova-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido quirúrgicamente 18 de las 24 capas de atención del modelo base por el operador `MinimalNOVAAttention` (registrado como `minimal_nova`) de la librería NeuralOps. Este operador implementa una atención factorizada de bajo rango mediante SVD, orientada a reducir la complejidad computacional de la atención. Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención GQA nativa de Qwen2 para mantener el enrutamiento contextual global.

Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 398.525,01 y alcanzando 71,15 tras la destilación. El modelo base de referencia obtiene 15,38 en el mismo conjunto. Es relevante como ejemplo reproducible de "attention surgery" y destilación de representaciones aplicada a un modelo causal compacto de 485 millones de parámetros.

Se trata de un artefacto de investigación, no de un modelo listo para producción: la brecha de perplejidad frente al profesor (71,15 frente a 15,38) es sustancial y no hay evaluación en tareas downstream más allá de la perplejidad en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con 18/24 capas de atención sustituidas por `MinimalNOVAAttention` (SVD de bajo rango) y 6/24 capas con GQA nativa |
| Parametros totales | 485.819.008 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; la evaluación se realizó a longitud 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 926,69 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta 1.000.000). Sobre esa base se aplica una cirugía de atención con proporción híbrida 3:1: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `minimal_nova` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` mantienen la atención softmax GQA preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta causalidad autorregresiva, GQA y RoPE gestionado por adaptador, con despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

La destilación se realizó en dos etapas sobre WikiText-2 con una RTX 3090 de 24 GB mediante caché offline de representaciones (sin VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 129 pasos) congela embeddings, MLP y `lm_head`, y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0) minimizando MSE más 0,25 veces (1 menos coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 289 pasos) aplica destilación de representaciones extremo a extremo con lr 6,0e-5 y peso 0,50 en el término coseno, sobre los 24 flujos residuales y sin `lm_head`.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento básico y generación de código heredados del modelo base Qwen2.5-0.5B, aunque degradados por la pérdida de calidad medida en perplejidad.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (solo se declara inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir capas de atención softmax por operadores SVD de bajo rango en modelos causales pequeños, comparando directamente contra el profesor Qwen2.5-0.5B.
- Experimentos de destilación de representaciones: la configuración de dos etapas (alineamiento con backbone congelado y luego destilación extremo a extremo) puede replicarse en otros modelos y datasets para medir la recuperación de perplejidad tras una cirugía de arquitectura.
- Prototipado de operadores en la librería NeuralOps: el modelo valida el funcionamiento de `MinimalNOVAAttention` con GQA, RoPE y despacho CUDA/Triton/PyTorch dentro de un transformer real.
- Evaluación de kernels y rendimiento: útil para medir latencia y throughput del operador `minimal_nova` frente a la atención GQA nativa en un modelo de 0,5B que cabe en GPU de consumo.
- Docencia y divulgación técnica: ejemplo concreto y documentado de "attention surgery", con métricas antes y después de la intervención y del proceso de destilación.
- Generación de texto en inglés de baja exigencia: para tareas exploratorias donde la calidad de 71,15 de perplejidad en WikiText-2 sea aceptable, siempre que no se requiera fiabilidad de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad WikiText-2 (validación), profesor Qwen2.5-0.5B | 15,38 | Referencia GQA softmax |
| Perplejidad WikiText-2, estudiante cero-shot tras cirugía | 398.525,01 | Inmediatamente tras sustituir 18/24 capas |
| Perplejidad WikiText-2, estudiante tras destilación | 71,15 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | -398.453,86 | Reducción lograda por destilación |
| Reducción relativa de perplejidad | 99,98 % | Recuperación desde el pico cero-shot |

Evaluación realizada en el split de validación de `wikitext-2-raw-v1` con longitud de secuencia 512, `batch_size=8` y `grad_accum=4`, sobre una NVIDIA GeForce RTX 3090 de 24 GB. No hay resultados en MMLU, HumanEval, GSM8K ni otras tareas downstream en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (926,69 MB de pesos más el adaptador y overhead de activaciones); alrededor de 0,5 GB en cuantización de 8 bits y 0,25-0,3 GB en 4 bits, estimaciones orientativas no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el entrenamiento de destilación se realizó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería declarada es `neuralops`, que requiere el operador `MinimalNOVAAttention` y el adaptador `QwenAttentionAdapter` de NeuralOps. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF publicados, la conversión a llama.cpp no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-minimal-nova-wikitext2` | 485,8 M | No disponible (base: 32.768) | 71,15 (post-KD) | MIT | Hugging Face (133 descargas) |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 | 15,38 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | 32.768 | No disponible | Apache 2.0 | Hugging Face |

El modelo destilado conserva el tamaño del base (485,8 M frente a 494 M declarados) pero sacrifica calidad de modelado del lenguaje: 71,15 frente a 15,38 de perplejidad en WikiText-2, es decir, aproximadamente 4,6 veces peor. Su interés no es competitivo sino metodológico, como demostración de cirugía de atención y destilación.

## Limitaciones y advertencias

- Brecha de calidad sustancial frente al modelo base: la perplejidad post-destilación (71,15) es 4,6 veces la del profesor (15,38), lo que indica una degradación notable en la modelización del lenguaje.
- Solo se declara inglés; no hay evidencia de capacidades multilingües.
- La evaluación se limita a perplejidad en WikiText-2 a longitud 512; no hay benchmarks de razonamiento, código, matemáticas ni instrucciones.
- Riesgo de alucinación y de generación incoherente elevado en comparación con el modelo base, derivado de la pérdida de calidad medida.
- Dependencia de la librería NeuralOps y de sus operadores personalizados (`minimal_nova`, `QwenAttentionAdapter`); no hay pesos GGUF ni integración documentada con motores de inferencia estándar como vLLM, llama.cpp o TGI.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B está bajo Apache 2.0; conviene revisar las condiciones combinadas antes de un uso comercial.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- No se han publicado datos de sesgos, evaluación de seguridad ni comportamiento en conversación más allá de la etiqueta `conversational`.
- El número de descargas (133) y de likes (0) sugiere un uso muy limitado y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-minimal-nova-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `MinimalNOVAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/minimal_nova.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
