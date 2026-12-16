# Xylolabs/SmolVLM2-500M-Video-Instruct-QC

## Resumen

SmolVLM2-500M-Video-Instruct-QC es una distribucion cuantizada del modelo multimodal HuggingFaceTB/SmolVLM2-500M-Video-Instruct, publicada por Xylolabs. El paquete contiene binarios de contexto QNN (Qualcomm Neural Network) compilados para la NPU Hexagon de Qualcomm, junto con un codificador de vision a 512x512 en precision W8A16 y un decodificador de texto tambien en W8A16 con longitud de contexto de 1024 tokens. El modelo base es un VLM de 500 millones de parametros orientado a tareas de imagen-texto y video-texto, con licencia Apache-2.0.

La relevancia de esta variante radica en que permite ejecutar inferencia multimodal sobre hardware Qualcomm de bajo consumo, como el SoC QCS6490 DragonWing (Hexagon HTP v68), sin necesidad de GPU dedicada. Segun la model card, el codificador de vision ocupa 154,7 MB y el decodificador 366,9 MB en formato de contexto QNN, con un consumo de memoria RSS de 119 MB y temperaturas en torno a 48,1 grados Celsius durante la inferencia. El repo completo ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en transformer (codificador de vision + decodificador de texto), empaquetado como binarios de contexto QNN |
| Parametros totales | 500M (modelo base SmolVLM2-500M-Video-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (decodificador de texto) |
| Tipos de cuantizacion | W8A16 (vision y texto), KV cache UINT8 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (repo de 0,9 GB) |

## Arquitectura y entrenamiento

La variante QC es una cuantizacion del modelo base SmolVLM2-500M-Video-Instruct, que combina un codificador de vision y un decodificador de texto de tipo transformer. La cuantizacion aplicada es W8A16 (pesos en 8 bits, activaciones en 16 bits) tanto para el codificador de vision como para el decodificador de texto, con KV cache en UINT8. El codificador de vision procesa imagenes a resolucion 512x512 y el decodificador opera con una ventana de contexto de 1024 tokens.

Los binarios estan compilados especificamente para la NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn, lo que implica que la ejecucion esta ligada a ese hardware. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) y a video, segun el pipeline declarado y el nombre del modelo base.
- Descripcion de imagenes y respuesta a preguntas visuales.
- Procesamiento de video (el modelo base es Video-Instruct).
- Soporte multilingue limitado al ingles (idioma declarado: en).
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia multimodal en dispositivos edge con SoC Qualcomm: el modelo puede ejecutarse en plataformas como QCS6490 DragonWing usando la NPU Hexagon, con un consumo de memoria de 119 MB, lo que lo hace adecuado para dispositivos con recursos limitados.
- Descripcion de imagenes en camaras o sensores embebidos: el codificador de vision a 512x512 con 154,7 MB permite procesar fotogramas en dispositivos IoT o industriales sin GPU dedicada.
- Analisis de video en tiempo casi real en hardware de bajo consumo: el modelo base esta orientado a video y la variante QNN permite desplegarlo en plataformas Qualcomm con latencias de 469,9 ms por imagen en el codificador de vision.
- Asistentes visuales locales para accesibilidad: un dispositivo movil con NPU Qualcomm podria describir escenas o leer texto en imagenes para usuarios con discapacidad visual, manteniendo los datos en el dispositivo.
- Clasificacion y anotacion automatica de imagenes en flujos de inspeccion: el modelo puede generar descripciones de imagenes capturadas por camaras industriales para etiquetado o control de calidad.
- Prototipado de aplicaciones VLM en entornos sin GPU: gracias a la integracion con onnxruntime-qnn, los desarrolladores pueden validar pipelines image-text-to-text en placas Qualcomm antes de portar a produccion.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 512x512 + texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 154,7 MB | 469,9 ms | 119 MB / 48,1 °C |
| Text decoder | QCS6490 DragonWing | W8A16 + KV UINT8 | 366,9 MB (`AR=1`) | `pp128` 362,53 tokens/s / `tg32` 27,84 tokens/s | 119 MB / 48,1 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing), mediante onnxruntime-qnn.
- Memoria: 119 MB de RSS durante la inferencia; binarios de 154,7 MB (vision) y 366,9 MB (texto); repo total de 0,9 GB.
- No esta disenado para GPU consumer (RTX 4090, etc.) ni para A100/H100; la ejecucion depende del backend QNN.
- Despliegue: onnxruntime + onnxruntime-qnn, con script `run_smolvlm_qc.py` incluido en el repo.
- Latencia y throughput medidos: 469,9 ms para el codificador de vision; 362,53 tokens/s en prefill (`pp128`) y 27,84 tokens/s en generacion (`tg32`) para el decodificador de texto.
- Temperatura observada: 48,1 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-500M-Video-Instruct-QC (este) | 500M | 1024 tokens | apache-2.0 | Binarios QNN para NPU Hexagon |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct (base) | 500M | no disponible en la informacion | apache-2.0 | Pesos originales en Hugging Face |
| Otras variantes cuantizadas de SmolVLM2 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- La ventana de contexto es de 1024 tokens, lo que limita conversaciones multi-turno largas y el procesamiento de videos extensos.
- La cuantizacion W8A16 y el KV cache UINT8 pueden degradar la precision respecto al modelo base en tareas de razonamiento o generacion fina.
- La ejecucion esta ligada a hardware Qualcomm Hexagon; no es portable a GPU o CPU sin recompilar o reconvertir.
- Riesgo de alucinacion inherente a modelos de 500M de parametros en tareas visuales complejas.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLM2-500M-Video-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Repositorio tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
