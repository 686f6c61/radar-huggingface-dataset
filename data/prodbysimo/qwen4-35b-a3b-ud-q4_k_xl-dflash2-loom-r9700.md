# prodbysimo/Qwen4-35B-A3B-UD-Q4_K_XL-DFlash2-loom-r9700

## Resumen

Este repositorio no contiene pesos de modelo, sino un paquete de configuracion y despliegue para ejecutar el modelo Qwen4-35B-A3B (un MoE de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por Alibaba Qwen) sobre una unica GPU AMD Radeon AI PRO R9700 de 32 GB, usando el runtime Loom 0.3.0. El paquete combina los pesos cuantizados UD-Q4_K_XL de Unsloth, una cache de clave/valor en Q8 para el modelo principal y un drafter DFlash2 destinado a decodificacion especulativa.

La propuesta resuelve un problema concreto de despliegue: servir un modelo MoE de 35B en una GPU de consumo profesional con 32 GB de VRAM, algo inviable en precision nativa, mediante cuantizacion agresiva mas decodificacion especulativa para recuperar velocidad. El autor reporta 243 tokens/s de mediana de salida con DFlash2 activado frente a 110 tokens/s sin el, con una tasa de aceptacion de borradores del 90,3 %, y un pico de memoria de 30,62 GiB.

El interes actual esta en que demuestra una via practica de inferencia local de modelos grandes en hardware AMD RDNA4 (gfx1201) fuera del ecosistema CUDA, con contexto configurado a 240.000 tokens y recuperacion verificada a 131.072 tokens en Windows 11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (indicado en el nombre del modelo base) |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | 240.000 tokens configurados; recuperacion verificada a 131.072 tokens en Windows 11 |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos principales, GGUF); Q8_0 (drafter DFlash2); cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | MIT para los programas y kernels de Loom; Apache 2.0 para el tokenizador Qwen; cada fichero de pesos mantiene su licencia upstream |
| Formato de pesos | GGUF (tres ficheros: dos shards UD-Q4_K_XL y un DFlash2 Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este repositorio solo describe el paquete de despliegue y no el entrenamiento del modelo base.

La innovacion tecnica del paquete es la integracion de decodificacion especulativa mediante un drafter DFlash2 cuantizado en Q8_0, que propone tokens que el modelo principal verifica en paralelo. Segun el autor, esto eleva el throughput de 110 a 243 tokens/s con una aceptacion del 90,3 % de las propuestas. El servidor Loom compila kernels GPU al arrancar, gestiona una peticion simultanea y utiliza una tabla de busqueda de 10,73 GiB que se transmite desde disco a traves de una cache de GPU. El runtime esta orientado a AMD RDNA4 (gfx1201) y se ha probado en Windows 11.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y respuesta a instrucciones conversacionales mediante API compatible con `/v1/chat/completions`.
- Procesamiento de contexto muy largo: hasta 240.000 tokens configurados, con recuperacion verificada a 131.072 tokens.
- Decodificacion especulativa integrada para acelerar la generacion.
- Ejecucion local en una unica GPU AMD Radeon AI PRO R9700 de 32 GB.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con contexto masivo: analisis de repositorios completos, documentacion extensa o libros enteros en una sola ventana de hasta 240.000 tokens, aprovechando la recuperacion verificada a 131.072 tokens.
- Procesamiento de documentos largos en estacion de trabajo: resumen y extraccion de informacion de contratos, informes tecnicos o expedientes que superan la ventana tipica de 32K-128K.
- Inferencia privada en hardware AMD: despliegue en equipos con RDNA4 sin depender de CUDA ni de servicios en la nube, con los datos permaneciendo en local.
- Prototipado de aplicaciones con API OpenAI-compatible: el servidor expone `/v1/chat/completions`, lo que permite integrarlo en clientes existentes sin reescribir el codigo de integracion.
- Evaluacion de decodificacion especulativa: banco de pruebas para medir el impacto de DFlash2 en throughput y tasa de aceptacion sobre un MoE de 35B.
- Generacion de texto de alta velocidad en un solo usuario: con 243 tokens/s de mediana en peticiones cortas, es adecuado para flujos interactivos de un unico usuario donde la latencia importa.
- Investigacion sobre cuantizacion UD-Q4_K_XL: comparar calidad y rendimiento de la cuantizacion dinamica de Unsloth frente a otras variantes en un MoE grande.

## Benchmarks y rendimiento

Datos reportados por el autor en una Radeon AI PRO R9700, con peticiones de 42 tokens de entrada y 256 tokens generados, incluyendo el procesamiento del prompt:

| Metrica | DFlash2 activado | DFlash2 desactivado |
|---|---:|---:|
| Throughput mediano de salida | 243 tokens/s | 110 tokens/s |
| Propuestas de borrador aceptadas | 90,3 % | — |
| Pico de memoria GPU | 30,62 GiB (incluye uso de escritorio) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete esta disenado para una GPU de 32 GB; el pico medido es de 30,62 GiB incluyendo el uso del escritorio. La descarga total de pesos es de aproximadamente 36,7 GB.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, RDNA4, gfx1201). No se documenta soporte para otras GPU.
- GPU de consumo: no cabe en GPU consumer de 24 GB o menos con esta configuracion de contexto y cache KV en Q8.
- Almacenamiento: se necesita espacio para los tres ficheros GGUF (unos 36,7 GB) y una tabla de busqueda de 10,73 GiB que se transmite desde disco a traves de una cache de GPU.
- Despliegue: runtime Loom 0.3.0 (`pip install hrx-loom==0.3.0`) y servidor `loom-serve` con `--device=amdgpu://`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 243 tokens/s de mediana con DFlash2 y 110 tokens/s sin el, en peticiones cortas de 42 tokens de entrada y 256 de salida.
- Concurrencia: el servidor atiende una peticion cada vez.
- Compilacion: Loom compila los kernels GPU al arrancar el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (paquete Loom, este repo) | 35B totales / 3B activos | 240.000 tokens | 243 tokens/s (DFlash2 on) en R9700 | MIT (Loom), Apache 2.0 (tokenizador), upstream por peso | Pesos en Unsloth y loom-fun; runtime Loom 0.3.0 |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth GGUF) | 35B totales / 3B activos | no disponible | no disponible | upstream por peso | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |

