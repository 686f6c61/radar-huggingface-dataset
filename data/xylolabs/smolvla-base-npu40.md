# Xylolabs/SmolVLA-base-NPU40

## Resumen

SmolVLA-base-NPU40 es una version cuantizada y compilada de SmolVLA-base, un modelo de vision-lenguaje-accion (VLA) desarrollado originalmente por Hugging Face y LeRobot para robotica asequible. Xylolabs ha tomado el checkpoint base `lerobot/smolvla_base` y lo ha empaquetado como artefacto optimizado para ejecucion en tarjetas NPU conectadas por PCIe, mediante su compilador `xylo-npu-compiler`.

El modelo procesa entradas multimodales (imagenes de multiples vistas, estado proprioceptivo e instrucciones opcionales en lenguaje natural) y genera acciones motoras continuas, pensadas para politicas de control robotico. La cuantizacion reduce el modelo a unos 396 MB en precision W8A16, lo que lo hace adecuado para despliegue en hardware accelerator dedicado con huella de memoria muy contenida.

Su relevancia para desarrolladores radica en que permite ejecutar SmolVLA en una NPU PCIe con runtime especifico, sin requerir GPU de gran formato, aunque el artefacto esta atado a una licencia propietaria y a un stack de software propio de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA); codificador visual + modelo de lenguaje + experto de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16: pesos 8 bits, activaciones 16 bits |
| Idiomas soportados | no disponible; instrucciones de lenguaje natural en SmolVLA, detalle por idioma no especificado |
| Licencia | Xylolabs Proprietary License 1.0 (artefactos compilados); modelo original Apache 2.0 |
| Formato de pesos | `smolvla_base_w8a16.n40pack` (396 MB, artefacto compilado) y `smolvla_host.safetensors` (96,4 MB, pesos host); repo 0,5 GB |

## Arquitectura y entrenamiento

SmolVLA-base es un modelo VLA compacto con tres componentes: un codificador de vision que ingiere imagenes multivista, un modelo de language para procesar instrucciones, y un experto de acciones que produce comandos continuos. El objetivo de entrenamiento original es flow matching. Las entradas son imagenes multivista, estado proprioceptivo y, opcionalmente, una instruccion de lenguaje natural; la salida son acciones continuas.

Esta version concreta de Xylolabs no aporta informacion sobre reentrenamiento: se describe como artefacto cuantizado y compilado para NPU PCIe mediante el compilador `xylo-npu-caller`, dependiente de `xylo-npu-runtime` v0.16.0 o posterior. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones continuas para control robotico a partir de observaciones visuales y estado del robot.
- Procesamiento de imagenes de multiples vistas (camaras) e integracion con estado proprioceptivo.
- Planificacion de acciones guiada por instrucciones opcionales en lenguaje natural.
- Base para fine-tuning por tareas concretas; los autores la describen como modelo base para adaptar.
- Inferencia con `lerobot` mediante `SmolVLAPolicy` y `select_action`.
- Compatibilidad con robots del ecosistema LeRobot como `so100_follower`.
- Capacidades de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponibles para este modelo.
- Multilingue: no especificado.

## Casos de uso

- Manipulacion robotica de escritorio con `so100_follower`: el modelo puede generar acciones continuas para tareas como "poner una pieza de lego en la caja transparente" a partir de camaras y estado proprioceptivo, integrdo en el script `lerobot-record`.
- Fine-tuning sobre datasets propios: el modelo se distribuye como base para adaptar a tareas especificas; el flujo `lerobot-train` permite ajustar con un dataset LeRobot y `batch_size=4`.
- Evaluacion de politicas en entornos controlados: usar 10 episodios de evaluacion con `lerobot-record` para medir exito en tareas concretas antes de producir.
- Prototipado de estaciones robotizadas low-cost: al empaquetarse en 396 MB W8A16 y ejecutarse en una NPU PCIe, puede integrarse en hardware de bajo perfil para tareas repetitivas de pick-and-place.
- Inferencia en hardware sin GPU de gran formato: en escenarios donde no hay A100/H100 disponibles, la NPU y el runtime `xylo-npu-runtime` permiten ejecutar la politica en un perfil de memoria muy reducido.
- Investigacion de algoritmos de cuantizacion para VLA: el artefacto W8A16 sobre el modelo base permite estudiar la degradacion de rendimiento frente al original Apache 2.0 en un banco de pruebas robotico.
- Integracion en pipelines con cinta y camaras: combinando imagenes multivista y estado del robot, el modelo puede asistir en tareas de clasificacion colocacion guiadas por una instruccion en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 396 MB para el artefacto compilado W8A16 y 96,4 MB de pesos host; el repo suma 0,5 GB.
- Hardware objetivo: tarjeta NPU PCIe con `xylo-npu-runtime` v0.16.0 o posterior.
- GPU recomendadas: no disponible; no hay informacion sobre ejecucion en GPU CUDA.
- Comportamiento en consumer GPU: no disponible; el artefacto `n40pack` esta compilado para NPU, no para GPUs de consumo.
- Opciones de despliegue: `xylo-npu-compiler` y `xylo-npu-runtime`; la API de inferencia se apoya en `lerobot[smolvla]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| SmolVLA-base-NPU40 (este) | no disponible (artefacto W8A16 de 396 MB) | no disponible | Propietaria Xylolabs 1.0 sobre compilado; original Apache 2.0 | NPU PCIe con runtime Xylolabs |
| lerobot/smolvla_base | no disponible | no disponible | Apache 2.0 | GPU consumer / CUDA |
| Otros VLA del ecosistema LeRobot | no disponible | no disponible | Apache 2.0 en su mayoria | GPU o hardware compatible |

## Limitaciones y advertencias

- Licencia propietaria: los artefactos compilados se publican como Xylolabs Proprietary; el modelo original es Apache 2.0, pero la redistribucion de la version compilada esta sujeta a la licencia propia y al NOTICE.
- Ataduras de stack: los archivos `n40pack` requieren compilador y runtime propietarios de Xylolabs; no son ejecutan en GPU convencionales.
- Sin datos de rendimiento: no se han publicado benchmarks de este artefacto ni comparativas frente al original en la informacion disponible.
- Riesgo de alucinacion en instrucciones en lenguaje natural: no se ha documentado el impacto de la cuantizacion W8A16 en la comprension de instrucciones.
- Datos de sesgo, idioma y contexto no disponibles.
- Uso recomendado como base para fine-tuning; la propia model card lo describe como checkpoint base, no como politica lista para produccion.
- El modelo esta disenado para robotica, no para generacion de texto general; no presenta soporte documentado de agentes ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-NPU40
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Revision del modelo base referenciada: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion de referencia LeRobot: https://github.com/huggingface/lerobot
- Repositorio del compilador Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de instalacion de LeRobot: https://huggingface.co/docs/lerobot/installation
- Script lerobot-record: https://github.com/huggingface/lerobot/blob/main/src/lerobot/scripts/lerobot_record.py
