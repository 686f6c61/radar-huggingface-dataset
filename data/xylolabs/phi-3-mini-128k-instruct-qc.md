# Xylolabs/Phi-3-mini-128k-instruct-QC

## Resumen

Phi-3-mini-128k-instruct-QC es una distribucion cuantizada del modelo microsoft/Phi-3-mini-128k-instruct empaquetada en forma de context binaries de QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es permitir la ejecucion local del modelo en hardware con acelerador Hexagon (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68) mediante el backend onnxruntime-qnn.

El modelo subyacente es un decoder transformer de 32 capas con atencion multi-cabeza (MHA) y ventana de contexto nominal de 128k tokens en su version original; sin embargo, los binarios QNN publicados estan compilados para `ctx_len=1024`, con cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) y cache KV en UINT8, en configuracion 2-PD Multi-PD. El repositorio ocupa 4,1 GB y se distribuye bajo licencia MIT heredada del modelo base.

Su relevancia radica en que demuestra un flujo de despliegue de un LLM instruct de ~3,8B parametros sobre NPU de bajo consumo (448 MB de RSS y 54,3 C en las mediciones publicadas) usando ONNX Runtime con el Execution Provider de QNN, lo que abre la puerta a inferencia en dispositivos embebidos y edge sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas, atencion multi-cabeza (MHA), formato QNN context binary |
| Parametros totales | No disponible en la informacion proporcionada (corresponde al modelo base Phi-3-mini, ~3,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en los binarios QNN publicados (`ctx_len=1024`); el modelo base soporta hasta 128k |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles (en) y coreano (ko) segun los metadatos del repo |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN EP); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 4,1 GB |
| Binarios | 1,99 GB (AR=1) / 1,90 GB (AR=64) |
| Configuracion | 2-PD Multi-PD |
| Libreria | onnxruntime (backend onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Phi-3-mini-128k-instruct de Microsoft: un transformer decoder de 32 capas con atencion multi-cabeza estandar, sin mecanismos MoE ni atencion lineal. Xylolabs no ha reentrenado el modelo; su aportacion es la conversion y cuantizacion a QNN context binaries para el Hexagon Tensor Processor (HTP) de Qualcomm, con cuantizacion W4A16 de pesos y activaciones, cache KV en UINT8 y compilacion especifica para `ctx_len=1024` y modo `burst`.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT y DPO) no se recogen en la informacion proporcionada; la model card del repo cuantizado se limita a referenciar el commit `f3c06aed622e` de microsoft/Phi-3-mini-128k-instruct. La innovacion tecnica destacable de esta distribucion es el empaquetado para NPU Hexagon con ONNX Runtime QNN EP, que permite ejecutar el modelo en hardware movil/embebido sin GPU, y la configuracion 2-PD Multi-PD para paralelismo de pipeline en el acelerador.

## Capacidades

- Generacion de texto instructiva en ingles y coreano, heredada del modelo base Phi-3-mini-128k-instruct.
- Razonamiento de proposito general y respuesta a instrucciones (modelo `-instruct`).
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Ejecucion local en NPU Hexagon mediante onnxruntime-qnn, con inferencia en dispositivo.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en la informacion proporcionada.
- No se documenta soporte multimodal (vision, audio) en esta distribucion.
- Contexto efectivo limitado a 1024 tokens en los binarios publicados, muy por debajo de los 128k del modelo base.

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo se ejecuta sobre Hexagon HTP v68 en plataformas como QCS6490 DragonWing con 448 MB de RSS, adecuado para dispositivos embebidos sin GPU.
- Asistentes locales de baja latencia en ingles o coreano: con `pp128` de 98,19 tokens/s en prefill y `tg32` de 2,65 tokens/s en generacion, sirve para respuestas cortas en aplicaciones de dispositivo.
- Clasificacion y resumen de textos breves en el dispositivo: el limite de 1024 tokens de contexto lo hace apto para entradas cortas (correos, notas, comandos) sin salir del hardware local.
- Prototipado de pipelines ONNX Runtime QNN: el repo incluye `run_qnn_llm.py` y sirve como referencia para integrar LLMs en el stack onnxruntime-qnn.
- Automatizacion industrial o IoT con requisitos de privacidad: al ejecutarse localmente en NPU, evita enviar datos a la nube en escenarios de bajo consumo.
- Evaluacion comparativa de cuantizacion W4A16 en NPU: util para investigadores que miden el impacto de la cuantizacion en calidad y throughput sobre Hexagon frente a otras precisiones recogidas en BENCHMARKS.md.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,99 GB / 1,90 GB | 98,19 | 2,65 | 448 MB / 54,3 C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta distribucion cuantizada.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; los binarios QNN ocupan 1,99 GB (AR=1) o 1,90 GB (AR=64) y se ejecutan en la NPU Hexagon con 448 MB de RSS medidos.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 o compatible, como la plataforma QCS6490 DragonWing.
- GPU: no se requiere GPU; el backend es onnxruntime-qnn sobre NPU.
- No cabe en GPU consumer en el sentido de que no se distribuyen pesos en formatos como safetensors o GGUF para CUDA; el despliegue es especifico para QNN.
- Opciones de despliegue: ONNX Runtime con Execution Provider QNN (`onnxruntime-qnn`), script `run_qnn_llm.py` incluido en el repo y descarga via `huggingface-hub`.
- Throughput medido: 98,19 tokens/s en prefill (`pp128`) y 2,65 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Phi-3-mini-128k-instruct-QC | Base Phi-3-mini (~3,8B, no confirmado en la info) | 1024 tokens en QNN | QNN context binaries, onnxruntime-qnn | MIT | Orientado a NPU Hexagon de Qualcomm |
| microsoft/Phi-3-mini-128k-instruct | ~3,8B (no confirmado en la info) | 128k tokens | Safetensors, transformers | MIT | Modelo base original, sin cuantizar para NPU |
| Otras cuantizaciones de Phi-3-mini (GGUF, AWQ, GPTQ) | ~3,8B | Hasta 128k segun backend | GGUF, safetensors | MIT | Orientadas a CPU/GPU, no a NPU Hexagon |

La comparativa se limita a variantes del mismo modelo base; no se dispone en la informacion proporcionada de datos de rendimiento de alternativas en el mismo hardware NPU.

## Limitaciones y advertencias

- Contexto efectivo de 1024 tokens en los binarios QNN publicados, muy inferior a los 128k del modelo base; no sirve para tareas que requieran ventanas largas.
- Throughput de generacion bajo (2,65 tokens/s en `tg32`), lo que limita su uso interactivo a respuestas cortas.
- Solo se declaran ingles y coreano como idiomas soportados; el rendimiento en castellano no esta garantizado.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento y codigo; no se publican benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de la familia Phi-3-mini, agravado potencialmente por la cuantizacion.
- Licencia MIT heredada del modelo base; se recomienda revisar NOTICE y NOTICE.md del upstream para obligaciones de atribucion.
- Proyecto comunitario independiente, sin afiliacion ni soporte de Qualcomm; el uso de marcas Qualcomm, Dragonwing y Hexagon esta sujeto a las politicas del titular.
- Dependencia de un hardware concreto (NPU Hexagon HTP v68 o compatible); no es portable a GPU o CPU sin reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-3-mini-128k-instruct-QC
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Commit del modelo base referenciado: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct/tree/f3c06aed622e14ca0abf5115094e4fc9a9948f36
- Repositorio del autor (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Script de ejemplo: `phi-3-mini-128k-instruct-qc/run_qnn_llm.py` (incluido en el repositorio)
