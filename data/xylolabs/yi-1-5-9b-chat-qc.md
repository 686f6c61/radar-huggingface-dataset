# Xylolabs/Yi-1.5-9B-Chat-QC

## Resumen

Yi-1.5-9B-Chat-QC es una version cuantizada del modelo 01-ai/Yi-1.5-9B-Chat, empaquetada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Se distribuye en formato ONNX Runtime con el backend onnxruntime-qnn, lo que permite ejecutar inferencia de un modelo de 9.000 millones de parametros sobre hardware movil y de borde con aceleracion NPU, en lugar de GPU o CPU convencionales.

El modelo base es un decoder de 48 capas con atencion de consultas agrupadas (GQA) y una ventana de contexto de 1024 tokens en esta compilacion concreta. La cuantizacion aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8, y el paquete se organiza en 4-PD Multi-PD. El repositorio ocupa 9,3 GB e incluye un script `run_qnn_llm.py` para ejecutar el modelo directamente.

Su relevancia radica en que demuestra que un modelo de 9B puede desplegarse en una NPU Hexagon HTP v68 (QCS6490 DragonWing) con un consumo de memoria RSS de 491 MB y una temperatura de 57,1 C, lo que abre la puerta a asistentes locales en dispositivos de borde sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 48 capas, GQA (Grouped Query Attention) |
| Parametros totales | 9.000 millones (modelo base Yi-1.5-9B-Chat) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (en esta compilacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Yi-1.5-9B-Chat es un transformer decoder de 48 capas con atencion de consultas agrupadas (GQA), desarrollado por 01-ai. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de 01-ai/Yi-1.5-9B-Chat y no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta version concreta es el empaquetado para NPU Qualcomm Hexagon: los pesos se cuantizan a 4 bits (W4A16) y se compilan como binarios de contexto QNN con configuracion 4-PD Multi-PD, lo que permite ejecutar el modelo sobre el Hexagon Tensor Processor (HTP v68) en modo `burst`. La cache KV se almacena en UINT8 para reducir el consumo de memoria. El resultado es un paquete de 4,51 GB (AR=1) o 4,26 GB (AR=64) que cabe en dispositivos de borde.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y conversacion multi-turno dentro de la ventana de 1024 tokens.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Yi-1.5-9B-Chat).
- Ejecucion local en NPU Hexagon mediante ONNX Runtime con backend QNN.
- Soporte de decodificacion autoregresiva con dos modos de compilacion: AR=1 (un token) y AR=64 (bloques de 64 tokens).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse en una NPU Hexagon HTP v68 (QCS6490 DragonWing) con 491 MB de RSS, lo que permite integrar un chatbot de 9B en equipos con recursos limitados sin conexion a la nube.
- Generacion de texto en tiempo real en hardware movil: con 68,01 tokens/s en prefill (pp128) y 2,83 tokens/s en generacion (tg32), es adecuado para aplicaciones donde la latencia de prefill importa mas que el throughput de generacion.
- Procesamiento de documentos cortos en el dispositivo: la ventana de 1024 tokens permite resumir, clasificar o extraer informacion de textos breves sin enviar datos a servidores externos.
- Prototipado de pipelines ONNX/QNN: sirve como referencia para desarrolladores que quieran compilar y desplegar modelos cuantizados en NPU Qualcomm usando onnxruntime-qnn.
- Aplicaciones multilingues en ingles, chino y coreano: util para interfaces de usuario o atencion al cliente en esos tres idiomas en dispositivos de borde.
- Evaluacion de cuantizacion W4A16 en produccion: el paquete incluye BENCHMARKS.md con desglose de precision, util para medir el impacto de la cuantizacion en calidad y rendimiento antes de adoptar el formato en un producto.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,51 GB / 4,26 GB | 68,01 | 2,83 | 491 MB / 57,1 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El archivo BENCHMARKS.md del repositorio contiene el desglose completo de precision y detalles adicionales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 491 MB de RSS en QCS6490 DragonWing con W4A16 + UINT8 KV; el binario ocupa 4,51 GB (AR=1) o 4,26 GB (AR=64).
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon HTP v68. No se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en hardware de borde con NPU Hexagon (QCS6490 DragonWing), no en GPU consumer convencionales en este formato.
- Opciones de despliegue: ONNX Runtime con backend onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub`), ejecucion mediante `run_qnn_llm.py`.
- Latencia y throughput estimados: 68,01 tokens/s en prefill (pp128) y 2,83 tokens/s en generacion (tg32) en QCS6490 DragonWing con ctx_len=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Yi-1.5-9B-Chat-QC | 9B | 1024 tokens | ONNX/QNN (NPU Hexagon) | Apache-2.0 | Hugging Face |
| 01-ai/Yi-1.5-9B-Chat | 9B | no disponible en esta ficha | safetensors (formato original) | Apache-2.0 | Hugging Face |
| Otros modelos 9B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras compilaciones QNN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens en esta compilacion, muy inferior a la del modelo base; no apta para tareas que requieran contexto largo.
- Throughput de generacion bajo (2,83 tokens/s en tg32), lo que limita su uso en aplicaciones interactivas que requieran respuestas largas y rapidas.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de espanol.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 9B; no se documentan evaluaciones de fidelidad en la informacion disponible.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base; no se publican metricas de calidad comparativas.
- Restringido a hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin recompilacion.
- Licencia Apache-2.0 heredada del modelo base, con NOTICE adicional; revisar obligaciones de atribucion antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Yi-1.5-9B-Chat-QC
- Modelo base: https://huggingface.co/01-ai/Yi-1.5-9B-Chat/tree/1a0fc698cf883c4f5c325f026ca79f0ebd9955a5
- Repositorio de assets y benchmark: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
