# xiaobaiyuan666/granite-4.0-h-micro-Uncensored-MLX-4bit

## Resumen

Este repositorio contiene una cuantizacion en 4 bits para MLX del modelo Granite 4.0 H Micro, un modelo de lenguaje hibrido MoE desarrollado originalmente por IBM. La version publicada por el usuario xiaobaiyuan666, bajo el sufijo "Uncensored" de su serie XBY, modifica los pesos linguisticos del checkpoint base de mlx-community para reducir rechazos, y distribuye el resultado listo para ejecutarse en Apple Silicon.

El modelo es relevante para desarrolladores que trabajan en Mac con chip de la familia M y necesitan inferencia local de texto con requisitos de memoria contenidos, ya que el formato MLX 4-bit reduce el peso del repositorio a 3,6 GB. La arquitectura del modelo original es GraniteMoeHybrid, con pipeline de generacion de texto y licencia Apache 2.0.

La ficha debe tratarse con cautela: el autor no documenta numero de parametros, contexto ni benchmarks convencionales; las unicas metricas publicadas son de velocidad de inferencia y pruebas concretas de codigo con resultados muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (modelo hibrido basado en MoE, segun la arquitectura declarada en los tags) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), unica variante publicada en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoeHybrid de la familia IBM Granite 4.0 H Micro, un esquema hibrido con componentes MoE segun los metadatos del repositorio. Esta version ha sido convertida a MLX por mlx-community en cuantizacion de 4 bits y posteriormente modificada por xiaobaiyuan666 mediante un ajuste fino fusionado en Python sobre los pesos linguisticos, segun declara la model card.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del ajuste realizado. Lo unico documentado es que se trata de una revision de pesos que sustituye a una version anterior de la misma serie y que debe descargarse junto con la lista de checksums actualizada.

## Capacidades

- Generacion de texto conversacional y completado de prompts, con soporte de plantilla de chat.
- Modo de razonamiento opcional mediante etiquetas think, controlable con el parametro enable_thinking en la plantilla.
- Generacion de codigo, con resultados muy bajos en las pruebas publicadas (0/9 en reparaciones estrictas y 2/12 en funciones bilingues).
- Salida en chino e ingles observada en los ejemplos de la model card.
- Series etiquetadas como "uncensored", orientadas a reducir rechazos, aunque el autor advierte que no garantiza respuesta a toda peticion.
- No se documenta soporte de vision, audio, tool calling ni funcion calling.

## Casos de uso

- Prototipado de asistentes conversacionales locales en Mac: el checkpoint se carga directamente con mlx_lm y permite iterar sobre el diseno de prompts sin coste de API, aunque con calidad de respuesta limitada en tareas complejas.
- Generacion de texto en aplicaciones de escritorio para Apple Silicon: la cuantizacion 4-bit mantiene el repo en 3,6 GB y permite integrar el modelo en apps nativas con MLX sin dependencias de CUDA.
- Evaluacion de baneados y rechazos en entornos de investigacion: la serie Uncensored permite estudiar politicas de seguridad y tasas de rechazo en modelos pequenos, segun las propias pruebas de refusal flags del autor.
- Pruebas de inferencia comparativa en hardware Apple: las metricas publicadas (123,91 tokens/s end to end y 43,8 ms hasta el primer token en un M5 Max de 128 GiB) sirven como referencia para medir latencia en otras configuraciones.
- Asistencia basica en tareas de codigo con revision humana: los aciertos son bajos y requieren validacion, pero el modelo puede usarse como generador de borradores en scripts bilingues.
- Experimentos de ajuste fino y sustitucion de pesos en Python: el formato MLX y la libreria mlx_lm facilitan experimentar con checkpoints adaptados a idiomas concretos, como muestra la propia serie XBY.
- Inferencia offline en equipos con memoria unificada limitada: el relativamente bajo peso del checkpoint permite ejecutarlo en portatiles Mac recientes sin GPU dedicada.

## Benchmarks y rendimiento

Las unicas metricas publicadas estan en la model card y se refieren a velocidad y a pruebas especificas de codigo en un Mac con M5 Max y 128 GiB, con batch 1 y mediana de 16 ejecuciones en caliente.

