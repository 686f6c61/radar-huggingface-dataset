# tahamajs/qwen-2.5-0.5b-gdn2-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-gdn2-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (75%) por el operador `gdn2_attention` (GDN2Attention, un mecanismo de recurrencia lineal con puerta y borrado/escritura desacoplados) procedente de la librería NeuralOps. Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención GQA softmax nativa de Qwen2, configurando una topología híbrida 3:1. Tras la cirugía se aplicó una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El modelo pertenece a la categoría de "attention surgery zoo": no busca ser un modelo de producción, sino un banco de pruebas reproducible para estudiar la sustitución de atención cuadrática por operadores subcuadráticos/lineales en modelos causales pequeños. Su relevancia radica en que documenta de forma explícita el protocolo de trasplante, la herencia de pesos de proyecciones y la telemetría de destilación, incluyendo el resultado negativo obtenido.

El resultado empírico es un caso de fallo: la perplejidad en validación de WikiText-2 se sitúa en 1.805.602,10 frente a los 15,38 del modelo profesor (Qwen2.5-0.5B original), y la destilación no redujo esa cifra (delta de +0,00, reducción relativa del 0,00%). El checkpoint tiene 533.994.100 parámetros según los metadatos del Hub, un repositorio de 1,2 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 18/24 capas con `gdn2_attention` (GDN2Attention, recurrencia lineal con puerta) y 6/24 capas con GQA softmax nativa de Qwen2 (topología `hybrid_3_1`) |
| Parametros totales | 533.994.100 (metadatos del Hub); la model card cita 494M para el modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, dato no declarado en esta ficha) |
| Tipos de cuantizacion | No disponible (los artefactos publicados son FP16 completos, 1018,56 MB, más un adaptador) |
| Idiomas soportados | Inglés (`language: en` en la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completos, 1018,56 MB) más adaptador; librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta y 2 de clave/valor, dimensión por cabeza d_h=64, RoPE con theta=1.000.000). Sobre esa base se sustituyen 18 bloques de atención (índices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22) por `GDN2Attention`, envuelto en un `QwenAttentionAdapter` que expande las cabezas KV de 2 a 14 y gestiona RoPE. El operador implementa una recurrencia lineal con borrado y escritura desacoplados: S_t = S_{t-1} · alpha_t · (I - beta_erase_t · k_t k_t^T) + beta_write_t · k_t v_t^T. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una única `o_proj` y sin proyecciones de salida duplicadas. El despacho de kernels es de tres niveles: CUDA, Triton y PyTorch.

La destilación se realizó con la arquitectura de caché offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM dedicada al profesor. Se dividió en dos etapas: la etapa 1 (30% del presupuesto, 2 pasos) congela embeddings, MLP y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping de gradiente 1.0), minimizando MSE por capa más 0,25·(1 - coseno) entre estados ocultos del estudiante y del profesor; la etapa 2 (70% del presupuesto, 4 pasos) aplica destilación de representación extremo a extremo con el término coseno ponderado a 0,50 y lr=6.0e-5. El presupuesto total de entrenamiento es de solo 6 pasos, lo que explica en parte la ausencia de recuperación de perplejidad.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Soporte de conversación multi-turno según el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Atención híbrida: 6 capas con GQA softmax actúan como anclas de enrutamiento contextual global y recuperación, mientras las 18 restantes usan recurrencia lineal subcuadrática.
- Capacidad de ejecución con kernels CUDA, Triton o PyTorch según disponibilidad de hardware.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- El estado funcional real de las capacidades generativas está comprometido por la perplejidad medida (1.805.602,10): el modelo no es utilizable para generación de texto coherente en su estado actual.

## Casos de uso

