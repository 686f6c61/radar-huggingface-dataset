# Xylolabs/Phi-3-mini-4k-instruct-QC

## Resumen

Phi-3-mini-4k-instruct-QC es una cuantizacion del modelo Phi-3-mini-4k-instruct de Microsoft, publicada por Xylolabs, orientada especificamente a la ejecucion en las NPU Hexagon de Qualcomm. El repositorio distribuye binarios de contexto QNN (Qualcomm Neural Network) generados con ONNX Runtime QNN, no pesos en safetensors ni GGUF, lo que lo convierte en un artefacto de despliegue cerrado para hardware concreto en lugar de un modelo reutilizable en cualquier runtime.

El modelo base es un decoder transformer de 32 capas con atencion multi-cabeza (MHA), aproximadamente 3.800 millones de parametros y una ventana de contexto de 4.096 tokens en su version original. Esta variante aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con KV cache en UINT8 y limita el contexto a 1.024 tokens, con configuracion multi-PD de 2 particiones. El resultado es un binario de unos 2 GB que cabe en dispositivos edge con NPU Hexagon, como el QCS6490 DragonWing.

Su relevancia radica en que demuestra un flujo de despliegue de LLM en NPU de bajo consumo (mediciones de 452 MB de RSS y 54,3 C en el QCS6490), un nicho donde la mayoria de los modelos open source no tienen binarios listos para usar. La licencia MIT del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 32 capas, atencion multi-cabeza (MHA) |
| Parametros totales | Aproximadamente 3.800 millones (modelo base Phi-3-mini) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en esta variante QNN (4.096 en el modelo base) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base microsoft/Phi-3-mini-4k-instruct: un transformer decoder de 32 capas con atencion multi-cabeza estandar, entrenado por Microsoft con un dataset sintetico y filtrado orientado a razonamiento, codigo y matematicas, seguido de ajuste por instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en el empaquetado: Xylolabs genera binarios de contexto QNN para la NPU Hexagon con cuantizacion W4A16, KV cache en UINT8 y una configuracion Multi-PD de 2 particiones, lo que permite repartir la inferencia entre particiones del Hexagon Tensor Processor (HTP v68 en el QCS6490). El contexto se recorta a 1.024 tokens, coherente con las limitaciones de memoria del dispositivo objetivo. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles con modo instruct (seguimiento de instrucciones).
- Razonamiento de proposito general y resolucion de problemas de complejidad media, heredado del modelo base Phi-3-mini.
- Generacion de codigo y matematicas basicas, capacidades documentadas en el modelo base.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con soporte de modo `burst`.
- No se documenta soporte de tool calling ni function calling en esta variante.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes locales en dispositivos edge con NPU Qualcomm: el modelo se ejecuta en el QCS6490 con 452 MB de RSS, lo que permite integrar un asistente conversacional en equipos industriales, IoT o embebidos sin conexion a la nube.
- Clasificacion y resumen de texto en el dispositivo: con 1.024 tokens de contexto, es adecuado para resumir correos, tickets o registros de sensores en el propio terminal antes de enviarlos.
- Generacion de codigo asistida en entornos de desarrollo embebido: el modelo base tiene capacidades de codigo; en esta variante se usaria para autocompletado o explicacion de fragmentos cortos en herramientas de escritorio con NPU.
- Procesamiento de lenguaje natural en kioscos o terminales de punto de venta: respuestas a consultas frecuentes con latencia controlada y sin dependencia de red.
- Prototipado de pipelines de IA en NPU: sirve como referencia para validar el flujo ONNX Runtime QNN con un LLM real antes de portar modelos mayores.
- Educacion y demostraciones de inferencia en hardware: el binario de 2 GB y el script `run_qnn_llm.py` facilitan reproducir la ejecucion en un dispositivo concreto para docencia o benchmarking.
- Filtrado y moderacion de contenido local: clasificacion de mensajes cortos en el dispositivo con coste energetico bajo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,00 GB / 1,91 GB | 97,19 | 2,62 | 452 MB / 54,3 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el binario ocupa unos 2,00 GB (AR=1) o 1,91 GB (AR=64); el RSS medido en ejecucion es de 452 MB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: los binarios QNN son especificos de la NPU Hexagon.
- Despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`; el repositorio incluye `run_qnn_llm.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 97,19 tokens/s en prefill `pp128` y 2,62 tokens/s en generacion `tg32`; temperatura de 54,3 C en el QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-3-mini-4k-instruct-QC | ~3.800 M | 1.024 | Binarios QNN | MIT | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | ~3.800 M | 4.096 | safetensors | MIT | Hugging Face |
| Phi-3-mini cuantizado en GGUF (comunidad) | ~3.800 M | 4.096 | GGUF | MIT | Hugging Face |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el runtime: esta variante solo funciona en NPU Hexagon, mientras que el modelo base y los GGUF se ejecutan en CPU, GPU y otros backends. A cambio, ofrece un binario listo para dispositivos edge de Qualcomm. No se dispone de comparativas con otros modelos de tamano similar en NPU Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 1.024 tokens, cuatro veces menos que el modelo base; no apta para tareas que requieran ventanas largas.
- Solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 3.800 millones de parametros, especialmente en tareas de conocimiento factual.
- Dependencia total de hardware Qualcomm Hexagon; no se puede ejecutar en GPU ni CPU convencionales con este artefacto.
- El repositorio no incluye pesos en safetensors ni GGUF, lo que impide reutilizar el modelo en otros runtimes.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia MIT heredada del modelo base; se recomienda revisar NOTICE y NOTICE.md del upstream para obligaciones de atribucion.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-3-mini-4k-instruct-QC
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Revision del modelo base referenciada: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/tree/f39ac1d28e925b323eae81227eaba4464caced4e
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Script de ejecucion: `run_qnn_llm.py` dentro del repositorio de Hugging Face
