# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es una compilación de binarios de contexto QNN para el NPU Hexagon de Qualcomm, generada por Xylolabs a partir del modelo base Nanbeige/Nanbeige4.3-3B. No se trata de un modelo nuevo, sino de una versión cuantizada y empaquetada para ejecutar inferencia de texto directamente sobre aceleradores Hexagon mediante onnxruntime-qnn, lo que permite desplegar un modelo de 3.000 millones de parámetros en hardware embebido sin GPU dedicada.

El paquete reutiliza un único conjunto de pesos de 22 capas en ambos bucles del transformer (44 capas efectivas) en formato W4A16, con cabeza LM de 8 bits y caché KV de 8 bits limitada a `ctx_len=1024`. El repositorio ocupa 4,9 GB e incluye scripts de ejecución (`run_qnn_llm.py`) y binarios precompilados con tamaños de 2.097 MB para `AR=1` y 1.598 MB para `AR=64`.

Su relevancia actual radica en que demuestra inferencia de un LLM de 3B en un SoC como el QCS6490 DragonWing con 426 MB de RSS y 58,3 °C, un perfil de consumo compatible con dispositivos de borde, robótica o automoción. Es un proyecto comunitario independiente, no afiliado a Qualcomm, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) compilado como binarios QNN para Hexagon; 22 capas reutilizadas en dos bucles (44 capas efectivas) |
| Parametros totales | 3B (según denominación del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM en 8 bits, caché KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN), empaquetado para onnxruntime-qnn; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 3.000 millones de parámetros. La versión QC no añade entrenamiento propio: Xylolabs toma los pesos del checkpoint `2840e39d4ab7` del modelo base y los cuantiza a W4A16 con cabeza LM de 8 bits y caché KV UINT8, compilándolos como binarios de contexto QNN para el NPU Hexagon (HTP v68 en el hardware de referencia).

La innovación técnica destacable es la reutilización de un único conjunto de pesos de 22 capas a lo largo de dos bucles, lo que da 44 capas efectivas y reduce el tamaño en memoria a 2.097 MB (`AR=1`) o 1.598 MB (`AR=64`). El paquete se ejecuta con `onnxruntime` y `onnxruntime-qnn`, y la model card no detalla datos de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y coreano.
- Inferencia en modo autorregresivo con dos variantes de binario (`AR=1` y `AR=64`) para ajustar memoria y rendimiento.
- Ejecución sobre NPU Hexagon de Qualcomm mediante onnxruntime-qnn, sin GPU.
- Contexto corto de 1024 tokens, adecuado para turnos breves y prompts acotados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; no disponibles en la información proporcionada.

## Casos de uso

- Asistentes embebidos en dispositivos de borde: el modelo cabe en 2.097 MB de binario y consume 426 MB de RSS, por lo que puede ejecutar respuestas conversacionales en un QCS6490 sin GPU ni conexión a la nube.
- Robótica y automatización industrial: con 1024 tokens de contexto puede interpretar comandos breves y generar respuestas de control en el propio SoC, reduciendo la latencia de red.
- Automoción y sistemas de infoentretenimiento: la ejecución en NPU Hexagon con 58,3 °C de temperatura permite integrar un asistente de voz o texto en cabina dentro de los límites térmicos del vehículo.
- Procesamiento de documentos cortos en el dispositivo: resúmenes y extracción de campos de formularios de menos de 1024 tokens, manteniendo los datos localmente por privacidad.
- Evaluación de LLM en hardware Qualcomm: el paquete sirve como referencia reproducible para medir `pp128` y `tg32` en HTP v68 y comparar configuraciones de cuantización.
- Prototipado de aplicaciones multilingües en inglés, chino y coreano en dispositivos IoT, aprovechando el soporte de los tres idiomas sin dependencias de servidor.
- Clasificación y etiquetado de texto en flujos de borde: pese al throughput moderado de 2,84 tokens/s en generación, el procesamiento de prompts de 128 tokens a 58,38 tokens/s permite tareas de extracción y clasificación acotadas.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio remite a BENCHMARKS.md para el desglose completo de precisión y rendimiento.

## Requisitos de hardware

- Hardware de referencia: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68; no se documenta soporte para otras plataformas.
- Memoria: 426 MB de RSS en ejecución y binarios de 2.097 MB (`AR=1`) o 1.598 MB (`AR=64`); no requiere VRAM de GPU.
- No cabe en GPU de consumo en este formato, ya que los pesos son binarios QNN específicos de Hexagon; para GPU habría que usar el modelo base en otro formato.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 58,38 tokens/s en prefill de 128 tokens (`pp128`) y 2,84 tokens/s en generación de 32 tokens (`tg32`), en modo `burst`.
- Temperatura observada: 58,3 °C en el QCS6490 de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QC | 3B (22 capas x 2 bucles) | 1024 | Binarios QNN para Hexagon | Apache-2.0 | Hugging Face (Xylolabs/Nanbeige4.3-3B-QC) |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | Pesos del modelo base (formato no especificado en la información) | Apache-2.0 | Hugging Face (modelo base) |
| Otras compilaciones QNN para Hexagon | no disponible | no disponible | ONNX/QNN | variable | no disponible en la información proporcionada |

La comparativa se limita al modelo base del que deriva este paquete; no se dispone de datos de otras alternativas cuantizadas para NPU Hexagon en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: `ctx_len=1024` restringe las tareas a prompts y conversaciones cortas; no sirve para documentos largos ni agentes multi-paso extensos.
- Rendimiento de generación bajo: 2,84 tokens/s en `tg32` implica respuestas lentas en modo autorregresivo; el uso práctico se orienta a prompts breves o tareas de prefill.
- Dependencia de hardware: los binarios QNN están compilados para Hexagon HTP v68 (QCS6490); no son portables a GPU, CPU genérica ni otros NPU sin recompilación.
- Idiomas limitados a inglés, chino y coreano; no se declara soporte de español.
- Riesgo de alucinación propio de un modelo de 3B cuantizado a 4 bits en pesos, agravado por la cuantización de la caché KV a 8 bits.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; conviene validar en producción.
- Licencia Apache-2.0 permite uso comercial con atribución, pero el proyecto es comunitario e independiente de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni razonamiento extendido; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
