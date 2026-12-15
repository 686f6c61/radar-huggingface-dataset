# Xylolabs/Qwen2.5-Coder-3B-Instruct-QC

## Resumen

Qwen2.5-Coder-3B-Instruct-QC es una version cuantizada y empaquetada para NPU de Qualcomm del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon, en lugar de como pesos safetensors o GGUF convencionales, lo que la convierte en una alternativa orientada a inferencia en dispositivo (edge) sobre hardware Qualcomm.

El modelo base es un decoder transformer de 36 capas con atencion GQA (Grouped Query Attention), orientado a generacion de codigo e instrucciones. Esta version aplica cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con cache KV en UINT8 y una longitud de contexto limitada a 1024 tokens, lo que reduce drasticamente la huella de memoria (binarios de 1,74 GB y 1,44 GB segun el modo de autoregresion).

Su relevancia radica en que permite ejecutar un modelo de codigo de 3B parametros sobre un SoC Qualcomm QCS6490 (Hexagon HTP v68) con un consumo de memoria RSS de 171 MB, algo inviable con el modelo original en precision completa. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con GQA (Grouped Query Attention) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | qwen-research (license: other, license_name: qwen-research) |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), libreria onnxruntime / onnxruntime-qnn |
| Tamano del repo | 3,8 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, probado en QCS6490 DragonWing) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen2.5-Coder-3B-Instruct: un transformer decoder de 36 capas con atencion GQA, disenado especificamente para tareas de generacion de codigo e instrucciones. El modelo original fue entrenado por Alibaba Qwen; esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Dichos datos corresponden al modelo base y no estan detallados en la informacion disponible.

La innovacion de esta version es el proceso de cuantizacion y empaquetado para NPU: los pesos se cuantizan a 4 bits (W4A16) y se compilan a binarios de contexto QNN ejecutables sobre el Hexagon Tensor Processor (HTP v68). La cache KV se almacena en UINT8, lo que reduce el consumo de memoria durante la generacion. El repositorio incluye un script `run_qnn_llm.py` para ejecutar la inferencia mediante `onnxruntime-qnn`, y se ofrecen dos variantes de binario segun el factor de autoregresion (AR=1 y AR=64), con tamanos de 1,74 GB y 1,44 GB respectivamente.

## Capacidades

- Generacion de texto y codigo en ingles, coreano, chino y otros idiomas (multilingual).
- Razonamiento y resolucion de problemas de programacion, heredados del modelo base Qwen2.5-Coder.
- Generacion de codigo en multiples lenguajes de programacion (capacidad del modelo base).
- Instrucciones conversacionales (variante Instruct).
- Inferencia en dispositivo sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistente de codigo en dispositivo edge: el modelo puede ejecutarse localmente sobre un SoC Qualcomm (por ejemplo, QCS6490) para autocompletar o explicar codigo sin conexion a la nube, gracias a su empaquetado QNN y su bajo consumo de memoria (171 MB RSS).
- Autocompletado en IDE embebido: con 1024 tokens de contexto y un throughput de generacion de 7,76 tokens/s en QCS6490, es adecuado para sugerencias cortas de codigo en entornos con recursos limitados.
- Generacion de fragmentos de codigo en herramientas de linea de comandos: el script `run_qnn_llm.py` permite integrar el modelo en scripts locales para generar snippets o responder preguntas tecnicas.
- Prototipado de aplicaciones de codigo en hardware Qualcomm: util para desarrolladores que quieran validar flujos de inferencia en NPU antes de escalar a modelos mayores.
- Procesamiento de prompts cortos en dispositivos IoT industriales: el modelo cabe en memoria reducida y puede responder consultas tecnicas o generar configuraciones en dispositivos con NPU Hexagon.
- Evaluacion de cuantizacion W4A16 en tareas de codigo: investigadores pueden comparar la calidad de la version cuantizada frente al modelo base en un entorno controlado.
- Soporte multilingue basico en dispositivo: al cubrir ingles, coreano y chino, puede usarse para generar o traducir fragmentos de codigo y documentacion tecnica en esos idiomas.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,74 GB / 1,44 GB | 279,48 | 7,76 | 171 MB / 53,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos son de rendimiento en hardware Qualcomm.

## Requisitos de hardware

- VRAM/RAM estimada: el binario ocupa 1,74 GB (AR=1) o 1,44 GB (AR=64); el RSS medido en inferencia es de 171 MB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68). Probado en QCS6490 DragonWing.
- No esta disenado para GPU consumer (RTX 4090, etc.) ni para GPU de datacenter (A100, H100), ya que el formato es QNN especifico de Qualcomm.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp128 de 279,48 tokens/s y tg32 de 7,76 tokens/s en QCS6490 con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-QC | 3B | 1024 | QNN (Hexagon NPU) | qwen-research | Qualcomm Hexagon (QCS6490) |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | 32K (modelo base) | safetensors | qwen-research | GPU/CPU generico |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32K | safetensors / GGUF | qwen-research | GPU/CPU generico |

La comparativa se limita al modelo base y a la variante de menor tamano de la misma familia, ya que no se dispone de datos de otros modelos cuantizados para NPU Qualcomm en la informacion proporcionada. La diferencia clave de esta version es el formato QNN y la restriccion de contexto a 1024 tokens, frente a los 32K del modelo base.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, frente a los 32K del modelo base, lo que limita tareas que requieran contexto largo.
- Cuantizacion W4A16: puede degradar la calidad de generacion respecto al modelo base en precision completa; no se han publicado benchmarks de calidad que lo cuantifiquen.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos de la licencia Qwen Research antes de desplegar en produccion.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU o CPU genericas sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- Riesgo de alucinacion inherente a modelos de 3B parametros, especialmente en tareas de codigo complejas.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en flujos agenticos.
- Idiomas soportados limitados a en, ko, zh y multilingual; el espanol no figura explicitamente en la lista.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio de assets y herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
