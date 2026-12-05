# pranil00/ONIX-Yi-1.5-9B-Chat-GGUF

## Resumen

ONIX-Yi-1.5-9B-Chat-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo 01-ai/Yi-1.5-9B-Chat, publicada por el usuario pranil00 bajo la etiqueta de comunidad ONIX. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del Yi-1.5-9B-Chat original a un formato optimizado para inferencia local con llama.cpp y Ollama. El modelo base lo desarrolla 01-ai (01.AI), laboratorio fundado por Kai-Fu Lee.

El modelo resuelve el problema de ejecutar un LLM conversacional de aproximadamente 8.800 millones de parámetros en hardware de consumo, reduciendo el peso de los pesos de aproximadamente 17 GB en FP16 a unos 4,96 GB en Q4_K_M. La arquitectura subyacente es un transformer denso (no MoE) con atención estándar, entrenado originalmente por 01-ai con un contexto largo y capacidades multilingües.

La relevancia de esta ficha radica en que es una publicación de cuantización de terceros, sin model card detallada más allá de instrucciones de uso, con muy poca tracción (224 descargas, 0 likes) y sin benchmarks propios. Cualquier evaluación de rendimiento debe remitirse al modelo base Yi-1.5-9B-Chat, no a esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Yi-1.5-9B-Chat) |
| Parametros totales | 8.829.407.232 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Yi-1.5 soporta contexto largo; consultar model card de 01-ai) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano de pesos (Q4_K_M) | 4,96 GB |
| Tamano del repositorio | 5,3 GB |
| Modelo base | 01-ai/Yi-1.5-9B-Chat |
| Libreria | gguf |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion de pesos del Yi-1.5-9B-Chat de 01-ai al formato GGUF mediante llama.cpp, segun indica la model card ("Verified authentic tensor conversion via llama.cpp"), realizada en Apple Silicon con Metal. La arquitectura, por tanto, es la del modelo base: un transformer denso de tipo decoder-only con 8.829 millones de parametros.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de esta cuantizacion mas alla del esquema Q4_K_M estandar de llama.cpp. Para cualquier detalle de entrenamiento debe consultarse la model card oficial de 01-ai/Yi-1.5-9B-Chat.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Yi-1.5-9B-Chat.
- Razonamiento y comprension de instrucciones en formato chat (pipeline text-generation, tag conversational).
- Generacion de codigo y tareas de matematicas: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta publicacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere despliegue via infraestructura de inferencia compatible.

## Casos de uso

- Asistente conversacional local: ejecutable con `ollama run pranil00/ONIX-Yi-1.5-9B-Chat-GGUF` en un portatil o estacion de trabajo, adecuado para prototipos de chatbot sin dependencia de la nube gracias al peso reducido de 4,96 GB.
- Inferencia en hardware de consumo: al caber en GPUs con 6-8 GB de VRAM o incluso en CPU con RAM suficiente, permite desplegar un modelo de casi 9.000 millones de parametros en equipos sin aceleradores de datacenter.
- Desarrollo y pruebas offline: util para entornos sin conectividad o con requisitos de privacidad, donde los datos no pueden salir del dispositivo; el formato GGUF con llama.cpp facilita la ejecucion aislada.
- Prototipado rapido de aplicaciones de texto: integrable mediante llama.cpp o la CLI `llama-cli` para validar prompts y flujos conversacionales antes de migrar a un despliegue mayor.
- Educacion e investigacion: sirve para estudiar el efecto de la cuantizacion Q4_K_M frente a los pesos originales en tareas de generacion, comparando calidad y latencia.
- Base para ajuste fino ligero o evaluacion comparativa: al estar en GGUF puede emplearse como referencia de rendimiento en entornos con recursos limitados, aunque para entrenamiento conviene partir de los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Cualquier dato de rendimiento debe obtenerse de la model card oficial de 01-ai/Yi-1.5-9B-Chat o de evaluaciones independientes del modelo base, no de esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (pesos de 4,96 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 aunque sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas; tambien puede ejecutarse en CPU con al menos 8 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Yi-1.5-9B-Chat-GGUF`), llama.cpp (`llama-cli`), y potencialmente otros runners compatibles con GGUF como LM Studio o llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Yi-1.5-9B-Chat-GGUF (esta ficha) | 8,83 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 224 descargas |
| 01-ai/Yi-1.5-9B-Chat (modelo base) | 8,83 B | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face, oficial |
| Otras cuantizaciones GGUF del mismo base | 8,83 B | no disponible | GGUF (varios) | Apache 2.0 | Hugging Face, comunidad |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La diferencia principal entre esta publicacion y el modelo base es el formato (GGUF cuantizado frente a safetensors completos) y el autor de la conversion (comunidad frente a 01-ai).

## Limitaciones y advertencias

- Publicacion de terceros: no es una conversion oficial de 01-ai; la calidad de la cuantizacion depende del autor y no hay validacion independiente mas alla de la afirmacion de la model card sobre verificacion via llama.cpp.
- Perdida de precision por cuantizacion: Q4_K_M introduce degradacion respecto a FP16, especialmente en tareas de razonamiento, matematicas y codigo; no se han publicado mediciones de esta perdida.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada; deben asumirse los del modelo base Yi-1.5-9B-Chat.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta conversion.
- Contexto: no se especifica la longitud de contexto efectiva en esta publicacion; debe consultarse el modelo base y verificar que la configuracion de llama.cpp u Ollama la respete.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que la conversion cumple las condiciones del modelo base y citar adecuadamente.
- Traccion minima: 0 likes y 224 descargas; no hay evidencia de uso en produccion ni reportes de la comunidad.
- Model card escasa: no incluye informacion sobre datos de entrenamiento, evaluaciones ni limitaciones especificas.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/pranil00/ONIX-Yi-1.5-9B-Chat-GGUF
- Modelo base Yi-1.5-9B-Chat: https://huggingface.co/01-ai/Yi-1.5-9B-Chat
- llama.cpp (herramienta de conversion e inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
