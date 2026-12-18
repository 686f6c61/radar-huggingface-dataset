# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una version cuantizada del modelo meta-llama/Llama-3.2-1B-Instruct, publicada por Xylolabs, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original es un transformer decoder-only de 1.230 millones de parametros desarrollado por Meta, disenado para generacion de texto e instrucciones en un rango de tamanos muy reducido.

La relevancia de esta publicacion reside en el formato y el objetivo de despliegue: no es un checkpoint convencional en safetensors o GGUF, sino un paquete ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`, pensado para inferencia local en dispositivos con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing). Los pesos se cuantizan a W4A16 con cabezal LM en 8 bits y cache KV en 8 bits, con una longitud de contexto de 1024 tokens, lo que reduce el peso del binario a 764,1 MB (AR=1) o 504,8 MB (AR=64).

El modelo hereda la licencia Llama 3.2 Community License y soporta ocho idiomas declarados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes. Es una pieza orientada a desarrolladores de sistemas embebidos y edge computing que necesitan un LLM pequeno ejecutandose en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a W4A16 con cabezal LM en 8 bits y cache KV UINT8 |
| Parametros totales | 1.230 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16, cabezal LM W8, cache KV UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | ONNX / QNN context binaries (binarios de contexto para Hexagon NPU) |
| Tamano del repo | 1,8 GB |
| Libreria | onnxruntime (con proveedor onnxruntime-qnn) |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, ajustado con instrucciones. El modelo base fue entrenado por Meta con un corpus multilingue y posteriormente alineado mediante tecnicas de ajuste supervisado y optimizacion de preferencias; la model card de esta publicacion no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos se consideran no disponibles.

La innovacion tecnica de esta ficha es el proceso de cuantizacion y empaquetado: los pesos se convierten a W4A16 (pesos de 4 bits con activaciones de 16 bits), el cabezal de lenguaje se mantiene en 8 bits y la cache KV se almacena en UINT8. El resultado se compila en binarios de contexto QNN para la NPU Hexagon (HTP v68), lo que permite ejecutar el modelo sin GPU dedicada en plataformas Qualcomm. La model card indica que el proyecto se construyo con herramientas del repositorio `XylolabsInc/tensix-bfp-gptq`, aunque no se detalla el algoritmo exacto de cuantizacion mas alla de la precision resultante.

## Capacidades

- Generacion de texto conversacional e instrucciones en ocho idiomas declarados.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo y matematicas sencillas, con calidad inferior a modelos de mayor escala.
- Ejecucion local en NPU Hexagon mediante ONNX Runtime con el proveedor QNN.
- Inferencia con cache KV cuantizada en 8 bits y contexto fijo de 1024 tokens.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos embebidos con NPU Qualcomm: el modelo cabe en 504,8-764,1 MB de peso y consume 228 MB de RSS, lo que permite integrarlo en equipos con memoria limitada para tareas de respuesta corta y contexto de hasta 1024 tokens.
- Clasificacion y enrutamiento de intenciones en el edge: con 14,52 tokens/s de generacion en QCS6490, es viable para decidir la accion de un flujo local sin depender de la nube.
- Generacion de respuestas en asistentes de punto de venta o terminales industriales: el bajo consumo termico (47,3 C en la medicion) y la ejecucion sobre NPU lo hacen adecuado para equipos sin ventilacion activa.
- Resumen y extraccion de informacion de textos cortos en aplicaciones de campo: el contexto de 1024 tokens cubre notas, formularios y mensajes breves.
- Traduccion y atencion multilingue basica en dispositivos: los ocho idiomas declarados permiten respuestas en espanol, ingles, aleman, frances, italiano, portugues, hindi y tailandes.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar el flujo `onnxruntime-qnn` antes de portar modelos mayores a la misma plataforma.
- Educacion y demostraciones de cuantizacion W4A16: el paquete y sus scripts de ejecucion permiten estudiar el impacto de la cuantizacion en calidad y latencia.

## Benchmarks y rendimiento

La model card incluye una medicion propia sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden exclusivamente a rendimiento de inferencia en hardware Qualcomm.

## Requisitos de hardware

- VRAM/RAM estimada: 504,8 MB (AR=64) o 764,1 MB (AR=1) de peso en disco; 228 MB de RSS en ejecucion segun la medicion del autor.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en la medicion), plataforma QCS6490 DragonWing.
- No esta pensado para GPU NVIDIA/AMD ni para ejecucion en CPU generica; el paquete usa el proveedor `onnxruntime-qnn`.
- No cabe en el sentido habitual de "consumer GPU": el formato QNN no es compatible con CUDA ni con llama.cpp/Ollama.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repositorio, y descarga via `huggingface-hub`.
- Throughput medido: 294,65 tokens/s en prefill (`pp128`) y 14,52 tokens/s en generacion (`tg32`) sobre QCS6490 en modo `burst`.
- Latencia: no disponible de forma explicita; puede inferirse a partir de `tg32` (aproximadamente 69 ms por token en generacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-QC (este) | 1,23B | 1024 | ONNX/QNN (Hexagon NPU) | Llama 3.2 Community | Hugging Face, 130 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128k (segun model card original de Meta) | safetensors | Llama 3.2 Community | Hugging Face, oficial de Meta |
| Llama-3.2-1B-Instruct en GGUF (comunidad) | 1,23B | 128k | GGUF | Llama 3.2 Community | Multiples repositorios comunitarios |
| Gemma 2 2B Instruct | 2,6B | 8192 | safetensors | Gemma Terms of Use | Hugging Face, oficial de Google |

La comparativa se limita a modelos de la misma categoria (LLM pequenos de 1-3B). El valor diferencial de esta publicacion es el formato QNN para NPU Qualcomm; en calidad y contexto, el modelo base original y sus variantes GGUF ofrecen mayor ventana de contexto (hasta 128k en el original) y no estan restringidos a hardware Hexagon. No se dispone de datos de benchmarks de calidad para comparar numericamente.

## Limitaciones y advertencias

- El contexto esta limitado a 1024 tokens, muy por debajo de los 128k del modelo base original, lo que restringe tareas de documento largo.
- El modelo es de 1B parametros: la calidad de razonamiento, codigo y matematicas es limitada y presenta mayor riesgo de alucinacion que modelos de mayor escala.
- La cuantizacion W4A16 con cache KV UINT8 puede degradar la calidad respecto al modelo en precision completa; no se han publicado evaluaciones de calidad en la informacion disponible.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar en produccion.
- El paquete esta atado a hardware Qualcomm Hexagon (QNN); no es portable a GPU o CPU sin reconvertir el modelo.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated, segun indica la propia model card.
- No se declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- El numero de descargas (130) y likes (0) es bajo, lo que implica poca validacion comunitaria del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Revision del modelo base citada: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Licencia: LICENSE.txt dentro del repositorio
- Politica de uso: USE_POLICY.md dentro del repositorio
- Aviso legal: NOTICE dentro del repositorio
