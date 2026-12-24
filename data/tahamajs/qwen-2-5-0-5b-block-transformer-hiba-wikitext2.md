# tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen
`tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha sustituido quirúrgicamente la atención softmax estándar de 18 de las 24 capas del decodificador por el operador `block_transformer_hiba` (`BlockTransformerHIBA`), una atención jerárquica por bloques con componente intra-bloque denso y componente inter-bloque disperso top-k, unificadas en un único softmax. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps / Hoosha AI "Attention Surgery Zoo", un banco de pruebas controlado para comparar arquitecturas de atención en modelos causales pequeños.

El modelo tiene 535.364.224 parámetros según los metadatos del Hub y conserva la configuración de Qwen2.5-0.5B (24 capas, dimensión 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000). Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre representaciones ocultas con WikiText-2 (`wikitext-2-raw-v1`), que redujo la perplejidad de validación de 114.801,79 (estado posterior al trasplante, sin ajuste) a 399,26.

Su relevancia es metodológica más que de producto: documenta de forma reproducible cómo se degrada y se recupera parcialmente un modelo causal al cambiar su mecanismo de atención, y ofrece un punto de comparación abierto (licencia MIT, pesos en safetensors) frente al modelo base original, cuya perplejidad de referencia es 15,38. No es un modelo para despliegue en producción: es un artefacto de investigación sobre atención subcuadrática.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con trasplante híbrido `hybrid_3_1`: 18/24 capas con `BlockTransformerHIBA` envuelto en `QwenAttentionAdapter` y 6/24 capas con GQA softmax nativo |
| Parametros totales | 535.364.224 (metadatos del Hub; la model card cita 494M para el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la evaluación se realizó con longitud de secuencia 512 y RoPE con theta 1.000.000 heredado del base |
| Tipos de cuantizacion | No disponible (los artefactos publicados son pesos completos en FP16 de 1021,18 MB más un adaptador) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, 1021,18 MB, más adaptador) |

## Arquitectura y entrenamiento
El punto de partida es `Qwen/Qwen2.5-0.5B`: 24 bloques de decodificador, `D=896`, `H_q=14`, `H_kv=2`, `d_h=64`, atención de consulta agrupada (GQA) y RoPE. Sobre esa base se aplica una "cirugía de atención" determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, el 75 %) usan `block_transformer_hiba`, mientras que las capas [3, 7, 11, 15, 19, 23] (6 de 24, el 25 %) mantienen la atención GQA softmax original para preservar el enrutamiento contextual global y las cabezas de recuperación. El operador `BlockTransformerHIBA` combina atención densa dentro de cada bloque con atención dispersa top-k entre bloques no locales, todo bajo un único softmax sobre las puntuaciones intra e inter. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una única proyección de salida y expansión de cabezas KV de 2 a 14.

El ajuste posterior es una destilación de conocimiento en dos etapas sobre representaciones ocultas, ejecutada con la arquitectura de caché offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB y con 0 MB de VRAM ocupada por el profesor durante la destilación. La etapa 1 (alineación de subespacio con backbone congelado, 30 % del presupuesto, 124 pasos) entrena únicamente los módulos de atención y las normalizaciones de capa, manteniendo congelados embeddings, MLP y `lm_head`, con pesos maestros en FP32 y precisión mixta. La información disponible no detalla la etapa 2 ni el número total de tokens de entrenamiento.

## Capacidades
- Generación de texto autoregresiva causal en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multiturno básica en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Atención jerárquica por bloques con coste subcuadrático en las 18 capas trasplantadas, pensada para estudiar eficiencia de contexto largo.
- Compatibilidad con GQA y RoPE mediante adaptador, lo que permite reutilizar el flujo de inferencia de Qwen2.
- Soporte de despacho de kernels en tres niveles (CUDA, Triton y PyTorch) a través de la librería NeuralOps.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Investigación comparativa de arquitecturas de atención: el checkpoint sirve como variante experimental dentro del Attention Zoo de Hoosha AI, comparable contra el modelo base y otras variantes del mismo banco de pruebas mediante la tabla de resultados pública.
- Validación de recetas de cirugía de atención: permite reproducir el protocolo `hybrid_3_1` (trasplante en 18 de 24 capas) y medir el impacto de distintos ratios de hibridación sobre la perplejidad en WikiText-2.
- Experimentos de destilación de conocimiento con memoria limitada: la caché offline de representaciones permite destilar un estudiante desde un profesor con 0 MB de VRAM de profesor, lo que resulta útil en GPUs de consumo como la RTX 3090.
- Estudio de la recuperación tras daño arquitectónico: la caída de perplejidad de 114.801,79 a 399,26 tras dos etapas de destilación es un caso de referencia para investigar cuánto conocimiento se puede recuperar con presupuestos de ajuste muy reducidos.
- Docencia y formación técnica: el modelo ilustra de forma medible cómo un cambio en el operador de atención afecta a la calidad del lenguaje, con cifras explícitas de profesor y estudiante.
- Análisis de operadores de atención subcuadrática: el código de `neuralops/layers/adaptive/block_transformer_hiba.py` y este checkpoint permiten perfilar coste computacional y consumo de memoria frente a GQA softmax en secuencias medianas.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente), medidos en el split de validación de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4`:

