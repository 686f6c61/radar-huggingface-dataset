# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF

## Resumen

Este repositorio contiene una cuantizacion en formato GGUF del modelo Mistral-Small-3.2-24B-Instruct-2506, publicado por el usuario richardyoung bajo el identificador Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic. Se trata de una variante modificada del modelo Mistral Small 3.2 de Mistral AI, en la que se han aplicado tecnicas de "abliteration" (eliminacion de mecanismos de rechazo) y un proceso denominado DiM, orientadas a reducir las restricciones de contenido del modelo original. El resultado es un modelo de 23.572.403.200 parametros (aproximadamente 24B) con licencia Apache 2.0.

La relevancia de esta publicacion es doble. Por un lado, ofrece el modelo en formato GGUF optimizado con imatrix, lo que permite su ejecucion en llama.cpp y Ollama sobre hardware de consumo. Por otro lado, documenta una practica de investigacion controvertida: la modificacion de pesos para eliminar comportamientos de rechazo, algo que tiene implicaciones eticas y de seguridad importantes para cualquier uso en produccion.

El repositorio esta marcado como de acceso restringido (gated), requiere aceptar condiciones en Hugging Face y cuenta con un volumen de descargas muy bajo (85 descargas, 0 likes en el momento de la consulta). Los metadatos indican soporte unicamente para ingles y una arquitectura derivada de Mistral Small 3.2, aunque los detalles especificos de la arquitectura base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Mistral Small 3.2, transformer denso segun el modelo base) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles, con imatrix; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que deriva de Mistral Small 3.2 (modelo base richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic, a su vez derivado de Mistral-Small-3.2-24B-Instruct-2506). Por el tamano de parametros (23,6B) y la nomenclatura de Mistral, se trata presumiblemente de un transformer denso, pero no se confirma en los metadatos.

El proceso de entrenamiento o modificacion aplicado incluye dos tecnicas declaradas en el nombre y las etiquetas: "DiM" y "heretic". La etiqueta "abliterated" indica que se han alterado los pesos para suprimir el comportamiento de rechazo aprendido durante el alineamiento (RLHF/DPO) del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se realizo un ajuste fino adicional tras la ablacion. La cuantizacion se ha realizado con imatrix, una tecnica de calibracion por matrices de importancia que mejora la calidad de los GGUF en niveles bajos de bits.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct original.
- Razonamiento y respuesta a instrucciones, presumiblemente con menor tasa de rechazo que el modelo base debido a la ablacion.
- Generacion de codigo y matematicas (capacidades tipicas de Mistral Small, no verificadas en esta variante).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Multilingue: limitado a ingles segun los metadatos, aunque el modelo base Mistral Small soporta varios idiomas.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar experimentalmente el efecto de la ablacion de rechazos sobre el comportamiento del modelo, comparando respuestas con el original.
- Evaluacion de tecnicas de cuantizacion: al estar disponible en GGUF con imatrix, sirve para medir la degradacion de calidad en distintos niveles de cuantizacion frente al modelo en precision completa.
- Despliegue local en hardware de consumo: el formato GGUF permite ejecutarlo con llama.cpp u Ollama en equipos con GPU consumer, util para prototipado offline.
- Generacion de texto creativo sin filtros: escenarios donde se requiere contenido que el modelo base rechazaria, siempre con supervision humana y dentro del marco legal aplicable.
- Pruebas de robustez y red teaming: analisis de como responde un modelo ablacionado ante prompts adversarios, para informar politicas de seguridad.
- Benchmarking comparativo de variantes comunitarias: comparacion de rendimiento entre el modelo original y esta version modificada en tareas estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~23,6B en GGUF, las cuantizaciones Q4 requieren aproximadamente 14-16 GB de VRAM; Q5 en torno a 17-19 GB; Q8 cerca de 25-27 GB. Estas cifras son estimaciones estandar por tamano y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4/Q5; A100 40/80 GB o H100 para precisiones mayores y mayor throughput.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones muy agresivas (Q3 o inferiores).
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (original) | ~24B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo oficial con alineamiento intacto |
| Esta variante (DiM-heretic GGUF) | 23,6B | no disponible | Apache 2.0 | GGUF | Ablacionado, solo ingles, acceso restringido |
| Mistral-Small-3.1-24B-Instruct | ~24B | no disponible | Apache 2.0 | safetensors, GGUF | Version anterior de la familia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazos elimina salvaguardas del modelo original, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal.
- Riesgo elevado de alucinacion, no cuantificado en esta variante.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado y probablemente sea inferior al del modelo base.
- Longitud de contexto no documentada; no asumir la del modelo original sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo ablacionado puede incumplir politicas de plataformas, terminos de servicio o normativa aplicable.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados.
- Baja traccion de la comunidad (85 descargas, 0 likes): sin validacion externa significativa.
- El proceso DiM no esta documentado en la informacion disponible; se desconoce su impacto exacto en los pesos.
- No apto para produccion sin evaluacion de seguridad previa y supervision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF
- Modelo base intermedio: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
