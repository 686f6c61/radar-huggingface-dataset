# Xylolabs/Falcon3-3B-Instruct-QC

## Resumen

Falcon3-3B-Instruct-QC es una version cuantizada y empaquetada del modelo tiiuae/Falcon3-3B-Instruct, distribuida por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para su ejecucion en la NPU Hexagon de Qualcomm. No es un modelo entrenado desde cero, sino un artefacto de despliegue: los pesos del Falcon3-3B-Instruct original se han convertido a un formato especifico para aceleracion en hardware Qualcomm (Hexagon HTP), con cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8.

El modelo base, Falcon3-3B-Instruct, es un decoder transformer de 3.000 millones de parametros con arquitectura estilo Llama de 22 capas y atencion GQA, desarrollado por el Technology Innovation Institute (TII) de Abu Dhabi. La version QC reduce el peso a binarios de 1,24-1,63 GB segun el modo de ejecucion y esta pensada para inferencia en dispositivos edge con NPU Qualcomm, como el QCS6490 DragonWing.

Su relevancia radica en que demuestra la viabilidad de ejecutar un LLM de 3B con contexto de 1024 tokens en hardware embebido con NPU dedicada, con un throughput de generacion de 5,86 tokens/s y prefill de 212,83 tokens/s, lo que abre la puerta a asistentes locales en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama, 22 capas, GQA (Grouped Query Attention) |
| Parametros totales | 3.000 millones (modelo base Falcon3-3B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la version QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, frances, espanol, portugues |
| Licencia | TII Falcon-LLM License 2.0 (licencia "other" en HF) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), no safetensors ni GGUF |
| Libreria | onnxruntime, onnxruntime-qnn |
| Tamano del repo | 3,7 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, QCS6490 DragonWing) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Falcon3-3B-Instruct de TII: un transformer decoder denso de 22 capas con atencion GQA, disenado para generacion de texto autoregresiva. La version QC no modifica la arquitectura, sino que aplica un pipeline de cuantizacion post-entrenamiento (W4A16 con KV cache en UINT8) y compila los pesos a binarios de contexto QNN optimizados para el Hexagon Tensor Processor (HTP) de Qualcomm. El proceso de cuantizacion es de tipo GPTQ segun la referencia del repositorio Tensix-BFP-GPTQ de Xylolabs.

No se dispone de informacion sobre los datos de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion principal de esta version es el propio empaquetado para NPU: los binarios QNN permiten ejecutar inferencia en el Hexagon HTP con un consumo de memoria RSS de 196 MB y una temperatura de 52,4 °C en el dispositivo de referencia.

## Capacidades

- Generacion de texto autoregresiva en cuatro idiomas (ingles, frances, espanol, portugues).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Instruct.
- Generacion de codigo y matematicas basicas (capacidades del Falcon3-3B-Instruct, aunque no se detallan en la model card de la version QC).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia local en dispositivos edge con contexto limitado a 1024 tokens.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos edge: el modelo puede ejecutarse en un QCS6490 DragonWing con NPU Hexagon para responder consultas en tiempo real sin conexion a la nube, gracias a su tamano reducido (1,24-1,63 GB) y su consumo de memoria de 196 MB.
- Clasificacion y resumen de texto en el dispositivo: con 1024 tokens de contexto y 5,86 tokens/s de generacion, es adecuado para tareas de resumen corto o clasificacion de mensajes en aplicaciones embebidas.
- Traduccion entre ingles, frances, espanol y portugues en entornos sin conectividad, aprovechando el soporte multilingue del modelo base.
- Generacion de respuestas en sistemas de atencion al cliente embebidos: conversaciones cortas de un solo turno o pocos turnos dentro de la ventana de 1024 tokens.
- Prototipado de aplicaciones de IA en hardware Qualcomm: el repositorio incluye un script `run_qnn_llm.py` que facilita la integracion y prueba del modelo en dispositivos con NPU Hexagon.
- Investigacion en cuantizacion y despliegue en NPU: sirve como referencia para evaluar el rendimiento de W4A16 + UINT8 KV en hardware Qualcomm y comparar con otras estrategias de cuantizacion.
- Automatizacion de tareas de generacion de texto en dispositivos IoT o industriales con Qualcomm QCS6490, donde no hay GPU dedicada pero si NPU Hexagon.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al dispositivo QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,63 GB / 1,24 GB | 212,83 | 5,86 | 196 MB / 52,4 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM: 196 MB de RSS en el dispositivo de referencia (QCS6490 DragonWing), con binarios de 1,24 GB (AR=64) o 1,63 GB (AR=1) en almacenamiento.
- GPU/NPU recomendada: Qualcomm Hexagon NPU (HTP v68) en QCS6490 DragonWing. No se menciona soporte para GPU NVIDIA, AMD ni Apple Silicon.
- Cabe en consumer GPU: no aplica; el formato QNN esta disenado para NPU Qualcomm, no para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion QNN (`onnxruntime-qnn`), mediante el script `run_qnn_llm.py` incluido en el repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 212,83 tokens/s (pp128) y generacion de 5,86 tokens/s (tg32) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-3B-Instruct-QC (este) | 3B | 1024 | QNN (ONNX Runtime QNN) | TII Falcon-LLM 2.0 | Hugging Face (Xylolabs) |
| tiiuae/Falcon3-3B-Instruct | 3B | no disponible en la informacion | safetensors (original) | TII Falcon-LLM 2.0 | Hugging Face (TII) |
| Otros modelos 3B cuantizados para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de informacion sobre otras alternativas cuantizadas para NPU Qualcomm en la documentacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy inferior al contexto tipico de modelos de 3B en GPU (que suele ser de 8K-32K tokens).
- Throughput de generacion bajo (5,86 tokens/s), adecuado para respuestas cortas pero no para generacion extensa en tiempo real.
- Formato propietario QNN: no es portable a GPU NVIDIA, AMD, Apple Silicon ni CPU generica sin reconversion.
- Dependencia de hardware Qualcomm Hexagon: solo funciona en dispositivos con NPU HTP compatible.
- Licencia TII Falcon-LLM 2.0: es necesario revisar los terminos en https://falconllm.tii.ae/falcon-terms-and-conditions.html para uso comercial.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated.
- No se menciona soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo fue creado en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Falcon3-3B-Instruct-QC
- Modelo base: https://huggingface.co/tiiuae/Falcon3-3B-Instruct
- Licencia: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Repositorio Tensix-BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa proporcionada)
