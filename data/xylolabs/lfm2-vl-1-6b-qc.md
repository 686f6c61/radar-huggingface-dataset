# Xylolabs/LFM2-VL-1.6B-QC

## Resumen

LFM2-VL-1.6B-QC es una version cuantizada del modelo multimodal LiquidAI/LFM2-VL-1.6B, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN (`onnxruntime-qnn`). El paquete distribuye context binaries QNN listos para el acelerador HTP v68 (plataforma QCS6490 DragonWing), con un encoder de vision W8A16 a 384x384 y un decoder de texto W4A16 con KV cache en UINT8 y `ctx_len=1024`.

El modelo base es un image-text-to-text de 1.6B parametros orientado a descripcion de imagenes, respuesta visual a preguntas y tareas multimodales ligeras. La relevancia de esta variante es que demuestra la ejecucion de un modelo vision-language en hardware de borde (edge) con NPU dedicada, lejos de GPUs de datacenter: el binario del encoder de vision ocupa 584.5 MB y el del decoder 658.2 MB, con un consumo de memoria RSS de 120 MB en la placa de referencia.

La ficha se centra en la variante QC, que es la publicada en este repositorio; los datos de arquitectura y entrenamiento del modelo base que no aparecen en la informacion disponible se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (encoder de vision + decoder de texto); detalles internos del modelo base no disponibles |
| Parametros totales | 1.6B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en la compilacion QNN (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | LFM Open License v1.0 (`lfm1.0`, categorizada como `other`) |
| Formato de pesos | ONNX / QNN context binaries (para `onnxruntime-qnn`); tamano del repo 2.0 GB |
| Entrada de vision | 384x384 |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68), probado en QCS6490 DragonWing |
| Libreria | onnxruntime (backend QNN) |

## Arquitectura y entrenamiento

La variante QC es una cuantizacion post-entrenamiento de LiquidAI/LFM2-VL-1.6B para el stack de Qualcomm. El pipeline se divide en dos componentes compilados como context binaries QNN: un vision tower en precision W8A16 que procesa imagenes de 384x384 (584.5 MB) y un text decoder en W4A16 con KV cache en UINT8 (658.2 MB con `AR=1`). Esta separacion permite cargar y ejecutar cada etapa por separado en la NPU Hexagon mediante `onnxruntime-qnn`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion principal de esta publicacion no es arquitectonica del modelo base, sino de despliegue: ofrece artefactos QNN precompilados y un script de inferencia (`run_lfm2_vl_qc.py`) que permite ejecutar un VLM de 1.6B en una NPU de borde. El modo `burst` del HTP v68 se usa para la medicion de rendimiento. Los detalles completos de precision y desglose estan en el archivo BENCHMARKS.md del repositorio.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta visual a preguntas y dialogos sobre contenido visual.
- Procesamiento de imagenes a resolucion 384x384 en el encoder de vision.
- Decodificacion autoregresiva de texto con ventana de contexto de 1024 tokens.
- Soporte multilingue declarado (ingles, coreano y multilingue).
- Ejecucion en NPU Hexagon de Qualcomm via ONNX Runtime QNN, pensada para dispositivos de borde.
- No se declara soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir o responder preguntas sobre una imagen capturada por la camara de un dispositivo con NPU Hexagon (por ejemplo, un terminal QCS6490), sin depender de la nube, gracias a los binarios QNN de 584.5 MB y 658.2 MB.
- Descripcion automatica de imagenes en aplicaciones industriales o de campo: con 1024 tokens de contexto y latencia de 741.6 ms para el vision tower en QCS6490, es adecuado para generar pies de foto o informes breves en tiempo casi interactivo.
- Clasificacion y moderacion visual de contenido: el pipeline image-text-to-text permite formular prompts cerrados ("describe si la imagen contiene X") y obtener respuestas cortas dentro de la ventana de 1024 tokens.
- Accesibilidad en dispositivos empotrados: lectura y descripcion de escenas para usuarios con discapacidad visual en hardware de bajo consumo (RSS de 120 MB en la placa de referencia).
- Prototipado de VLM en NPU para investigacion: el repositorio sirve como referencia reproducible para medir rendimiento de un VLM cuantizado en Hexagon HTP v68 con `pp128` de 123.04 tokens/s y `tg32` de 20.64 tokens/s.
- Integracion en pipelines ONNX Runtime existentes: al usar `onnxruntime-qnn`, el modelo se puede insertar en aplicaciones que ya despliegan modelos ONNX en Qualcomm sin cambiar de runtime.
- Escenarios multilingues ligeros (ingles/coreano): generacion de respuestas visuales en esos idiomas en dispositivos de borde.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 584.5 MB | 741.6 ms | 120 MB / 47.7 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 658.2 MB (`AR=1`) | `pp128` 123.04 tokens/s / `tg32` 20.64 tokens/s | 120 MB / 47.7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68; probado en la plataforma QCS6490 DragonWing.
- Memoria: RSS de 120 MB medido en la placa de referencia durante la ejecucion.
- Almacenamiento: repositorio de 2.0 GB; binarios QNN de 584.5 MB (vision) y 658.2 MB (decoder de texto).
- No esta pensado para GPU convencionales (A100, H100, RTX 4090): los artefactos son context binaries QNN especificos de Hexagon.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers`, `pillow` y `huggingface-hub`; script de inferencia `run_lfm2_vl_qc.py`.
- Latencia y throughput: 741.6 ms para el vision tower; `pp128` de 123.04 tokens/s y `tg32` de 20.64 tokens/s en el decoder de texto (QCS6490, modo `burst`).
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2-VL-1.6B-QC | 1.6B | 1024 tokens (QNN) | ONNX/QNN para Hexagon NPU | LFM Open License v1.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| LiquidAI/LFM2-VL-1.6B | 1.6B | no disponible | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otras variantes cuantizadas de VLM para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta cuantizacion, ya que no se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto en esta compilacion QNN esta fijada en 1024 tokens, lo que limita conversaciones largas y prompts con muchas imagenes o texto extenso.
- La resolucion de entrada de vision es 384x384; detalles finos de imagenes de alta resolucion pueden perderse.
- La cuantizacion W8A16/W4A16 puede degradar la precision respecto al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos generativos; en descripcion de imagenes conviene validar las salidas en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio antes de desplegar.
- Los artefactos estan ligados a la NPU Hexagon HTP v68 y al backend `onnxruntime-qnn`; no son portables a GPU o CPU sin reconversion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2-VL-1.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-1.6B
- Revision del modelo base referenciada: https://huggingface.co/LiquidAI/LFM2-VL-1.6B/tree/2c2e7f9b0f48a478d7d497ef1864519dfd3994cd
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks (referenciada en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y avisos (referenciados en la model card): LICENSE y NOTICE dentro del repositorio de Hugging Face
