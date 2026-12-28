# Tsuru93/Hy4.1-flash-HaloTQ-v4

## Resumen

Hy4.1 Flash HaloTQ v4 es una cuantizacion del modelo multimodal Hy4.1 Flash de Tencent, desarrollada por el usuario Tsuru93 y publicada el 27 de diciembre de 2026. No se trata de un modelo nuevo, sino de una conversion de pesos a HaloTQ, un formato de cuantizacion disenado especificamente para ejecutar el modelo en GPUs integradas AMD Strix Halo (arquitectura `gfx1151`). El modelo base es `tencent/Hy4.1-flash`, con 63.360.615.936 parametros en sus pesos completos.

El repositorio ocupa 144,2 GB e incluye, ademas de los pesos cuantizados en la carpeta `4.0bpw/`, una tabla Engram en FP8 de 59 GiB que se lee desde disco durante la inferencia. El objetivo es hacer viable un modelo de ~63.000 millones de parametros en hardware de consumo integrado con memoria unificada, a costa de excluir el codificador de vision y el drafter DFly2.1 del modelo original. Su interes radica en ser una de las pocas cuantizaciones especificas para Strix Halo publicadas para este modelo, aunque la documentacion tecnica del autor es todavia muy escasa y los benchmarks quedan pendientes de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y tabla Engram; arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | 63.360.615.936 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HaloTQ (`.htq`); carpetas de 4.0 bpw con expertos a 4,0 bits y atencion a 5,0 bits; tabla Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (`tencent-hy-license`), Apache 2.0 modificada |
| Formato de pesos | HaloTQ (`.htq`), `halotq.json`, `engram_index.safetensors` y GGUF del Engram (segunda parte del Q4_K_M de AngelSlim, renombrada) |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura de mezcla de expertos con una tabla Engram, segun se deduce de la organizacion de la cuantizacion (expertos a 4,0 bits y capa de atencion a 5,0 bits) y de la tabla Engram en FP8 que se lee desde disco. El autor no documenta detalles adicionales del entrenamiento: se desconoce el numero de tokens, la composicion del dataset y si hubo fases de RLHF, DPO o aprendizaje por refuerzo. Los metadatos del pipeline lo etiquetan como `image-text-to-text`, pero la cuantizacion no incluye el codificador de vision, por lo que la entrada efectiva de esta version es exclusivamente de texto.

Los cambios respecto al original son tres: los pesos han sido cuantizados y almacenados en archivos `.htq`, se han anadido `halotq.json` y `engram_index.safetensors`, y se han eliminado el codificador de vision y el drafter DFly2.1. La configuracion, el tokenizador y la plantilla de chat son los originales de Tencent. La tabla Engram procede del GGUF `Q4_K_M` de AngelSlim, renombrada sin cambios. El autor indica que esta version no esta hecha ni respaldada por Tencent.

## Capacidades

