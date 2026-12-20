# rikicecchi/ragdoll

## Resumen

RAGdoll es un ajuste fino (fine-tune) de Qwen3.5-9B publicado por el usuario rikicecchi en Hugging Face, orientado a un caso de uso muy concreto: consultar un grafo de conocimiento (knowledge graph), citar las evidencias utilizadas y declarar explícitamente cuando no hay evidencia suficiente para responder. No es un modelo generalista, sino un componente especializado dentro del ecosistema RAGdoll, cuyo motor de grafo y planificador de consultas se distribuye por separado en el repositorio de GitHub del proyecto.

El modelo se publica como un GGUF cuantizado en Q4_K_M de 5,68 GB, listo para inferencia local con llama.cpp. Deriva de Qwen3.5-9B (8.953.803.264 parámetros según los metadatos del Hub) y se obtuvo fusionando un adaptador QLoRA NF4 (step 500) entrenado sobre el dataset `agentic-3x` y cuantizando el resultado con llama.cpp. La relevancia práctica está en sus métricas de citación y corrección de respuestas planificadas, muy superiores a los controles cuantizados equivalentes.

La licencia es Apache 2.0, heredada del modelo base, aunque los datos de entrenamiento tienen términos propios (MuSiQue, KQA Pro, artículos de Wikipedia). El proyecto está en fase temprana: 206 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (commit `c202236`) y aplica un ajuste fino con QLoRA en precisión NF4, fusionando el adaptador del step 500 sobre los pesos base. Después se cuantiza a Q4_K_M con llama.cpp (commit `62e9a6c`). El entrenamiento usó el dataset `agentic-3x` (identificador `379eb5163edc5d5f`), con 2.802 registros de entrenamiento y 570 de validación, y el run de exportación fue `20261214T202200Z-agentic-3x-export`.

Los datos de entrenamiento combinan mundos ficticios de RAGdoll (Apache 2.0), MuSiQue (CC BY 4.0), artículos enlazados de Wikipedia (CC BY-SA) y KQA Pro (CC BY-SA 4.0). El proyecto convirtió los ejemplos a trazas de consulta sobre grafo y generó variantes de respuesta. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible. La innovación destacable es el formato de salida esperado: respuestas con citas verificables y señalización de insuficiencia de evidencia, lo que exige un comportamiento de abstención calibrado.

## Capacidades

- Generación de texto orientada a consultas sobre grafos de conocimiento.
- Planificación de consultas: produce respuestas planificadas a partir de un plan de consulta generado por el motor RAGdoll.
- Citación de evidencias: emite citas con precisión y recall medibles (ver benchmarks).
- Detección de insuficiencia de evidencia: informa cuando no hay datos para responder.
- Conversación multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Razonamiento y código: no documentados específicamente para este fine-tune; hereda lo que aporte Qwen3.5-9B, pero no hay datos en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de consulta sobre grafos de conocimiento locales: el modelo recibe el plan de consulta del motor RAGdoll y devuelve una respuesta con citas a las aristas o nodos utilizados, lo que permite auditar cada afirmación. Es adecuado porque su métrica de recall de citas planificadas (88,86%) es muy superior a la del control (41,12%).
- Sistemas RAG con trazabilidad obligatoria: en dominios regulados (legal, sanitario, financiero) donde cada respuesta debe referenciar la fuente; el modelo está entrenado para citar y para abstenerse cuando falta evidencia.
- Detección de lagunas de conocimiento: el modelo reporta explícitamente falta de evidencia, lo que sirve para marcar consultas que requieren ampliar el grafo o el corpus.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el GGUF Q4_K_M de 5,68 GB cabe en GPUs de consumo con 8 GB o más de VRAM, y también en CPU con llama.cpp.
- Evaluación de pipelines de recuperación: al medir corrección con contexto dorado (85,86%) frente a corrección planificada (72,83%), el modelo permite separar errores del planificador de errores del generador.
- Prototipado de agentes de consulta estructurada: integrado con el script de configuración del proyecto (`--with-pretrained`), sirve para construir agentes que consultan grafos en lugar de índices vectoriales.
- Investigación en atribución y abstención: el modelo es un caso de estudio reproducible para medir precisión y recall de citas en respuestas generadas.

