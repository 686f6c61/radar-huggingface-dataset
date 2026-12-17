# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Xylolabs/Nanbeige4.3-3B-QCS6490 es una cuantizacion del modelo Nanbeige4.3-3B (desarrollado por Nanbeige) preparada por Xylolabs para ejecutarse en la NPU Hexagon de los SoC Qualcomm QCS6490 mediante ONNX Runtime con el proveedor de ejecucion QNN. El paquete contiene binarios de contexto QNN, no pesos en formato convencional, y esta disenado para despliegue en dispositivos edge con aceleracion NPU.

La cuantizacion emplea W4A16 (pesos de 4 bits, activaciones de 16 bits) con cabecera LM de 8 bits y cache KV de 8 bits, limitando la longitud de contexto a 1024 tokens. Una particularidad tecnica es que reutiliza un unico conjunto de pesos de 22 capas en ambos bucles del modelo (44 capas efectivas), lo que reduce el tamano en disco a 4,9 GB en el repositorio.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de 3B parametros en hardware movil/edge Qualcomm con un throughput medido de 58,38 tokens/s en prefill y 2,84 tokens/s en generacion, con un consumo de memoria RSS de 426 MB. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.3-3B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 3B (modelo base); pesos cuantizados W4A16 con LM head de 8 bits |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la compilacion QNN) |
| Tipos de cuantizacion | W4A16, KV cache UINT8, LM head W8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer de 3B parametros. La version QCS6490 es una cuantizacion post-entrenamiento para la NPU Hexagon (HTP v68) de Qualcomm, compilada como binarios de contexto QNN. El detalle tecnico mas destacable es la reutilizacion de un unico conjunto de pesos de 22 capas en ambos bucles del modelo, logrando 44 capas efectivas con la mitad de los pesos, lo que permite ajustar el modelo a la memoria disponible del SoC.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de atencion o decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Soporte multilingue limitado a ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia con contexto de hasta 1024 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos edge: el modelo puede gestionar conversaciones multi-turno en dispositivos con SoC QCS6490 (por ejemplo, camaras inteligentes, terminales industriales o IoT) gracias a su ejecucion en NPU con 1024 tokens de contexto y consumo RSS de 426 MB.
- Procesamiento de lenguaje en el dispositivo sin nube: al ejecutarse localmente en la NPU, permite tareas de generacion de texto sin enviar datos a servidores externos, util en escenarios con requisitos de privacidad.
- Traduccion y asistencia multilingue en ingles, chino y coreano en entornos embebidos donde no hay conectividad.
- Prototipado de aplicaciones de IA generativa en hardware Qualcomm: el script run_qnn_llm.py facilita la integracion en pipelines de prueba con onnxruntime-qnn.
- Sistemas de respuesta a preguntas de dominio acotado en dispositivos con recursos limitados, aprovechando el bajo consumo de memoria.
- Educacion y demostraciones de inferencia en NPU: el modelo sirve como referencia para desarrolladores que quieran portar LLMs a Hexagon HTP v68.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: RSS medido de 426 MB durante la inferencia en QCS6490; binarios de contexto de 2.097 MB (AR=1) y 1.598 MB (AR=64).
- GPU/NPU recomendada: NPU Qualcomm Hexagon HTP v68 integrada en el SoC QCS6490 DragonWing; no se soporta ejecucion en GPU convencional con este paquete.
- No cabe en GPU consumer estandar porque el formato es especifico de QNN/Hexagon; para GPU habria que usar el modelo base Nanbeige4.3-3B en otro formato.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (proveedor QNN); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,38 tokens/s en prefill (pp128) y 2,84 tokens/s en generacion (tg32) en QCS6490 con ctx_len=1024.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo base Nanbeige4.3-3B es el punto de partida, pero no se han facilitado metricas de calidad ni de otros modelos cuantizados para QCS6490.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-QCS6490 | 3B (W4A16) | 1024 | Apache-2.0 | Hugging Face, ONNX/QNN |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos edge para QCS6490 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo soporta ingles, chino y coreano; no hay soporte documentado de castellano.
- La cuantizacion W4A16 y la cache KV de 8 bits pueden degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad.
- El paquete esta atado a la NPU Hexagon HTP v68 del QCS6490; no es portable a otras plataformas sin recompilacion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion inherente a modelos de 3B; no se han publicado tasas de error.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE y las marcas registradas de Qualcomm.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
