# Xylolabs/Qwen3-4B-Thinking-2507-QC

## Resumen

Qwen3-4B-Thinking-2507-QC es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Qwen (Alibaba), empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su objetivo es ejecutar un decoder de razonamiento de 4B parametros directamente sobre aceleradores Hexagon HTP en lugar de GPU o CPU.

El modelo base es un decoder transformer de 36 capas con atencion GQA y modo "thinking", especializado en tareas de razonamiento, matematicas y generacion de codigo. Esta version concreta usa cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con KV cache en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el binario a 2,27 GB (AR=1) o 1,89 GB (AR=64).

Su relevancia practica es que demuestra inferencia de un modelo de razonamiento de 4B en hardware Snapdragon/Dragonwing de gama IoT y movil, con metricas medidas sobre un QCS6490 DragonWing: 80,45 tokens/s en prefill (pp128) y 4,08 tokens/s en generacion (tg32), con un RSS de 386 MB y 52,4 °C de temperatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 36 capas, modo thinking (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4B (modelo base; no se detalla recuento exacto en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el binario QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP) para Hexagon NPU; repo de 5,0 GB |
| Libreria | onnxruntime (onnxruntime-qnn) |
| Hardware objetivo | Qualcomm Hexagon HTP (probado en HTP v68 / QCS6490 DragonWing) |
| Modo de ejecucion | burst, AR=1 y AR=64 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer decoder con 36 capas y atencion de tipo Grouped Query Attention (GQA), entrenado por Qwen con un modo de razonamiento explicito que emite etiquetas think antes de la respuesta final. La ficha del modelo cuantizado no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan incluidos en la informacion disponible.

La innovacion de esta version es el pipeline de cuantizacion y empaquetado: pesos en W4A16, KV cache en UINT8 y compilacion a binarios de contexto QNN para el Hexagon Tensor Processor. El repo incluye un script `run_qnn_llm.py` que orquesta la descarga, la carga del binario y la generacion, y se distribuye con dos variantes de binario segun el factor de autoregresion (AR=1 y AR=64).

## Capacidades

- Generacion de texto en modo razonamiento con etiquetas think, orientado a problemas de varios pasos.
- Razonamiento matematico y aritmetico (la propia ficha usa como ejemplo "What is 23 * 17?").
- Generacion de codigo y resolucion de problemas tecnicos, heredado del modelo base Qwen3.
- Capacidades multilingues limitadas a ingles, chino y coreano segun los metadatos de la ficha.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN Execution Provider.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta version cuantizada.

## Casos de uso

- Asistentes embebidos en dispositivos Snapdragon/Dragonwing: el binario de 1,89-2,27 GB y un RSS de 386 MB permiten ejecutar un modelo de razonamiento en equipos IoT o moviles sin GPU dedicada, con la NPU Hexagon como acelerador.
- Razonamiento matematico en el borde: el modo thinking del modelo base y los 1024 tokens de contexto son suficientes para problemas aritmeticos y algebraicos de enunciado corto, utiles en aplicaciones educativas offline.
- Generacion de codigo asistida en entornos sin conectividad: el modelo puede sugerir fragmentos de codigo o explicar errores en dispositivos con NPU Qualcomm, aunque el contexto de 1024 tokens limita el tamano del prompt.
- Clasificacion y resumen de textos cortos en ingles, chino o coreano: con 1024 tokens de ventana se pueden procesar correos, tickets o mensajes de chat en un dispositivo local.
- Prototipado de pipelines QNN: el repo sirve como referencia para compilar y ejecutar modelos Qwen3 cuantizados en Hexagon HTP, con script de inferencia y benchmarks incluidos.
- Evaluacion de latencia en hardware IoT: las metricas publicadas (80,45 tokens/s en pp128, 4,08 tokens/s en tg32) permiten dimensionar aplicaciones de voz o texto en tiempo casi real sobre QCS6490.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en la NPU, los datos no salen del dispositivo, lo que encaja en escenarios de salud, industria o administracion con datos sensibles.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 80,45 | 4,08 | 386 MB / 52,4 °C |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 2,27 GB (AR=1) o 1,89 GB (AR=64); el RSS medido en inferencia es de 386 MB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es especifico de QNN/Hexagon.
- Cabe en hardware consumer movil/IoT con Snapdragon o Dragonwing; no esta pensado para GPU de escritorio.
- Opciones de despliegue: ONNX Runtime con el Execution Provider QNN (`onnxruntime-qnn`), mediante el script `run_qnn_llm.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80,45 tokens/s en prefill (pp128) y 4,08 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-QC | 4B (base) | 1024 | QNN / Hexagon NPU | Apache-2.0 | Hugging Face (repo de 5,0 GB) |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | no disponible en esta ficha (modelo base completo) | safetensors / GPU o CPU | Apache-2.0 | Hugging Face |
| Otras cuantizaciones W4A16 de Qwen3-4B | 4B | depende del runtime | GGUF, AWQ, GPTQ / GPU o CPU | Apache-2.0 | Hugging Face (no verificadas en esta busqueda) |

La diferencia clave frente al modelo base es el hardware objetivo: esta version solo funciona en NPU Hexagon via QNN, mientras que el modelo original se ejecuta en GPU/CPU con safetensors. Frente a cuantizaciones GGUF/AWQ/GPTQ, la ventaja es el despliegue en dispositivos Qualcomm; la desventaja, un contexto reducido a 1024 tokens y dependencia del ecosistema QNN.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o repositorios de codigo.
- Solo tres idiomas (en, zh, ko); no hay soporte documentado de castellano.
- Dependencia total de hardware Qualcomm Hexagon HTP; no se puede ejecutar en GPU NVIDIA/AMD ni en CPU convencional con este formato.
- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la precision del razonamiento frente al modelo base en FP16/BF16.
- Riesgo de alucinacion propio de un modelo de 4B en modo thinking, especialmente en matematicas y codigo con prompts largos.
- Proyecto comunitario independiente, no afiliado a Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repo por posibles atribuciones adicionales.
- No se documentan capacidades de tool calling, agentes ni vision en esta version; no asumirlas en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repo de Hugging Face)
- Licencia: LICENSE y NOTICE (incluidos en el repo de Hugging Face)
