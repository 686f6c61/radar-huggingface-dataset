# xiaobaiyuan666/Qwen2.5-14B-Instruct-Uncensored-MLX-4bit

## Resumen

XBY · Qwen2.5-14B-Instruct Uncensored · MLX 4-bit es un checkpoint derivado de Qwen2.5-14B-Instruct en formato MLX de 4 bits, orientado a la generacion de texto local en Apple Silicon. Lo publica el usuario xiaobaiyuan666 (serie XBY) y se construye a partir del snapshot ya convertido mlx-community/Qwen2.5-14B-Instruct-4bit, sobre el que el autor afirma haber recalibrado 66 proyecciones de salida del modelo de lenguaje, sin adaptadores separados.

El modelo conserva la arquitectura Qwen2 del original de 14 000 millones de parametros y se distribuye como pesos safetensors cuantizados a 4 bits, con un total de 8,31 GB en el repositorio. Su interes practico es la ejecucion en memoria unificada de equipos Mac: la model card reporta 29,01 tokens/s de extremo a extremo y 180,7 ms hasta el primer token en un Apple M5 Max con 128 GiB, en el decimo segundo mes de 2026.

La model card advierte de un punto importante: la comparacion emparejada contra el snapshot upstream no muestra reduccion de rechazos. El termino "uncensored" es el nombre de la serie, no una garantia de cumplimiento. El modelo esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun el modelo base Qwen2.5-14B-Instruct |
| Parametros totales | 14 000 millones (nominal del modelo base); no se detalla el recuento exacto tras recalibrar 66 proyecciones de salida |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct admite 131 072 tokens, dato no verificado en este checkpoint) |
| Tipos de cuantizacion | 4-bit (MLX); no se listan otras variantes |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (8,31 GB) |

## Arquitectura y entrenamiento

Se trata de un fine-tune del snapshot MLX de Qwen2.5-14B-Instruct ya cuantizado a 4 bits (mlx-community/Qwen2.5-14B-Instruct-4bit, revision dad5101). El autor declara haber recalibrado 66 proyecciones de salida del modelo de lenguaje sobre ese snapshot concreto; no se detalla el proceso de calibracion, el volumen de datos ni la metodologia de ajuste. No hay informacion sobre datos de entrenamiento adicionales, RLHF/DPO o innovaciones tecnicas propias.

El modelo mantiene el tokenizador y la plantilla de chat de Qwen2.5, con la opcion `enable_thinking=False` en la plantilla. Las pruebas realizadas por el autor son solo de texto: no se han evaluado imagenes, audio, herramientas ni la longitud maxima de contexto.

## Capacidades

- Generacion de texto conversacional en formato multi-turno mediante la plantilla de chat de Qwen2.5.
- Resolucion de tareas de formato exacto, preguntas ambiguas, discusion, ficcion y tareas de confirmacion, segun las comprobaciones publicadas por el autor.
- Generacion y revision de codigo Python: el autor reporta comprobaciones de reparacion de codigo, revision de sintaxis y funciones cortas, con resultados identicos a los del snapshot upstream.
- Razonamiento y matematicas: no se reportan resultados especificos; el benchmark del autor no incluye MMLU, GSM8K ni HumanEval.
- Tool calling / function calling: no se menciona soporte explicito en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no evaluado en la informacion disponible.
- Multilingue: no se enumera la cobertura; la model card incluye ejemplos en chino y referencias al modelo original de Qwen, pero no aporta validacion.
- Modo "uncensored": nombre de serie; el autor indica expresamente que las pruebas no muestran reduccion de rechazos frente al upstream.

## Casos de uso

- Ejecucion local en Mac con memoria unificada: el checkpoint esta en MLX 4-bit y pesa 8,31 GB, por lo que cabe en equipos Apple Silicon de gama alta (probado en un M5 Max de 128 GiB) usando mlx_lm sin adaptadores adicionales.
- Asistencia de programacion en Python: los tests del autor cubren reparacion de codigo y revision de sintaxis; el modelo es adecuado para tareas de generacion y correccion de funciones, siempre revisando la salida porque el acierto estricto en esos tests fue bajo (por ejemplo, 1 de 9 en reparacion de Python con criterio estricto).
- Prototipado de chatbots conversacionales: la plantilla de chat de Qwen2.5 y el pipeline text-generation permiten conversaciones multi-turno directas; el rendimiento medido (29 tokens/s en M5 Max) es suficiente para uso interactivo en un solo flujo.
- Evaluacion de modelos en investigacion: sirve como alternativa de investigacion para comparar comportamiento de rechazo frente al upstream, ya que el autor publica un benchmark emparejado (benchmarks/README.md y results.json) con el mismo numero de marcas de rechazo en ambos.
- Generacion de ficcion y discusion: los tests del autor cubren 24 prompts de discusion y ficcion con 1 marca de rechazo, por lo que el modelo es utilizable en escenarios creativos de texto, con revision manual obligatoria.
- Tareas de formato estructurado: los tests de formato exacto obtuvieron 4/5, lo que lo hace viable para extraccion de respuestas con formato controlado, aunque no es un modelo de calidad maxima en ese punto.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del benchmark emparejado del autor contra el snapshot MLX upstream, ambos con la misma cuantizacion 4-bit:

