# tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

`qwen-2.5-0.5b-fused-svd-kernel-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo, que parte del modelo base `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 bloques de atención (disposición híbrida 3:1) por el operador `fused_svd_kernel` (`FusedSVDKernelAttention`), un módulo de atención lineal basado en SVD con despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El objetivo declarado es medir empíricamente el coste de reemplazar atención softmax GQA por atención subcuadrática en un modelo causal compacto de 533 millones de parámetros, y comprobar si la destilación de representaciones ocultas (dos etapas, sobre WikiText-2) permite recuperar la calidad del profesor. El resultado publicado es una perplejidad de 364,46 tras la destilación, frente a una línea base del profesor de 15,38 y una perplejidad inmediata tras la cirugía de 821.427,41.

La relevancia es doble: por un lado, documenta de forma transparente (incluidos los malos resultados) una técnica de cirugía de atención que podría reducir el coste cuadrático en contextos largos; por otro, el checkpoint es, a día de hoy, un artefacto de investigación con pérdida de calidad muy significativa, no apto como sustituto directo del modelo base en producción. Todas las cifras proceden del autor y están marcadas como no verificadas en el model-index.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con sustitución híbrida: 18/24 capas usan `FusedSVDKernelAttention` (`fused_svd_kernel`) y 6/24 conservan GQA softmax nativa |
| Parametros totales | 533.299.840 (metadatos del Hub); 494M según la model card para el modelo base |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible de forma explícita (la evaluación se realizó con longitud de secuencia 512; RoPE con theta de 1.000.000 heredado del base) |
| Tipos de cuantizacion | No disponible (solo se documentan pesos completos FP16 de 1017,23 MB más un adaptador) |
| Idiomas soportados | Inglés (`en` en la cabecera de la model card; el campo de idiomas del Hub aparece como no disponible) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 capas, dimensión oculta 896, 14 cabezas de consulta, 2 cabezas KV con GQA, dimensión por cabeza 64). Sobre esa base, el proyecto NeuralOps aplica una cirugía determinista con ratio `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` se reemplazan por `fused_svd_kernel` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` mantienen la atención softmax GQA preentrenada como anclas de recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin duplicar proyectores de salida. El operador admite RoPE mediante adaptador y despacho de kernel CUDA/Triton/PyTorch.

El entrenamiento consiste en una destilación de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB mediante caché offline de representaciones del profesor (0 MB de VRAM ocupada por el profesor). La etapa 1 (30 % del presupuesto, 129 pasos) congela embeddings, MLPs y `lm_head` y entrena solo los módulos `self_attn` y las normalizaciones de capa, con pesos maestros en FP32, AMP FP16, AdamW (lr 2,0e-4, weight decay 0,01) y recorte de gradiente 1,0, minimizando un MSE por capa más un término de 0,25 ponderado. No se documenta el detalle completo de la etapa 2 ni el uso de RLHF o DPO. La perplejidad salta de 821.427,41 (cero-shot tras la cirugía) a 364,46 tras la destilación, una reducción relativa del 99,96 %, pero sigue siendo unas 24 veces peor que el profesor (15,38).

## Capacidades

- Generación de texto causal autorregresiva, heredada del modelo base Qwen2.5-0.5B.
- Conversación y ajuste instructivo limitado: la etiqueta del pipeline es `text-generation` y `conversational`, pero el base es la variante 0.5B sin sufijo Instruct, por lo que el comportamiento de chat es básico.
- Atención GQA preservada en 6 capas ancla y cabezas de inducción parciales; no es un modelo de razonamiento o código fiable tras la cirugía.
- Multilingüe: no. La model card declara únicamente inglés (`en`).
- Tool calling y function calling: no disponible; no se documenta soporte.
- Uso como agente o razonamiento multi-paso: no disponible; el deterioro de perplejidad hace recomendable no asumir capacidades avanzadas.
- Modo de pensamiento o etiquetas think: no disponible; no se mencionan en la model card.
- Valor principal como artefacto de investigación reproducible en el banco Attention Zoo para comparar topologías de atención.

## Casos de uso

- Investigación de arquitecturas de atención: reproducir el benchmark Attention Surgery Zoo comparando este checkpoint con otras variantes del zoo sobre WikiText-2 con el mismo protocolo de evaluación (longitud 512, batch 8, grad_accum 4), para medir el coste real de sustituir atención softmax por operadores SVD lineales en modelos de 0,5B.
- Experimentos de destilación de representaciones: usar el checkpoint como estudiante de referencia para probar protocolos de KD con caché offline de representaciones del profesor en GPUs de 24 GB, midiendo cuánta perplejidad se recupera con presupuesto fijo de pasos (129 pasos en la etapa 1 documentada).
- Pruebas de operadores lineales y kernels CUDA/Triton: validar el despacho en tres niveles de `FusedSVDKernelAttention` y su integración con `QwenAttentionAdapter` (RoPE, GQA, herencia de proyecciones) antes de escalar la cirugía a modelos mayores.
- Estudio de didáctica de fallo y recuperación: analizar cómo un modelo pierde casi por completo la distribución aprendida tras un transplante quirúrgico (perplejidad 821.427) y qué fracción se recupera con destilación, útil para publicaciones sobre cirugía de modelos.
- Prototipado educativo de coste cuadrático frente a lineal: medir memoria y latencia de la atención sustituida en secuencias medias/largas en una RTX 3090, aunque los resultados de calidad no sean competitivos.
- No se recomienda como sustituto del base `Qwen/Qwen2.5-0.5B` en aplicaciones de usuario final (chat, generación de código, resúmenes) mientras la perplejidad no se acerque a la del profesor.

## Benchmarks y rendimiento

Todos los datos proceden del autor y están marcados como no verificados en el model-index (`verified: false`).

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | WikiText-2 (`wikitext-2-raw-v1`), split validation | Perplexity post-destilación | 364,46 |
| Causal Language Modeling | WikiText-2, validation | Perplexidad del profesor (Qwen2.5-0.5B) | 15,38 |
| Causal Language Modeling | WikiText-2, validation | Perplexidad cero-shot tras cirugía | 821.427,41 |
| Causal Language Modeling | WikiText-2, validation | Reducción relativa tras KD | 99,96 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint se distribuye en FP16 completo con 1017,23 MB de pesos; el repo ocupa 1,2 GB. En FP16 cabe en GPUs de 8 GB o menos, aunque no se documentan cuantizaciones GGUF/4 bits.
- GPU recomendadas: para el protocolo de destilación documentado se usó una NVIDIA GeForce RTX 3090 (24 GB) con caché offline de representaciones del profesor; para inferencia basta cualquier GPU consumer reciente con 4-8 GB.
- GPU consumer: sí cabe en RTX 3060, 4060, 4070, 4090, etc.; es un modelo de 0,5B.
- Despliegue: la librería declarada es `neuralops`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la atención sustituida requeriría el operador `FusedSVDKernelAttention` de NeuralOps, por lo que la compatibilidad con runtimes estándar de transformers no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-fused-svd-kernel-wikitext2` | 533M (24 capas híbridas) | No disponible (evaluado a 512) | 364,46 (autor, no verificado) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32K (según base) | 15,38 (línea base del autor) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~494M | 32K (según base) | No disponible | Apache 2.0 | Hugging Face |
| Otras variantes de NeuralOps Attention Zoo | No disponible | No disponible | No disponible (leaderboard del proyecto) | MIT | Hugging Face Spaces |

