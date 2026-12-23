# Xylolabs/Qwen3-8B-QC

## Resumen
Qwen3-8B-QC es una distribucion cuantizada del modelo Qwen3-8B de Qwen (Alibaba), preparada por Xylolabs para ejecutarse sobre las NPU Hexagon de Qualcomm mediante binarios de contexto QNN y el runtime onnxruntime-qnn. No es un modelo nuevo: mantiene la arquitectura del Qwen3-8B original (decoder de 36 capas con GQA), pero sus pesos se han convertido a un formato W4A16 con KV cache en UINT8 y una longitud de contexto reducida a 1024 tokens, optimizado para inferencia en hardware movil y edge con acelerador neuronal.

Su relevancia radica en que demuestra que un modelo de 8.000 millones de parametros puede ejecutarse en un SoC como el QCS6490 DragonWing con un consumo de memoria de unos 530 MB en RSS y temperaturas de 52 grados, algo impensable con los pesos en precision original. La ficha esta orientada a desarrolladores que quieran integrar LLMs en dispositivos Qualcomm sin depender de la nube, sacrificando contexto y velocidad de generacion a cambio de portabilidad.

La licencia es Apache-2.0, heredada de Qwen3-8B, y el repositorio ocupa 9,2 GB, aunque los binarios QNN efectivos para inferencia son de 4,27 GB (AR=1) o 3,66 GB (AR=64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con Grouped Query Attention (GQA), convertido a grafo ONNX/QNN |
| Parametros totales | 8.000 millones (heredados de Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN) para Hexagon NPU, con script de ejecucion en Python |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-8B, un transformer decoder de 36 capas con atencion GQA, entrenado por Qwen con datos multilingues (ingles, chino y coreano entre los idiomas declarados). Xylolabs no ha reentrenado el modelo: ha partido de la revision `b968826d9c46` de Qwen3-8B y ha aplicado cuantizacion W4A16 junto con una KV cache en UINT8 para generar binarios de contexto QNN compatibles con el Hexagon Tensor Processor (HTP v68 en el QCS6490).

La innovacion tecnica principal es la conversion a un grafo ejecutable por onnxruntime-qnn con dos variantes de atencion: AR=1 (autoregresivo token a token, binario de 4,27 GB) y AR=64 (procesamiento en bloques de 64 tokens, binario de 3,66 GB). No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento en el modelo base, ni la composicion exacta del dataset de entrenamiento original.

## Capacidades
- Generacion de texto en ingles, chino y coreano.
- Razonamiento y respuesta a preguntas generales heredados de Qwen3-8B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en la cuantizacion).
- Ejecucion local en NPU Hexagon sin dependencia de GPU ni de la nube.
- Modo de procesamiento por bloques (AR=64) para mejorar el throughput de prefill.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso
- Asistentes offline en dispositivos moviles: el modelo cabe en unos 530 MB de RSS en el QCS6490, lo que permite integrar un chatbot local en tablets, moviles o equipos industriales sin conexion a internet.
- Clasificacion y enrutado de texto en edge: con 1024 tokens de contexto se pueden procesar tickets, correos cortos o consultas de usuario para categorizarlas antes de enviarlas a un backend mayor.
- Generacion de respuestas en kioscos y terminales de atencion: el modelo puede responder preguntas frecuentes en ingles, chino o coreano directamente en el dispositivo, reduciendo latencia y coste de red.
- Prototipado de pipelines de IA en SoC Qualcomm: los binarios QNN y el script `run_qnn_llm.py` permiten validar rapidamente la viabilidad de un LLM en un QCS6490 antes de invertir en un modelo mayor.
- Investigacion en cuantizacion W4A16 sobre NPU: el repositorio sirve como referencia reproducible para estudiar el impacto de la cuantizacion de 4 bits y la KV cache UINT8 en calidad y velocidad.
- Evaluacion de latencia y termica en hardware DragonWing: los datos publicados (57,12 tokens/s en pp128, 2,54 tokens/s en tg32, 52 grados) permiten comparar configuraciones de despliegue en condiciones reales.
- Generacion de texto corto en aplicaciones de automocion o robotica embebida: con contexto de 1024 tokens encaja en tareas de resumen, extraccion de entidades o generacion de comandos.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst, ctx_len=1024) | W4A16 + UINT8 KV | 4,27 GB / 3,66 GB | 57,12 | 2,54 | 530 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de rendimiento y recursos en el hardware citado.

## Requisitos de hardware
- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta compatibilidad con otras generaciones HTP.
- Memoria: 530 MB de RSS en ejecucion segun la medicion publicada; los binarios en disco ocupan 4,27 GB (AR=1) o 3,66 GB (AR=64).
- No cabe en GPU consumer (RTX 4090, etc.) en el formato distribuido: los pesos son binarios QNN especificos de Hexagon, no safetensors ni GGUF.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers<1 + huggingface-hub; script `run_qnn_llm.py` incluido en el repositorio.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 57,12 tokens/s en prefill pp128 y 2,54 tokens/s en generacion tg32 con AR=64 y ctx_len=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-QC | 8.000 M | 1024 | QNN / onnxruntime-qnn | Apache-2.0 | Hugging Face (74 descargas) |
| Qwen/Qwen3-8B (original) | 8.000 M | no disponible en esta ficha | safetensors | Apache-2.0 | Hugging Face |
| Modelos GGUF de Qwen3-8B (p. ej. Q4_K_M) | 8.000 M | no disponible en esta ficha | GGUF / llama.cpp | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de otros modelos cuantizados para NPU Qualcomm en la informacion proporcionada. Frente al Qwen3-8B original, Qwen3-8B-QC reduce el contexto a 1024 tokens y restringe el runtime a Hexagon, pero permite ejecucion en hardware movil con huella de memoria muy baja.

## Limitaciones y advertencias
- Contexto muy reducido (1024 tokens): inutil para tareas que requieran documentos largos, conversaciones extensas o razonamiento multi-paso con mucho historial.
- Cuantizacion W4A16 y KV cache UINT8: previsible degradacion de calidad respecto al Qwen3-8B en precision completa; no se publican evaluaciones de calidad que la cuantifiquen.
- Solo tres idiomas declarados (en, zh, ko); no se garantiza un buen rendimiento en castellano.
- Dependencia total de hardware Qualcomm Hexagon HTP v68: no es portable a GPU, CPU ni a otras NPU sin reconversion.
- Velocidad de generacion baja (2,54 tokens/s en tg32): poco adecuada para aplicaciones interactivas que requieran respuestas largas en tiempo real.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion inherente a un modelo de 8B cuantizado; no se han publicado evaluaciones especificas.
- Proyecto comunitario independiente de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con solo 74 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
