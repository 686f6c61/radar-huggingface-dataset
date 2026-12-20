# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Xylolabs/Qwen3-1.7B-QCS6490 es una cuantización específica de Qwen/Qwen3-1.7B preparada por Xylolabs para su ejecución sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN (onnxruntime-qnn). Se distribuye como binarios de contexto QNN, no como pesos estándar en safetensors o GGUF, y está orientada a dispositivos con el SoC QCS6490 (DragonWing, Hexagon HTP v68).

El modelo mantiene la arquitectura del Qwen3-1.7B original: un decoder de 28 capas con atención GQA, cuantizado en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) y con caché KV en UINT8. La longitud de contexto configurada en los binarios es de 1024 tokens. El objetivo es habilitar inferencia de un LLM de 1.7B parámetros en hardware de borde con NPU, con un consumo de memoria muy reducido (RSS de 207 MB en las pruebas del autor).

Es relevante porque muestra el patrón actual de despliegue de LLMs en dispositivos embebidos: cuantización agresiva de pesos, caché KV comprimida y compilación a binarios específicos de acelerador. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (Grouped Query Attention) |
| Parametros totales | 1.7B (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV en UINT8 |
| Idiomas soportados | en, zh, ko, ja (según tags; la model card declara en, zh, ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer decoder de 28 capas con atención GQA. Xylolabs no entrena el modelo; parte del checkpoint Qwen/Qwen3-1.7B (commit 70d244cc86cc) y lo cuantiza y compila para el acelerador Hexagon HTP v68 del SoC QCS6490. La cuantización es W4A16, con caché KV en UINT8 y una ventana de contexto fijada en 1024 tokens en los binarios.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se detalla el método exacto de cuantización empleado por Xylolabs más allá de la nomenclatura W4A16 y el formato de binarios QNN. La innovación destacable es la propia compilación a binarios de contexto QNN con dos variantes de tamaño (1.09 GB para AR=1 y 781.5 MB para AR=64), lo que permite ajustar el equilibrio entre memoria y rendimiento en el dispositivo.

## Capacidades

- Generación de texto autoregresiva en inglés, chino, coreano y japonés.
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo base Qwen3-1.7B.
- Generación de código y matemáticas básicas (capacidades del modelo base; no se aportan benchmarks específicos en la documentación).
- Ejecución en NPU Hexagon mediante ONNX Runtime con backend QNN.
- Dos modos de compilación: AR=1 (autoregresivo token a token, binario de 1.09 GB) y AR=64 (procesamiento en bloques de 64 tokens, binario de 781.5 MB).
- No se documenta soporte de tool calling, function calling, modo agente, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el modelo está compilado para el Hexagon HTP v68 del QCS6490, por lo que se usa en equipos con ese SoC para generar texto localmente sin depender de la nube.
- Asistentes embebidos con presupuesto de memoria reducido: con un RSS de 207 MB medido en las pruebas del autor, cabe en dispositivos con RAM limitada donde un modelo de 1.7B en FP16 no sería viable.
- Procesamiento de prompts cortos en tiempo casi real: el rendimiento de prefill de 190.69 tokens/s en pp128 permite responder a consultas de hasta 128 tokens de entrada con latencia baja.
- Generación de texto en inglés y chino en aplicaciones de borde: los idiomas declarados (en, zh, ko, ja) cubren escenarios multilingües asiáticos en dispositivos empotrados.
- Prototipado de pipelines ONNX Runtime + QNN: el repositorio incluye run_qnn_llm.py y un run guide, lo que facilita integrar el modelo en aplicaciones existentes basadas en onnxruntime-qnn.
- Evaluación de cuantización W4A16 en hardware real: los benchmarks publicados (pp128, tg32, RSS, temperatura) sirven como referencia para comparar configuraciones de cuantización en el mismo SoC.
- Despliegue con ventana de contexto de 1024 tokens: adecuado para tareas de generación de texto corto o completado, no para conversaciones largas ni documentos extensos.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.09 GB / 781.5 MB | 190.69 | 6.73 | 207 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son de rendimiento y consumo en el hardware indicado.

## Requisitos de hardware

- VRAM/RAM: RSS de 207 MB medido en inferencia con el binario AR=64; el binario AR=1 ocupa 1.09 GB en disco y el AR=64 781.5 MB.
- GPU/NPU recomendada: NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 (DragonWing). No está pensado para GPU convencionales.
- Compatibilidad con GPU de consumo: no aplica; los binarios QNN son específicos del acelerador Hexagon y no se distribuyen pesos en formatos estándar para RTX 4090 u otras GPU.
- Opciones de despliegue: ONNX Runtime con backend onnxruntime-qnn (pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub); script run_qnn_llm.py incluido en el repositorio.
- Latencia y throughput: pp128 de 190.69 tokens/s y tg32 de 6.73 tokens/s en el QCS6490 con ctx_len=1024; temperatura de 50.4 °C en las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1.7B | 1024 | Binarios QNN (W4A16) | Apache-2.0 | Hugging Face (172 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la información | Safetensors (presumible) | Apache-2.0 | Hugging Face |
| Otros despliegues de Qwen3-1.7B en GGUF | 1.7B | No disponible en la información | GGUF | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada. La comparación relevante es con el modelo base Qwen3-1.7B: la versión de Xylolabs sacrifica contexto (1024 tokens) y portabilidad (solo NPU Hexagon) a cambio de un consumo de memoria muy bajo y ejecución acelerada en el QCS6490.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Los binarios QNN son específicos del SoC QCS6490 y del Hexagon HTP v68; no son portables a otras GPU, CPU o NPU sin recompilación.
- No se distribuyen pesos en safetensors ni GGUF, lo que impide usar el modelo con vLLM, llama.cpp, Ollama o TGI.
- La cuantización W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento y matemáticas; no se aportan benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinación inherente a un modelo de 1.7B, mayor que en modelos de mayor tamaño.
- Idiomas declarados de forma inconsistente: los tags incluyen en, zh, ko, ja, mientras que la model card declara en, zh, ko; el soporte real de japonés no está confirmado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
