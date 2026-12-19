# Xylolabs/Qwen2-7B-Instruct-QC

## Resumen
Xylolabs/Qwen2-7B-Instruct-QC es una version cuantizada del modelo Qwen2-7B-Instruct de Alibaba, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliacion con Qualcomm.

El modelo resuelve un problema muy concreto: desplegar un LLM de 7.000 millones de parametros en hardware Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68) con un consumo de memoria moderado (RSS de 401 MB) y una ventana de contexto limitada a 1024 tokens. Frente al modelo base en precision completa, esta version aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, lo que reduce el tamano del binario a 3,93 GB (o 3,41 GB en modo AR=64).

Su relevancia actual radica en que demuestra la viabilidad de ejecutar modelos de 7B en NPUs de borde con un throughput de generacion de 2,81 tokens/s y un prefill de 73,41 tokens/s, abriendo la puerta a inferencia local en dispositivos moviles, IoT industrial y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (28 capas) |
| Parametros totales | 7.000 millones (modelo base Qwen2-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen2-7B-Instruct: un decoder transformer de 28 capas con Grouped Query Attention (GQA), entrenado por Alibaba sobre un corpus multilingue con enfasis en ingles, chino y coreano, seguido de alineamiento mediante instrucciones (SFT y preferencia). Xylolabs no ha realizado entrenamiento adicional; su aportacion es exclusivamente la conversion y cuantizacion para el backend QNN de ONNX Runtime.

La innovacion tecnica clave es el pipeline de cuantizacion orientado a Hexagon HTP: pesos en 4 bits con activaciones en 16 bits (W4A16) y cache KV en UINT8, empaquetados como binarios de contexto QNN que aprovechan el modo "burst" del HTP v68. Esta combinacion permite reducir el footprint a 3,41-3,93 GB manteniendo una fidelidad razonable respecto al modelo base, a costa de recortar la ventana de contexto a 1024 tokens.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento e instrucciones conversacionales heredadas de Qwen2-7B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- Ejecucion en NPU Hexagon mediante ONNX Runtime con el execution provider QNN.
- Dos modos de inferencia documentados: AR=1 (autoregresivo token a token) y AR=64 (procesamiento en bloques de 64 tokens).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni vision en esta version cuantizada.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso
- Inferencia local en dispositivos con SoC Qualcomm (QCS6490 DragonWing): el modelo se ejecuta sobre la NPU Hexagon con 401 MB de RSS, adecuado para asistentes embebidos en equipos industriales o de borde donde no hay GPU disponible.
- Chatbot de bolsillo en hardware movil: con 3,41-3,93 GB de binario y contexto de 1024 tokens, permite conversaciones cortas en ingles, chino o coreano sin conexion a la nube.
- Clasificacion y extraccion de informacion en edge: tareas de resumen o extraccion de campos sobre textos de hasta 1024 tokens en entornos con conectividad limitada.
- Prototipado de pipelines QNN: sirve como referencia para desarrolladores que quieran convertir otros modelos Qwen2 a binarios QNN y medir rendimiento en HTP v68.
- Automatizacion de linea de produccion: generacion de respuestas o instrucciones en pantallas HMI con latencia controlada (2,81 tokens/s en generacion).
- Investigacion en cuantizacion de bajo bit-width: el paquete incluye BENCHMARKS.md con desglose de precision, util para estudiar el impacto de W4A16 + UINT8 KV en modelos de 7B.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,93 GB / 3,41 GB | 73,41 | 2,81 | 401 MB / 49,6 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon. El binario ocupa 3,93 GB (AR=1) o 3,41 GB (AR=64) y el RSS medido es de 401 MB.
- GPU recomendadas: no aplica; el backend es QNN para Hexagon. No se documenta ejecucion en GPU NVIDIA/AMD.
- Compatibilidad consumer: no cabe en GPU de consumo por diseno; esta pensado para SoCs Qualcomm con Hexagon HTP v68 (verificado en QCS6490 DragonWing).
- Opciones de despliegue: ONNX Runtime con execution provider QNN (`onnxruntime-qnn`), script `run_qnn_llm.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 73,41 tokens/s (pp128) y generacion de 2,81 tokens/s (tg32) en QCS6490 con ctx_len=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2-7B-Instruct-QC | 7B | 1024 | QNN / Hexagon NPU | Apache-2.0 | Hugging Face |
| Qwen/Qwen2-7B-Instruct | 7B | 32.768 (modelo base) | GPU/CPU (transformers, vLLM) | Apache-2.0 | Hugging Face |
| Qwen2-7B-Instruct en GGUF (comunidad) | 7B | 32.768 | llama.cpp / CPU | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es el contexto reducido (1024 frente a 32.768 tokens) y el backend especifico para NPU Qualcomm, a cambio de un despliegue en hardware de borde con bajo consumo de memoria.

## Limitaciones y advertencias
- Ventana de contexto muy limitada (1024 tokens) frente a los 32.768 del modelo base; no apta para tareas de contexto largo.
- Solo soporta ingles, chino y coreano; no se documenta castellano.
- No se documenta soporte de tool calling, agentes ni vision en esta version.
- La cuantizacion W4A16 + UINT8 KV puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad (MMLU, HumanEval, etc.) en la informacion disponible.
- El throughput de generacion (2,81 tokens/s) es bajo para aplicaciones interactivas en tiempo real.
- Requiere hardware Qualcomm con Hexagon HTP v68; no es portable a GPU o CPU sin reconversion.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar NOTICE para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2-7B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Repositorio de referencia del pipeline: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio de Hugging Face)
