# Xylolabs/Ling-3.3-flash-Strata

## Resumen

Ling-3.3-flash-Strata es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo MoE Ling-3.3-flash de inclusionAI en una unica GPU NVIDIA con 24 GiB de memoria, utilizando una version parcheada de Strata v0.2.44 y el fichero GGUF IQ1_M de 139,1 GB del repositorio de Xylolabs. El modelo base es un transformer de mezcla de expertos orientado a razonamiento y generacion de texto en ingles y chino, cuantizado a precision de 1 bit por peso (IQ1_M) para caber en hardware de consumo o de una sola tarjeta.

La relevancia del paquete reside en la eficiencia: con 24 GiB de VRAM y 129 GiB de RAM libre, Strata mantiene 112,6 GiB de expertos en memoria paginada y alcanza 30 tokens por segundo en escritura y 320 tokens por segundo en lectura sobre un H200 con memoria limitada, frente a 13 y 78 tokens por segundo de llama.cpp ejecutando el mismo fichero. El repositorio de la ficha ocupa 0,5 GB porque solo contiene los scripts, parches y binarios de Strata; los pesos de 139,1 GB se descargan aparte durante la instalacion.

El contexto por defecto es de 8.192 tokens, configurable mediante la variable `CTX` (por ejemplo, 32.768), y el modelo es solo de texto. La licencia MIT se hereda tanto del modelo original como de Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun las etiquetas del modelo base |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 8.192 tokens por defecto, configurable con `CTX` (por ejemplo 32.768) |
| Tipos de cuantizacion | IQ1_M (GGUF de 139,1 GB, la cuantizacion mas gruesa del modelo); referencia FP8 en el codigo de inclusionAI |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (distribuido en el repositorio Xylolabs/Ling-3.3-flash-GGUF, no en este repo); el repo de la ficha contiene binarios y parches de Strata |
| Modelo base | inclusionAI/Ling-3.3-flash |
| Relacion con el base | Cuantizado (base_model_relation: quantized) |
| Tamano del repo | 0,5 GB (el modelo de 139,1 GB se descarga al ejecutar serve.sh) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash, desarrollado por inclusionAI, es un transformer de mezcla de expertos (MoE) con capacidad de razonamiento, segun las etiquetas `moe` y `reasoning` de la ficha. Los detalles concretos de su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El paquete Strata anade una capa de ejecucion optimizada: la version parcheada de Strata v0.2.44 (con todos los cambios en `ling33-strata-v0.2.44.patch`) mantiene los expertos en memoria paginada (112,6 GiB a 24 y 48 GiB de VRAM) y los lee desde fichero cuando no hay RAM suficiente. La precision es IQ1_M, la variante mas agresiva de cuantizacion del modelo; la divergencia KL respecto a los pesos FP8 del codigo original de inclusionAI es de 0,4167 con Strata y 0,4246 con llama.cpp, con un Top-1 del 78,8% en ambos casos. Esta version de Strata no puede hacer decodificacion especulativa para este modelo, por lo que el drafter DSpark de inclusionAI no se utiliza.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de modo de razonamiento (etiquetas think en la model card del modelo base, segun las etiquetas `reasoning`).
- Ejecucion en una sola GPU NVIDIA con 24 GiB de VRAM mediante Strata; tambien soporta llama.cpp con el mismo fichero GGUF.
- Inferencia multimodal no incluida: el paquete es solo de texto ("Text only; for images use the GGUF in llama.cpp").
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, lo que facilita la integracion con agentes de programacion.
- Sin soporte de tool calling, function calling ni agentes multi-paso documentado en la informacion proporcionada; las capacidades de razonamiento se derivan de las etiquetas del modelo base, no de una especificacion detallada.

## Casos de uso

- Asistente de programacion local con agentes: el servidor expone `http://127.0.0.1:8080/v1` y el modelo base tiene etiquetas de razonamiento y MoE, por lo que se puede conectar un agente de codigo que consulte la API local sin enviar datos a la nube.
- Chat de larga duracion en ingles o chino: con `CTX=32768` y 129 GiB de RAM libre se obtiene un contexto amplio para conversaciones multi-turno con 55 tokens por segundo de escritura a 48 GiB de VRAM.
- Procesamiento por lotes de documentos de lectura larga en chino e ingles: con 626 tokens por segundo de lectura a tarjeta completa (141 GB) en H200, el cuello de botella no es la ingestion de contexto.
- Sustitucion de llama.cpp en entornos ya existentes: al ejecutar exactamente el mismo fichero IQ1_M con mejor rendimiento (30 frente a 13 tok/s a 24 GiB), sirve como upgrade directo en despliegues locales de inferencia.
- Investigacion sobre cuantizacion extrema: el paquete permite reproducir la comparativa de KL (0,4167 frente a 0,4246) y el Top-1 (78,8%) entre Strata y llama.cpp sobre pesos identicos.
- Evaluacion de servidores LLM en hardware de consumo: con una RTX 4090 (24 GiB) o similar y 129 GiB de RAM se puede medir el throughput real de un modelo MoE de 139,1 GB comprimido.
- Prototipado offline sin conexion a internet una vez descargado el modelo, siempre que el equipo cumpla los requisitos de glibc y driver NVIDIA.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA H200 con la memoria limitada a distintos tamanos, prompt de lectura de 8.192 tokens y 256 tokens generados tras un prompt de 512, comparando Strata con llama.cpp (mejor lote):