- Investigación en atención subcuadrática: sirve como punto de partida reproducible para estudiar el impacto de sustituir atención softmax por operadores de recurrencia lineal en modelos de 0,5B, comparando la topología híbrida 3:1 frente a alternativas 1:1 o 7:1.
- Reproducción de experimentos de destilación: el protocolo de dos etapas con caché offline de representaciones y presupuesto de 6 pasos permite replicar el experimento en una única RTX 3090 sin mantener el profesor en VRAM, útil para validar metodologías de destilación con recursos limitados.
- Banco de pruebas de "attention surgery": la herencia explícita de `q_proj`, `k_proj`, `v_proj` y `o_proj` y la expansión GQA de 2 a 14 cabezas documentadas permiten auditar cómo se inicializan las capas trasplantadas y medir el colapso de proyecciones.
- Estudio de casos de fallo: el delta de perplejidad de +0,00 tras destilación y la perplejidad de 1,8 millones constituyen una referencia negativa para calibrar presupuestos de entrenamiento mínimos en destilación de representaciones.
- Evaluación de kernels: los tres niveles de despacho (CUDA, Triton, PyTorch) permiten comparar corrección numérica y rendimiento del operador GDN2Attention entre backends en hardware consumer.
- Docencia y formación: ejemplo práctico de cirugía de arquitectura sobre un modelo abierto con licencia MIT, adecuado para ilustrar topologías híbridas y telemetría de destilación en cursos de arquitecturas de transformers.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante pre-KD (zero-shot tras trasplante) | 1.805.602,10 | Inmediatamente tras sustituir 18/24 capas |
| Perplejidad del estudiante post-KD | 1.805.602,10 | Tras destilación de representación en 2 etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 0,00% | Recuperación desde el pico post-cirugía |

Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1018,56 MB) más overhead de activaciones y caché KV; en la práctica cabe con holgura en cualquier GPU con 4 GB o más.
- GPU recomendadas: el autor realizó el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en FP16; con cuantización a 8 bits o 4 bits (no publicada) cabría en GPUs de 2 GB.
- Opciones de despliegue: la librería declarada es `neuralops`, con despacho de kernels CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible. Al estar en formato safetensors FP16, sería convertible a GGUF mediante herramientas externas, pero no hay confirmación de que el operador `gdn2_attention` tenga implementación en esos runtimes.
- Latencia y throughput estimados: no disponibles. La motivación del operador es la complejidad subcuadrática, pero no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-gdn2-attention-wikitext2` | 533.994.100 | No disponible | 1.805.602,10 (post-KD) | MIT | Hugging Face, 141 descargas |
| `Qwen/Qwen2.5-0.5B` (modelo base/profesor) | 494M | Hasta 32.768 tokens (dato del modelo base, no declarado en esta ficha) | 15,38 (referencia del autor) | Apache 2.0 (modelo base; no confirmado en la información proporcionada) | Hugging Face |
| Alternativas de recurrencia lineal en 0,5B (p. ej. variantes Mamba, RWKV o DeltaNet) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa relevante es con el propio modelo base: el checkpoint trasplantado multiplica la perplejidad por un factor de aproximadamente 117.400 respecto al profesor, sin recuperación tras la destilación. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Calidad generativa inutilizable: la perplejidad de 1.805.602,10 en WikiText-2 indica que el modelo no produce texto coherente; no debe desplegarse en producción ni usarse para tareas reales de generación.
- La destilación no logró recuperación alguna (delta +0,00, 0,00% de reducción) con un presupuesto de solo 6 pasos; el resultado debe interpretarse como un experimento de cirugía fallido o incompleto, no como una validación del operador GDN2Attention.
- Sesgos conocidos: no se documentan análisis de sesgo; al derivar de Qwen2.5-0.5B, hereda los sesgos del corpus de entrenamiento del modelo base, pero no hay evaluación publicada.
- Riesgo de alucinación: extremadamente alto por el estado degenerado de los pesos; cualquier salida debe considerarse no fiable.
- Limitaciones de idioma: solo inglés declarado; no hay evaluación multilingüe.
- Limitaciones de contexto: la longitud de contexto efectiva del checkpoint trasplantado no está documentada; las capas de recurrencia lineal pueden degradar la recuperación de largo alcance más allá de lo que permitían las capas GQA originales.
- Restricciones de licencia: MIT para este checkpoint, lo que permite uso comercial del artefacto; sin embargo, el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la información pública del modelo base, no confirmada en esta ficha) que debe verificarse antes de cualquier uso comercial.
- Dependencia de la librería `neuralops`: el checkpoint requiere esa librería y el operador `gdn2_attention` para cargarse correctamente; no es compatible de forma nativa con `transformers` estándar sin el adaptador correspondiente.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El repositorio ocupa 1,2 GB para un modelo de ~1 GB en FP16, lo que sugiere artefactos adicionales (adaptador, cachés) no detallados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-gdn2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
