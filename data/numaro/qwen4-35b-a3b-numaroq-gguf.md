# Numaro/Qwen4-35B-A3B-NumaroQ-GGUF

## Resumen
Numaro/Qwen4-35B-A3B-NumaroQ-GGUF es un conjunto de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, desarrolladas por Numaro. El modelo base es un transformer de tipo MoE (mixture of experts) con 35.037.609.088 parámetros totales, según los metadatos del Hub, y el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos por token. El repositorio ofrece versiones cuantizadas de 4, 3, 2 y 1 bit en formato GGUF estándar, compatibles con llama.cpp, LM Studio y Ollama sin kernels personalizados.

La propuesta de valor de esta ficha es el ahorro de memoria y la fidelidad numérica frente al modelo en BF16. El autor publica métricas de divergencia KL (KLD) y coincidencia de Top-1 en WikiText-2 y en código fuente OOD (fuera de distribución), comparando directamente con las cuantizaciones de Unsloth. En los niveles Q4_K_M e IQ4_XS, las versiones de Numaro ocupan menos espacio y obtienen KLD inferior a la referencia de Unsloth.

El modelo es relevante para despliegues locales de un MoE de 35.000 millones de parámetros en hardware de consumo o en servidores con VRAM limitada, manteniendo el formato estándar de GGUF para máxima portabilidad entre motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.037.609.088 |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3.000 millones, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en 4-bit, 3-bit, 2-bit y 1-bit; niveles publicados: Q4_K_M, IQ4_XS, IQ3_S (el listado completo de niveles no esta disponible) |
| Idiomas soportados | No disponible (etiqueta multilingual en los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 35.037.609.088 parámetros totales según los metadatos del Hub. El repositorio NumaroQ no contiene información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

La contribución técnica de Numaro es el proceso de cuantización: produce GGUF 100% estándar para llama.cpp, sin kernels personalizados ni forks del motor. El autor evalúa la fidelidad de las cuantizaciones mediante `llama-perplexity --kl-divergence` contra la referencia BF16 en WikiText-2 y en código fuente real OOD, y reporta que las versiones de dos shards son más pequeñas que las de Unsloth y presentan menor KLD en ambos benchmarks.

## Capacidades
- Generación de texto conversacional y de código (tags: conversational, coding).
- Capacidades multilingües declaradas en los tags (idiomas concretos no disponibles).
- Inferencia en formato GGUF estándar con llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Despliegue local en estación de trabajo con GPU de consumo: usar Q4_K_M (23,652 GB) o IQ4_XS (20,440 GB) en llama.cpp o LM Studio para ejecutar un MoE de 35B sin servidor dedicado, aprovechando la activación dispersa de expertos.
- Asistente de programación en IDE: integrar el GGUF en LM Studio o llama.cpp como backend local para autocompletado y chat sobre código, apoyándose en las métricas de fidelidad en código OOD reportadas por el autor.
- Servicio de chat multilingüe autoalojado: servir el modelo con Ollama o llama.cpp en un entorno con restricciones de privacidad, usando la licencia Apache-2.0 para uso comercial.
- Prototipado de agentes y pipelines conversacionales: emplear el tag endpoints_compatible para conectar el modelo a frameworks que consumen APIs compatibles con OpenAI.
- Evaluación comparativa de cuantizaciones: usar las tablas de KLD y coincidencia Top-1 del repositorio para elegir el nivel de cuantización según el presupuesto de VRAM y la tolerancia a pérdida de calidad.
- Investigación sobre cuantización de MoE: reproducir las mediciones con `llama-perplexity --kl-divergence` frente a BF16 en WikiText-2 y código OOD para validar el método NumaroQ.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de cuantización (KLD y coincidencia Top-1 frente a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Tier | Release | Main shard | WikiText-2 KLD | OOD Code KLD | Same Top-1 (WT2 / Code) |
|---|---|---|---|---|---|
| Q4_K_M | Unsloth UD-Q4_K_M | 23,664 GB | 0,04819 | 0,02416 | 91,51% / 96,29% |
| Q4_K_M | NumaroQ-Q4_K_M | 23,652 GB | 0,04378 (−9,15%) | 0,02402 (−0,58%) | 92,03% / 96,54% |
| IQ4_XS | Unsloth UD-IQ4_XS | 20,516 GB | 0,06722 | 0,03676 | 89,86% / 95,69% |
| IQ4_XS | NumaroQ-IQ4_XS | 20,440 GB | 0,06283 (−6,53%) | 0,03617 (−1,61%) | 90,09% / 95,64% |
| IQ3_S | Unsloth UD-IQ3_S | 18,289 GB | 0,07723 | 0,04232 | 89,00% / 95,36% |
| IQ3_S | NumaroQ-IQ3_S | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: Q4_K_M requiere al menos 23,652 GB de pesos; IQ4_XS, 20,440 GB; IQ3_S, 18,289 GB (shard principal). Hay que añadir la memoria de la ventana de contexto y del KV cache, no cuantificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, los niveles de 4-bit no caben en GPUs de consumo de 16 GB o menos; encajan en GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: los niveles publicados (18-24 GB) no caben en GPUs de 8, 12 o 16 GB; los niveles de 2-bit y 1-bit mencionados en los tags podrían caber, pero no se publican sus tamaños.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runner compatible con GGUF estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD WT2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NumaroQ-Q4_K_M (este) | 35,04B totales (MoE) | No disponible | 0,04378 | Apache-2.0 | GGUF en Hugging Face |
| Unsloth UD-Q4_K_M | 35,04B totales (MoE) | No disponible | 0,04819 | Apache-2.0 (heredada del base) | GGUF en Hugging Face |
| NumaroQ-IQ4_XS (este) | 35,04B totales (MoE) | No disponible | 0,06283 | Apache-2.0 | GGUF en Hugging Face |
| Unsloth UD-IQ4_XS | 35,04B totales (MoE) | No disponible | 0,06722 | Apache-2.0 (heredada del base) | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Las métricas publicadas miden fidelidad de cuantización (KLD, Top-1), no calidad de tareas; no hay evidencia en la información disponible sobre rendimiento en MMLU, HumanEval o similares.
- Los niveles de 3-bit, 2-bit y 1-bit tienen mayor pérdida de fidelidad; el KLD de IQ3_S es aproximadamente un 76% superior al de Q4_K_M en WikiText-2.
- La cuantización a 1-bit y 2-bit, aunque anunciada en los tags, no tiene métricas publicadas en la información disponible; su calidad es incierta.
- Sesgos conocidos: no disponible. El modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Longitud de contexto e idiomas concretos: no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio ocupa 272,8 GB por incluir múltiples niveles de cuantización; la descarga completa no es necesaria para usar un solo nivel.
- Fecha de creación del repositorio: 2026-12-20; los datos de benchmarks proceden del propio autor y no de una evaluación independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Numaro/Qwen4-35B-A3B-NumaroQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://numaro.tech
