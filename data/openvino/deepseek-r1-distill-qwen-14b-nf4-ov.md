# OpenVINO/DeepSeek-R1-Distill-Qwen-14B-nf4-ov

## Resumen

DeepSeek-R1-Distill-Qwen-14B-nf4-ov es la conversion al formato OpenVINO IR del modelo DeepSeek-R1-Distill-Qwen-14B, un transformer de 14.000 millones de parametros destilado por DeepSeek a partir de su modelo de razonamiento R1 y publicado originalmente sobre la base Qwen2. El paquete lo distribuye el equipo OpenVINO de Intel con los pesos comprimidos a NF4 mediante NNCF, con el objetivo de ejecutar el modelo en las unidades NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3.

La relevancia de esta variante es de despliegue: permite llevar un modelo de razonamiento de 14B a portatiles y mini-PC con NPU Intel sin depender de GPU dedicada, reduciendo el peso del repositorio a 8,2 GB. No es un modelo nuevo ni un reentrenamiento, sino una representacion optimizada del checkpoint original, por lo que sus capacidades de generacion, razonamiento y codigo son las del modelo base.

La ficha se centra en los datos disponibles en la informacion proporcionada; los detalles de arquitectura, entrenamiento y benchmarks del modelo original no se incluyen en la model card de esta conversion y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada del modelo base DeepSeek-R1-Distill-Qwen-14B) |
| Parametros totales | 14B (modelo base); pesos comprimidos a NF4 en este repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 con `ratio=1.0` y `group_size=-1` (compresion canal a canal mediante `nncf.compress_weights`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (comprimido con NNCF); tamano del repo 8,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-14B, un transformer denso de 14.000 millones de parametros construido sobre la arquitectura Qwen2. DeepSeek lo obtuvo por destilacion a partir de su modelo de razonamiento R1, lo que le confiere el comportamiento caracteristico de los modelos de razonamiento: cadenas de pensamiento extensas antes de la respuesta final, mediante etiquetas think en la plantilla de conversacion.

Esta variante concreta no modifica la arquitectura: aplica una conversion a OpenVINO IR y una compresion de pesos en formato NF4 con `nncf.compress_weights` (modo NF4, ratio 1.0, group_size -1). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional y de un solo turno mediante el pipeline text-generation.
- Razonamiento multi-paso con cadenas de pensamiento extensas, herencia del proceso de destilacion de DeepSeek-R1.
- Resolucion de problemas matematicos y tareas de codigo, capacidades tipicas del modelo base.
- Ejecucion en NPU Intel mediante OpenVINO GenAI (`ov_genai.LLMPipeline` con dispositivo `NPU`).
- Inferencia con compresion de pesos NF4 canal a canal, orientada a reducir huella de memoria.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y modo agente: no documentados en esta model card.

## Casos de uso

- Asistentes de razonamiento en portatiles con NPU Intel: ejecutar el modelo en un Core Ultra 200V o Series 3 usando `ov_genai.LLMPipeline(model_path, "NPU")` para tareas de analisis y resolucion de problemas sin GPU dedicada.
- Generacion de codigo en estaciones de trabajo locales: el modelo base esta orientado a tareas de programacion; la variante NF4 permite integrarlo en editores o scripts de desarrollo en equipos con NPU.
- Tutoria matematica y resolucion paso a paso: aprovechar las cadenas de razonamiento del modelo para explicar procedimientos en aplicaciones educativas locales.
- Sistemas RAG en el borde: la documentacion de OpenVINO incluye ejemplos de RAG text generation; el modelo puede servir como generador en pipelines de recuperacion ejecutados en local.
- Prototipado de agentes conversacionales en Windows: con el driver Intel NPU 32.0.100.4023 y OpenVINO 2026.5.1, desplegar chatbots de un solo turno o conversacionales en aplicaciones de escritorio.
- Evaluacion de cuantizacion NF4 en NPU: usar este repositorio como referencia para medir el impacto de la compresion NF4 frente al checkpoint original en tareas de razonamiento.
- Despliegue en entornos con restricciones de memoria: el repositorio ocupa 8,2 GB, lo que facilita su distribucion en equipos con RAM limitada frente a los pesos en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 8,2 GB en disco con pesos NF4; se requiere memoria suficiente para cargar el modelo comprimido y las activaciones, aunque la cifra exacta de RAM no esta disponible.
- GPU recomendadas: no aplica de forma principal; el modelo esta optimizado para NPU Intel.
- Plataformas NPU soportadas: Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Cabe en hardware consumer: si, en equipos con NPU Intel Core Ultra 200V o Series 3; no se documenta soporte para GPU consumer en esta model card.
- Runtime: OpenVINO 2026.5.1 como requisito base; en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`), con ejemplos en OpenVINO Notebooks; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/DeepSeek-R1-Distill-Qwen-14B-nf4-ov | 14B (NF4) | No disponible | OpenVINO IR | MIT | NPU Intel Core Ultra |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14B | No disponible | Safetensors (modelo original) | MIT | GPU/CPU genericos |
| Otras conversiones OpenVINO del mismo base | No disponible | No disponible | OpenVINO IR | MIT | CPU/GPU/NPU Intel |

La comparativa se limita al modelo original y a la propia variante, ya que la informacion proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- La model card remite a la del modelo original para las limitaciones; no se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base; no se cuantifica en esta ficha.
- La compresion NF4 con `group_size=-1` puede introducir degradacion en tareas de razonamiento; no hay datos publicados de evaluacion en esta variante.
- El funcionamiento puede variar segun la configuracion de runtime, plataforma y driver, segun advierte el autor.
- Requisitos estrictos de version: OpenVINO 2026.5.1 y, en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia y los terminos del modelo original DeepSeek-R1-Distill-Qwen-14B.
- No se documentan idiomas soportados ni longitud de contexto en esta model card.
- El modelo esta orientado a inferencia en NPU; su uso en GPU o CPU no esta documentado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/DeepSeek-R1-Distill-Qwen-14B-nf4-ov
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Licencia del modelo original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
