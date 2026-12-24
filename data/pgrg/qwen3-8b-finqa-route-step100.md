# PGRG/Qwen3-8B-FinQA-Route-step100

## Resumen

Qwen3-8B-FinQA-Route-step100 es un ajuste fino (fine-tuning) de Qwen/Qwen3-8B, un modelo de lenguaje de 8.190.735.360 parámetros publicado por el usuario PGRG en Hugging Face. El modelo parte de la arquitectura Qwen3 y se ha entrenado específicamente sobre datos financieros de MMOPD Finance con evaluación sobre FinQA, lo que lo orienta a tareas de preguntas y respuestas sobre documentos financieros.

El ajuste se ha realizado durante 100 pasos con una tasa de aprendizaje de 1e-6 y semilla 42, partiendo de los pesos base de Qwen3-8B. La model card indica que las posiciones de prompt utilizan todas las respuestas con sus recompensas originales, mientras que las posiciones de respuesta emplean ventajas calculadas solo sobre respuestas completadas naturalmente, lo que sugiere un esquema de optimización tipo política con recompensas.

Su relevancia radica en ser un ejemplo de especialización vertical sobre un modelo open source de 8B con licencia Apache 2.0, disponible en safetensors y en precisión BF16. El repositorio ocupa 16.4 GB, coherente con pesos en BF16 de un modelo de 8B parámetros. No se dispone de información sobre cuantizaciones publicadas, idiomas explícitos ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen/Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B, un modelo denso de 8.190.735.360 parámetros. El ajuste fino se ha realizado sobre el checkpoint base Qwen/Qwen3-8B con 100 pasos de entrenamiento, tasa de aprendizaje 1e-6 y semilla 42. Los datos de entrenamiento proceden de MMOPD Finance, con evaluación sobre FinQA.

La model card describe una estrategia de entrenamiento en la que las posiciones de prompt usan todas las respuestas con las recompensas originales, mientras que las posiciones de respuesta usan ventajas calculadas únicamente sobre respuestas completadas naturalmente. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO más allá de este esquema de recompensas. La inferencia recomendada es en precisión BF16.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Respuesta a preguntas sobre documentos financieros (FinQA), objetivo declarado del ajuste.
- Razonamiento y matemáticas financieras como consecuencia del entrenamiento sobre MMOPD Finance y FinQA.
- Capacidades heredadas de Qwen3-8B en generación de texto, código y razonamiento general, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo de pensamiento (thinking mode): no disponible explícitamente; Qwen3 lo soporta en el modelo base, pero no se confirma en este ajuste.

## Casos de uso

- Preguntas y respuestas sobre informes financieros: el modelo se ha ajustado sobre FinQA, por lo que puede responder preguntas numéricas y de razonamiento sobre estados financieros y tablas de resultados.
- Análisis de documentos contables: extracción de cifras y comparación de magnitudes entre ejercicios a partir de texto financiero.
- Asistentes para equipos de finanzas: apoyo en consultas sobre balances, cuentas de resultados y ratios, con respuestas generadas en texto.
- Validación de pipelines de evaluación FinQA: el checkpoint con 100 pasos permite comparar el efecto del ajuste frente al modelo base en tareas de QA financiero.
- Investigación en optimización con recompensas: el esquema de ventajas descrito en la model card lo hace útil como referencia para estudios de RL sobre modelos de 8B.
- Despliegue en entornos con licencia permisiva: al ser Apache 2.0 y safetensors, puede integrarse en productos propietarios sin restricciones copyleft.
- Generación de explicaciones financieras: redacción de resúmenes y justificaciones a partir de datos contables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16.4 GB de pesos, más overhead de activaciones y caché KV, por lo que se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: A100 40GB, H100 80GB, L40S 48GB o RTX 4090 24GB para BF16.
- En consumer GPU: cabe en RTX 4090 24GB en BF16; en GPUs de 16 GB sería necesario cuantizar, aunque no se publican versiones cuantizadas.
- Opciones de despliegue: transformers (carga indicada en la model card con `AutoModelForCausalLM` y `use_safetensors=True`), vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Route-step100 | 8.190.735.360 | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste fino sobre FinQA |
| Qwen/Qwen3-8B | 8B aprox. | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste financiero |
| Otros modelos de QA financiero | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

La comparación directa con el modelo base Qwen/Qwen3-8B es la más relevante: el ajuste añade especialización en FinQA a costa de posibles regresiones en capacidades generales no evaluadas. No se dispone de resultados de benchmarks que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Riesgo de alucinación en cifras financieras: al ser un modelo generativo ajustado sobre QA, puede producir números o referencias incorrectas en contextos contables.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Idiomas: no declarados; no se garantiza un rendimiento multilingüe más allá del inglés probable del dataset FinQA.
- Contexto: la longitud de contexto no está documentada en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B también es Apache 2.0, por lo que no hay restricciones copyleft conocidas.
- Advertencia de producción: el modelo tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-24; no hay evidencia de validación externa ni de resultados de benchmarks.
- Integridad: la model card indica que los pesos son para inferencia y que los SHA256 están en `checksums.json`; conviene verificarlos antes de desplegar.
- Especialización estrecha: el ajuste de 100 pasos sobre FinQA puede degradar capacidades generales del modelo base si se usa fuera del dominio financiero.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Route-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper FinQA: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
