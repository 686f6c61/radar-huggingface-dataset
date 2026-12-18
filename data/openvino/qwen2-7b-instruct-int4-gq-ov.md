# OpenVINO/Qwen2-7B-Instruct-int4-gq-ov

## Resumen

OpenVINO/Qwen2-7B-Instruct-int4-gq-ov es la conversion a formato OpenVINO IR del modelo Qwen2-7B-Instruct de Alibaba Qwen, con los pesos comprimidos a INT4 mediante NNCF (Neural Network Compression Framework). El modelo original es un transformer denso de 7.000 millones de parametros, ajustado para instrucciones y orientado a generacion de texto conversacional y tareas de razonamiento, codigo y matematicas.

La relevancia de esta variante concreta reside en su optimizacion para inferencia en NPU de Intel: esta pensada para ejecutarse en Intel Core Ultra 200V e Intel Core Ultra Series 3, con OpenVINO 2026.5.1 como requisito base. La compresion INT4 simetrica con group_size 128 reduce el peso del repositorio a 4,5 GB, lo que permite desplegar un modelo de 7B en equipos cliente con aceleracion NPU en lugar de depender de GPU dedicada.

Al estar construido sobre Qwen2-7B-Instruct, hereda la licencia Apache 2.0 del modelo base y sus capacidades conversacionales, aunque la model card no detalla la longitud de contexto ni los idiomas soportados de esta conversion especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2-7B-Instruct) |
| Parametros totales | 7B (aproximadamente 7.000 millones, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de esta conversion |
| Tipos de cuantizacion | INT4 simetrica (INT4_SYM), ratio 1.0, group_size 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (repositorio de 4,5 GB) |

## Arquitectura y entrenamiento

Esta variante no introduce cambios arquitectonicos respecto a Qwen2-7B-Instruct: es un transformer denso de 7B convertido a OpenVINO IR. La unica transformacion relevante es la compresion de pesos con `nncf.compress_weights` en modo INT4_SYM, ratio 1.0 y group_size 128, que cuantiza todos los pesos a 4 bits con grupos de 128 elementos para limitar la perdida de precision.

La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; remite al modelo base Qwen/Qwen2-7B-Instruct para esa informacion. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El objetivo declarado de la conversion es la inferencia en NPU con OpenVINO GenAI, con OpenVINO 2026.5.1 como version minima y el driver de NPU de Intel 32.0.100.4023 en Windows como requisito base.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas de Qwen2-7B-Instruct.
- Razonamiento y resolucion de problemas de codigo y matematicas, segun las capacidades del modelo base (la model card de esta conversion no las detalla).
- Inferencia acelerada en NPU de Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI.
- Integracion con el pipeline `LLMPipeline` de `openvino_genai` para generacion de texto.
- Soporte de casos de uso de RAG y generacion de texto en contexto, segun los notebooks referenciados por el autor.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion de esta conversion (depende del modelo base).

## Casos de uso

- Asistentes locales en portatiles con Core Ultra: el modelo se ejecuta en la NPU del equipo con OpenVINO GenAI, permitiendo un asistente de texto sin GPU dedicada y con un repositorio de 4,5 GB.
- Generacion de texto en aplicaciones de escritorio Windows: integrable mediante `openvino_genai.LLMPipeline` con `device="NPU"`, adecuado para funciones de autocompletado, resumen o redaccion dentro de una aplicacion nativa.
- Sistemas RAG en cliente: los notebooks de OpenVINO referenciados incluyen ejemplos de generacion de texto con RAG, por lo que el modelo puede usarse como generador en pipelines de recuperacion ejecutados localmente.
- Procesamiento de documentos en entornos con requisitos de privacidad: al ejecutarse en hardware local sin depender de la nube, encaja en flujos donde los datos no deben salir del dispositivo.
- Chat conversacional de bajo consumo: la cuantizacion INT4 reduce el peso a 4,5 GB, lo que facilita desplegar un modelo de 7B en equipos cliente con memoria limitada.
- Evaluacion y prototipado de inferencia en NPU: util para desarrolladores que quieran medir el rendimiento de Qwen2-7B en NPU de Intel antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: repositorio de 4,5 GB en INT4; el modelo esta orientado a NPU, no a GPU.
- GPU recomendadas: no aplica para esta conversion; el objetivo declarado es la NPU.
- Plataformas NPU soportadas: Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Requisitos de software: OpenVINO 2026.5.1 (minimo) y, en Windows, Intel NPU Driver 32.0.100.4023 (minimo).
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline` con `device="NPU"`); no se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Qwen2-7B-Instruct-int4-gq-ov | 7B | no disponible | OpenVINO IR (INT4) | Apache 2.0 | NPU Intel |
| Qwen/Qwen2-7B-Instruct | 7B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | GPU/CPU generica |
| Otras conversiones OpenVINO de Qwen2-7B-Instruct | 7B | no disponible | OpenVINO IR | Apache 2.0 | CPU/GPU/NPU Intel |

La diferencia principal frente al modelo original es el formato y la cuantizacion: esta variante sacrifica precision de pesos (INT4) a cambio de un tamano de 4,5 GB y ejecucion en NPU. Frente a otras conversiones OpenVINO, se distingue por estar etiquetada especificamente para NPU de Core Ultra 200V y Series 3.

## Limitaciones y advertencias

- La cuantizacion INT4_SYM con group_size 128 puede degradar la calidad respecto al modelo en precision completa; la model card no cuantifica esa perdida.
- La model card remite a la del modelo base para limitaciones; no detalla sesgos, riesgo de alucinacion ni restricciones adicionales.
- No se especifican idiomas soportados ni longitud de contexto en esta conversion.
- El rendimiento puede variar segun la configuracion de runtime, plataforma y driver, segun advierte el propio autor.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver de NPU 32.0.100.4023 o superior; versiones anteriores pueden no funcionar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen2-7B-Instruct para confirmar condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen2-7B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct/blob/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
