# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una version cuantizada del modelo Qwen/Qwen3-1.7B de Alibaba, publicada por Xylolabs y empaquetada como contextos binarios QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo: es un artefacto de despliegue optimizado para ejecutar el transformer de 1.700 millones de parametros en hardware Qualcomm mediante ONNX Runtime con el backend QNN (onnxruntime-qnn).

El modelo conserva la arquitectura original del Qwen3-1.7B: un decoder de 28 capas con atencion GQA (grouped-query attention). La cuantizacion aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8, y la longitud de contexto compilada en los binarios es de 1024 tokens. El repositorio ocupa 2,5 GB e incluye binarios de contexto QNN ademas de scripts de ejecucion.

Su relevancia es practica: permite desplegar un LLM de 1,7B en dispositivos con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing) con un consumo de memoria RSS de unos 207 MB en modo burst y una velocidad de generacion de 6,73 tokens/s, lo que abre la puerta a inferencia local en dispositivos embebidos o de borde sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 28 capas, GQA (grouped-query attention) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len compilado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko, ja (segun tags del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder de 28 capas con atencion GQA, entrenado por Alibaba. Esta version no ha sido reentrenada: Xylolabs toma los pesos del checkpoint `70d244cc86cc` de Qwen/Qwen3-1.7B y los convierte a contextos binarios QNN para la NPU Hexagon (HTP v68 en el caso de QCS6490).

La innovacion tecnica de este artefacto no esta en el modelo sino en el pipeline de cuantizacion y empaquetado: cuantizacion W4A16 con cache KV en UINT8, compilacion de contextos QNN para ejecucion en el Hexagon Tensor Processor, y scripts de inferencia (`run_qnn_llm.py`) que usan onnxruntime-qnn. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card de esta version cuantizada.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y japones.
- Razonamiento y respuesta a preguntas de proposito general, heredados del Qwen3-1.7B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime con backend QNN.
- Inferencia en dos modos de atencion: `AR=1` (autoregresivo token a token) y `AR=64` (bloques de 64 tokens), segun los binarios incluidos.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de vision o audio en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la model card.

## Casos de uso

- Inferencia local en dispositivos de borde con NPU Hexagon: el modelo se ejecuta en QCS6490 DragonWing con 207 MB de RSS y 6,73 tokens/s en generacion, lo que permite asistentes de texto offline en hardware embebido sin GPU.
- Asistentes de voz o texto en dispositivos IoT: con 1,7B de parametros y cuantizacion W4A16 cabe en memoria de sistemas empotrados y responde en ingles, chino, coreano y japones.
- Prototipado de pipelines ONNX Runtime + QNN: sirve como referencia para validar la integracion de onnxruntime-qnn antes de portar modelos mayores a la misma plataforma.
- Clasificacion y resumen de texto corto en el dispositivo: con contexto de 1024 tokens es adecuado para tareas de una sola pasada sobre entradas breves (notas, mensajes, titulares).
- Generacion de respuestas en aplicaciones de accesibilidad o interfaces sin conexion: al no requerir nube, reduce latencia de red y mantiene los datos en el dispositivo.
- Evaluacion comparativa de cuantizacion W4A16 + UINT8 KV: el repositorio incluye benchmarks y scripts que permiten medir el impacto de la precision en throughput y temperatura en hardware Qualcomm.
- Educacion e investigacion sobre despliegue en NPU: util para estudiar el flujo completo desde un checkpoint de Hugging Face hasta contextos QNN ejecutables.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing); no esta pensado para GPU convencional.
- Memoria: RSS de 207 MB en modo burst con `ctx_len=1024`; el binario AR=1 ocupa 1,09 GB y el AR=64 ocupa 781,5 MB en disco.
- No cabe en el sentido tradicional de "consumer GPU": el formato QNN esta compilado para Hexagon, no para CUDA ni ROCm.
- Despliegue: ONNX Runtime con backend QNN (`onnxruntime-qnn`), script `run_qnn_llm.py` incluido en el repo.
- Throughput medido: 190,69 tokens/s en prefill (pp128) y 6,73 tokens/s en generacion (tg32).
- Temperatura observada: 50,4 °C en carga en el dispositivo de referencia.
- No se dispone de datos de latencia para otras plataformas Qualcomm ni para GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-QC (este) | 1,7B | 1024 (compilado) | ONNX/QNN para Hexagon | Apache-2.0 | Hugging Face, 172 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face |
| Modelos 1-2B en GGUF para CPU | ~1-2B | variable | GGUF | variable | llama.cpp / Ollama |

La comparativa directa con otras cuantizaciones del mismo Qwen3-1.7B (por ejemplo, GGUF para CPU o AWQ/GPTQ para GPU) no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato y el hardware objetivo: QNN para NPU Hexagon frente a safetensors para GPU/CPU.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binarios QNN; no sirve para tareas que requieran ventanas largas.
- Cuantizacion W4A16 y KV en UINT8: puede degradar la calidad respecto al modelo base en tareas sensibles a precision (matematicas, codigo).
- Solo se documentan cuatro idiomas (en, zh, ko, ja); el espanol no esta listado como soportado.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades en produccion.
- Riesgo de alucinacion propio de un modelo de 1,7B sin datos de evaluacion publicados en esta version.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El formato QNN esta ligado a hardware Hexagon concreto; no es portable a GPU o CPU sin reconversion.
- El modelo fue creado en diciembre de 2026 segun los metadatos del repo; verificar vigencia y compatibilidad con versiones actuales de onnxruntime-qnn.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