| Memoria de GPU | Strata lectura | llama.cpp lectura | Strata escritura | llama.cpp escritura |
|---|---:|---:|---:|---:|
| 24 GiB | 320 tok/s | 78 tok/s | 30 tok/s | 13 tok/s |
| 48 GiB | 386 tok/s | 181 tok/s | 55 tok/s | 32 tok/s |
| Tarjeta completa (141 GB) | 626 tok/s | 397 tok/s | 63 tok/s | 61 tok/s |

Precision frente a los pesos FP8 del codigo de inclusionAI:

| Programa | KL (chat) | Top-1 |
|---|---:|---:|
| Strata | 0.4167 | 78.8% |
| llama.cpp | 0.4246 | 78.8% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- GPU: una NVIDIA con al menos 24 GiB de VRAM. Los binarios se compilan para Ampere, Ada y Blackwell, aunque solo se han ejecutado en una H200; el resto de arquitecturas "never run there" segun la model card.
- RAM: 129 GiB libres para alcanzar las velocidades de la tabla; a 24 y 48 GiB de VRAM, Strata mantiene 112,6 GiB de expertos en memoria paginada. Con menos RAM lee de fichero y baja a 6-9 tok/s a 24 GiB y 21-23 tok/s a 48 GiB.
- Concurrencia: una respuesta cada vez; las peticiones adicionales esperan.
- Sistema operativo: Linux x86-64 con glibc 2.38 o superior (Ubuntu 24.04) y driver NVIDIA 580.95.05 o superior.
- Espacio en disco: 139,1 GB para el modelo GGUF IQ1_M y 0,5 GB para el programa Strata.
- Opciones de despliegue: Strata v0.2.44 parcheada (servidor HTTP compatible con OpenAI en el puerto 8080) o llama.cpp con el mismo fichero GGUF del repositorio Xylolabs/Ling-3.3-flash-GGUF.
- Latencia y throughput: los datos de la tabla anterior; llama.cpp 13 en la model card se refiere a 13 tokens por segundo de escritura a 24 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (24 GiB escritura) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-Strata (Xylolabs) | No disponible (MoE, base Ling-3.3-flash) | 8.192 por defecto, configurable | 30 tok/s (Strata); 13 tok/s (llama.cpp) | MIT | Hugging Face (Xylolabs) |
| Ling-3.3-flash (inclusionAI, pesos originales) | No disponible | No disponible | No aplica: pesos FP8 sin cuantizar de 1 bit | MIT (segun licencia heredada en esta ficha) | Hugging Face (inclusionAI) |
| Ling-3.3-flash-GGUF (Xylolabs, via llama.cpp) | No disponible | No disponible | 13 tok/s a 24 GiB | MIT | Hugging Face (Xylolabs) |
| Ling-3.3-flash + DSpark drafter (inclusionAI) | No disponible | No disponible | No aplica: el drafter no se usa en esta version de Strata | MIT | Hugging Face (inclusionAI) |

No se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada; los unicos comparables documentados son las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo es solo de texto; para imagenes hay que usar el GGUF con llama.cpp, no Strata.
- La cuantizacion IQ1_M es la mas agresiva del modelo y degrada la precision: KL de 0,4167 frente a los pesos FP8. Con 256 GB de RAM o mas, una cuantizacion mayor en llama.cpp da mejores respuestas.
- Sin decodificacion especulativa en esta version de Strata: el DSpark drafter de inclusionAI no se puede usar.
- Idiomas limitados a ingles y chino; no se documenta soporte de otros idiomas.
- Contexto por defecto de 8.192 tokens; ampliarlo requiere configurar `CTX` y mas memoria.
- Una sola peticion simultanea; las demas esperan. No es adecuado para cargas concurrentes.
- Requisitos estrictos de plataforma: solo Linux x86-64 con glibc 2.38+ y driver NVIDIA 580.95.05+; no se ha probado en Ampere, Ada ni Blackwell pese a estar compilado para ellas.
- Rendimiento real no validado fuera de una H200 con memoria limitada.
- Licencia MIT del modelo, pero el paquete incluye bibliotecas CUDA de NVIDIA sujetas a los terminos de NVIDIA (ver NOTICE).
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Strata (GitHub): https://github.com/Niko1221/Strata
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-strata/
- Script de arranque: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/serve.sh
- Parche de Strata v0.2.44: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/blob/main/ling33-strata-v0.2.44.patch
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/blob/main/BENCHMARKS.md
