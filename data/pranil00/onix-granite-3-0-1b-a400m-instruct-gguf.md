# pranil00/ONIX-granite-3.0-1b-a400m-instruct-GGUF

## Resumen

ONIX-granite-3.0-1b-a400m-instruct-GGUF es una cuantizacion en formato GGUF (Q5_K_M) del modelo IBM granite-3.0-1b-a400m-instruct, publicada por el usuario pranil00 bajo la etiqueta de comunidad ONIX. Se trata de una conversion de pesos realizada con llama.cpp sobre hardware Apple Silicon (Metal), pensada para ejecucion local en entornos con recursos limitados. El modelo base es un transformer denso de IBM con 1.334.628.352 parametros totales, disenado para instrucciones y generacion de texto conversacional.

La relevancia de esta publicacion es practica: ofrece los pesos del modelo de IBM en un formato listo para Ollama y llama.cpp con un tamano de fichero de aproximadamente 0,89 GB, lo que permite desplegarlo en portatiles y equipos sin GPU dedicada. La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial.

No obstante, la model card es extremadamente escueta: no documenta composicion del dataset, idiomas soportados, resultados de benchmarks ni detalles de entrenamiento mas alla de la referencia al modelo original de IBM. Las descargas y likes registrados son cero en el momento de la consulta, y el repositorio se creo y actualizo el mismo dia (3 de diciembre de 2026), lo que indica una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base IBM granite-3.0-1b-a400m-instruct) |
| Parametros totales | 1.334.628.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base de IBM, un transformer denso de aproximadamente 1,3 mil millones de parametros. La model card de esta cuantizacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esos detalles, en su caso, residen en la documentacion del modelo original de IBM, no en este repositorio.

La unica innovacion tecnica documentada en esta publicacion es el propio proceso de cuantizacion: conversion autentica de tensores mediante llama.cpp con el esquema Q5_K_M, verificada por el autor y realizada en Apple Silicon con Metal. El resultado es un fichero de pesos de 0,89 GB frente al tamano del repositorio de 1,0 GB, con una perdida de precision de 5 bits por peso en la mayoria de las capas.

## Capacidades

- Generacion de texto conversacional orientada a instrucciones, heredada del modelo instruct de IBM.
- Razonamiento basico y respuesta a preguntas en formato de chat multi-turno.
- Ejecucion local en CPU y GPU de gama baja gracias al formato GGUF cuantizado.
- Compatibilidad con endpoints y herramientas que consumen GGUF (Ollama, llama.cpp).
- Soporte de tool calling y function calling: no documentado en esta model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el fichero Q5_K_M de 0,89 GB permite arrancar un chatbot con Ollama en un portatil sin GPU dedicada, ideal para validar prompts antes de migrar a un modelo mayor.
- Generacion de texto en aplicaciones de escritorio: al integrarse via llama.cpp, el modelo puede embeberse en herramientas de escritorio para resumen o redaccion asistida sin depender de la nube.
- Filtrado y clasificacion de texto en pipelines ligeros: su tamano reducido permite ejecutar tareas de etiquetado o reformateo en lotes sobre CPU en entornos con presupuesto de computo minimo.
- Educacion y demostraciones de IA local: sirve como ejemplo didactico de cuantizacion GGUF y despliegue con Ollama en cursos y talleres.
- Pruebas de regresion de infraestructura: util para verificar que un stack de inferencia (Ollama, llama.cpp, servidores compatibles con GGUF) funciona correctamente antes de cargar modelos de mayor tamano.
- Asistencia offline en dispositivos con conectividad limitada: el modelo puede desplegarse en equipos aislados donde no se permite enviar datos a servicios externos, siempre que se acepte su calidad limitada por el tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizacion Q5_K_M (0,89 GB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, Apple Silicon, etc.).
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-granite-3.0-1b-a400m-instruct-GGUF`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-granite-3.0-1b-a400m-instruct-GGUF (este) | 1,33 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Hugging Face, Ollama |
| ibm-granite/granite-3.0-1b-a400m-instruct (base) | 1,33 B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otros modelos ~1B cuantizados en GGUF | ~1-2 B | variable | variable | GGUF | Hugging Face |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion disponible; se recomienda consultar la model card del modelo base de IBM para obtener contexto y benchmarks de referencia.

## Limitaciones y advertencias

- Model card muy escueta: no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a un modelo de 1,3 B de parametros; no apto para tareas que exijan alta fidelidad factual sin verificacion.
- Idiomas soportados no declarados: el rendimiento fuera del ingles (y posiblemente espanol) es incierto.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas o documentos extensos.
- Cuantizacion Q5_K_M: introduce una perdida de precision respecto al modelo base en safetensors; puede degradar tareas sensibles a matices.
- Publicacion sin traccion (0 descargas, 0 likes) y sin validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM por si anaden condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-granite-3.0-1b-a400m-instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-instruct
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
- Ollama (repositorio): https://github.com/ollama/ollama
