# OpenVINO/Qwen3-30B-A3B-nf4-ov

## Resumen

OpenVINO/Qwen3-30B-A3B-nf4-ov es la conversion a formato OpenVINO IR del modelo Qwen3-30B-A3B de Qwen, con los pesos comprimidos en NF4 mediante NNCF (Neural Network Compression Framework). Se trata de un modelo de mezcla de expertos (MoE) con 30.500 millones de parametros totales y 3.300 millones de parametros activos por token, lo que permite una inferencia mucho mas ligera que un modelo denso de tamano equivalente.

El checkpoint original es la version base de Qwen3-30B-A3B (no la variante Base ni la Instruct-2507), que incluye modos de pensamiento y no pensamiento. Esta conversion esta optimizada especificamente para inferencia en NPU de Intel Core Ultra Series 3 con compresion de pesos NF4 canal a canal (group size -1), y requiere OpenVINO 2026.5.1 como version minima.

Su relevancia radica en que permite ejecutar un modelo MoE de 30B en hardware de PC con NPU integrada, algo impracticable con el checkpoint original en FP16/BF16. El repo ocupa 31,4 GB, coherente con pesos de 4 bits mas buffers y metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.500 millones (30.5B) |
| Parametros activos | 3.300 millones (3.3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo fuente y de la configuracion del pipeline NPU) |
| Tipos de cuantizacion | NF4 (NormalFloat 4-bit), simetrica, group size -1 (canal a canal), ratio 1.0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer de mezcla de expertos con 30.5B parametros totales y 3.3B activos por token. La conversion a OpenVINO IR se realizo con `optimum-cli export openvino` usando `--weight-format nf4 --sym --group-size -1 --ratio 1.0`, lo que aplica compresion NF4 canal a canal (no en grupos de pocos pesos) y simetrica. NF4 es un formato de 4 bits NormalFloat, no INT4; la opcion `--sym` no cambia el modo a INT4_SYM.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo fuente. El checkpoint original incluye modos de pensamiento y no pensamiento, y la model card muestra como desactivar el modo pensamiento mediante `extra_context={"enable_thinking": False}` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento ("thinking") y modo no pensamiento, seleccionables via plantilla de chat.
- Razonamiento multi-paso y agentes, heredados del modelo fuente Qwen3.
- Generacion de codigo y matematicas, segun las capacidades del checkpoint Qwen3-30B-A3B original.
- Soporte multilingue: no disponible en la informacion proporcionada; depende del modelo fuente.
- Ejecucion en NPU de Intel Core Ultra Series 3 con OpenVINO GenAI.
- No se documentan capacidades de vision, audio ni tool calling especificas en esta conversion.

## Casos de uso

- Asistentes conversacionales locales en PC con NPU Intel Core Ultra Series 3: el modelo se ejecuta con `ov_genai.LLMPipeline` sobre dispositivo `NPU`, aprovechando los 3.3B parametros activos para mantener latencia baja en hardware de consumo.
- Generacion de texto en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en local sin dependencia de la nube, es adecuado para procesar documentos sensibles en el propio equipo.
- Prototipado de pipelines RAG en local: los notebooks de OpenVINO incluyen ejemplos de RAG text generation; el modelo puede integrarse como generador en un sistema de recuperacion aumentada.
- Evaluacion de modelos MoE en entornos OpenVINO: util para investigadores que quieran medir el rendimiento de Qwen3-30B-A3B en NPU frente a CPU o GPU sin reexportar el modelo.
- Despliegue en entornos edge con OpenVINO: la conversion IR permite usar el mismo artefacto en CPU, GPU y NPU de Intel, facilitando portabilidad entre dispositivos.
- Chat multi-turno con control de modo pensamiento: la plantilla de chat permite activar o desactivar el razonamiento segun la tarea, util en aplicaciones donde se prioriza velocidad (no thinking) o precision (thinking).
- Inferencia de bajo consumo energetico en portatiles: el uso de NPU reduce el consumo frente a GPU dedicada, adecuado para sesiones largas de generacion en equipos portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 31,4 GB; la model card advierte de que hay que reservar memoria suficiente para los pesos completos y los buffers del runtime, y que el numero de parametros activos no describe el footprint total de memoria.
- Plataforma objetivo: NPU de Intel Core Ultra Series 3.
- Runtime: OpenVINO 2026.5.1 o superior (requisito base), con `openvino-tokenizers` y `openvino-genai` en la misma version.
- Sistema operativo y driver: en Microsoft Windows, Intel NPU Driver 32.0.100.4023 como requisito base.
- No se documenta soporte en GPU consumer (RTX 4090, etc.) para este artefacto concreto; el formato OpenVINO IR esta pensado para dispositivos Intel (CPU, GPU, NPU).
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`), con ejemplos en OpenVINO Notebooks. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-30B-A3B-nf4-ov | 30.5B totales / 3.3B activos | no disponible | Apache 2.0 | OpenVINO IR (NF4) | NPU Intel Core Ultra Series 3 |
| Qwen/Qwen3-30B-A3B (original) | 30.5B totales / 3.3B activos | no disponible en la informacion | Apache 2.0 | safetensors (BF16/FP16) | GPU/CPU genericos |
| Qwen/Qwen3-30B-A3B-Base | 30.5B totales / 3.3B activos | no disponible en la informacion | Apache 2.0 | safetensors | GPU/CPU genericos |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30.5B totales / 3.3B activos | no disponible en la informacion | Apache 2.0 | safetensors | GPU/CPU genericos |

La diferencia clave frente al checkpoint original es el formato y la plataforma: esta conversion esta pensada para NPU Intel con compresion NF4, mientras que los checkpoints de Qwen estan en safetensors sin cuantizar y requieren hardware con mayor capacidad de memoria. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card remite a la model card original de Qwen3-30B-A3B para las limitaciones del modelo fuente; no se detallan sesgos conocidos en esta conversion.
- Riesgo de alucinacion: no se documenta especificamente, pero es inherente a los modelos de lenguaje; se recomienda validacion en produccion.
- El limite de contexto en NPU depende de la configuracion del pipeline y no viene implicado por la longitud de contexto del modelo fuente.
- Requiere memoria de sistema suficiente para los pesos completos (31,4 GB de repo) y los buffers del runtime; el numero de parametros activos no refleja el consumo real de memoria.
- La compresion NF4 es canal a canal (group size -1), no en grupos pequenos; esto puede afectar la precision frente a cuantizaciones con group size positivo.
- Dependencia de versiones concretas: OpenVINO 2026.5.1 y, en Windows, Intel NPU Driver 32.0.100.4023; el comportamiento puede variar segun runtime, plataforma y driver.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- No se documenta soporte para GPU consumer ni para runtimes alternativos (llama.cpp, vLLM, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-30B-A3B-nf4-ov
- Modelo original Qwen3-30B-A3B: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Licencia Apache 2.0 del modelo fuente: https://huggingface.co/Qwen/Qwen3-30B-A3B/blob/main/LICENSE
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion y compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Instalacion de OpenVINO 2026.5.1: https://docs.openvino.ai/install
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
