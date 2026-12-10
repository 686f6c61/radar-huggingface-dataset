# vycecrash/gliner2.5-decide-vyce

## Resumen

`vycecrash/gliner2.5-decide-vyce` es una copia sin modificar (snapshot) del modelo `fastino/GLiNER2.5-Decide`, publicada por el usuario vycecrash con el objetivo de conservar una versión estable de los pesos aunque el repositorio original cambie. No se trata de un modelo nuevo ni de un fine-tuning: los pesos, el tokenizador y la configuración son idénticos a los del modelo base, y se redistribuyen bajo la misma licencia Apache 2.0.

El modelo subyacente pertenece a la familia GLiNER2, desarrollada por Fastino, orientada a la extracción de información y al reconocimiento de entidades nombradas (NER) de forma zero-shot. GLiNER2.5-Decide se construye sobre `fastino/gliner2-large-v1` y añade una capa de decisión que permite resolver tareas de extracción estructurada sin entrenamiento específico por tarea.

Con 486.444.053 parámetros (aproximadamente 486 M) y un tamaño de repositorio de 1,9 GB, es un modelo de escala media pensado para despliegue en producción con requisitos de hardware moderados. Su relevancia radica en su utilidad como componente fiable de extracción de entidades en pipelines de NLP, especialmente cuando se necesita una referencia congelada y auditable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia GLiNER2, encoder basado en transformer; detalles no especificados en la información proporcionada) |
| Parámetros totales | 486.444.053 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo pertenece a la familia GLiNER2 y que su base es `fastino/gliner2-large-v1`. GLiNER2 es una línea de modelos diseñada para extracción de información zero-shot, con un encoder tipo transformer y una cabeza de decisión que permite formular tareas de extracción mediante prompts estructurados. El repositorio incluye un `encoder_config/config.json` separado del `config.json` principal, lo que sugiere una arquitectura con encoder y módulo de decisión diferenciados.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Esta ficha es un snapshot: no se ha realizado ningún entrenamiento adicional ni modificación de los pesos respecto al modelo original.

## Capacidades

- Extracción de entidades nombradas (NER) zero-shot mediante prompts de tipos de entidad.
- Extracción de información estructurada sin necesidad de fine-tuning por tarea.
- Clasificación y decisión sobre esquemas de extracción definidos por el usuario (de ahí el sufijo "Decide").
- Procesamiento de texto en varios idiomas (los idiomas concretos no están especificados en la información disponible).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de entidades en documentos legales: el modelo permite definir tipos de entidad personalizados (partes, fechas, importes, cláusulas) mediante prompts y extraerlos sin entrenamiento adicional, lo que facilita el procesamiento de contratos en pipelines automatizados.
- Enriquecimiento de datos en CRM: se puede usar para identificar nombres de empresas, cargos, correos y teléfonos en correos y notas de reuniones, alimentando bases de datos estructuradas.
- Procesamiento de noticias y monitorización de medios: extracción de personas, organizaciones y localizaciones para sistemas de seguimiento de menciones y análisis de sentimiento a nivel de entidad.
- Anonimización y cumplimiento normativo (RGPD): detección de datos personales en textos antes de su almacenamiento o compartición, usando esquemas de entidad adaptados a categorías sensibles.
- Análisis de documentos científicos: extracción de autores, afiliaciones, métodos y métricas de artículos para construir grafos de conocimiento o bases de datos bibliográficas.
- Preprocesado para RAG: extracción de entidades y relaciones de fragmentos de texto para mejorar la indexación y el filtrado de recuperación en sistemas de generación aumentada.
- Moderación de contenido: identificación de entidades y términos relevantes en textos generados por usuarios para su revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1,9 GB de pesos, más overhead de activaciones y tokenizador; se recomienda un mínimo de 4 GB de VRAM.
- En fp16/bf16: aproximadamente 1 GB de pesos; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- GPU recomendadas para producción: NVIDIA T4, L4, A10G o A100 para despliegues con alta concurrencia; RTX 4090 para desarrollo y pruebas.
- Opciones de despliegue: al ser un modelo de extracción con arquitectura específica, no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI; el despliegue habitual sería mediante la librería GLiNER o el código del repositorio original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vycecrash/gliner2.5-decide-vyce | 486 M | no disponible | Extracción NER zero-shot | apache-2.0 | Hugging Face |
| fastino/GLiNER2.5-Decide (original) | 486 M | no disponible | Extracción NER zero-shot | apache-2.0 | Hugging Face |
| fastino/gliner2-large-v1 (base) | no disponible | no disponible | Extracción NER zero-shot | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot sin modificaciones: cualquier mejora o corrección del modelo original no se reflejará en este repositorio.
- No se han documentado los idiomas soportados ni el comportamiento multilingüe; conviene validar el rendimiento en el idioma objetivo antes de usarlo en producción.
- Al ser un modelo de extracción, puede generar falsos positivos o negativos en entidades ambiguas o poco representadas en sus datos de entrenamiento; se recomienda evaluación con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; para producción es preferible referenciar el modelo original de Fastino.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento, lo que limita la evaluación de riesgos.

## Enlaces

- Repositorio del snapshot: https://huggingface.co/vycecrash/gliner2.5-decide-vyce
- Modelo original: https://huggingface.co/fastino/GLiNER2.5-Decide
- Modelo base: https://huggingface.co/fastino/gliner2-large-v1
