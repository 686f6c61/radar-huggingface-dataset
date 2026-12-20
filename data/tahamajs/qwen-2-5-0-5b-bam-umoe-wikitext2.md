# tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2

## Resumen

`qwen-2.5-0.5b-bam-umoe-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs dentro del proyecto NeuralOps ("Attention Surgery Zoo"). Parte del modelo base Qwen/Qwen2.5-0.5B (494 millones de parámetros, 24 capas, dimensión 896, GQA con 14 cabezas de consulta y 2 de clave/valor) y sustituye 18 de sus 24 bloques de atención por el operador `bam_umoe` (BAMUMoEBlock, familia sparse) de la librería NeuralOps, manteniendo 6 capas con la atención GQA original como anclas.

Tras la cirugía de atención se aplica una destilación de conocimiento en dos etapas sobre WikiText-2 (Salesforce/wikitext, split de validación), con el objetivo de recuperar la perplejidad perdida por el reemplazo. El resultado declarado por el autor es una perplejidad de 80,85 frente a los 15,38 del profesor original, lo que supone una recuperación del 99,98 % respecto al pico posterior a la cirugía (338.496,47).

Su relevancia es metodológica más que de rendimiento: sirve como demostración reproducible de sustitución de bloques de atención por operadores subcuadráticos y de destilación de representaciones ocultas con presupuesto de VRAM reducido (RTX 3090 de 24 GB, sin cargar el profesor en GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con cirugía híbrida 3:1 (18/24 capas con `bam_umoe` sparse + 6/24 capas con GQA nativa) |
| Parametros totales | 494.085.760 |
| Parametros activos | no disponible (no se declara como MoE en el Hub; el operador se describe como "Unified Mixture of Experts Attention Block", sin datos de activación) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32K, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 942,46 MB, más adaptador) |
| Idiomas soportados | inglés (`en` en la model card); el Hub indica "no disponibles" |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 bloques decodificadores, dimensión oculta 896, 14 cabezas de consulta, 2 cabezas KV (GQA), dimensión por cabeza 64 y RoPE con theta 1.000.000. La cirugía `hybrid_3_1` sustituye los índices de capa [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `bam_umoe` envuelto en `QwenAttentionAdapter`, y conserva la atención softmax GQA original en [3, 7, 11, 15, 19, 23]. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin duplicar proyecciones de salida. El operador declara soporte causal autorregresivo, manejo de GQA y despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilación de representaciones ocultas en dos etapas, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps sobre una RTX 3090 de 24 GB y 0 MB de VRAM de profesor en GPU. La etapa 1 (30 % del presupuesto, 121 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr 2,0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 con AMP FP16 y GradScaler, minimizando MSE por capas más 0,25·(1 − coseno). La etapa 2 (70 % del presupuesto, 284 pasos) realiza destilación extremo a extremo con el término coseno elevado a 0,50. El conjunto de datos es WikiText-2 (`wikitext-2-raw-v1`), en inglés.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno según los tags del Hub (`conversational`), aunque no se documenta un formato de chat específico en la model card.
- Atención subcuadrática/sparse en 18 de las 24 capas, con despacho CUDA, Triton y PyTorch.
- Compatibilidad con GQA y RoPE mediante adaptador.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido ("thinking").
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en sustitución de atención: el checkpoint permite comparar directamente la perplejidad de un modelo con 18 capas `bam_umoe` frente al Qwen2.5-0.5B original en WikiText-2, usando el código de NeuralOps para reproducir la cirugía.
- Experimentos de destilación con VRAM limitada: la técnica de caché offline de representaciones permite reproducir el pipeline de dos etapas en una única GPU de 24 GB, útil como plantilla para destilar modelos pequeños con profesores más grandes.
- Prototipado de operadores sparse en producción ligera: al ser un modelo de 494 M de parámetros en FP16 (942 MB), puede desplegarse en GPUs de gama media para probar latencia y calidad de operadores subcuadráticos antes de escalar a modelos mayores.
- Evaluación comparativa de topologías híbridas: la proporción 3:1 (75 % sparse / 25 % GQA) sirve como punto de referencia para estudiar el equilibrio entre eficiencia y recuperación de cabezas de inducción.
- Generación de texto en inglés de bajo coste: para tareas de continuación o resumen sencillo en entornos con un solo modelo pequeño, siempre que se acepte la degradación de perplejidad frente al base.
- Docencia y formación técnica: el repositorio documenta paso a paso la cirugía, los hiperparámetros y las métricas, lo que lo convierte en material didáctico sobre destilación de representaciones y atención sparse.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`, validación, longitud de secuencia 512, batch 8, grad accum 4, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad del estudiante tras la cirugía (zero-shot) | 338.496,47 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación | 80,85 | Tras destilación en dos etapas |
| Delta absoluto de perplejidad | −338.415,61 | Cambio logrado por destilación |
| Reducción relativa de perplejidad | 99,98 % | Recuperación respecto al pico post-cirugía |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (942,46 MB) más overhead de activaciones y caché KV; el contexto máximo efectivo no está documentado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; una RTX 3090 de 24 GB fue la hardware usada para la destilación.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; no se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) para ejecutarlo en CPU o en GPUs de menos de 4 GB.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `bam_umoe` requiere el código de NeuralOps para cargarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| qwen-2.5-0.5b-bam-umoe-wikitext2 | 494 M | no disponible | 80,85 (declarada) | MIT | Hugging Face (neuralops) |
| Qwen/Qwen2.5-0.5B (base/profesor) | 494 M | hasta 32K (según Qwen) | 15,38 (declarada aquí) | Apache 2.0 (según Qwen) | Hugging Face, ampliamente soportado |
| Qwen2.5-0.5B-Instruct | 494 M | hasta 32K (según Qwen) | no disponible | Apache 2.0 (según Qwen) | Hugging Face, transformers/vLLM |

La comparativa se limita al modelo base y su variante Instruct porque no hay datos de otros modelos de 0,5 B en la información proporcionada. El checkpoint destilado presenta una perplejidad 5,3 veces mayor que el profesor, por lo que su interés es experimental y no de rendimiento bruto.

## Limitaciones y advertencias

- Degradación de calidad: la perplejidad de 80,85 frente a 15,38 del base indica una pérdida sustancial de modelado del lenguaje; no es apto para producción sin validación adicional.
- Solo inglés declarado; no hay datos de comportamiento multilingüe.
- Riesgo de alucinación elevado por el tamaño (0,5 B) y por la degradación introducida por la cirugía y la destilación limitada a WikiText-2.
- Sesgos: no se documentan análisis de sesgo; al entrenarse solo con WikiText-2 (texto enciclopédico), el dominio y el estilo quedan sesgados hacia ese registro.
- Licencia MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0 según su propia ficha; conviene revisar ambas condiciones antes de uso comercial.
- Dependencia de la librería `neuralops` y del operador `bam_umoe`: no es un checkpoint estándar de `transformers`, por lo que la carga requiere código específico y no se garantiza compatibilidad con servidores de inferencia habituales.
- Longitud de contexto efectiva no documentada; la cirugía con atención sparse puede alterar el comportamiento más allá de la longitud de entrenamiento (512 tokens).
- Métricas no verificadas (`verified: false` en el model-index) y sin evaluación en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-bam-umoe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `bam_umoe`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/bam_umoe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
