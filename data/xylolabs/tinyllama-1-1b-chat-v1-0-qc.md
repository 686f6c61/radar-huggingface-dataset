# Xylolabs/TinyLlama-1.1B-Chat-v1.0-QC

## Resumen

TinyLlama-1.1B-Chat-v1.0-QC es una version cuantizada del modelo TinyLlama-1.1B-Chat-v1.0 de TinyLlama, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un decoder Llama compacto de 22 capas con atencion GQA (Grouped Query Attention) y 1.1 mil millones de parametros, disenado para generacion de texto en ingles.

La relevancia de esta publicacion radica en que permite ejecutar inferencia de un LLM en hardware movil y de borde con NPU Qualcomm, sin depender de GPU dedicada. Los binarios estan cuantizados en W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el peso a unos 555 MB (AR=1) o 493 MB (AR=64) y permite un consumo de memoria RSS de 121 MB en el dispositivo de referencia QCS6490 DragonWing.

El proyecto se distribuye bajo licencia Apache-2.0 heredada del modelo base y se enmarca como proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder de 22 capas con GQA (Grouped Query Attention) |
| Parametros totales | 1.1B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN context (ONNX Runtime QNN / Hexagon HTP), ejecutables con onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base TinyLlama-1.1B-Chat-v1.0 es un transformer decoder de tipo Llama con 22 capas, atencion GQA y 1.1B parametros, entrenado sobre aproximadamente 3 billones de tokens segun la documentacion publica del modelo original (no se detalla en la informacion proporcionada la composicion exacta del dataset ni si hubo RLHF o DPO). La version QC no reentrena el modelo: aplica cuantizacion W4A16 y compila los grafos a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el dispositivo de referencia).

La innovacion tecnica principal es el empaquetado como binarios QNN context con dos variantes segun el factor de autoregresion (AR=1 y AR=64), que permiten ejecutar el modelo en modo `burst` sobre la NPU. La KV cache se almacena en UINT8 para reducir huella de memoria. No se reportan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1024 tokens.
- Razonamiento basico y respuesta a preguntas (modelo chat del base TinyLlama).
- Generacion de codigo y matematicas basicas, limitada por el tamano de 1.1B parametros.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Asistentes conversacionales en dispositivos moviles y de borde: el modelo cabe en ~555 MB y usa 121 MB de RSS en QCS6490, lo que permite integrarlo en aplicaciones Android o embebidas con NPU Qualcomm para respuestas locales sin conexion.
- Clasificacion y etiquetado de texto en el dispositivo: con contexto de 1024 tokens y latencia de ~23 tokens/s en generacion, es adecuado para tareas de resumen corto, extraccion de entidades o moderacion en tiempo real.
- Autocompletado y sugerencias en editores o formularios: la variante AR=64 alcanza 503 tokens/s en prefill (pp128), lo que favorece respuestas rapidas a prompts cortos.
- Prototipado de pipelines de IA en el borde: sirve como banco de pruebas para validar flujos ONNX Runtime QNN antes de escalar a modelos mayores en la misma NPU.
- Educacion e investigacion en cuantizacion: el repositorio documenta precision W4A16 y KV UINT8, util para estudiar el impacto de la cuantizacion en calidad y rendimiento en NPU.
- Sistemas de bajo consumo termico: con 53.5 °C en el dispositivo de referencia, es viable en dispositivos con restricciones termicas estrictas donde una GPU no es opcion.
- Generacion de respuestas en asistentes de voz locales (si se combina con un modulo TTS/ASR externo), aprovechando la baja huella de memoria.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 555 MB / 493 MB | 503.36 | 22.99 | 121 MB / 53.5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~555 MB (AR=1) o ~493 MB (AR=64) para los binarios; 121 MB de RSS en ejecucion en el dispositivo de referencia.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte en GPU NVIDIA, AMD ni Apple.
- Cabe en hardware de borde con NPU Qualcomm; no esta pensado para consumer GPU convencionales.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 503.36 tokens/s en prefill (pp128) y 22.99 tokens/s en generacion (tg32) sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-QC | 1.1B | 1024 | Binarios QNN (ONNX Runtime QNN) | Apache-2.0 | Hugging Face (Xylolabs) |
| TinyLlama-1.1B-Chat-v1.0 | 1.1B | 2048 (modelo base) | safetensors / GGUF | Apache-2.0 | Hugging Face (TinyLlama) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | safetensors / GGUF | Apache-2.0 | Hugging Face (Qwen) |
| Llama-3.2-1B-Instruct | 1.2B | 128K | safetensors / GGUF | Llama 3.2 Community License | Hugging Face (Meta) |

La version QC se diferencia por su empaquetado especifico para NPU Hexagon y su contexto reducido a 1024 tokens; los modelos comparables ofrecen contextos mayores y formatos estandar para GPU/CPU, pero no binarios QNN listos para NPU Qualcomm.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base TinyLlama; no se documentan analisis especificos de sesgo en la informacion disponible.
- Riesgo de alucinacion: alto en un modelo de 1.1B parametros, especialmente en tareas de conocimiento factual y matematicas complejas.
- Limitaciones de contexto: 1024 tokens, inferior al contexto del modelo base (2048), lo que restringe conversaciones largas y documentos extensos.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y las atribuciones del modelo base.
- Caveat para produccion: el despliegue depende de hardware Qualcomm Hexagon y de onnxruntime-qnn; no es portable a otras plataformas sin recompilacion. El proyecto es comunitario y no cuenta con soporte oficial de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TinyLlama-1.1B-Chat-v1.0-QC
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa proporcionada)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa proporcionada)