No se dispone de datos de rendimiento de los modelos base ni de la cuantizacion de Unsloth en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: hay que descargar tres ficheros GGUF (unos 36,7 GB) desde Unsloth y loom-fun y colocarlos en `parameter/` junto a `model.json`.
- El servidor procesa una sola peticion a la vez; no es adecuado para cargas concurrentes multi-usuario sin escalado adicional.
- Solo se documenta soporte para AMD RDNA4 (gfx1201) y Windows 11; no hay informacion sobre Linux, CUDA u otras GPU.
- La cuantizacion UD-Q4_K_XL introduce perdida de precision frente a los pesos originales; no se publican evaluaciones de calidad que cuantifiquen esa perdida.
- El contexto configurado es de 240.000 tokens, pero la verificacion de recuperacion solo llega a 131.072 tokens; el comportamiento por encima de ese umbral no esta validado.
- La licencia MIT cubre los programas y kernels de Loom; cada fichero de pesos mantiene su licencia upstream, que debe revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La propia model card advierte de que la descripcion fue generada por un LLM y verificada por el autor, lo que conviene tener en cuenta al citar sus afirmaciones.
- El rendimiento reportado corresponde a peticiones cortas (42 tokens de entrada, 256 de salida); con contextos largos el throughput sera considerablemente menor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prodbysimo/Qwen4-35B-A3B-UD-Q4_K_XL-DFlash2-loom-r9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos UD-Q4_K_XL (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2 (loom-fun): https://huggingface.co/loom-fun/Qwen4-35B-A3B-dflash2-GGUF
- Detalles del benchmark: `evidence/verify/README.md` (en el repositorio)
- Avisos de terceros: `THIRD_PARTY_NOTICES.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