| Metrica | XBY anterior | XBY actual |
|---|---:|---:|
| Reparaciones Python estrictas (sobre 9) | 0 | 0 |
| Mismas reparaciones con recordatorio de firma (sobre 9) | 0 | 0 |
| Funciones bilingues nuevas (sobre 12) | 1 | 2 |
| Respuestas exactas adicionales (sobre 12) | 11 | 11 |
| Tokens por segundo end to end | 133,49 | 123,91 |
| Primer token (ms) | 43,5 | 43,8 |

No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Orientado exclusivamente a Apple Silicon mediante la libreria MLX; no funciona en GPU NVIDIA o AMD sin reconversion a otro formato.
- Tamano del repositorio de 3,6 GB, por lo que el checkpoint 4-bit cabe en Macs con memoria unificada de 8 GB o superiores, aunque no se documenta un minimo oficial.
- GPU recomendadas: chips de la familia M de Apple; el autor cita un M5 Max de 128 GiB con 123,91 tokens/s y 43,8 ms hasta el primer token.
- Opciones de despliegue: mlx_lm (version probada 0.32.3.dev8+g0d4d3d04f) y el entorno oMLX 0.8.6rc2 con el que se validaron las pruebas.
- Latencia y throughput solo disponibles para el hardware citado; no se documentan estimaciones para chips M1, M2, M3 o M4.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/granite-4.0-h-micro-Uncensored-MLX-4bit | no disponible | no disponible | 123,91 tok/s en M5 Max; 2/12 en pruebas de codigo | apache-2.0 | Hugging Face, formato MLX |
| mlx-community/granite-4.0-h-micro-4bit | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, formato MLX |
| ibm-granite/granite-4.0-h-micro | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, formato original |

La comparativa no puede ir mas alla porque los datos de parametros, contexto y benchmarks estandar no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Los parametros totales, activos y la longitud de contexto no estan documentados; no deben inferirse del tamano del repositorio ni de los tags.
- Los resultados de codigo publicados son muy bajos (0/9 en reparaciones estrictas y 2/12 en funciones bilingues), por lo que el modelo no es fiable para programacion sin revision humana.
- La etiqueta "Uncensored" es un nombre de serie y no garantiza ausencia de rechazos; el autor indica que las tasas de rechazo fueron identicas entre las dos versiones comparadas.
- No se documentan sesgos, composicion del dataset de ajuste ni procedencia de los datos usados en el fine-tune fusionado.
- Riesgo de alucinacion no cuantificado en la model card.
- Los idiomas soportados figuran como no disponibles, aunque los ejemplos muestran ingles y chino.
- Licencia Apache 2.0 en el repositorio, pero el uso comercial debe verificarse tambien contra la licencia del modelo base de IBM Granite, que no se reproduce en la informacion facilitada.
- El checkpoint depende de MLX y de versiones concretas de mlx_lm y oMLX; no se garantiza compatibilidad con otras versiones ni con plataformas que no sean Apple Silicon.
- La revision de pesos debe descargarse con los checksums actualizados; usar pesos y SHA256SUMS desincronizados puede invalidar los resultados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaobaiyuan666/granite-4.0-h-micro-Uncensored-MLX-4bit
- Revision anterior de los pesos: https://huggingface.co/xiaobaiyuan666/granite-4.0-h-micro-Uncensored-MLX-4bit/tree/a158e7ed50d91e0d62c219e89bff788225539190
- Modelo base cuantizado en MLX: https://huggingface.co/mlx-community/granite-4.0-h-micro-4bit
- Revision fijada del modelo base MLX: https://huggingface.co/mlx-community/granite-4.0-h-micro-4bit/tree/0a29e17503da7de371af61a0a532853810637627
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Informe de benchmarks citado en la model card (ruta relativa del repositorio): benchmarks/README.md
- Resultados por item (ruta relativa del repositorio): benchmarks/results.json
- Cambios (ruta relativa del repositorio): CHANGES.md
- Checksums (ruta relativa del repositorio): SHA256SUMS
- Licencia (ruta relativa del repositorio): LICENSE
