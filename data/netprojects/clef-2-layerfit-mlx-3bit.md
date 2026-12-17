# netprojects/Clef-2-LayerFit-MLX-3bit

## Resumen

Clef-2-LayerFit-MLX-3bit es una cuantizacion en 3 bits del modelo de decision Cloudflare/clef-2, publicada por NetProjects el 12 de diciembre de 2026 y preparada especificamente para Apple Silicon mediante la libreria MLX. El modelo base es un Qwen4-35B-A3B (arquitectura MoE) afinado por Cloudflare con una cabeza de esquema conjunta ("joint schema head") que convierte la tarea en clasificacion estructurada: se envia un estado (texto o JSON arbitrario) y un conjunto de preguntas tipadas (`noul` si/no, `choice`, `score`), y el modelo devuelve una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass, sin generar texto.

La relevancia de esta variante concreta es doble. Por un lado, demuestra una receta de cuantizacion selectiva ("LayerFit") que mantiene en 8 bits los pesos usados por todos los tokens (atencion, expertos compartidos, hyper-connections y embeddings) y comprime unicamente los expertos enrutados, consiguiendo un tamano de repo de 30,6 GB con una coincidencia del 97,3% en la opcion top respecto al BF16 de referencia y una brecha media de probabilidad de 0,034. Por otro, incluye el runtime `clef2_mlx` con un servidor HTTP `/v1/systemone` y soporte de una imagen PNG o JPEG por peticion, lo que permite desplegar el modelo localmente en un Mac sin depender de PyTorch.