- Generacion de texto en un modelo de ~63.000 millones de parametros cuantizado a 4,0 bits en expertos y 5,0 bits en atencion.
- Inferencia con tabla Engram en FP8 leida desde disco bajo demanda, que permite reducir el uso de memoria residente en GPU.
- Ejecucion en GPUs integradas AMD Strix Halo (`gfx1151`) mediante el runtime Gufo.
- Soporte de tool calling, razonamiento multi-paso o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades de vision: no disponibles en esta cuantizacion (el codificador de vision no se incluye).
- Capacidades multilingues: no disponibles.
- Uso en ambito de agentes: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con AMD Strix Halo: el formato HaloTQ y el runtime Gufo estan disenados para estos SoCs, de modo que permite ejecutar un modelo de 63.000 millones de parametros en memoria unificada sin depender de GPUs dedicadas.
- Investigacion sobre cuantizacion de modelos MoE: la carpeta `4.0bpw/` aplica una precision distinta a expertos (4,0 bits) y atencion (5,0 bits), lo que la convierte en un caso de estudio util para medir el compromiso entre tamano y calidad en modelos de gran escala.
- Desarrollo de runtimes alternativos para Strix Halo: el repositorio aporta pesos `.htq` y un `halotq.json` de configuracion que sirven como entrada de pruebas para implementaciones de Gufo u otros motores compatibles.
- Evaluacion de la lectura de tablas Engram desde disco: el patron de cargar la tabla FP8 de 59 GiB desde almacenamiento durante la ejecucion permite estudiar el equilibrio entre latencia de E/S y huella de memoria en dispositivos con memoria unificada limitada.
- Reutilizacion del Engram de AngelSlim: si ya se dispone de `Hy4.1-flash-Q4_K_M-00002-of-00002.gguf`, se puede apuntar `engram_gguf` a su ruta en `4.0bpw/halotq.json` y ahorrar la descarga de los 59 GiB.
- Pruebas de despliegue en entornos sin vision: al excluir el codificador de vision, la cuantizacion sirve para validar flujos exclusivamente de texto con la configuracion y el tokenizador originales de Tencent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las instrucciones y los benchmarks se publicaran junto con la version de Gufo necesaria para ejecutar el modelo.

## Requisitos de hardware

- VRAM (memoria unificada en Strix Halo) estimada: pesos en `4.0bpw/` de 75,3 GiB; la tabla Engram ocupa 59 GiB en FP8 y se lee desde disco durante la inferencia, por lo que no necesita residir completa en memoria.
- GPU objetivo: GPUs integradas AMD Strix Halo (arquitectura `gfx1151`). La cuantizacion esta pensada exclusivamente para ese hardware.
- GPU de consumo dedicadas: no disponible; el formato HaloTQ no tiene soporte documentado en GPUs NVIDIA ni en llama.cpp estandar.
- Despliegue: runtime Gufo (https://github.com/gufo-org/gufo) con la extension Hy4 en la rama `feat/halotq` (https://github.com/franzmoca/hy4-gufo-extension/tree/feat/halotq). No se documenta soporte para vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsuru93/Hy4.1-flash-HaloTQ-v4 | 63.360.615.936 | HaloTQ (`.htq`), 4,0/5,0 bpw | AMD Strix Halo (`gfx1151`) | Tencent Hy License | Hub (11 descargas) |
| tencent/Hy4.1-flash | no disponible | Pesos originales multimodal | No disponible | Tencent Hy License | Hub |
| AngelSlim/Hy4.1-flash-GGUF | no disponible | GGUF `Q4_K_M` | Inferencia GGUF generica | No disponible | Hub |

La comparativa con otros modelos cuantizados para Strix Halo de tamano equivalente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bits en expertos y 5,0 bits en atencion puede degradar la calidad respecto al modelo original; en la informacion disponible no hay evaluaciones que cuantifiquen esa perdida.
- El codificador de vision y el drafter DFly2.1 no estan incluidos, por lo que no hay capacidad de imagen ni decodificacion especulativa en esta version.
- La tabla Engram se lee desde disco durante la ejecucion: el rendimiento dependera de la velocidad del almacenamiento y podra penalizar la latencia.
- El formato HaloTQ solo tiene soporte documentado en el runtime Gufo sobre AMD Strix Halo; no es portable a otras plataformas sin reconversion.
- La licencia Tencent Hy es una Apache 2.0 modificada con condiciones adicionales para ofrecer el modelo como servicio; debe leerse la seccion 10 antes de un despliegue comercial de ese tipo.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados.
- El repositorio tiene muy pocas descargas (11) y la documentacion de ejecucion y benchmarks esta pendiente de publicacion, por lo que el soporte de la comunidad puede ser limitado.
- El modelo base puede contener datos de entrenamiento opacos; no se dispone de informacion sobre su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- GGUF de referencia (AngelSlim): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Runtime Gufo: https://github.com/gufo-org/gufo
- Extension Hy4 para Gufo (rama HaloTQ): https://github.com/franzmoca/hy4-gufo-extension/tree/feat/halotq
