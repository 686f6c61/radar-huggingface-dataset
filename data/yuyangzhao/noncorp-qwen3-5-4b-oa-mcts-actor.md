# YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Actor

## Resumen
NonCorp-Qwen3.5-4B-OA-MCTS-Actor es un ajuste fino del modelo base Qwen3.5-4B publicado por el autor YuyangZhao, pensado específicamente para investigación en negociación simulada comprador-vendedor. El checkpoint actúa como "Actor" dentro de un sistema de búsqueda en árbol de Monte Carlo consciente del oponente (OA-MCTS): puntúa 11 movimientos de diálogo candidatos y genera la siguiente intervención del comprador durante la búsqueda, además de redactar respuestas simuladas del vendedor.

El entrenamiento se realizó mediante optimización directa de preferencias (DPO) sobre pares de actos de diálogo ordenados según la búsqueda MCTS. Los pesos derivan de actualizaciones LoRA de rango 32 con alpha 32 durante tres épocas (651 pasos de optimización, lr 5e-06, batch 16), fusionadas posteriormente en los pesos base y guardadas como safetensors completos.

Su relevancia ahora es de nicho: no es un modelo generalista, sino una pieza concreta de un flujo de trabajo de investigación sobre negociación automatizada con modelos de lenguaje. El propio autor advierte que se entrenó para investigación en regateo simulado y que sus predicciones sobre preferencias y costes del vendedor pueden ser erróneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), pipeline image-text-to-text |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint safetensors de precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal de ~4,66 mil millones de parámetros con capacidad de entrada imagen-texto. Sobre esa base se aplicaron actualizaciones LoRA de rango 32 y alpha 32 durante tres épocas (651 pasos de optimización, learning rate 5e-06, batch 16), fusionadas después en los pesos originales para producir un checkpoint completo de inferencia.

El procedimiento de entrenamiento es específico de OA-MCTS: el Actor puntúa 11 actos de diálogo candidatos y genera movimientos del comprador durante la búsqueda en árbol; también provee respuestas simuladas del vendedor. La optimización se hizo mediante DPO sobre pares de actos ordenados según los resultados de la búsqueda. El modelo se evalúa solo con entradas de texto, con el "modo thinking" desactivado y cinco simulaciones de búsqueda por decisión, y se coordina con un modelo Analyzer y con el Qwen3.5-4B base congelado. El controlador de búsqueda y el estado del optimizador no forman parte de este checkpoint.

## Capacidades
- Generación de texto conversacional orientado a negociación multi-turno.
- Puntuación de 11 actos de diálogo candidatos para su uso como función de valor/actor en MCTS.
- Generación de movimientos del comprador durante la búsqueda y de respuestas simuladas del vendedor.
- Ajuste fino por DPO a partir de rankings derivados de la búsqueda.
- Pipeline declarado image-text-to-text (entrada de imágenes y texto), aunque la evaluación reportada es solo textual.
- Soporte de tool calling, agentes, matemáticas o lenguas múltiples: no documentado en la información disponible.

## Casos de uso
- Investigación en negociación automatizada: usar el Actor como generador de candidatos y puntuador dentro de un controlador OA-MCTS para estudiar estrategias de regateo comprador-vendedor.
- Simulación de vendedores sintéticos: generar réplicas del lado vendedor para evaluar agentes compradores en entornos controlados de investigación.
- Evaluación comparativa de políticas de negociación: puntuar actos de diálogo para comparar estrategias de búsqueda (por ejemplo, MCTS frente a greedy) sobre el mismo estado de conversación.
- A/B de métodos de alineación: servir como base para estudiar el efecto de DPO sobre rankings generados por búsqueda frente a otras señales de preferencia.
- Análisis de errores en predicción de preferencias: examinar dónde el Actor y el Analyzer discrepan sobre costes y preferencias del vendedor.
- Generación de datos de preferencia: producir pares de actos de diálogo etiquetados por búsqueda que alimenten futuros bucles de entrenamiento DPO.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada de inferencia: ~9,3 GB en BF16/FP16 (dos shards safetensors que suman 9,3 GB), alrededor de 10–12 GB contando overhead de activaciones y KV cache.
- Cuantización a 8 bits: ~5–6 GB; a 4 bits: ~3–4 GB (no hay cuantizaciones publicadas oficialmente, pero el tamaño de pesos lo permite).
- GPU recomendadas: NVIDIA A100/H100 para búsqueda con muchas simulaciones; RTX 4090 (24 GB) como tarjeta consumer ampliamente suficiente en BF16.
- GPU consumer: cabe en tarjetas de 12 GB o más en BF16, y en 8 GB si se aplica cuantización.
- Despliegue: transformers (`AutoModelForImageTextToText` con `dtype="auto"`, `device_map="auto"`), vLLM o TGI para servirlo en producción; `llama.cpp`/Ollama solo si se convierte a GGUF, no hay GGUF oficial.
- Latencia y throughput: no disponibles; el coste dominante será el número de simulaciones de búsqueda por decisión (cinco en la evaluación reportada), no la generación aislada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-OA-MCTS-Actor | 4,66 B | no disponible | Actor de OA-MCTS para negociación con DPO | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo general multimodal | Apache 2.0 (según modelo base) | Hugging Face, amplia adopción |
| YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer | no disponible | no disponible | Módulo Analyzer del mismo sistema OA-MCTS | Apache 2.0 (declarada en el ecosistema) | Hugging Face |

No se han identificado en la información disponible otros modelos de la misma categoría (actores de MCTS para negociación) con los que comparar benchmarks de forma significativa.

## Limitaciones y advertencias
- Sesgos: heredados del base Qwen3.5-4B, además de los propios de un dataset de negociación simulado que puede no reflejar dinámicas reales de mercado.
- Riesgo de alucinación: el autor advierte explícitamente que las predicciones del modelo sobre preferencias y costes del vendedor pueden ser erróneas.
- Contexto e idiomas: no documentados en la información disponible; no asumir soporte multilingüe más allá de lo que herede Qwen3.5-4B.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado y validado solo para investigación en regateo simulado; no hay evidencia de rendimiento fuera de ese ámbito.
- Dependencia de sistema: el checkpoint por sí solo no ejecuta la búsqueda OA-MCTS; requiere el Analyzer, el Qwen3.5-4B base congelado y un controlador de búsqueda separado.
- Modo thinking: la evaluación se hizo con el modo thinking desactivado; comportamiento con thinking activado no está documentado.
- Adopción: 0 descargas y 0 likes en la ficha en la fecha de creación, sin señales de comunidad ni mantenimiento.
- Reproducción: no se especifican datos concretos de entrenamiento, composición del dataset de preferencias ni hiperparámetros de la búsqueda más allá de "cinco simulaciones por decisión".

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Actor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Analyzer del mismo sistema: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Analyzer
- Qwen3.5-4B base (referencia principal): https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-OA-MCTS-Actor/blob/main/LICENSE
