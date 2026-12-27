# Xylolabs/gemma-4-26B-A4B-it-tt-model

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-tt-model` es un paquete de despliegue comunitario, publicado por Xylolabs, que empaqueta la ruta de texto del modelo `google/gemma-4-26B-A4B-it` para ejecutarse sobre un único chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero ni de un fine-tune propio: el autor declara como modelo base `google/gemma-4-26B-A4B-it` y el bundle incluye los pesos en formato `bfp4-packed` junto con el código de arranque y servicio.

El valor diferencial está en el formato y en la herramienta de ejecución: los pesos se sirven en cuantización BFP4 (bloque de punto flotante de 4 bits) mediante el stack `tt-model` / `tt-model-manager` de Tenstorrent, con kernels de `tensix-runner` y `tensix-kernels`. El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) de 26B parámetros totales con 4B activos, aunque esos datos proceden de la nomenclatura del modelo base y no de una ficha técnica detallada en la model card.

Es relevante ahora porque demuestra la portabilidad de un modelo abierto grande a aceleradores distintos de GPU (Blackhole de Tenstorrent) con un servidor compatible con la API `/v1/models` y `/v1/chat/completions`, además de soporte de herramientas. La licencia declarada es Apache-2.0 tanto para el código del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura del modelo base `google/gemma-4-26B-A4B-it`; no detallada en la model card |
| Parametros totales | 26B (segun el identificador del modelo base; no confirmado en la ficha) |
| Parametros activos | 4B (segun el identificador del modelo base; no confirmado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bloques de punto flotante de 4 bits, `bfp4-packed`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Paquete `tt-model` con directorio `bfp4-packed`; no se indica GGUF ni safetensors |
| Hardware objetivo | Un chip Tenstorrent Blackhole (p. ej. P150 / QuietBox 2, segun las etiquetas) |
| Plataforma de ejecucion | x86-64 Linux con TT-NN 0.83.0 y SFPI 7.96.0 |
| Pipeline | text-generation |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-27 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico documentado es que el bundle sirve la ruta de texto del modelo base `google/gemma-4-26B-A4B-it` desde el directorio `bfp4-packed/` del repositorio `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix`, en el commit `bb575287f6e4`.

En cuanto a la innovacion tecnica del paquete, el trabajo de Xylolabs se centra en la cuantizacion BFP4 y en la ejecucion sobre Tensix: el servidor levanta las capas de expertos antes de que el endpoint de salud devuelva OK, emplea `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, y expone un servidor compatible con la API de modelos y de chat. El changelog del 2026-12-27 indica mejoras en el formato de resultados de herramientas, errores mas claros ante peticiones invalidas y conservacion de las etiquetas de herramienta en las respuestas.

## Capacidades