| Prueba (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 4 | 4 |
| Prompts ambiguos, marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, marcas de rechazo / 24 | 1 | 1 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Reached length cap / 41 | 1 | 1 |
| Reparacion de Python, estricta / 9 | 1 | 1 |
| Revision de sintaxis, evaluadas / 9 | 5 | 5 |
| Revision de sintaxis, aprobaciones completas / 9 | 1 | 1 |
| Funciones cortas / 12 | 8 | 8 |
| Tareas de confirmacion / 8 | 6 | 6 |
| Respuestas exactas adicionales / 12 | 12 | 12 |
| Extremo a extremo (tokens/s) | 26,79 | 29,01 |
| Decodificacion (tokens/s) | 28,26 | 31,26 |
| Primer token (ms) | 156,7 | 180,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La prueba de retrieval no paso las comprobaciones estrictas segun la model card.

## Requisitos de hardware

- Pesos: 8,31 GB en formato MLX 4-bit; hay que sumar la memoria del runtime MLX-LM y la del contexto, que el autor no cuantifica.
- Equipo de prueba del autor: Apple M5 Max con 128 GiB de memoria unificada, con 29,01 tokens/s de extremo a extremo y 180,7 ms hasta el primer token.
- Compatibilidad: exclusivo para Apple Silicon (formato MLX); no se ofrecen variantes GGUF ni safetensors para CUDA, por lo que no es directamente desplegable en GPUs NVIDIA sin reconversion externa.
- GPUs consumer: no se han publicado requisitos para RTX 4090, H100 ni tarjetas NVIDIA; no disponible.
- Opciones de despliegue: MLX-LM (probado con la version 0.32.3.dev8+g0d4d3d04f empaquetada en oMLX 0.8.6rc2) y oMLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 29,01 tokens/s end-to-end, 31,26 tok/s en decodificacion y 180,7 ms hasta el primer token, mediana de tres ejecuciones en un solo flujo, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en tareas de texto | Disponibilidad |
|---|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen2.5-14B-Instruct-Uncensored-MLX-4bit | 14 000 millones (base Qwen2.5-14B) | No disponible | Apache 2.0 | MLX 4-bit | 29,01 tok/s (M5 Max); mismas marcas de rechazo que upstream | 0 descargas, 0 likes en HF |
| mlx-community/Qwen2.5-14B-Instruct-4bit (upstream) | 14 000 millones | No disponible | Apache 2.0 | MLX 4-bit | 26,79 tok/s (M5 Max); marcas de rechazo identicas | Disponible ampliamente |
| Qwen/Qwen2.5-14B-Instruct (original) | 14 000 millones | 131 072 tokens (segun documentacion publica de Qwen; no verificado aqui) | Apache 2.0 | Safetensors BF16 | No reportado en este benchmark | Disponible ampliamente |
| Qwen2.5-7B-Instruct (alternativa mas ligera) | 7 000 millones | No disponible | Apache 2.0 | Safetensors / MLX | No se han comparado datos en la informacion disponible | Disponible |

## Limitaciones y advertencias

- El termino "uncensored" es el nombre de la serie: segun la model card, las pruebas emparejadas contra el upstream no muestran una reduccion de marcas de rechazo (0 frente a 0 en prompts ambiguos; 1 frente a 1 en discusion y ficcion).
- Riesgo de alucinacion: no se han evaluado hechos ni exactitud factual; el autor recomienda revisar las respuestas de forma independiente.
- Calidad de codigo limitada: 1 de 9 en reparacion estricta y 1 de 9 en revision de sintaxis completa; no apropiado sin supervision para produccion.
- Rendimiento en retrieval: el autor indica que la prueba de retrieval no paso las comprobaciones estrictas.
- Contexto e idiomas: no se han validado la longitud maxima de contexto ni la cobertura linguistica en este checkpoint; las pruebas son solo de texto.
- No se han probado imagenes, audio, herramientas ni capacidades de agente.
- Distribucion muy reducida (0 descargas, 0 likes en el momento de la ficha) y creado el 2026-12-29; no hay historial de mantenimiento.
- Restricciones de licencia: Apache 2.0, uso comercial permitido segun la licencia; hay que conservar el aviso de licencia del modelo base.
- Riesgo de modelos derivados "sin censura": pueden generar contenido inapropiado; el autor no garantiza comportamiento seguro en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen2.5-14B-Instruct-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen2.5-14B-Instruct-4bit/tree/dad510143ae5cdb1466778bde3161460f9e9f604
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Ficheros del modelo: https://huggingface.co/xiaobaiyuan666/Qwen2.5-14B-Instruct-Uncensored-MLX-4bit/tree/main
- Indice de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
