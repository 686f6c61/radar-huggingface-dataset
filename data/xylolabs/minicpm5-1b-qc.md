# Xylolabs/MiniCPM5-1B-QC

## Resumen

MiniCPM5-1B-QC es una version cuantizada del modelo de lenguaje openbmb/MiniCPM5-1B, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs y esta pensado para ejecutar inferencia de un transformer de 1.000 millones de parametros directamente sobre el acelerador Hexagon HTP de plataformas Snapdragon, sin depender de la GPU ni de la CPU.

La cuantizacion emplea pesos W4A16 (pesos de 4 bits, activaciones de 16 bits), con una cabeza LM (LM head) en 8 bits y una cache KV tambien en 8 bits, con una longitud de contexto configurada de 1024 tokens. El paquete se distribuye en formato ONNX/ONNXRuntime con el ejecutor onnxruntime-qnn, y ocupa 1,3 GB en el repositorio de Hugging Face.

Su relevancia actual radica en que permite desplegar un LLM de calidad razonable en dispositivos edge con NPU dedicada (por ejemplo, placas QCS6490 DragonWing), con un consumo de memoria RSS de unos 176 MB y una temperatura de 59,8 °C en las pruebas publicadas, lo que lo hace apto para escenarios de inferencia local con presupuesto termico y de memoria muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base: openbmb/MiniCPM5-1B) |
| Parametros totales | 1.000 millones (heredados del modelo base; no se detalla desglose en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en pesos, LM head en 8 bits, cache KV en UINT8 (8 bits) |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/ONNXRuntime-QNN); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento; se limita a indicar que se trata de una cuantizacion del checkpoint openbmb/MiniCPM5-1B (revision `ac83f813ba7d`). Por tanto, no hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica relevante de este paquete no esta en la arquitectura del modelo, sino en el pipeline de cuantizacion y empaquetado para NPU: pesos W4A16 con LM head y cache KV en 8 bits, compilados como binarios de contexto QNN para el Hexagon HTP v68, con soporte de ejecucion en modo `burst` y dos variantes de binario segun el factor de auto-regresion (`AR=1` y `AR=64`). El proyecto se apoya en el repositorio tensix-bfp-gptq de Xylolabs para el proceso de cuantizacion.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Inferencia local en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecucion con cache KV en 8 bits para reducir huella de memoria.
- Soporte de dos modos de auto-regresion (AR=1 y AR=64) que permiten intercambiar tamano de binario y rendimiento.
- No se documentan en la model card capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes de voz o texto en dispositivos Snapdragon: el modelo se ejecuta en la NPU Hexagon con 176 MB de RSS, lo que permite integrarlo en moviles, wearables o placas embebidas QCS6490 sin consumir la GPU ni calentar en exceso el SoC.
- Traduccion y generacion multilingue en edge: al soportar en, zh y ko, es adecuado para interfaces de usuario locales en dispositivos destinados a mercados asiaticos sin conexion a la nube.
- Clasificacion y resumen de texto corto en el dispositivo: con 1024 tokens de contexto, encaja en tareas de resumen de notificaciones, correos o mensajes de chat que no requieren ventanas largas.
- Prototipado de aplicaciones de IA on-device: el script `run_qnn_llm.py` y el formato ONNX-QNN facilitan pruebas rapidas en placas de desarrollo DragonWing antes de portar a produccion.
- Sistemas de automatizacion industrial o IoT con NPU: la baja temperatura medida (59,8 °C) y el bajo consumo de memoria permiten desplegar generacion de texto en entornos con restricciones termicas.
- Evaluacion comparativa de cuantizacion W4A16 en NPU: util como referencia para medir el impacto de la cuantizacion de 4 bits frente al modelo base en tareas de generacion de texto corto.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no se especifica VRAM al tratarse de NPU; la model card reporta un RSS de 176 MB en QCS6490.
- Tamano de binarios: 549,6 MB con AR=1 y 350,4 MB con AR=64.
- GPU: no aplica; el paquete esta orientado a NPU Hexagon de Qualcomm.
- NPU recomendada: Hexagon HTP v68 (plataforma QCS6490 DragonWing, entre otras compatibles con QNN).
- No cabe en GPU consumer en el sentido habitual porque el formato de pesos es QNN, no safetensors ni GGUF.
- Opciones de despliegue: onnxruntime con el ejecutor onnxruntime-qnn; el script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput medidos: 611,27 tokens/s en prefill (pp128) y 22,04 tokens/s en generacion (tg32) sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QC | 1B | 1024 | QNN (ONNX) | Apache-2.0 | NPU Hexagon |
| openbmb/MiniCPM5-1B | 1B | no disponible en esta ficha | safetensors (modelo base) | Apache-2.0 | GPU/CPU |
| Otros LLM de ~1B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 y la cache KV en 8 bits pueden degradar la calidad de generacion frente al modelo base en tareas de razonamiento o codigo; no se han publicado metricas de calidad que lo cuantifiquen.
- La longitud de contexto esta fijada en 1024 tokens en los binarios QNN, lo que limita tareas que requieran ventanas mas largas.
- Solo se declaran los idiomas en, zh y ko; no hay soporte documentado para castellano.
- El modelo esta atado a hardware Qualcomm Hexagon; no es portable a GPU consumer ni a CPU sin recompilar o reconvertir.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que dependan de esas funciones.
- Riesgo de alucinacion propio de modelos de 1B parametros; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por si incluye atribuciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- Licencia: LICENSE (dentro del repositorio de Hugging Face)
- Aviso legal: NOTICE (dentro del repositorio de Hugging Face)
