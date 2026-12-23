# Xylolabs/Qwen3-4B-QC

## Resumen

Qwen3-4B-QC es una distribucion cuantizada del modelo Qwen/Qwen3-4B empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su proposito es llevar un LLM de 4.000 millones de parametros a hardware movil y de borde con aceleracion NPU, algo que los formatos habituales (GGUF, safetensors) no cubren de forma nativa.

El modelo base es un decodificador de 36 capas con atencion GQA, cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8 y una longitud de contexto fijada en 1024 tokens en los binarios publicados. El repositorio ocupa 5,0 GB e incluye los binarios QNN para modo `burst` en Hexagon HTP v68, junto con un script de ejecucion (`run_qnn_llm.py`) basado en `onnxruntime-qnn`.

Su relevancia es practica: demuestra que un modelo de 4B puede ejecutarse en un SoC como el QCS6490 DragonWing con un consumo de memoria RSS de 379 MB y una temperatura de 51,2 °C, con 79 tokens/s de prefill y 4,25 tokens/s de generacion. Es una pieza util para quien necesite inferencia local en dispositivos Qualcomm sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 36 capas, GQA (Grouped Query Attention) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B: un decodificador transformer de 36 capas con atencion de consultas agrupadas (GQA), que reduce el coste de la KV cache frente a la atencion multi-cabeza completa. Xylolabs no ha reentrenado el modelo; el trabajo consiste en la conversion y cuantizacion para el backend QNN de Qualcomm, generando binarios de contexto especificos para Hexagon HTP v68 en modo `burst`.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan documentados en la informacion disponible de esta ficha. La innovacion tecnica destacable de esta distribucion es el propio pipeline de cuantizacion W4A16 con KV cache UINT8 y el empaquetado como contexto QNN, que permite ejecutar el modelo en la NPU Hexagon con un footprint de memoria muy reducido (379 MB de RSS en el benchmark publicado).

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base Qwen3-4B.
- Generacion de codigo y matematicas (capacidades del modelo base; no se detallan en la model card de esta cuantizacion).
- Ejecucion en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`, con modos de ejecucion `AR=1` y `AR=64`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Contexto limitado a 1024 tokens en los binarios publicados, lo que restringe tareas de contexto largo.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el modelo puede ejecutarse en la NPU Hexagon de un QCS6490 con 379 MB de RSS, lo que permite integrar un asistente de texto en equipos de borde sin conexion a la nube.
- Clasificacion y resumen de textos cortos en el dispositivo: con 1024 tokens de contexto, es adecuado para resumir notas, correos o transcripciones breves directamente en el terminal.
- Generacion de respuestas en aplicaciones de kiosco o punto de venta: la latencia de 4,25 tokens/s en generacion y 79 tokens/s en prefill permite respuestas interactivas para consultas cortas.
- Prototipado de pipelines de IA en borde: sirve como banco de pruebas para validar el rendimiento real de Qwen3-4B cuantizado en NPU antes de escalar a modelos mayores.
- Traduccion y asistencia multilingue EN/ZH/KO en entornos embebidos: los tres idiomas soportados cubren escenarios de atencion al cliente en mercados asiaticos.
- Evaluacion comparativa de backends QNN: el repositorio incluye benchmarks y scripts que permiten medir throughput y temperatura en hardware DragonWing para decidir despliegues.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 79,00 | 4,25 | 379 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 379 MB de RSS en el benchmark publicado para el binario de 1,89 GB con `AR=64`; el binario de 2,27 GB corresponde a `AR=1`.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- No cabe en GPU consumer convencional porque el formato de pesos es QNN, no safetensors ni GGUF; requeriria reconversion para otros backends.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79 tokens/s en prefill (pp128) y 4,25 tokens/s en generacion (tg32) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-QC | 4B | 1024 | QNN (ONNX Runtime QNN) | Apache-2.0 | Hugging Face, 68 descargas |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | depende de la cuantizacion | GGUF / safetensors | Apache-2.0 | Hugging Face |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF/AWQ/GPTQ es el backend: Qwen3-4B-QC solo se ejecuta en NPU Hexagon via QNN, mientras que las alternativas estan orientadas a GPU y CPU. No se dispone de comparativas de calidad (benchmarks de precision) entre esta cuantizacion y el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en los binarios publicados, muy por debajo de la ventana tipica de Qwen3-4B.
- Solo se ejecuta en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`; no es portable a otros backends sin reconversion.
- Idiomas soportados limitados a en, zh y ko; no se documenta espanol.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento y codigo; no hay datos publicados de esa degradacion.
- Riesgo de alucinacion inherente a modelos de 4B, no mitigado en esta distribucion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; el soporte y las actualizaciones dependen de Xylolabs.
- La licencia Apache-2.0 se hereda de Qwen/Qwen3-4B; conviene revisar el archivo NOTICE del repositorio antes de uso comercial.
- El benchmark publicado corresponde a un unico hardware (QCS6490 DragonWing); el rendimiento en otros SoC Qualcomm no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
