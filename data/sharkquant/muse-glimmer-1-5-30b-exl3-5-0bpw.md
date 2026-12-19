# SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-5.0bpw es una cuantizacion EXL3 a 5,0 bits por peso del checkpoint BF16 de Muse-Glimmer-1.5-30B, un modelo multimodal imagen-texto desarrollado por Meta Superintelligence Labs. La conversion la firma SharkQuant y se ha realizado con ExLlamaV3 1.7.4 sin entrenamiento adicional, sin fusion de adaptadores ni edicion de pesos mas alla de la propia cuantizacion.

El modelo conserva tanto el componente de lenguaje como el de vision del original: 52 capas de lenguaje y 50 capas de vision, segun la validacion del export. El repositorio ocupa 20,9 GB repartidos en cinco shards (19,46 GiB), con un peso total declarado en metadatos de 10.446.330.240 parametros. La cuantizacion emplea 5,0 bpw para los pesos de lenguaje, 6 bits para la cabeza de salida y 6 bits para el codificador de vision, calibrada con 128 secuencias de 2.048 tokens.

Su relevancia practica es que permite ejecutar un modelo multimodal de esta escala en GPUs con menos de 24 GB de VRAM efectiva mediante el runtime ExLlamaV3, a cambio de asumir la perdida de precision inherente a la cuantizacion y la ausencia de validacion publicada de calidad frente al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision), base Muse-Glimmer-1.5-30B |
| Parametros totales | 10.446.330.240 (metadatos del Hub); 52 capas de lenguaje y 50 de vision |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de validacion usa una cache de 4.096 tokens, no es la ventana oficial) |
| Tipos de cuantizacion | EXL3 a 5,0 bits por peso (pesos de lenguaje), cabeza de salida a 6 bits, codificador de vision a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base mas alla de que se trata de un modelo multimodal con pipeline `image-text-to-text`, compuesto por un stack de lenguaje y un codificador de vision. La validacion del export confirma la presencia de las 52 capas de lenguaje y las 50 capas de vision del checkpoint original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base paso por fases de RLHF o DPO.

La innovacion tecnica relevante de esta publicacion es exclusivamente la cuantizacion: conversion directa de BF16 a EXL3 con ExLlamaV3 1.7.4 (commit 01194eba), calibracion con 128 secuencias de 2.048 tokens, escalas de codebook y salida configuradas como `mul1` y `auto`, y ejecucion de la conversion en una NVIDIA RTX PRO 6000 Blackwell Server Edition. El asistente de decodificacion especulativa del modelo original queda excluido de este repositorio. El autor verifico los 12 shards de origen contra sus hashes SHA-256 y comprobo que todos los nombres de tensor exportados coinciden con el indice de shards.

## Capacidades

- Generacion de texto conversacional en formato multimodal imagen-texto.
- Comprension de imagenes mediante el codificador de vision incluido (50 capas, cuantizado a 6 bits).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no verificado en esta cuantizacion, aunque el modelo base lo contempla segun la nomenclatura de la ficha.
- Razonamiento multi-paso y uso en agentes: no verificado.
- Capacidades multilingues: no disponibles en los metadatos.
- Decodificacion especulativa: el asistente especulativo del modelo original no esta incluido en este repositorio.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, siempre que se configure una cache de KV acorde al contexto real necesario.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o tickets escaneados combinando el codificador de vision con la generacion de texto estructurado.
- Asistentes de soporte tecnico con capturas de error: el usuario envia una captura de pantalla de un fallo y el modelo describe el error y propone pasos de resolucion.
- Generacion de codigo asistida por imagenes: a partir de un mockup o diagrama de arquitectura, el modelo puede producir esqueletos de codigo o descripciones tecnicas.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 20,9 GB en disco y requerir memoria adicional para cache KV y activaciones, es viable en GPUs de 24 GB o superiores con ExLlamaV3, lo que permite prototipado local sin infraestructura de servidor.
- Clasificacion y etiquetado de imagenes con instrucciones en lenguaje natural: el modelo puede describir o categorizar imagenes segun un prompt, util para pipelines de moderacion o catalogacion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de EXL3 a 5,0 bpw frente al BF16 original en tareas de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision en contexto largo, el throughput y la calidad relativa frente al BF16 no han sido probados. La unica validacion reportada es una recarga en CUDA que produjo texto no vacio con una prueba de completado corta y una cache de 4.096 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 20,89 GB (19,46 GiB); hay que sumar cache KV, activaciones y sobrecarga del runtime, por lo que el consumo real supera los 20,9 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la conversion), A100 40/80 GB, H100, y en general GPUs con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, siempre que se limite la longitud de contexto para contener la cache KV.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3, build con soporte para Muse Glimmer, revision 01194eba o posterior). No hay soporte declarado para llama.cpp, Ollama, vLLM ni TGI en esta ficha.
- Latencia y throughput estimados: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos multimodales de escala similar, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion a 5,0 bpw introduce perdida de precision frente al BF16 original; no hay evaluacion publicada de esa degradacion en tareas de vision ni de lenguaje.
- La inferencia de vision, el tool calling, la precision en contexto largo y el throughput estan explicitamente sin probar por el autor.
- La ventana de contexto oficial no esta documentada; la cache de 4.096 tokens de la prueba es solo un ajuste de test y no debe interpretarse como limite del modelo.
- El asistente de decodificacion especulativa del modelo original no esta incluido, por lo que no se puede usar esa optimizacion de latencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- La licencia es Apache 2.0, pero el autor remite a una politica de uso (`USAGE_POLICY.md`) del modelo original que conviene revisar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- Requiere una build de ExLlamaV3 con soporte para Muse Glimmer; versiones anteriores del runtime no cargaran el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- ExLlamaV3 (revision usada): https://github.com/turboderp-org/exllamav3/tree/01194eba7a506a160ec9e05c8e172f2361a0b519
- Licencia Apache 2.0: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw/blob/main/LICENSE
- Politica de uso: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw/blob/main/USAGE_POLICY.md
- Manifiesto de checksums: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw/blob/main/SHA256SUMS