El pipeline declarado en Hugging Face es `text-classification`, la licencia es Apache 2.0 y el repo tiene 75 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B afinado) con cabeza de esquema conjunta para decision estructurada |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (LayerFit: atencion, expertos compartidos, hyper-connections y embeddings en 8 bits; solo expertos enrutados comprimidos a 3 bits; cabeza conjunta en BF16; capa de salida en 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); existe variante GGUF en netprojects/Clef-2-GGUF |
| Tamano del repositorio | 30,6 GB |
| Modelo base | Cloudflare/clef-2 |
| Libreria | mlx |
| Pipeline | text-classification |
| Entrada multimodal | Texto mas una imagen PNG o JPEG inline por peticion (pesos de vision incluidos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone Qwen4-35B-A3B, un transformer de mezcla de expertos, sobre el que Cloudflare anadio una cabeza de esquema conjunta que produce, en un solo forward pass, una distribucion de probabilidad sobre las opciones permitidas de cada pregunta tipada. No es un modelo generativo: no emite texto y, de hecho, la cabeza MTP (multi-token prediction) del backbone se elimina en esta build porque Clef-2 no genera texto.

La cuantizacion aplica la receta LayerFit de NetProjects, ya usada en sus builds Qwen4-35B-A3B LayerFit MLX: los pesos que todos los tokens utilizan (atencion, expertos compartidos, hyper-connections y embeddings) permanecen en 8 bits, mientras que solo los expertos enrutados se comprimen a 3 bits, redondeados con una matriz de importancia medida sobre los propios pesos BF16 de Clef-2. La cabeza de esquema conjunta se distribuye sin cambios en BF16 (`joint_head.safetensors`) y lee las filas de tokens de opcion de la capa de salida, que se mantiene en 8 bits.

La validacion publicada por el autor compara el head de decision con el head PyTorch de Cloudflare usando los mismos hidden states, verifica que el encoder de prompt produce los mismos token IDs que el procesador de Cloudflare y que ambos heads devuelven puntuaciones de opcion coincidentes. No se ejecuto el modelo completo en PyTorch. El autor no detalla el dataset de entrenamiento ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Cloudflare/clef-2.

## Capacidades

- Decision estructurada sin generacion de texto: devuelve probabilidades para cada opcion de preguntas tipadas `noul` (si/no), `choice` (eleccion entre criterios) y `score` (puntuacion ordinal con criterios).
- Evaluacion conjunta de multiples preguntas en un unico forward pass sobre un mismo estado.
- Aceptacion de estado arbitrario: texto libre o JSON.
- Clasificacion de texto: tickets de soporte, resenas, spam, codigo y otros dominios de decision.
- Entrada multimodal limitada: una imagen PNG o JPEG inline por peticion, enviada como data URI en la lista `images`; los pesos de vision estan incluidos y no requieren descargar un `mmproj` en MLX.
- Servidor HTTP local con endpoint `/v1/systemone` mediante el runtime `clef2_mlx` v0.2.0.
- Integracion con `mlx-vlm` 0.8.4 y, si oMLX esta instalado, uso de su runtime Qwen4.
- No soporta video.
- No soporta generacion de texto ni tool calling ni razonamiento multi-paso generativo; su naturaleza es puramente discriminativa.

## Casos de uso

- Enrutado de tickets de soporte: se envia el mensaje del cliente como estado y preguntas `choice` sobre intencion (reembolso, envio, otro) y `score` sobre urgencia; el modelo devuelve probabilidades por opcion en una sola pasada, lo que permite umbralizar y escalar automaticamente a un humano cuando la confianza es baja.
- Moderacion y triaje de resenas: clasificacion simultanea de sentimiento, toxicidad y tema con preguntas `noul` y `choice` sobre el mismo texto, evitando multiples llamadas a un modelo generativo.
- Deteccion de spam y fraude en formularios: evaluacion de campos JSON estructurados con preguntas booleanas (`noul`) para marcar indicadores de riesgo, aprovechando que el estado puede ser cualquier JSON.
- Clasificacion de fragmentos de codigo: etiquetado de snippets por lenguaje, presencia de vulnerabilidades o tipo de tarea, util en pipelines de revision estatica donde se necesita una probabilidad calibrada y no una explicacion en texto.
- Inspeccion visual ligera: verificacion de atributos simples en imagenes (por ejemplo, color dominante o presencia de un objeto) combinada con preguntas de control sobre el mismo estado; el autor reporto 0,998 de probabilidad en la opcion correcta para imagenes rojas y azules en su prueba de humo con la build de 4 bits.
- Automatizacion de encuestas y feedback: conversion de respuestas abiertas en variables ordinales (`score`) y categoricas (`choice`) para analitica, con la ventaja de que todas las preguntas se resuelven en un unico forward pass.
- Servicio local en Apple Silicon: despliegue en un MacBook Pro M5 Max con el servidor `clef2 serve` para prototipado o procesamiento de datos sensibles sin salida a la nube.

## Benchmarks y rendimiento

El autor publica una comparativa entre builds LayerFit MLX frente a su referencia MLX BF16, no frente a modelos externos:

| Build | Tamano | Coincidencia con la opcion top de MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3-bit (este repo) | 30,6 GB | 97,3% | 0,034 |
| LayerFit MLX 4-bit | 34,9 GB | 97,3% | 0,022 |
| LayerFit MLX 6-bit | 48,2 GB | 97,3% | 0,012 |
| LayerFit MLX 8-bit | 61,4 GB | 100,0% | 0,008 |

Prueba de humo adicional: en la build de 4 bits con el servidor HTTP sobre un M5 Max, la seleccion de color en imagenes rojas y azules (incluida una imagen roja repetida) fue correcta con 0,998 de probabilidad cada vez, y el control de facturacion se mantuvo en 0,9964 antes y despues de las imagenes. En la suite de texto, 36 de 37 elecciones coincidieron con la referencia MLX BF16 con una brecha maxima media de 0,0218. El propio autor advierte que esta prueba de humo no mide precision general en imagenes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a la model card de Cloudflare/clef-2 para los resultados de benchmark del modelo base.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 30,6 GB, por lo que la inferencia requiere al menos ese espacio mas overhead de runtime; en Apple Silicon se trata de memoria unificada, no de VRAM dedicada.
- GPU recomendadas: el runtime es MLX, por lo que el objetivo son chips de Apple (el autor valido en un MacBook Pro M5 Max con MLX 0.32.5). No se documenta soporte para GPU NVIDIA en esta build; para CUDA o llama.cpp el autor remite a la variante GGUF `netprojects/Clef-2-GGUF` con Q4_K_M nativo y proyector BF16 opcional.
- Cabe en GPU de consumo: en Apple Silicon, si el equipo dispone de al menos ~32 GB de memoria unificada; no es viable en GPUs de consumo con 24 GB o menos en esta cuantizacion de 3 bits.
- Opciones de despliegue: `clef2 serve` (runtime `clef2_mlx` incluido en el repo), `mlx-vlm` 0.8.4, oMLX si esta instalado, y llama.cpp mediante la build GGUF.
- Latencia y throughput: no disponibles. El autor solo indica un timeout de 120 segundos en el ejemplo de cliente HTTP y que la build de 4 bits se probo en un M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-3bit (este repo) | No disponible (backbone Qwen4-35B-A3B) | No disponible | Decision estructurada, 3 bits, MLX | Apache 2.0 | Hugging Face, 30,6 GB |
| Cloudflare/clef-2 | No disponible (backbone Qwen4-35B-A3B) | No disponible | Decision estructurada, BF16 original | No disponible en la informacion | Hugging Face |
| Clef-2-LayerFit-MLX-4bit | No disponible | No disponible | Decision estructurada, 4 bits, MLX | Apache 2.0 | Hugging Face, 34,9 GB |
| netprojects/Clef-2-GGUF | No disponible | No disponible | Decision estructurada, Q4_K_M para llama.cpp | No disponible en la informacion | Hugging Face |

No se dispone de datos de modelos de decision comparables de otros autores en la informacion proporcionada, ni de parametros, contexto o benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso generativo; cualquier uso que requiera explicaciones o cadenas de pensamiento queda fuera de su alcance.
- La cuantizacion a 3 bits introduce una brecha media de probabilidad de 0,034 frente al BF16 y reduce la coincidencia en la opcion top al 97,3%; para decisiones sensibles a la calibracion conviene evaluar las builds de 4, 6 u 8 bits.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- La prueba de humo de vision es muy limitada (imagenes de color solido) y el propio autor indica que no mide precision general en imagenes; no hay datos de rendimiento multimodal en escenarios reales.
- Soporte de imagen restringido a una unica PNG o JPEG inline por peticion, enviada como data URI; no se aceptan rutas locales, URLs web ni video.
- El runtime esta orientado a Apple Silicon via MLX; el despliegue en NVIDIA requiere la variante GGUF y no se documenta paridad de resultados entre ambas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominio; la model card de Cloudflare/clef-2 es la referencia para el entrenamiento y los benchmarks del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Cloudflare/clef-2 antes de produccion.
- El servidor HTTP es un componente local sin garantias de seguridad, autenticacion ni concurrencia documentadas; no se describe como listo para exposicion publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 4 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