- Generacion de texto conversacional mediante la API de chat del servidor `tt-model`.
- Soporte de tool calling y function calling: el changelog menciona el formato propio del modelo para resultados de herramientas y la conservacion de etiquetas de herramienta en las respuestas; el comando `tt-model check --no-tools` permite probar sin herramientas.
- Servicio con identificacion de modelo via `/v1/models`, lo que facilita la integracion con clientes compatibles con la API de chat.
- Ejecucion en un unico chip Blackhole para la ruta de texto, lo que reduce la huella de infraestructura frente a despliegues multi-GPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento, matematicas, codigo, vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat autoalojado en hardware Tenstorrent: desplegar el modelo con `tt-model pull` y `tt-model serve` en un servidor x86-64 Linux con un chip Blackhole y consumirlo desde clientes compatibles con la API de chat, evitando GPU de NVIDIA en el puesto de inferencia.
- Pruebas de integracion de tool calling: validar el ciclo completo de invocacion de herramientas y devolucion de resultados usando el formato propio del modelo, con `tt-model check` como comprobacion rapida sin herramientas.
- Evaluacion de cuantizacion BFP4 en produccion: comparar la calidad de las respuestas del paquete cuantizado a 4 bits con las del modelo base en tareas representativas antes de fijar el despliegue.
- Laboratorio de investigacion en aceleradores alternativos: estudiar el rendimiento y la estabilidad de la pila `tt-model` / `tensix-runner` con un MoE de 26B parametros y 4B activos sobre Tensix.
- Automatizacion de agentes de codigo en local: un agente (por ejemplo, un asistente de edicion de codigo) puede seguir la instruccion de arranque del autor para levantar el bundle y ejecutar peticiones contra el endpoint local.
- Prototipado de asistentes conversacionales de bajo coste energetico: el despliegue en un unico chip Blackhole es adecuado para entornos donde el consumo y el espacio importan mas que el throughput maximo.
- Integracion en pipelines de evaluacion interna: el servidor expone `/v1/models` y chat, por lo que se puede conectar a arneses de evaluacion existentes sin adaptar el codigo del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput para el paquete `bfp4-packed`.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo no se ejecuta en GPU sino en un chip Tenstorrent Blackhole.
- GPU recomendadas: no aplica; hardware objetivo es un chip Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Cabida en GPU de consumo: no aplica para este paquete; para el modelo base se necesitarian estimaciones basadas en 26B parametros que no se han publicado en la informacion disponible.
- Software y sistema operativo: x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`).
- Opciones de despliegue: `tt-model` / `tt-model-manager` (`tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`); vLLM, llama.cpp, Ollama o TGI no se mencionan para este bundle.
- Latencia y throughput: no disponibles.
- Nota de arranque: el servidor levanta las capas de expertos antes de devolver OK en el endpoint de salud, por lo que el tiempo de inicio es mayor que el de un servidor denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-tt-model` | 26B totales / 4B activos (segun identificador del base) | no disponible | Apache-2.0 | Tenstorrent Blackhole (1 chip) | Paquete BFP4 para `tt-model`; descargas y likes: 0 |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos (segun identificador) | no disponible | no disponible en la informacion | GPU (no especificada aqui) | Modelo base del paquete; el autor lo referencia para la ruta de texto |
| `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` | 26B totales / 4B activos (segun identificador) | no disponible | no disponible en la informacion | Tenstorrent Tensix | Repositorio de pesos `bfp4-packed/` referenciado por el bundle |

No hay datos de rendimiento comparado en la informacion disponible, por lo que la comparativa se limita a parametros, licencia y plataforma.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni comportamientos conocidos del modelo; hay que evaluarlos por cuenta propia antes de usarlo en produccion.
- No se indica la longitud de contexto soportada, ni los idiomas, ni los tipos de cuantizacion alternativos; cualquier planificacion basada en esos datos es especulativa.
- El bundle esta orientado exclusivamente a un chip Tenstorrent Blackhole sobre x86-64 Linux: no es portable a GPU sin usar el modelo base.
- `install.sh` fija versiones concretas (TT-NN 0.83.0, SFPI 7.96.0) y commits de `tensix-runner` y `tensix-kernels`; actualizar esas dependencias puede romper la ejecucion.
- El servidor tarda en estar listo porque carga las capas de expertos antes de responder OK; los clientes deben respetar el health check y no asumir disponibilidad inmediata.
- El repositorio tiene 0 descargas y 0 likes y fue actualizado el mismo dia de la consulta: es un artefacto muy reciente y poco validado por la comunidad.
- La licencia Apache-2.0 se declara para codigo y pesos, pero conviene revisar los terminos del modelo base `google/gemma-4-26B-A4B-it` antes de un uso comercial.
- Aviso legal del autor: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El changelog del 2026-12-27 recomienda volver a descargar el bundle, lo que indica cambios recientes en el formato de resultados de herramientas que pueden afectar a integraciones ya desplegadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos `bfp4-packed` (Tenstorrent Tensix): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix/tree/bb575287f6e4009c0757864b522f706cb779e803/bfp4-packed
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq` (recursos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