La comparativa relevante es con el propio profesor: el estudiante destilado mantiene 24 veces la perplejidad del base, por lo que en uso generalista el modelo original es claramente preferible. Otras alternativas de 0,5B (SmolLM2-135M/360M, Qwen2.5-1.5B) no se han evaluado en la información disponible.

## Limitaciones y advertencias

- Perplejidad muy alta: 364,46 frente a 15,38 del profesor. La calidad de generación será pobre en tareas reales; no usar en producción sin reevaluar.
- Resultados declarados por el autor y marcados como no verificados; el notebook o test de reproducción no se detalla en la información disponible.
- Solo inglés declarado; no hay garantía multilingüe pese a que Qwen2.5 lo soporta.
- Dependencia de la librería `neuralops` y del operador `fused_svd_kernel`; no se garantiza carga directa en transformers estándar sin la clase adaptadora.
- Sesgos: heredados del base Qwen2.5-0.5B (sesgos de género, culturales y de dominio) y posiblemente amplificados por el entrenamiento de destilación sobre un corpus pequeño (WikiText-2).
- Riesgo de alucinación elevado por el deterioro de la distribución de lenguaje medida.
- Restricciones de licencia: MIT en este checkpoint, pero el base Qwen2.5-0.5B es Apache 2.0; conviene revisar la cadena de licencias antes de un uso comercial.
- La model card no documenta longitud de contexto efectiva tras la cirugía, cuantizaciones ni compatibilidad con tool calling; no asumir estas capacidades.
- Entorno de entrenamiento limitado (RTX 3090, 24 GB, presupuesto corto de 129 pasos en la etapa 1): el ajuste es insuficiente para recuperar al profesor.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
