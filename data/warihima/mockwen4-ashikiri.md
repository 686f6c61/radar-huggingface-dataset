# WariHima/Mockwen4-ashikiri

## Resumen

Mockwen4-ashikiri (足切) es un modelo experimental de tipo "mock" publicado por el usuario WariHima en Hugging Face bajo licencia Apache 2.0. Su propósito declarado no es competir como modelo de producción, sino servir como banco de pruebas para estimar el rendimiento de arquitecturas LLM en tareas de cribado o filtrado (足切り, "ashikiri"), es decir, evaluar la viabilidad de combinar módulos de memoria y eficiencia sobre una base pequeña.

El modelo parte de una base MiniCPM-V-4.7-1B (según la model card, aunque el autor reconoce una discrepancia entre la versión subida y la convertida a MoE) y le añade componentes como looped transformer, ngram embed / engram memory, mobius, casual encoder decoder y memT. El repositorio ocupa 3,7 GB en formato safetensors, lo que sugiere pesos en precisión alta para un modelo de escala cercana a 1B de parámetros.

La relevancia actual es limitada: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks estándar publicados (solo una evaluación interna con Elyza Task juzgada por un modelo externo). Su interés es principalmente documental para quienes investigan la incorporación modular de mecanismos de memoria en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con módulos añadidos (looped transformer, engram memory, mobius, casual encoder decoder, memT); variante MoE en algunas configuraciones |
| Parámetros totales | No disponible (base MiniCPM-V-4.7-1B, ~1B; tamaño de repo 3,7 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un enfoque modular sobre una base MiniCPM-V-4.7-1B a la que se incorporan componentes experimentales: un looped transformer inspirado en SenseNova-Loop-9B, ngram embed / engram memory inspirado en Qwen3.8-Flash-Next, un módulo mobius inspirado en Intern-S2-Mobius, un casual encoder decoder inspirado en DeepSeek-V4.1-Flash-1017 y un módulo memT derivado de MemT-1.0-Nano. El autor indica que el módulo memT fue escrito por una IA (qwen4-max) a partir de un paper.

El entrenamiento se realizó de forma ligera: un checkpoint "know" ajustado sobre OmniAICreator/Japanese-Wikipedia-202506 y un checkpoint "sft" ajustado sobre el dataset self_chat_qwen3.nanochat_sft.chat_filtered.jsonl de tohoku-nlp/nanochat-jp-sft. El autor señala que el learning rate de router, expert, mhc, mobius, ced y ple se mantuvo bajo para facilitar el añadido posterior, y que router/expert/mhc se entrenaron por separado de mobius/ced/ple. En la variante MoE se convirtió el FFN original en shared expert congelado y se añadieron dos expertos adicionales para no alterar el balance.

Las innovaciones destacadas por el autor incluyen: el uso de engram memory como mecanismo de memoria de gran capacidad con sesgo fuerte (que requiere normalización estática para su supresión), la incorporación de casual encoder decoder y mhc con impacto negativo bajo según su evaluación, y la posibilidad de aplicar MoE de forma posterior sobre modelos de 9B o 27B. El módulo photon (reducción de KV cache) estaba pendiente de añadir en el momento de la publicación.

## Capacidades

- Generación de texto en japonés (el entrenamiento y la evaluación se realizaron sobre datasets japoneses).
- Razonamiento y conversación básica, evaluados mediante Elyza Task con un juez externo (inkling-2-mini-sq-10 de Strata).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas soportados.
- Capacidades especiales: el autor menciona que el modelo incorpora mecanismos de memoria (engram, memT) y que algunos módulos están orientados a la experimentación con arquitecturas eficientes, pero no se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre arquitecturas modulares de memoria: el modelo sirve como banco de pruebas para medir el efecto de añadir engram memory, memT o mobius sobre una base pequeña, comparando checkpoints con y sin cada módulo.
- Experimentación con conversión posterior a MoE: el autor documenta que es posible convertir el FFN en shared expert y añadir expertos, por lo que el modelo puede usarse como caso de estudio para validar pipelines de MoE posterior en modelos de ~1B.
- Evaluación de técnicas de cribado (足切り): el propósito declarado del modelo es estimar el rendimiento de arquitecturas en tareas de filtrado, por lo que puede emplearse en experimentos de selección de respuestas o descarte de candidatos.
- Estudio de normalización estática en memorias ngram: el modelo permite analizar cómo la normalización estática suprime el sesgo de engram memory y su impacto en la calidad de generación.
- Reproducción de experimentos de bajo coste: al estar entrenado con datasets japoneses pequeños (Wikipedia y nanochat-jp-sft), puede servir para reproducir experimentos de ajuste ligero en entornos con recursos limitados.
- Análisis de degradación por combinación de módulos: la evaluación del autor muestra que ciertas combinaciones (sft + engram) degradan la puntuación, por lo que el modelo es útil para estudiar interacciones negativas entre componentes.

## Benchmarks y rendimiento

El autor publica una evaluación interna con Elyza Task (n=100, juzgada por inkling-2-mini-sq-10 de Strata, escala 1-5):

| Configuración | n | Media (1-5) | Distribución (1/2/3/4/5) |
|---|---|---|---|
| base | 100 | 2,19 | 37/29/20/6/8 |
| base + model1 (ckpt_know) | 100 | 2,19 | 40/26/19/5/10 |
| base + model2 (ckpt_sft) | 100 | 2,17 | 39/24/25/5/7 |
| base + model1 + model2 | 100 | 2,12 | 40/29/18/5/8 |

El autor concluye que el modelo SFT degrada ligeramente la puntuación, que el engram con normalización fija apenas cambia el resultado, que la combinación sft + engram degrada más, y que mhc, mobius y ced no tienen impacto apreciable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un tamaño de repo de 3,7 GB en safetensors, la inferencia en precisión completa requeriría aproximadamente 4-6 GB de VRAM, y en cuantización de 4 bits podría reducirse a ~1-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o más si se cuantiza, pero no confirmado.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mockwen4-ashikiri | ~1B (base MiniCPM-V-4.7-1B) | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-0.8B | ~0,8B | No disponible | No disponible | Hugging Face (referencia citada por el autor) |
| MiniCPM-V-4.7-1B | ~1B | No disponible | No disponible | Hugging Face (base del modelo) |
| Ling-3.0-tiny | No disponible | No disponible | No disponible | Hugging Face (referencia citada por el autor) |

La comparativa es limitada porque no se dispone de datos de rendimiento de los modelos de referencia en la información proporcionada. El autor cita Qwen3.5-0.8B, MiniCPM-V-4.7-1B y Ling-3.0-tiny como bases o referencias, pero no publica comparaciones cuantitativas entre ellos y Mockwen4.

## Limitaciones y advertencias

- Modelo experimental sin uso en producción: 0 descargas y 0 likes, sin pipeline declarado ni idiomas soportados.
- El autor reconoce una discrepancia entre la versión subida y la versión convertida a MoE ("el contenido subido parece ser distinto del convertido a MoE").
- La evaluación interna muestra puntuaciones bajas (media ~2,1-2,2 sobre 5) y degradación al aplicar SFT y engram combinados.
- Riesgo de alucinación: no evaluado; el autor advierte que el engram memory puede facilitar el benchmark maximization y la fuga de datasets, por lo que requiere auditoría estricta.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento es en japonés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un experimento sin garantías de calidad.
- La model card incluye una sección final de opiniones personales del autor ("ヒス怪文") sin relación técnica con el modelo, que debe ignorarse para fines de evaluación.
- El módulo photon (reducción de KV cache) no estaba incluido en el momento de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/WariHima/Mockwen4-ashikiri
- Base citada: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Referencia: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- v1: https://huggingface.co/sensenova/SenseNova-Loop-9B
- v1: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- v1: https://huggingface.co/MemTensor/MemT-1.0-Nano
- v2: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- v2: https://huggingface.co/internlm/Intern-S2-Mobius
- Paper photon: https://aclanthology.org/2026.acl-long.1778/
