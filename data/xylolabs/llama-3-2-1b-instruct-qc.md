# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una cuantización de meta-llama/Llama-3.2-1B-Instruct empaquetada como context binaries de QNN para ejecutarse en la NPU Hexagon de Qualcomm. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y el repositorio ocupa 1,3 GB con pesos en formato ONNX Runtime QNN.

El objetivo es ejecutar generación de texto conversacional en hardware Qualcomm (por ejemplo, la placa QCS6490 DragonWing con Hexagon HTP v68) mediante ONNX Runtime con el execution provider QNN, sin depender de una GPU. Los pesos usan cuantización W4A16 con cabeza LM de 8 bits y caché KV en 8 bits, con `ctx_len=1024`; el binario mide 771,2 MB y sirve tanto para `AR=1` como para `AR=64`.

Es relevante para desarrolladores que trabajan en edge computing y quieran correr un modelo de 1B parámetros instruct en NPU con una huella de memoria reducida (246 MB de RSS medidos). El modelo base está en inglés principalmente, aunque la model card declara soporte para ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B instruct), empaquetado como QNN context binary ONNX Runtime |
| Parametros totales | 1.000 millones (modelo base); cuantizados en W4A16 con LM head de 8 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head 8 bits, KV cache UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | ONNX / QNN context binary (binario de 771,2 MB), librería onnxruntime |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base meta-llama/Llama-3.2-1B-Instruct (commit `9213176726f5`), un transformer decoder-only de 1.000 millones de parámetros. No se ha reentrenado: la transformación consiste en cuantizar los pesos a W4A16, mantener la cabeza de salida en 8 bits y convertir la caché KV a UINT8, todo ello para compilar context binaries compatibles con el Hexagon Tensor Processor (HTP) v68 de Qualcomm y ejecutarse a través de onnxruntime-qnn.

Según el changelog del 29 de diciembre de 2026, los pesos se recalibraron con más texto y con respuestas generadas por el propio modelo; la capa de salida se separó en dos ficheros. No se han publicado en la información disponible datos de entrenamiento propios (número de tokens, composición del dataset ni etapas de RLHF/DPO adicionales): son los del modelo base original de Meta.

## Capacidades

- Generación de texto conversacional multi-turno dentro de la ventana de 1024 tokens.
- Razonamiento básico y respuesta a preguntas en ocho idiomas según la model card (en, de, fr, it, pt, hi, es, th).
- Ejecución en NPU Hexagon mediante el execution provider QNN de ONNX Runtime, con soporte para batching de atención (`AR=1` y `AR=64`).
- Generación de código de complejidad baja-media heredada del modelo base.
- Ejecución local en placas integradas Qualcomm sin GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes ni visión en este paquete; el modelo base no incluye capacidades multimodales.

## Casos de uso

- Asistente conversacional en dispositivo edge: el modelo puede gestionar diálogos de hasta 1024 tokens en placas como QCS6490 DragonWing, aprovechando los 246 MB de RSS y la NPU Hexagon para no saturar la CPU.
- Clasificación y enrutado de intenciones en IoT industrial: con 15,98 tokens/s de generación es suficiente para decidir acciones cortas o generar etiquetas estructuradas en local.
- Generación de resúmenes breves de telemetría o logs en equipos embebidos: el modelo cabe en 771 MB de binario y no requiere conexión a la nube.
- Prototipado de asistentes multilingües en placas Qualcomm: la model card lista español, francés, alemán, italiano, portugués, hindi, inglés y tailandés.
- Autocompletado de formularios o texto corto en aplicaciones de campo: la ventana de 1024 tokens es adecuada para contextos de una sola pantalla.
- Docencia e investigación en cuantización W4A16 + QNN: el repositorio incluye un script `run_qnn_llm.py` y benchmarks reproducibles para estudiar la degradación por cuantización (77 de 92 respuestas correctas frente a 80 del original en el conjunto de prueba).

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Aciertos vs original |
|---|---|---|---:|---:|---|---:|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 771,2 MB, un fichero para AR=1 y AR=64 | 310,40 | 15,98 | 246 MB / 54,3 °C | 77 de 92 / 80 de 92 |

Nota: cuatro de las 96 preguntas se excluyeron porque los prompts de calibración contenían su contenido. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 246 MB de RSS medidos en QCS6490 con el binario de 771,2 MB; no requiere GPU.
- Hardware objetivo: NPU Hexagon HTP v68 (QCS6490 DragonWing) con onnxruntime-qnn. No se documentan otros SoC Qualcomm probados.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el paquete QNN está pensado para Hexagon, no para CUDA ni ROCm.
- Opciones de despliegue: ONNX Runtime con execution provider QNN (`onnxruntime-qnn`), script `run_qnn_llm.py` incluido. Requiere `fastrpc` 1.0.7 y, en la placa, `fastrpc-dev` (`sudo apt install fastrpc-dev`).
- Throughput medido: 310,40 tokens/s de prefilling (pp128) y 15,98 tokens/s de generación (tg32).
- Latencia: no disponible de forma explícita; puede derivarse de los tokens/s anteriores (~63 ms por token en generación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QC | 1B (W4A16) | 1024 | ONNX / QNN | Llama 3.2 Community | Hugging Face (511 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1B (BF16) | 128 000 (modelo base original) | safetensors | Llama 3.2 Community | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | safetensors, GGUF | Apache 2.0 (según su model card) | Hugging Face |

La comparativa con cuantizaciones GGUF o de otros fabricantes para NPU Qualcomm no está disponible en la información proporcionada. La diferencia clave frente al modelo base es la reducción de contexto (de 128 000 a 1024 tokens) a cambio de ejecución en NPU con menos de 250 MB de memoria.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 1024 tokens, frente a los 128 000 del modelo base, lo que descarta casos con documentos largos.
- Calidad degradada respecto al original: 77 de 92 aciertos en el test interno frente a 80 de 92 del modelo sin cuantizar.
- El modelo base de 1B tiene un riesgo elevado de alucinación en preguntas factuales; conviene validar salidas en producción.
- Licencia Llama 3.2 Community: restringe usos comerciales en empresas con más de 700 millones de usuarios mensuales y exige cumplir USE_POLICY.md; revisa NOTICE y LICENSE.txt antes de redistribuir.
- Dependencia de hardware Qualcomm Hexagon: no es portable a CUDA, ROCm ni CPU estándar sin reconversión.
- Idiomas declarados en la model card incluyen ocho lenguas, pero el entrenamiento del modelo base está centrado en inglés; el rendimiento en español, hindi o tailandés no se ha medido en esta información.
- No se documentan capacidades de tool calling, agentes ni visión; no asumas soporte de function calling.
- Proyecto comunitario independiente: no cuenta con soporte oficial de Qualcomm ni de Meta.
- Requiere `fastrpc` 1.0.7 y `tokenizers<1`; versiones distintas pueden romper el script de ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE.txt (Llama 3.2 Community License) y USE_POLICY.md (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
