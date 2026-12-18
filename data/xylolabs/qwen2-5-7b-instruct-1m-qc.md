# Xylolabs/Qwen2.5-7B-Instruct-1M-QC

## Resumen

Qwen2.5-7B-Instruct-1M-QC es una cuantizacion en formato QNN context binary del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs para su ejecucion en NPU Qualcomm Hexagon. El modelo base es un decoder transformer de 28 capas con atencion GQA y ventana de contexto de 1M tokens; esta variante cuantizada lo adapta a W4A16 con KV cache en UINT8 y una longitud de contexto operativa de 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B parametros en hardware edge de Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) mediante ONNX Runtime con el proveedor de ejecucion QNN, sin necesidad de GPU dedicada. El repositorio ocupa 8,6 GB e incluye binarios QNN y un script de inferencia (`run_qnn_llm.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (heredada de Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7B (modelo base); no se detalla el tamano efectivo tras cuantizacion |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en esta compilacion QNN (`ctx_len=1024`); el modelo base soporta hasta 1M |
| Tipos de cuantizacion | W4A16 para pesos, KV cache en UINT8; binarios QNN context binary |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binary (ONNX Runtime QNN EP); repositorio de 8,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct-1M: un transformer decoder denso de 28 capas con atencion grouped-query (GQA), disenado para contexto largo de hasta 1 millon de tokens. Esta publicacion no reentrena el modelo, sino que lo cuantiza y compila para el backend QNN de Qualcomm Hexagon, con pesos en W4A16 y KV cache en UINT8, y lo empaqueta como context binaries con soporte de 3-PD Multi-PD.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de la propia cuantizacion y compilacion para NPU.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct-1M.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con el execution provider QNN.
- Inferencia con contexto limitado a 1024 tokens en esta compilacion concreta.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada para esta variante cuantizada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo se ejecuta en hardware como QCS6490 DragonWing con Hexagon HTP v68, lo que permite desplegar un LLM de 7B en equipos embebidos sin GPU dedicada.
- Asistentes locales en dispositivos industriales o IoT: con 1024 tokens de contexto y un consumo de memoria de aproximadamente 406 MB en RSS, es adecuado para tareas de respuesta corta y clasificacion en entornos con recursos limitados.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar el flujo `onnxruntime-qnn` antes de escalar a modelos mayores o contextos mas largos.
- Generacion de texto multilingue en ingles, chino y coreano en dispositivos sin conectividad a la nube.
- Evaluacion de cuantizacion W4A16 + KV UINT8: util para medir el impacto de la cuantizacion en calidad y latencia sobre hardware Qualcomm.
- Despliegue en entornos de bajo consumo termico: el benchmark reporta 51,2 °C en QCS6490, lo que lo hace apto para dispositivos con restricciones termicas.
- Integracion en aplicaciones moviles o de borde que requieran un LLM local con licencia permisiva Apache-2.0.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,00 GB / 3,48 GB | 74,22 | 2,72 | 406 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el benchmark reporta 406 MB de RSS en ejecucion y binarios de 4,00 GB (AR=1) o 3,48 GB (AR=64); el repositorio completo ocupa 8,6 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; esta variante no esta pensada para GPU NVIDIA/AMD.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`; el repositorio incluye `run_qnn_llm.py` para inferencia.
- Latencia y throughput: 74,22 tokens/s en prefill (pp128) y 2,72 tokens/s en generacion (tg32) sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M-QC (esta ficha) | 7B | 1024 tokens (compilacion QNN) | QNN context binary | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M tokens | safetensors | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-7B | 7B | segun configuracion | GGUF | Apache-2.0 | Hugging Face / llama.cpp |

No se dispone de datos comparativos de rendimiento con otras variantes cuantizadas en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto en esta compilacion QNN esta limitada a 1024 tokens, muy por debajo del 1M del modelo base.
- Solo soporta ingles, chino y coreano; no hay soporte declarado para castellano.
- El modelo esta restringido a hardware Qualcomm Hexagon con soporte QNN; no es ejecutable en GPU convencionales sin reconversion.
- Riesgo de alucinacion inherente a modelos de 7B y acentuado por la cuantizacion W4A16; no se han publicado evaluaciones de calidad tras cuantizar.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Licencia Apache-2.0 permisiva para uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en el repositorio de Hugging Face del modelo.