| Metrica | Valor | Nota |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal |
| Perplejidad del estudiante sin destilación (post-trasplante) | 114.801,79 | Inmediatamente tras trasplantar 18 de 24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 399,26 | Valor declarado en el model-index; `verified: false` |
| Delta absoluto de perplejidad | -114.402,54 | Cambio logrado con la destilación |
| Reducción relativa de perplejidad | 99,65 % | Recuperación respecto al pico inicial |

No se han publicado resultados de benchmarks en la información disponible más allá de la perplejidad en WikiText-2 (no hay MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2 GB en FP16 para los pesos (1021,18 MB de artefactos más el adaptador) y adicional por caché KV; cabe holgadamente en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: NVIDIA GeForce RTX 3090 de 24 GB fue la plataforma usada para la destilación; para inferencia basta una RTX 3060, RTX 4060 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en FP16 y menos si se cuantiza.
- Opciones de despliegue: la librería declarada es `neuralops`, con despacho de kernels CUDA/Triton/PyTorch, por lo que la ruta nativa requiere ese entorno; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (validacion) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` | 535.364.224 (metadatos Hub) | No disponible (evaluado a 512) | 399,26 | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M (model card) | No disponible en la informacion | 15,38 (referencia del autor) | No disponible en la informacion | Hugging Face |
| Otras variantes del Attention Zoo (`Hooshaai/neuralops-results`) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (dataset de metricas y leaderboard) |

La diferencia entre los 535 millones de parámetros reportados por el Hub y los 494 millones del modelo base suele deberse a que el Hub cuenta entradas de peso duplicadas o compartidas, aunque la model card indica que no hay proyecciones de salida duplicadas; el dato exacto no se detalla.

## Limitaciones y advertencias
- La perplejidad en WikiText-2 de 399,26 frente a 15,38 del modelo base indica una degradación severa de la calidad del lenguaje; el modelo no es apto para uso en producción.
- El resultado está marcado como `verified: false` en el `model-index`; procede únicamente del autor.
- El alcance lingüístico es inglés (`en`); el comportamiento en castellano u otros idiomas no está evaluado.
- La definición de la etapa 2 de la destilación no aparece completa en la documentación disponible, por lo que el procedimiento no es totalmente reproducible con lo publicado.
- Licencia MIT: permite uso comercial y modificación, pero la licencia del modelo base `Qwen/Qwen2.5-0.5B` aplica en la medida en que contenga pesos derivados y debe verificarse por separado.
- La evaluación se limita a una ventana de 512 tokens; no hay datos sobre comportamiento en contextos más largos ni sobre estabilidad de la atención top-k entre bloques.
- Requiere la librería `neuralops` para cargar el operador personalizado; sin ella los pesos no son directamente utilizables en frameworks estándar.
- No hay garantías de que el adaptador de RoPE o la expansión de cabezas KV de 2 a 14 se comporten igual en distribuciones distintas a WikiText-2.
- Riesgo de sesgo y alucinación no medido: no se han publicado evaluaciones de sesgos ni de tasas de alucinación.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
