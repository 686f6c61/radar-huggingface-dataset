# SectileLabs/qwen36_35b_a3b_smol

## Resumen

Qwen3.6-35B-A3B GInfer SMOL es un empaquetado cuantizado y de archivo unico del modelo Qwen/Qwen3.6-35B-A3B, distribuido por Sectile Labs para su uso en los runtimes GInfer y GChat. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi la nomenclatura A3B). Este empaquetado resuelve el problema de desplegar un modelo MoE de gran tamano en hardware modesto: reduce el peso a unos 14,4-14,7 GB mediante cuantizacion mixta de 2, 4 y 8 bits.

La relevancia del empaquetado radica en su perfil de despliegue: la variante AutoRound puede ejecutarse en CPU y tambien en GPU NVIDIA, mientras que la variante DFlash2 incorpora un drafter de decodificacion especulativa cuantizado a 4 bits y un perfil de enrutamiento para decidir que expertos mantener en memoria de GPU. Ambas variantes conservan la torre de vision del modelo original, por lo que mantienen capacidades multimodales. La licencia es Apache 2.0, tanto en el modelo base como en el drafter, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.000 millones (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: 2 bits (matrices routed gate y up mediante AutoRound), 4 bits (matrices routed down, salvo capas 0, 4 y 6 que usan 2 bits), 8 bits (resto de matrices de texto). Drafter DFlash2 en 4 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (modelo base y drafter upstream) |
| Formato de pesos | `.ginfer` (archivo unico para GInfer y GChat); no se ofrecen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 29,2 GB |
| Tamano por archivo | 14.446.362.368 bytes (AutoRound) y 14.726.183.680 bytes (DFlash2) |
| Libreria | ginfer |
| Tensor-parallel | 1 (ambos paquetes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen con 35.000 millones de parametros totales y alrededor de 3.000 millones activos por token, disenado para obtener la capacidad de un modelo denso grande con el coste de inferencia de uno mucho menor. El empaquetado de Sectile Labs no reentrena el modelo, sino que lo convierte y cuantiza: aplica su implementacion propia de AutoRound para calibrar las matrices routed gate y up sobre texto web, libros y codigo fuente, convirtiendo esas matrices a enteros de 2 bits. Las matrices routed down se cuantizan a 4 bits, excepto en las capas 0, 4 y 6, que bajan a 2 bits. El resto de matrices de texto se mantienen en 8 bits, y los pesos fuera de la calibracion AutoRound se convierten con redondeo al mas cercano.

El paquete DFlash2 anade un drafter procedente de incoai/Qwen3.6-35B-A3B-DFlash2, convertido desde los pesos originales y cuantizado a 4 bits, junto con un perfil de enrutamiento que GInfer utiliza al arrancar para decidir que expertos se mantienen residentes en memoria de GPU. Ambos paquetes incluyen la torre de vision del modelo base. No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base se ajusto con RLHF o DPO; esos datos corresponden a la documentacion de Qwen y no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-35B-A3B (el empaquetado no altera la arquitectura, solo la cuantizacion).
- Capacidades multimodales a traves de la torre de vision incluida en ambos paquetes.
- Decodificacion especulativa en la variante DFlash2 gracias al drafter Q4, orientada a aumentar el throughput en una sola GPU NVIDIA.
- Ejecucion en CPU en la variante AutoRound, que tambien funciona en GPU NVIDIA.
- Gestion de memoria de expertos mediante perfil de enrutamiento en DFlash2, que permite fijar en GPU los expertos mas usados al inicio de la sesion.
- Soporte de tensores en un unico dispositivo (tensor-parallel size 1) en ambos paquetes, sin sharding.
- El soporte de tool calling, agentes, razonamiento multi-paso y el numero exacto de idiomas dependen del modelo base y no se detallan en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo MoE de 35.000 millones en un unico servidor con CPU: la variante AutoRound cabe en aproximadamente 14,4 GB de disco y memoria y permite servir generacion de texto sin GPU dedicada, util para entornos de desarrollo, pruebas internas o entornos sin acelerador.
- Servicio de inferencia en una sola GPU NVIDIA con mayor throughput: el paquete DFlash2 con drafter Q4 y perfil de enrutamiento mantiene en VRAM los expertos calientes y usa decodificacion especulativa, adecuado para backends de chat que priorizan latencia por token.
- Aplicaciones con entrada de imagenes: al conservar la torre de vision, ambos paquetes sirven para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y preguntas sobre contenido visual.
- Asistencia de codigo en local: la cuantizacion AutoRound se calibro sobre codigo fuente y el modelo trabajar con documentacion y repositorios; util para generacion y revision de codigo en puestos de trabajo con GPU de consumo.
- Chat interno con los runtimes GChat/GInfer: los archivos `.ginfer` estan pensados para cargarse directamente en esas aplicaciones, de modo que un equipo puede desplegar un modelo Qwen multimodal con un solo archivo, sin pipeline de conversion propio.
- Evaluacion y prototipado de investigacion sobre cuantizacion MoE: el repositorio detalla la asignacion de bits por tipo de matriz y capa, lo que permite reproducir y comparar esquemas de cuantizacion mixta (2/4/8 bits) sobre un mismo modelo base.
- Sustitucion de servicios en la nube por inferencia local con licencia Apache 2.0: el perfil de permisos permite integrar el modelo en productos comerciales sin obligaciones de apertura adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: aproximadamente 13,5 GiB para el archivo AutoRound (14.446.362.368 bytes) y aproximadamente 13,7 GiB para el archivo DFlash2 (14.726.183.680 bytes), mas el overhead de contexto y runtime de GInfer.
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada. La variante AutoRound funciona en CPU y en GPU NVIDIA; la variante DFlash2 requiere una unica GPU NVIDIA (tensor-parallel size 1).
- GPU de consumo: el tamano de los archivos sugiere que cabe en tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4090, RTX 4080 de 16 GB o RTX 5080), aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: unicamente los runtimes GInfer y GChat consumen el formato `.ginfer`. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.
- El paquete DFlash2 incorpora un perfil de enrutamiento que determina que expertos permanecen en GPU, por lo que la memoria efectiva depende del conjunto de expertos fijado al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B GInfer SMOL (este) | 35B totales, ~3B activos | no disponible | `.ginfer` unico, mixta 2/4/8 bits, ~14,5 GB | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Pesos completos del modelo base (safetensors) | Apache 2.0 | Hugging Face, upstream oficial |
| incoai/Qwen3.6-35B-A3B-DFlash2 | 35B totales, ~3B activos + drafter | no disponible | Pesos del drafter DFlash2 | Apache 2.0 | Hugging Face, upstream del drafter |

No hay datos de rendimiento publicados para establecer una comparativa cuantitativa entre estas variantes ni frente a otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- La cuantizacion agresiva a 2 bits en las matrices routed gate y up, y a 2 bits en las routed down de las capas 0, 4 y 6, introduce perdida de precision que puede degradar la calidad frente al modelo base en tareas sensibles; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La ventana de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin consultar su model card.
- No se especifican los idiomas soportados; el castellano no esta verificado.
- El formato `.ginfer` solo es compatible con GInfer y GChat, lo que limita la portabilidad frente a safetensors, GGUF o formatos compatibles con vLLM o llama.cpp.
- El repositorio registra 0 descargas y 0 likes y no incluye pipeline declarado; conviene validar la integridad de los archivos con `sha256sum` frente a los hashes publicados antes de usarlos.
- El procedimiento de calibracion AutoRound se realizo sobre texto web, libros y codigo fuente; dominios muy alejados de esos datos (por ejemplo, jerga tecnica muy especializada o idiomas con poca presencia) pueden sufrir mayor degradacion.
- Las etiquetas think y modos de razonamiento del modelo base no se documentan en este repositorio; su comportamiento tras la cuantizacion no esta verificado.
- La licencia Apache 2.0 figura tanto en el modelo base como en el drafter, pero cualquier uso comercial debe conservar los avisos y textos de licencia correspondientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/qwen36_35b_a3b_smol
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/995ad96eacd98c81ed38be0c5b274b04031597b0
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2/tree/51ef7b6923ad6c14cb1bb41c37a9041446496ab6
