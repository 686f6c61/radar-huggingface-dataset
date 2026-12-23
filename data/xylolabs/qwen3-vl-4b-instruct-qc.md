# Xylolabs/Qwen3-VL-4B-Instruct-QC

## Resumen

Qwen3-VL-4B-Instruct-QC es una version cuantizada y empaquetada para NPU de Qualcomm del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta variante convierte los pesos en binarios de contexto QNN (Qualcomm Neural Network) ejecutables sobre la NPU Hexagon, con un codificador visual W8A16 a 384x384 y un decodificador de texto W4A16 con contexto de 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo vision-lenguaje de 4.000 millones de parametros en hardware de borde con NPU Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), algo que con los pesos originales en precision completa no seria viable en ese tipo de dispositivo. El repositorio ocupa 5,5 GB e incluye el script de ejecucion `run_qwen3_vl_qc.py`, pensado para el runtime `onnxruntime-qnn`.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm, distribuido bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta compilacion) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal que combina un codificador visual con un decodificador de texto, disenado para tareas image-text-to-text. Esta variante QC no reentrena el modelo: toma el checkpoint `ebb281ec70b0` de Qwen y lo cuantiza y compila para la NPU Hexagon de Qualcomm, generando binarios QNN con precision mixta (W8A16 para la torre de vision y W4A16 para el decodificador de texto, con KV cache en UINT8).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica principal de esta publicacion es el empaquetado para NPU: reduce el decodificador a 2.272,3 MB (con AR=1) y la torre de vision a 560,7 MB, permitiendo inferencia en un SoC de borde con un consumo de memoria RSS de 462 MB (vision) y 439 MB (texto).

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal a partir de una imagen y una instruccion de texto.
- Soporte multilingue limitado a ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Modo de ejecucion `burst` en la NPU HTP v68 (segun los benchmarks publicados).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, modo thinking, audio ni video.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo puede describir o responder preguntas sobre una imagen capturada por la camara de un dispositivo con NPU Qualcomm, con un contexto de 1024 tokens suficiente para consultas cortas y respuestas concisas.
- Clasificacion y etiquetado de imagenes en campo: en escenarios de inspeccion o inventario donde no hay conectividad, el modelo corre localmente en el SoC y evita enviar imagenes a la nube.
- Accesibilidad en tiempo real: descripcion de escenas para usuarios con discapacidad visual en hardware movil, aprovechando la latencia de la torre de vision (704,7 ms por imagen a 384x384 en QCS6490).
- Automatizacion de documentacion con capturas: extraccion de informacion de capturas de pantalla o fotos de documentos en ingles, chino o coreano, integrada en un flujo local.
- Prototipado de aplicaciones VLM en NPU: uso del repositorio como referencia para desarrolladores que quieran desplegar Qwen3-VL en Hexagon con `onnxruntime-qnn` y medir rendimiento con `XylolabsInc/npu-benchmarks`.
- Evaluacion comparativa de cuantizacion: el modelo sirve para medir el impacto de W4A16 y KV UINT8 frente al modelo base en tareas de descripcion de imagenes, dado que se publican cifras de throughput (`pp128` 85,06 tokens/s, `tg32` 4,28 tokens/s).
- Demos offline en dispositivos embebidos: ejecucion de un asistente visual sin conexion en placas con QCS6490 DragonWing.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 560,7 MB | 704,7 ms | 462 MB / 50,0 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 2.272,3 MB (AR=1) | pp128 85,06 tokens/s / tg32 4,28 tokens/s | 439 MB / 50,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son de rendimiento en hardware, no de precision de la tarea.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 5,5 GB; en ejecucion, los binarios QNN ocupan 560,7 MB (vision) y 2.272,3 MB (texto), con un RSS medido de 462 MB y 439 MB respectivamente en QCS6490.
- GPU recomendadas: no aplica; esta variante esta compilada para NPU Qualcomm Hexagon (HTP v68 en los benchmarks).
- Compatibilidad con GPU de consumo: no disponible; el formato QNN no esta pensado para RTX 4090 ni GPUs convencionales. Para GPU o CPU habria que usar el modelo base Qwen/Qwen3-VL-4B-Instruct en otro formato.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con Python, segun el comando de la model card (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" pillow huggingface-hub`).
- Latencia y throughput estimados: 704,7 ms por imagen en la torre de vision; 85,06 tokens/s en prefill de 128 tokens (`pp128`) y 4,28 tokens/s en generacion (`tg32`) en QCS6490 DragonWing, modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-QC | 4B | 1024 tokens (esta compilacion) | Binarios QNN para Hexagon NPU | Apache-2.0 | Hugging Face (28 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en la informacion proporcionada | Pesos originales (safetensors, segun el modelo base) | Apache-2.0 | Hugging Face, modelo oficial |
| Otras variantes cuantizadas de Qwen3-VL-4B | 4B | variable segun cuantizacion | GGUF, ONNX u otras | Apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a variantes cuantizadas genericas, ya que no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens en esta compilacion, muy por debajo del contexto nativo del modelo base; no apta para conversaciones largas ni documentos extensos.
- Resolucion de vision fijada en 384x384, lo que limita la lectura de texto pequeno o detalles finos en imagenes.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de castellano.
- El decodificador en W4A16 y la KV cache en UINT8 pueden degradar la calidad frente al modelo base en precision completa; no se publican metricas de calidad que lo cuantifiquen.
- El throughput de generacion es bajo (4,28 tokens/s en QCS6490), adecuado para respuestas cortas pero no para generacion extensa.
- Dependencia de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin recurrir al modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion propio de los modelos de lenguaje, no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets y referencia del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC/blob/main/NOTICE
