# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) orientado a tareas de razonamiento, y esta colección lo empaqueta para su uso con llama.cpp en un rango que va desde Q2_K hasta Q8_0, incluyendo además una serie de cuantizaciones propias de Xylolabs con calibración imatrix (IQ1_S hasta IQ4_NL).

El problema que resuelve esta publicación es práctico: permitir ejecutar un modelo de razonamiento de casi 4B parámetros en hardware de consumo, desde tarjetas con poca VRAM hasta estaciones de trabajo y Macs con memoria unificada. Las cuantizaciones van desde 1,14 GB (IQ1_S) hasta 4,08 GB (Q8_0), lo que abre el despliegue local incluso en GPUs de gama media y en equipos con memoria limitada.

La relevancia actual radica en la combinación de un modelo de razonamiento compacto con una escala de cuantización bien documentada: el autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantización con criterio de ingeniería en lugar de a ciegas. La licencia MIT del modelo base se mantiene en esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-reasoning) |
| Parametros totales | 3.836.021.856 (~3,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_XXS, IQ3_M, IQ2_M, IQ3_S, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 3,8 mil millones de parámetros, perteneciente a la familia Phi-4-mini de Microsoft y especializado en razonamiento. Esta publicación no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; esa información correspondería a la model card del modelo original de Microsoft, no incluida en la información disponible.

La innovación técnica de esta publicación concreta está en el proceso de cuantización: el autor aplica calibración imatrix y publica una evaluación de fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 de token, tanto en WikiText-2 como en un conjunto de prosa reservada. Además, la serie Xylolabs de cuantizaciones IQ (de IQ1_S a IQ4_NL) está marcada como "pending" en la model card, con tipos de tensor ajustados al tamaño de cuantizaciones públicas equivalentes, lo que conviene tener en cuenta antes de usarlas en producción.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matemático y resolución de problemas, según el propósito declarado del modelo base.
- Generación y comprensión de código, como capacidad esperable en la familia Phi-4-mini (no verificada en la información disponible para esta publicación).
- Conversación multi-turno (tag "conversational" en el repo).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: el modelo base es de razonamiento; la model card de esta cuantización no detalla el formato exacto de las etiquetas think.

## Casos de uso

- Razonamiento local en GPU de consumo: con la cuantización Q4_K_M (2,49 GB) el modelo cabe en GPUs de 8 GB o menos, permitiendo ejecutar tareas de razonamiento sin depender de la nube; es adecuado porque el tamaño reducido deja margen para el contexto KV.
- Asistente de análisis y resolución de problemas en estaciones de trabajo: con Q8_0 (4,08 GB) y 32K de contexto se obtiene la mayor fidelidad de la escala (91,53% de acuerdo top-1 en WikiText-2), apropiada para entornos donde prima la calidad sobre el ahorro de memoria.
- Despliegue en portátiles y Macs con memoria unificada: la escala de cuantizaciones bajas (IQ2_XXS de 1,29 GB, IQ1_S de 1,14 GB) permite ejecutar el modelo en equipos con 8 GB de RAM o menos, útil para prototipado y pruebas offline.
- Integración en pipelines de llama.cpp: al ser GGUF nativo, se puede servir mediante llama-cli o llama-server y encadenar con herramientas existentes del ecosistema (por ejemplo, como backend de asistentes de código o de documentación técnica).
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a un equipo de ingeniería seleccionar el nivel de cuantización óptimo para su presupuesto de memoria y su tolerancia a la degradación, sin necesidad de repetir la evaluación.
- Procesamiento de documentos largos: con 32K de contexto y una cuantización intermedia como Q5_K_M (2,81 GB, 75,09% top-1 en WikiText-2) se pueden resumir o analizar documentos extensos en hardware modesto.
- Educación e investigación reproducible: la licencia MIT y la disponibilidad de pesos GGUF facilitan su uso en laboratorios y cursos donde se necesita un modelo de razonamiento pequeño y auditable.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantización. Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,2 GB con IQ1_S hasta ~4,1 GB con Q8_0 para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada hasta 32K.
- GPU recomendadas según el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB); en todos los casos el autor indica Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí; con Q4_K_M (2,49 GB) o inferiores es viable en GPUs de 8 GB o menos, y con Q8_0 en GPUs de 8-12 GB o superiores.
- Memoria unificada: el autor cita Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y cualquier frontend compatible con GGUF (Ollama, LM Studio, etc., siempre que acepten el formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-GGUF (esta publicacion) | ~3,8B | 32K | GGUF (Q2_K–Q8_0 + IQ) | MIT | Hugging Face |
| microsoft/Phi-4-mini-reasoning | ~3,8B | No disponible | Safetensors (BF16) | MIT | Hugging Face |
| Alternativas de ~3-4B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento de modelos comparables, por lo que no es posible establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- Las cuantizaciones de la serie Xylolabs IQ (de IQ1_S a IQ4_NL) están marcadas como "pending" en la model card; sus tipos de tensor se ajustaron al tamaño de cuantizaciones públicas equivalentes, por lo que su fidelidad no está validada con la misma evaluación que la escala Q_K.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S a IQ3_XXS) degradan notablemente la fidelidad: Q2_K baja al 44,01% de acuerdo top-1 en WikiText-2, lo que puede comprometer tareas de razonamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia MIT del modelo base se mantiene, pero conviene verificar los términos del modelo original de Microsoft antes de un uso comercial a gran escala.
- El contexto máximo documentado es de 32K; superarlo puede degradar la calidad o provocar errores.
- El repo ocupa 36,9 GB, aunque cada archivo individual es mucho menor; hay que descargar solo la cuantización necesaria.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
