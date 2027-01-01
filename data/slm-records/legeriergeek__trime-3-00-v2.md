# SLM-Records/legeriergeek__trime-3.00-v2

## Resumen
trime-3.00-v2 es un modelo de lenguaje de 99,6 millones de parámetros (78,7M sin contar embeddings) desarrollado por SLM-Records (publicado en la cuenta de Hugging Face de legeriergeek) y entrenado desde cero. Se trata de una continuación del modelo trime-3.00 original, que se entrenó con 3,2B de tokens por un coste de 3,00 dólares en una RTX 3080 20 GB alquilada; esta v2 prolonga el entrenamiento hasta 9,46B de tokens, aproximadamente el 4,7× del cómputo óptimo de Chinchilla, con una fase final de decaimiento WSD, usando créditos gratuitos de Modal en una H100. El coste total del proyecto asciende a 3,38 dólares.

El modelo utiliza una arquitectura de backbone estilo LLaMA con mejoras tomadas del linaje de modded-nanogpt: pre-RMSNorm, RoPE, QK-RMSNorm, MLP con activación ReLU², proyecciones residuales de salida inicializadas a cero, soft-capping de logits con tanh a 30, embeddings de entrada y salida compartidos, 16 capas de 640 dimensiones, 10 cabezas de 64 dimensiones, vocabulario BPE de 32.768 tokens y longitud máxima de secuencia de 2048. Su relevancia radica en ser una demostración reproducible de que un entrenamiento completo de un LM desde cero con hiperparámetros canónicos y sin trucos de speedrun puede costar menos que una comida.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer estilo LLaMA (pre-RMSNorm, RoPE, QK-RMSNorm, ReLU² MLP, embeddings compartidos, tanh soft-cap de logits a 30) |
| Parámetros totales | 99.637.888 (78,7M sin embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, código personalizado `custom_code`) |

## Arquitectura y entrenamiento
El modelo parte de un backbone LLaMA con 16 capas y dimensión 640, 10 cabezas de 64 dimensiones, RMSNorm previo en cada bloque y RoPE en la atención. A ello añade QK-RMSNorm (normalización RMS por cabeza de queries y keys antes de RoPE, empleada en ViT-22B, Chameleon y los récords de modded-nanogpt desde el nº 5), un MLP con activación ReLU² (dimensión interna 4×, dos matmuls), proyecciones residuales de salida inicializadas a cero (estilo DeepNet), soft-capping tanh de logits a 30 para estabilidad en fp16 y embeddings de entrada y salida compartidos. El vocabulario BPE es de 32.768 tokens y la secuencia máxima de 2048.

El entrenamiento usa una mezcla de datos tomada de SmolLM/SmolLM2 (FineWeb-Edu + Cosmopedia + math + code) con pesos 72/15/8/5. Usa el reparto de un optimizador Muon (momentum 0.95, Nesterov, 5 iteraciones de Newton-Schulz) sobre todas las matrices ocultas y AdamW (β 0.9/0.95) en embeddings y normas, con un scheduler WSD sobre 36.100 pasos totales: 250 pasos de calentamiento, fase estable larga y decaimiento lineal a 0,1× durante el último 10% (3.610 pasos, 0,946B tokens). El batch es de 262.144 tokens por paso (128 ventanas) en bf16 con pesos maestros en fp32. La continuación v2 retomó los pesos del trime-3.00 (que completó 12.207 pasos con 3,2B tokens a secuencia 1024) y añadió 6,2B tokens con Muon lr 0,02, AdamW lr 1e-3 y secuencia 2048, alcanzando una pérdida de validación final de 2,6853 (ppl 14,66) frente a 2,7396 justo antes del decaimiento (paso 32.200). La primera fase usó 1× RTX 3080 20 GB a 0,127 $/h durante ~19 h a 42,9k tokens/s; la continuación usó 1× H100 con créditos gratuitos durante ~6,7 h a ~325k tokens/s.

