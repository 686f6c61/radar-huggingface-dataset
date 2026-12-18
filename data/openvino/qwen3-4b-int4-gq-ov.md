# OpenVINO/Qwen3-4B-int4-gq-ov

## Resumen

OpenVINO/Qwen3-4B-int4-gq-ov es una version cuantizada y convertida a formato OpenVINO IR del modelo Qwen3-4B de Alibaba Qwen, preparada por el equipo OpenVINO (Intel) para ejecucion en las unidades de procesamiento neuronal (NPU) integradas en los procesadores Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3. El modelo original es un transformer denso de 4.000 millones de parametros con capacidad de generacion de texto, razonamiento, codigo y modo de pensamiento (etiquetas think), orientado a despliegue local en dispositivos cliente.

La relevancia de esta variante radica en que comprime los pesos a INT4 simetrico con tamano de grupo 128 mediante NNCF, reduciendo el repositorio a 2,3 GB y permitiendo inferencia en NPU de portatiles y equipos de sobremesa con aceleracion de IA integrada, sin necesidad de GPU dedicada. Requiere OpenVINO 2026.5.1 como version minima y, en Windows, el driver NPU de Intel 32.0.100.4023.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B), convertido a OpenVINO IR |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), ratio 1.0, group_size 128 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros desarrollado por Qwen (Alibaba). Esta variante no reentrena el modelo: aplica compresion de pesos mediante `nncf.compress_weights` con modo INT4_SYM, ratio 1.0 y grupo de 128, y exporta el grafo a OpenVINO IR (Intermediate Representation) para inferencia optimizada en NPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. La model card remite a la ficha original de Qwen3-4B para cualquier informacion sobre el entrenamiento y las limitaciones del modelo base.

## Capacidades

- Generacion de texto conversacional en modo texto (pipeline `text-generation`).
- Razonamiento y modo de pensamiento del modelo base Qwen3, con etiquetas think.
- Generacion de codigo y resolucion de tareas matematicas heredadas del modelo base Qwen3-4B.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente de texto.
- Ejecucion en NPU de Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3 mediante OpenVINO GenAI.

## Casos de uso

- Asistente local en portatil con NPU: el modelo se ejecuta con `ov_genai.LLMPipeline(model_path, "NPU")` en equipos Intel Core Ultra 200V, ofreciendo generacion de texto sin GPU dedicada y con bajo consumo energetico.
- Chat conversacional offline en aplicaciones de escritorio: al caber en 2,3 GB de pesos comprimidos, puede integrarse en asistentes de escritorio que no envian datos a la nube, aprovechando el pipeline conversacional del modelo.
- Generacion de codigo en entornos de desarrollo locales: el modelo base Qwen3-4B esta orientado a tareas de codigo; la variante INT4 permite autocompletado y explicacion de fragmentos en IDE sobre hardware cliente con NPU.
- Sistemas RAG en dispositivo: la documentacion de OpenVINO Notebooks incluye ejemplos de RAG con generacion de texto, por lo que el modelo puede usarse como generador en pipelines de recuperacion aumentada ejecutados localmente.
- Prototipado de aplicaciones de IA en Windows: con el driver NPU 32.0.100.4023 y OpenVINO 2026.5.1, sirve para validar flujos de inferencia en NPU antes de escalar a otros modelos o plataformas.
- Educacion e investigacion en eficiencia de modelos: permite estudiar el impacto de la cuantizacion INT4 con group_size 128 en la calidad de generacion frente al modelo Qwen3-4B en precision original.
- Automatizacion de tareas de texto en equipos de sobremesa Core Series 3: resumenes, clasificacion y generacion de borradores en aplicaciones de productividad que aprovechan la NPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,3 GB en disco con pesos INT4; la memoria necesaria en inferencia depende de la longitud de contexto y del runtime, no especificada en la informacion proporcionada.
- GPU recomendadas: no aplica como requisito principal; el modelo esta optimizado para NPU integrada en Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3.
- Cabe en hardware cliente: si, en equipos con NPU Intel de las plataformas indicadas; no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`) con `LLMPipeline` sobre dispositivo `NPU`; runtime OpenVINO 2026.5.1 como minimo. No se mencionan vLLM, llama.cpp ni Ollama para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card advierte de que el rendimiento puede variar segun runtime, plataforma y configuracion del driver.
- Sistema operativo y driver: en Microsoft Windows se requiere Intel NPU Driver 32.0.100.4023 como minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-4B-int4-gq-ov | 4.000 M | No disponible | OpenVINO IR (INT4) | Apache 2.0 | NPU Intel Core Ultra 200V / Series 3 |
| Qwen/Qwen3-4B | 4.000 M | No disponible | Safetensors (precision original) | Apache 2.0 | GPU/CPU generica |
| Otras variantes OpenVINO de Qwen3 | No disponible | No disponible | OpenVINO IR | Apache 2.0 | CPU/GPU/NPU Intel |

La comparativa se limita al modelo base y a la familia de conversiones OpenVINO, ya que la informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion INT4 simetrica con group_size 128 puede degradar la calidad de generacion respecto al modelo Qwen3-4B en precision original; no se aportan metricas de esa perdida.
- La model card remite a la ficha de Qwen3-4B para las limitaciones del modelo base, que no se detallan en la informacion disponible.
- El rendimiento puede variar segun la configuracion de runtime, plataforma y driver; la propia model card lo advierte explicitamente.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, el driver NPU 32.0.100.4023 o superior; versiones anteriores pueden no funcionar correctamente.
- El modelo esta optimizado para NPU Intel de plataformas concretas; su uso en otras plataformas no esta documentado en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; deben evaluarse segun el modelo base Qwen3-4B.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingue de esta variante sin consultar la ficha del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Qwen3-4B-int4-gq-ov
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Principios globales de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
