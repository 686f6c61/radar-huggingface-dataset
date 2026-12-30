# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantización en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con llama.cpp. El artefacto principal es un fichero MXFP4 de 12,11 GB reconstruido con una combinación de OBS y GPTQ, pensado para ejecutar el modelo en GPUs de consumo con contexto largo (32K en una GPU de 16 GB). El modelo base tiene 20.914.757.184 parámetros según los metadatos del Hub.

Su relevancia inmediata es práctica: permite ejecutar un modelo de 20B en local con llama.cpp y servidor compatible con la API de OpenAI, manteniendo una divergencia KL de 0,0838 en chat de texto frente al modelo original, ligeramente mejor que el fichero de referencia de ggml-org del mismo tamaño (0,0882). La licencia Apache 2.0, heredada del modelo base, facilita su evaluación y despliegue en entornos de desarrollo e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base openai/gpt-oss-20b; detalles específicos no disponibles en la información proporcionada) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo con `-c 32768`); límite máximo del modelo base no disponible |
| Tipos de cuantizacion | MXFP4 (fichero de 12,11 GB reconstruido con OBS/GPTQ); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY y NOTICE adicionales) |
| Formato de pesos | GGUF para llama.cpp |

Metadatos adicionales del Hub: 11.618 descargas, tamaño del repositorio 12,2 GB, librería `gguf`, pipeline `text-generation`, etiquetas `imatrix` y `conversational`, y compatibilidad con endpoints. Fecha de creación 2026-11-26; última actualización 2026-12-28.

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantización, no a un entrenamiento desde cero. El modelo base es openai/gpt-oss-20b, y el repositorio redistribuye un fichero GGUF en MXFP4 de 12,11 GB para llama.cpp. La reconstrucción del fichero se realizó con una técnica que combina OBS (optimal brain surgeon) y GPTQ, según el changelog del 2026-12-06.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base más allá de su identificación. La model card incluye comparativas de fidelidad de la cuantización mediante divergencia KL y acuerdo top-1, que se recogen en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja mediante `--jinja` en llama.cpp.
- Servidor compatible con la API de OpenAI mediante `llama-server` (uso con `-hf Xylolabs/gpt-oss-20b-GGUF:MXFP4`).
- Ejecución local en llama.cpp desde el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Contexto de hasta 32.768 tokens en la configuración recomendada.
- Uso con agentes de programación mediante el prompt de inicio rápido de la model card.
- Capacidades de visión, audio, tool calling o razonamiento multi-paso: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Servidor local compatible con OpenAI: desplegar `llama-server -hf Xylolabs/gpt-oss-20b-GGUF:MXFP4 --jinja -ngl 99 -c 32768` permite sustituir llamadas a una API remota por inferencia local en un endpoint con el mismo esquema, útil para entornos de desarrollo sin conexión o con requisitos de privacidad.
- Asistente de código en local con agentes: el prompt de inicio rápido incluido en la model card está orientado a que un agente de programación levante el modelo en llama.cpp y lo use como backend, lo que permite integrarlo en flujos de edición asistida sin salir a servicios externos.
- Evaluación de modelos en investigación: al tratarse de una cuantización con métricas de fidelidad publicadas (KL y top-1 frente al original), es adecuada para comparar el impacto de la cuantización en tareas de chat antes de decidir qué fichero usar en producción.
- Chat conversacional con memoria extensa: los 32K tokens de contexto en una GPU de 16 GB permiten mantener conversaciones largas multi-turno o procesar documentos extensos en una sola pasada.
- Prototipado de aplicaciones de texto en estaciones de trabajo: un modelo de 20B en 12,11 GB cabe en GPUs de consumo de 16 GB, lo que facilita el desarrollo iterativo sin presupuesto de infraestructura dedicada.
- Despliegue en entornos con licencia permisiva: la licencia Apache 2.0 facilita la evaluación interna y la integración en herramientas de desarrollo, siempre que se revisen USAGE_POLICY y NOTICE.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval. No se han publicado resultados de benchmarks de tareas en la información disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MXFP4 | 12,110 | 0,0676 | 85,1% | 0,0838 | 83,8% | 0,0777 | 83,5% |

Referencia adicional de la model card: en chat de texto, la KL de este fichero es 0,0838 frente a 0,0882 del fichero de ggml-org del mismo tamaño. Una KL menor indica mayor cercanía al modelo original; top-1 es la fracción de tokens en que ambos eligen el mismo token. Los otros publicadores y el método de comparación se detallan en BENCHMARKS.md del repositorio. No se aportan datos de los modelos con los que se compara, aparte de ese valor de KL del fichero de ggml-org.

## Requisitos de hardware

- VRAM estimada: el fichero MXFP4 ocupa 12,11 GB, y según la model card cabe en una GPU de 16 GB con un contexto de 32K.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para la configuración descrita (32K de contexto); modelos concretos como RTX 4090, A100 o H100 no se mencionan en la información proporcionada.
- Cabe en GPU de consumo: sí, según la model card, en una GPU de 16 GB con 32K de contexto; no se especifica una lista de GPUs concretas.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99` para descargar todas las capas en GPU; otros motores (vLLM, Ollama, TGI) no están indicados en la información disponible.
- Latencia y throughput: no disponibles.
- Requisito de versión: llama.cpp en el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL en chat) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs/gpt-oss-20b-GGUF (MXFP4) | 20.914.757.184 | 32K en ejemplo de uso | 0,0838 | Apache 2.0 | Hugging Face, GGUF 12,11 GB |
| Fichero GGUF de ggml-org (mismo tamano) | no disponible | no disponible | 0,0882 | no disponible | no disponible |
| openai/gpt-oss-20b (modelo base) | 20.914.757.184 (según metadatos del modelo cuantizado) | no disponible | referencia (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: introduce pérdida de precisión respecto al modelo original, cuantificada por una KL de 0,0676–0,0838 según el conjunto de evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la información disponible; es un caveat general de los modelos de generación de texto.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad fuera del idioma principal de entrenamiento del modelo base.
- Requiere una versión reciente de llama.cpp (commit indicado o posterior); versiones anteriores pueden no cargar correctamente el formato o la plantilla.
- La licencia Apache 2.0 va acompañada de USAGE_POLICY y NOTICE en el repositorio; deben revisarse antes de uso comercial o redistribución.
- Solo se publica una cuantización MXFP4; no hay otras variantes de precisión disponibles en este repositorio.
- No hay datos publicados de latencia, throughput ni de benchmarks de tareas, lo que limita la evaluación de rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-gguf/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/LICENSE
- USAGE_POLICY: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/USAGE_POLICY
- NOTICE: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/NOTICE