## Capacidades
- Generación de texto en inglés.
- Razonamiento básico y matemáticas aritméticas limitadas (la model card menciona ArithMark 3 como benchmark de evaluación).
- Capacidad de mantener conversaciones simples en inglés, aunque el modelo publicado es base (no el hermano con SFT de chat, que se menciona con un coste de 0,38 $ extra).
- Capacidades de agente o tool calling: no disponibles.
- Capacidades multimodales (visión, audio): no disponibles.
- Conocimiento factual limitado por tamaño y datos de entrenamiento (la propia model card reconoce opiniones incorrectas sobre la luna, aunque gramaticalmente correctas).
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso
- Experimentación académica sobre coste mínimo de entrenamiento: recrear o analizar el pipeline completo (datos, Muon+AdamW, WSD) para entender el suelo de coste de un entrenamiento desde cero reproducible.
- Investigación en arquitecturas y optimizadores: evalúa QK-RMSNorm, ReLU² MLP, soft-capping de logits y Muon/AdamW split en un modelo pequeño con todos los componentes de récords recientes de modded-nanogpt.
- Docencia y formación: permite ilustrar el ciclo completo de entrenamiento (tokenización, mezcla de datos, scheduler WSD, cuantización de embeddings atados) con un modelo desplegable en hardware de consumo.
- Generación de texto corto en inglés en aplicaciones embebidas con restricciones extremas de cómputo, gracias a sus 99,6M parámetros.
- Evaluación comparativa en leaderboards de modelos pequeños (la model card reporta un score de 19,40 en el Intelligence Index de Open_SLM_Leaderboard con ArithMark 3 sustituyendo a ArithMark 4).
- Estudio de reproducibilidad y automatización: el modelo fue entrenado y documentado por un agente autónomo (Nexus Auto de Fireworks sobre OpenCode), por lo que sirve como caso de estudio de automatización end-to-end de entrenamientos pequeños.
- Base para fine-tuning ligero posterior sobre datos de dominio en inglés, dado que los pesos están en safetensors y la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento
| Benchmark | trime-3.00-v2 | trime-3.00 (versión anterior) |
|---|---|---|
| Intelligence Index (Open_SLM_Leaderboard, con ArithMark 3) | 19,40 | 17,26 |
| Pérdida de validación final | 2,6853 (ppl 14,66) | 2,7396 (justo antes del decaimiento del v2) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; con 99,6M de parámetros en bf16 los pesos ocupan ~0,2 GB, y en fp32 ~0,4 GB, más los estados de inferencia.
- GPU recomendadas: el entrenamiento original usó 1× RTX 3080 20 GB; la continuación usó 1× H100.
- Cabe con holgura en cualquier GPU de consumo (GTX 1660, RTX 3060, RTX 4090, etc.) y probablemente en CPU con llama.cpp, aunque no se documentan métodos de cuantización ni despliegue alternativo.
- Opciones de despliegue: transformers con `custom_code` (el modelo usa código personalizado, por lo que requiere `trust_remote_code`); no se documenta soporte específico en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en inferencia. Durante el entrenamiento original se alcanzaron 42,9k tokens/s en RTX 3080 y ~325k tokens/s en H100.

## Comparativa con modelos similares
| Modelo | Parámetros | Tokens de entrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trime-3.00-v2 | 99,6M (78,7M sin embeddings) | 9,46B | 2048 | Apache 2.0 | Hugging Face (SLM-Records/legeriergeek__trime-3.00-v2) |
| trime-3.00 (original) | 99,6M | 3,2B | 1024 | Apache 2.0 | Hugging Face (mismo autor) |
| SmolLM2-135M | 135M | 2T (64×H100) | 2048 | no disponible en la información | Hugging Face (HuggingFaceTB) |

La model card compara explícitamente el cómputo de trime-3.00-v2 (~0,35%) con el de SmolLM2-135M (2T tokens en 64×H100). No hay datos de benchmarks comparativos frente a SmolLM2-135M en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles explícitamente; al entrenarse con mezcla SmolLM/SmolLM2 en inglés, se heredan los sesgos de FineWeb-Edu y Cosmopedia.
- Riesgo de alucinación: alto para un modelo de 99,6M parámetros y 9,46B tokens; la model card admite explícitamente que el modelo tiene opiniones incorrectas sobre la luna.
- Limitaciones de contexto e idioma: contexto máximo de 2048 tokens y entrenado en inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código personalizado (`custom_code`) y el requisito de `trust_remote_code` deben revisarse antes de producción.
- Caveat importante: los resultados de la Intelligence Index se reportaron sustituyendo ArithMark 4 por ArithMark 3 en el leaderboard original, lo que impide comparación directa con otras entradas del leaderboard.
- El modelo es base (no SFT de chat), por lo que no está orientado a diálogo directo sin ajuste.
- El entrenamiento se realizó con un único modelo de hardware por fase, sin réplicas ni validaciones independientes más allá de una pérdida de validación reportada.
- El repositorio tiene 0 descargas y 0 likes, y no hay señales de validación por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/legeriergeek__trime-3.00-v2
- Perfil del productor: https://huggingface.co/legeriergeek
- Open_SLM_Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper (arXiv): https://arxiv.org/abs/2502.02737
- Fireworks (Nexus Auto): https://fireworks.ai
- OpenCode: https://opencode.ai
