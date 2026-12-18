# Xylolabs/Mistral-7B-Instruct-v0.3-QC

## Resumen

Mistral-7B-Instruct-v0.3-QC es una cuantizacion especifica para NPU Qualcomm Hexagon del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. Se distribuye en formato de context binaries QNN (Qualcomm Neural Network) para ejecutarse mediante el backend `onnxruntime-qnn`, lo que permite desplegar el modelo sobre aceleradores Hexagon HTP en lugar de GPU o CPU convencionales.

El modelo base es un decoder de 32 capas con atencion GQA de 7.400 millones de parametros, cuantizado a W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens. El repositorio ocupa 7,6 GB y esta etiquetado como cuantizacion del modelo original, con licencia Apache-2.0 heredada.

Su relevancia radica en que ofrece una via de inferencia de un LLM de 7B en hardware movil y edge con NPU Qualcomm, con benchmarks medidos sobre QCS6490 DragonWing. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 32 capas, GQA (Grouped Query Attention) |
| Parametros totales | 7.400 millones (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijado en los context binaries) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV UINT8 |
| Idiomas soportados | en, fr, de, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (backend onnxruntime-qnn); libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder con 32 capas y atencion GQA, ajustado por instrucciones. La version QC no reentrena el modelo: aplica cuantizacion de pesos a 4 bits con activaciones en 16 bits (W4A16) y cuantiza la cache KV a UINT8, y compila el grafo a context binaries QNN para el Hexagon HTP v68 de Qualcomm.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el empaquetado para NPU: los binaries se ejecutan con `onnxruntime-qnn` y el script `run_qnn_llm.py` incluido en el repositorio, con configuracion de `ctx_len=1024` y modo `burst` en el HTP.

## Capacidades

- Generacion de texto en ingles, frances, aleman y coreano.
- Razonamiento y respuesta a instrucciones (modelo Instruct del base).
- Generacion de codigo y matematicas (capacidades heredadas de Mistral-7B-Instruct-v0.3).
- Soporte de tool calling / function calling segun las capacidades del modelo base (no verificado en esta cuantizacion).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con backend QNN.
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo esta compilado para Hexagon HTP v68 y se ejecuta con `onnxruntime-qnn`, adecuado para prototipos en placas QCS6490 DragonWing donde no hay GPU dedicada.
- Asistentes locales de baja latencia en contexto corto: con `ctx_len=1024` y 2,73 tokens/s de generacion en QCS6490, sirve para respuestas breves y tareas acotadas en dispositivo.
- Clasificacion y resumen de textos cortos en ingles, frances, aleman y coreano: el soporte multilingue del base permite procesar entradas breves en esos cuatro idiomas.
- Evaluacion de cuantizacion W4A16: util como referencia para medir el impacto de la cuantizacion 4 bits en calidad frente al modelo base en FP16.
- Pipelines de preprocesado en edge: generar prompts, extraer campos o reformatear datos antes de enviarlos a un servidor, aprovechando el bajo consumo del NPU.
- Investigacion en despliegue QNN: el repositorio incluye `run_qnn_llm.py` y `BENCHMARKS.md`, util para reproducir el flujo de compilacion y ejecucion en Hexagon.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,73 GB / 3,61 GB | 66,26 | 2,73 | 391 MB / 53,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Hexagon, con binarios de 3,73 GB (AR=1) y 3,61 GB (AR=64) y un RSS medido de 391 MB.
- Hardware objetivo: Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing.
- No cabe en GPU consumer en este formato: los context binaries QNN son especificos de NPU Qualcomm y no se ejecutan en CUDA.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` del repositorio; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,26 tokens/s en prefill de 128 tokens (`pp128`) y 2,73 tokens/s en generacion de 32 tokens (`tg32`) sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-QC | 7,4B | 1024 | QNN context binaries | Apache-2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,4B | 32768 (modelo base) | safetensors | Apache-2.0 | Hugging Face (Mistral AI) |
| Otras cuantizaciones GGUF de Mistral-7B-Instruct-v0.3 | 7,4B | segun configuracion | GGUF | Apache-2.0 | Hugging Face (comunidad) |

La diferencia clave frente al modelo base es el contexto reducido a 1024 tokens y el formato QNN especifico de NPU, a cambio de ejecucion en hardware Qualcomm. No se dispone de datos de benchmarks comparativos con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy por debajo de los 32768 del modelo base; no apto para conversaciones largas ni documentos extensos.
- Rendimiento de generacion bajo (2,73 tokens/s en QCS6490), adecuado solo para respuestas breves.
- Formato QNN especifico de Hexagon HTP v68: no es portable a GPU, CPU ni otros aceleradores sin recompilacion.
- Solo cuatro idiomas declarados (en, fr, de, ko); el espanol no esta listado.
- Riesgo de alucinacion inherente al modelo base y potencialmente agravado por la cuantizacion W4A16; no hay evaluacion de calidad publicada en la informacion disponible.
- Licencia Apache-2.0 heredada del base; se debe revisar el archivo NOTICE del repositorio para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Sin descargas ni likes registrados en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Revision del modelo base referenciada: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/c170c708c41dac9275d15a8fff4eca08d52bab71
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