## Benchmarks y rendimiento

Evaluación sobre el split v3 held-out (datos de la model card):

| Modelo | Correccion con contexto dorado | Correccion de respuesta planificada | Precision de citas planificadas | Recall de citas planificadas |
|---|---:|---:|---:|---:|
| Control con cuantizacion equivalente | 59,69% | 44,02% | 97,34% | 41,12% |
| GGUF de referencia | 61,78% | 47,83% | 91,41% | 51,54% |
| RAGdoll threefold fine-tune | 85,86% | 72,83% | 93,90% | 88,86% |
| RAGdoll evidence-sufficiency fine-tune | 83,25% | 74,46% | 91,40% | 87,68% |

Nota de la model card: el threefold fine-tune no superó el umbral de precisión de citas planificadas del control equivalente. En el split de validación ampliado alcanzó un 88,48% de corrección en modo recuperación con 24 candidatos léxicos y 24 elementos de contexto. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6-7 GB con Q4_K_M (archivo de 5,68 GB más overhead de contexto y KV cache); no se especifica el tamaño de contexto, por lo que la cifra es orientativa.
- GPU recomendadas: no documentadas por el autor. Por tamaño, encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100; en GPUs de 8 GB el margen es ajustado.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama (compatible con GGUF), y el script de configuración del proyecto RAGdoll con `--with-pretrained`. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAGdoll (Qwen3.5-9B fine-tune) | 8,95 B | No disponible | Consulta a grafo con citas y abstención | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen3.5-9B (base) | 8,95 B | No disponible | Modelo generalista | Apache 2.0 (segun el proyecto) | Pesos en HF |
| Control cuantizado equivalente | 8,95 B | No disponible | Base sin fine-tune, misma cuantizacion | Apache 2.0 | Referencia interna del proyecto |

La comparativa se limita al propio ecosistema del proyecto porque no hay datos de modelos externos en la información disponible. Frente al control cuantizado, RAGdoll mejora la corrección con contexto dorado en 26,17 puntos y el recall de citas planificadas en 47,74 puntos, a costa de una precisión de citas ligeramente inferior (93,90% frente a 97,34%).

## Limitaciones y advertencias

- El threefold fine-tune no alcanzó el umbral de precisión de citas planificadas definido frente al control cuantizado; la precisión baja de 97,34% a 93,90%.
- Es un modelo especializado: su rendimiento fuera del flujo "plan de consulta + grafo" no está evaluado y no debe asumirse.
- Riesgo de alucinación: aunque está entrenado para abstenerse, no hay datos de tasa de alucinación fuera del split de evaluación del proyecto.
- Idiomas soportados no declarados; no se recomienda asumir multilingüismo sin validación previa.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento con grafos o planes de consulta extensos.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento tienen términos propios (MuSiQue CC BY 4.0, KQA Pro CC BY-SA 4.0, Wikipedia CC BY-SA); revisar las obligaciones de atribución antes de uso comercial.
- Proyecto muy reciente y con poca tracción (206 descargas, 0 likes); no hay evidencia de mantenimiento a largo plazo.
- Depende del motor RAGdoll para el grafo y el planificador; el GGUF por sí solo no ejecuta el flujo completo.
- No hay información sobre sesgos conocidos ni sobre comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikicecchi/ragdoll
- Repositorio del motor RAGdoll: https://github.com/cekkr/ragdoll
- Script de configuración con modelo preentrenado: https://github.com/cekkr/ragdoll#use-the-fine-tuned-model
- Informe de resultados del fine-tune: https://github.com/cekkr/ragdoll/blob/main/docs/FINETUNE.md#rocm-results-2026-12-14
- Data card v3: https://github.com/cekkr/ragdoll/tree/main/datasets/agentic-1k-v3
- Modelo base Qwen3.5-9B (commit c202236): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset MuSiQue: https://github.com/StonyBrookNLP/musique
- Dataset KQA Pro: https://github.com/shijx12/KQAPro_Baselines
- Copyright de Wikipedia: https://en.wikipedia.org/wiki/Wikipedia:Copyrights
