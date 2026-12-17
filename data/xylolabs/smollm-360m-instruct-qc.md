# Xylolabs/SmolLM-360M-Instruct-QC

## Resumen

SmolLM-360M-Instruct-QC es una distribucion cuantizada del modelo SmolLM-360M-Instruct de Hugging Face, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm. El objetivo no es mejorar la calidad del modelo base, sino ofrecer un artefacto listo para desplegar en hardware Qualcomm con aceleracion NPU, evitando al desarrollador el proceso de compilacion y cuantizacion.

El modelo base es un transformer de 360 millones de parametros, orientado a generacion de texto en ingles y con capacidad de seguir instrucciones. La version QC conserva esa funcionalidad, pero los pesos se almacenan en formato W8A16 (pesos de 8 bits, activaciones de 16 bits) junto con una cache KV en UINT8 y una longitud de contexto fija de 1024 tokens. El repositorio ocupa 0,8 GB e incluye binarios de contexto QNN y un script de ejecucion (`run_qnn_llm.py`).

Su relevancia practica radica en el nicho: inferencia de un LLM pequeno directamente en la NPU de plataformas como QCS6490 (Hexagon HTP v68), con un consumo de memoria de alrededor de 127 MB y temperaturas de 46,1 °C segun las mediciones del autor. Es un caso de uso de edge computing y dispositivos embebidos, no de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM-360M-Instruct); empaquetado como context binaries QNN para Hexagon NPU |
| Parametros totales | 360 millones (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (ONNX Runtime QNN EP); tamano de binario 366,8 MB (`AR=1` + head) y 322,5 MB (`AR=64`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM-360M-Instruct, un transformer decoder-only de 360 millones de parametros entrenado por Hugging Face. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esa informacion corresponde a la model card original de HuggingFaceTB/SmolLM-360M-Instruct y no se incluye en la informacion proporcionada.

La aportacion especifica de esta version es el pipeline de cuantizacion y empaquetado para Qualcomm: los pesos se convierten a W8A16, la cache KV se almacena en UINT8 y el grafo se compila a context binaries de QNN con dos variantes de batch/autoregresion (`AR=1` y `AR=64`). El autor referencia un repositorio `tensix-bfp-gptq` como origen de las herramientas, aunque no se detallan las tecnicas exactas de calibracion ni el metodo de cuantizacion empleado.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones (hereda el comportamiento instruct del modelo base).
- Ejecucion acelerada en NPU Hexagon mediante ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`).
- Inferencia con contexto de hasta 1024 tokens.
- Dos modos de ejecucion precompilados: `AR=1` (autoregresivo token a token) y `AR=64` (bloques de 64 tokens).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistentes embebidos en dispositivos con SoC Qualcomm: el modelo puede ejecutarse en la NPU Hexagon de plataformas como QCS6490 con unos 127 MB de RSS, lo que permite integrar un asistente conversacional en equipos con recursos muy limitados.
- Clasificacion y etiquetado de texto en el edge: con 360M de parametros y contexto de 1024 tokens, es adecuado para tareas cortas de extraccion de intenciones, categorizacion de mensajes o resumen de fragmentos breves sin salir del dispositivo.
- Prototipado de pipelines on-device: el script `run_qnn_llm.py` y los binarios precompilados permiten validar rapidamente la inferencia en NPU antes de invertir en modelos mayores.
- Aplicaciones de bajo consumo termico: las mediciones del autor (46,1 °C, 127 MB) lo hacen apto para dispositivos sin ventilacion activa donde un modelo mayor provocaria throttling.
- Generacion de respuestas en formularios o interfaces de voz transcritas: con prompts cortos y salidas breves, el throughput de 24,07 tokens/s en `tg32` es suficiente para interacciones de baja latencia percibida.
- Evaluacion comparativa de cuantizacion W8A16: sirve como referencia para medir perdida de calidad frente al modelo base en tareas de generacion en ingles.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 366,8 MB (`AR=1` + head) / 322,5 MB (`AR=64`) | 364,78 | 24,07 | 127 MB / 46,1 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precision y detalles.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, validado en QCS6490 DragonWing con HTP v68 y modo `burst`.
- Memoria: aproximadamente 127 MB de RSS en ejecucion segun la medicion del autor.
- Tamano en disco: repositorio de 0,8 GB; binarios de contexto de 366,8 MB (`AR=1` + head) y 322,5 MB (`AR=64`).
- No es un artefacto para GPU convencionales (NVIDIA, AMD) ni para CPU generica: los context binaries QNN estan compilados para el HTP de Hexagon.
- Despliegue: ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`), junto con `numpy`, `tokenizers` y `huggingface-hub`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 364,78 tokens/s en prefill (`pp128`) y 24,07 tokens/s en generacion (`tg32`) sobre QCS6490.
- Latencia: no disponible de forma explicita; puede inferirse a partir del throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM-360M-Instruct-QC (este) | 360M | 1024 | Context binaries QNN para Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| HuggingFaceTB/SmolLM-360M-Instruct | 360M | No disponible en esta ficha | Pesos originales (safetensors) para GPU/CPU | Apache-2.0 | Hugging Face |
| SmolLM-360M-Instruct en ONNX estandar | 360M | No disponible en esta ficha | ONNX para CPU/GPU via ONNX Runtime | Apache-2.0 | No disponible en la informacion proporcionada |

La comparativa relevante es frente al modelo base: misma arquitectura y licencia, pero este artefacto sacrifica portabilidad (solo Hexagon) a cambio de aceleracion NPU y un footprint de memoria muy reducido. No se dispone de datos de calidad comparada entre la version cuantizada y el modelo original en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la etiqueta de idioma del repositorio es `en`; no hay soporte multilingue documentado.
- Contexto muy corto (1024 tokens), insuficiente para tareas de documento largo o conversaciones extensas.
- El modelo base tiene 360M de parametros, por lo que su calidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos de mayor tamano; no se han publicado evaluaciones de calidad de esta version cuantizada.
- Riesgo de alucinacion propio de un modelo pequeno; no se documentan mecanismos de mitigacion.
- Dependencia estricta de hardware Qualcomm Hexagon: los binarios no son portables a otras NPU ni a GPU/CPU sin recompilacion.
- La cuantizacion W8A16 y la cache KV en UINT8 pueden introducir degradacion adicional respecto al modelo base; no se cuantifica en la informacion disponible.
- Proyecto comunitario independiente: el autor declara no estar afiliado ni respaldado por Qualcomm. El soporte y mantenimiento dependen de Xylolabs.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base; deben respetarse las condiciones de atribucion y el archivo NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM-360M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-360M-Instruct
- Revision del modelo base referenciada: https://huggingface.co/HuggingFaceTB/SmolLM-360M-Instruct/tree/f208704b329bb362d3df06b0da251075b17ab7b0
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso legal (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
