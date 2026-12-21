# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Nanbeige4.3-3B-QCS6490 es una distribucion cuantizada y compilada del modelo Nanbeige/Nanbeige4.3-3B, publicada por Xylolabs, orientada a ejecucion en la NPU Hexagon de los SoC Qualcomm QCS6490 (DragonWing). No es un modelo nuevo: es un port a formato ONNX Runtime con el proveedor QNN (Qualcomm Neural Network) que empaqueta los pesos como context binaries listos para ejecutarse sobre el acelerador HTP v68 del chip.

La relevancia de esta ficha radica en que demuestra que un modelo de 3.000 millones de parametros puede ejecutarse en inferencia local sobre hardware embebido de clase movil/edge, con un consumo de memoria RSS de 426 MB y una temperatura de 58,3 °C. La cuantizacion es W4A16 (pesos de 4 bits, activaciones de 16 bits), con cabeza LM en 8 bits y cache KV en UINT8, y una longitud de contexto fijada en 1024 tokens.

El modelo base Nanbeige4.3-3B esta disenado para generacion de texto y conversacion en ingles, chino y coreano, con licencia Apache-2.0. Esta distribucion hereda esa licencia y anade el codigo de ejecucion (`run_qnn_llm.py`) para desplegar el modelo sobre onnxruntime-qnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B); distribucion compilada para Hexagon NPU con reutilizacion de pesos entre dos bucles (44 capas efectivas) |
| Parametros totales | 3B (modelo base); pesos cuantizados a 4 bits en la distribucion QNN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head 8 bits, KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (repo de 4,9 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder-only de 3.000 millones de parametros. La distribucion de Xylolabs no reentrena el modelo: toma los pesos del checkpoint `2840e39d4ab7` y los compila a context binaries de QNN para el Hexagon HTP v68. Una innovacion tecnica destacable de este port es que reutiliza un unico conjunto de pesos de 22 capas a traves de dos bucles, logrando 44 capas efectivas sin duplicar el almacenamiento, lo que reduce el tamano en disco y en memoria.

La cuantizacion aplicada es W4A16 con cabeza LM en 8 bits y cache KV en UINT8, con un contexto fijado en 1024 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta distribucion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y coreano.
- Razonamiento basico y respuesta a preguntas (el ejemplo de la model card es un calculo aritmetico: "What is 23 * 17?").
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, con modo `burst`.
- Soporte de decodificacion autoregresiva con dos configuraciones de `AR` (AR=1 y AR=64) segun el benchmark publicado.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos edge: el modelo cabe en 426 MB de RSS y se ejecuta en la NPU de un QCS6490, lo que permite integrar un chatbot local en equipos industriales, IoT o dispositivos moviles sin depender de la nube.
- Clasificacion y resumen de texto en el borde: con 1024 tokens de contexto y generacion a 2,84 tokens/s, es adecuado para tareas de resumen corto o extraccion de informacion en escenarios donde la latencia de red no es aceptable.
- Prototipado de aplicaciones de voz/texto en hardware Qualcomm: el repo incluye `run_qnn_llm.py` y un Model Zoo run guide, lo que facilita validar pipelines de generacion de texto sobre DragonWing antes de portar a produccion.
- Investigacion en cuantizacion W4A16 sobre NPU: los benchmarks publicados (pp128 y tg32) sirven como referencia reproducible para comparar estrategias de compresion en HTP v68.
- Demos offline en dispositivos sin conectividad: al ser un paquete autocontenido de 4,9 GB con pesos y script de ejecucion, se puede desplegar en entornos aislados.
- Evaluacion de modelos multilingues en edge: soporta en, zh y ko, util para validar calidad de generacion en esos idiomas sobre hardware restringido.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (DragonWing).
- Memoria: RSS de 426 MB en ejecucion; el binario ocupa 2.097 MB (AR=1) o 1.598 MB (AR=64).
- No cabe en GPU consumer convencional: esta distribucion esta compilada para QNN/Hexagon, no para CUDA ni ROCm.
- Opciones de despliegue: onnxruntime-qnn con el script `run_qnn_llm.py` incluido en el repo; requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`.
- Rendimiento: 58,38 tokens/s en prefill (pp128) y 2,84 tokens/s en generacion (tg32) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-QCS6490 (esta ficha) | 3B (W4A16) | 1024 | Apache-2.0 | ONNX/QNN para Hexagon |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | Apache-2.0 | Pesos originales en HF |
| Otros ports QNN de 3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Rendimiento de generacion bajo: 2,84 tokens/s en tg32, lo que limita su uso a aplicaciones interactivas de baja exigencia.
- Solo ejecutable en hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin recompilar.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no asumir su disponibilidad.
- Riesgo de alucinacion inherente a un modelo de 3B; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a en, zh y ko; no hay soporte declarado de castellano.
- La model card indica que es un proyecto comunitario independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue depende de las condiciones de uso de onnxruntime-qnn y del SDK de Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
