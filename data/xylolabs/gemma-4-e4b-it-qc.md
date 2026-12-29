# Xylolabs/gemma-4-E4B-it-QC

## Resumen

Xylolabs/gemma-4-E4B-it-QC es una version cuantizada de google/gemma-4-E4B-it preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. El repositorio distribuye binarios de contexto QNN del decodificador de texto de 42 capas, cuantizados en W4A16 con PLE en INT8, con una ventana de contexto fijada en 1024 tokens.

El modelo resuelve el problema de ejecutar un LLM conversacional de la familia Gemma 4 en hardware Qualcomm Dragonwing (por ejemplo, QCS6490) sin GPU dedicada, reduciendo el peso del binario a 2,26-2,91 GB segun la variante AR y manteniendo un consumo de memoria RSS de 663 MB. Es relevante ahora porque la inferencia local en NPU de dispositivos embebidos es un nicho con pocas opciones listas para usar, y este paquete ofrece un runner Python y benchmarks reproducibles.

El repo tiene 9,4 GB en total, 106 descargas y licencia Apache-2.0 heredada del modelo base. Incluye scripts (`run_gemma4_qc.py`, `qnn_multipd.py`) y documentacion de benchmarks, pero no publica metricas de calidad (MMLU, HumanEval, etc.) del modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 42 capas (binarios de contexto QNN para Hexagon NPU); arquitectura exacta del modelo base: no disponible |
| Parametros totales | no disponible (la designacion E4B del modelo base sugiere 4B, sin confirmar en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete contiene los binarios de contexto QNN del decodificador de texto de 42 capas de google/gemma-4-E4B-it (commit `4ecc2ba63bca`). La cuantizacion aplicada es W4A16 para los pesos con PLE (per-layer embeddings) en INT8, pensada para las unidades tensor del Hexagon HTP v68. El contexto esta fijado en 1024 tokens, lo que limita el uso conversacional de ventanas largas.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion QNN. El modelo base es una variante instruct (`-it`) de Gemma 4.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Soporte multilingue segun la model card: ingles, coreano, chino y otros idiomas (multilingual).
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN (`onnxruntime-qnn`).
- Variantes de binario con `AR=1` (2,91 GB) y `AR=64` (2,26 GB), orientadas a distinto modo de decodificacion/autoregresion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo razonamiento o thinking: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o agentes: no disponibles en la informacion proporcionada.
- El runner `run_gemma4_qc.py` y `qnn_multipd.py` gestionan la carga de pesos y reportan archivos omitidos; la version del 29-12-2026 termina con error si la NPU rechaza un archivo de pesos.

## Casos de uso

- Prototipado de asistentes conversacionales en placas Qualcomm Dragonwing (QCS6490 y similares): con 2,26-2,91 GB de binario y 663 MB de RSS, el modelo cabe en dispositivos embebidos con memoria limitada.
- Demostraciones de inferencia en NPU para investigadores: los benchmarks publicados (68,40 tokens/s en pp128 y 3,29 tokens/s en tg32) permiten reproducir resultados en HTP v68.
- Integracion en aplicaciones de texto corto en entornos Windows on Snapdragon o Linux embebido: la ventana de 1024 tokens es suficiente para consultas y respuestas breves.
- Evaluacion comparativa de cuantizacion: el paquete permite medir el impacto de W4A16 + INT8 PLE frente al modelo base en el mismo hardware.
- Formacion y benchmarking de pipelines ONNX Runtime QNN: el repositorio sirve como referencia para construir ejecutores propios sobre Hexagon.
- Generacion de texto multilingue (en/ko/zh) en dispositivos perifericos: util en interfaces locales sin conexion a servidores.
- Documentado por el autor: ejecucion automatizada mediante agentes de codigo con el prompt de quickstart ("Run ... in ONNX Runtime QNN").

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,91 GB / 2,26 GB | 68,40 | 3,29 | 663 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` para el desglose completo de precision.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); otros chips no estan verificados en la informacion disponible.
- VRAM/GPU: no aplica; el despliegue es en NPU. Se requiere ONNX Runtime QNN y el stack Qualcomm correspondiente.
- Memoria: 663 MB de RSS medidos, con binarios de 2,26 GB (AR=64) o 2,91 GB (AR=1) en disco.
- No cabe en GPU consumer de forma directa porque los pesos estan en formato binario QNN, no GGUF ni safetensors.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`; ejecucion con `run_gemma4_qc.py`.
- Rendimiento estimado segun el autor: 68,40 tokens/s de prefilling (pp128) y 3,29 tokens/s de generacion (tg32) en QCS6490.
- Temperatura medida en la placa: 47,3 °C durante el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-QC | no disponible (familia E4B) | 1024 | Binario QNN | Hexagon NPU | Apache-2.0 |
| google/gemma-4-E4B-it | no disponible (familia E4B) | no disponible | no disponible | GPU/CPU | Apache-2.0 |
| Otros modelos cuantizados para NPU de 4B | no disponible | no disponible | no disponible | NPU | no disponible |

Alternativas especificas de la misma categoria (cuantizaciones QNN de modelos de ~4B para Hexagon) no estan disponibles en la informacion proporcionada. El modelo base google/gemma-4-E4B-it es la referencia directa; el paquete QC es una cuantizacion para NPU del mismo.

## Limitaciones y advertencias

- Contexto maximo de 1024 tokens: insuficiente para documentos largos, conversaciones prolongadas o razonamiento multi-paso extenso.
- Sin datos de calidad: no hay benchmarks publicados que cuantifiquen la perdida de precision frente al modelo base tras W4A16 + INT8 PLE.
- Dependencia de hardware propietario: requiere NPU Qualcomm Hexagon con QNN; no es portable a GPU o CPU convencionales sin reconversion.
- Versiones previas de `run_gemma4_qc.py` y `qnn_multipd.py` podian colgar la placa si la NPU rechazaba un archivo de pesos; actualizar al runner del 29-12-2026.
- El paquete no es oficial: proyecto comunitario de Xylolabs, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada de google/gemma-4-E4B-it; consultar `NOTICE` para atribuciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Cobertura de idiomas: la card declara en, ko, zh y multilingual, pero no se especifican niveles de calidad por idioma.
- Repositorio poco validado por la comunidad: 0 likes y 106 descargas en la fecha de actualizacion (28-12-2026).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
