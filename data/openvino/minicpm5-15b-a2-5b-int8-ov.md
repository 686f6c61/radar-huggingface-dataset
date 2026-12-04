# OpenVINO/MiniCPM5-15B-A2.5B-int8-ov

## Resumen

MiniCPM5-15B-A2.5B-int8-ov es la conversion al formato OpenVINO IR, con compresion de pesos a INT8 mediante NNCF, del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 15 mil millones de parametros totales y 2,5 mil millones de parametros activos por token, disenado para generacion de texto y conversacion. Esta version concreta la publica el equipo de OpenVINO (Intel) para facilitar la inferencia optimizada sobre hardware Intel, tanto en CPU como en GPU integrada o dedicada.

El interes de esta ficha radica en que combina dos tendencias relevantes: por un lado, los modelos MoE de activacion dispersa que ofrecen una relacion calidad/coste computacional muy favorable (solo se activa una fraccion de los parametros en cada paso); por otro, la cuantizacion INT8 y el runtime OpenVINO, que permiten ejecutar el modelo en equipos sin GPU de datacenter. El repositorio ocupa 15,1 GB, coherente con un modelo de 15B parametros comprimido a 8 bits.

No obstante, el propio autor lo marca como modelo EXPERIMENTAL: no ha sido validado por completo con OpenVINO y requiere versiones de desarrollo (nightly) de OpenVINO, Optimum Intel y OpenVINO GenAI. Esto lo hace adecuado para evaluacion e investigacion, pero no para produccion sin validacion previa. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun el modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15B (aproximado, segun nombre del modelo) |
| Parametros activos | 2,5B por token (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 asimetrica (INT8_ASYM) con group_size -1, mediante `nncf.compress_weights` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (modelo comprimido INT8); repo de 15,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de su naturaleza MoE (el tag `minicpm5_moe` y el nombre A2.5B indican activacion de aproximadamente 2,5B parametros). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Para esos detalles debe consultarse la model card del modelo base openbmb/MiniCPM5-15B-A2.5B.

La innovacion tecnica de esta publicacion concreta es el pipeline de conversion y compresion: se ha aplicado compresion de pesos INT8 asimetrica con `nncf.compress_weights` (group_size -1, es decir, sin agrupacion) para reducir el footprint del modelo, y se distribuye como IR compatible con OpenVINO. La model card menciona ademas que en GPU conviene usar una KV cache en i8 (precision `i8` con modo `BY_TOKEN`), ya que la opcion por defecto u4 puede degradar la fiabilidad del tool calling; en CPU no se soporta i8 en KV cache.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones en formato chat (uso de `apply_chat_template`).
- Soporte de tool calling / function calling: la model card incluye un notebook especifico de "Local tool calling with MiniCPM5 and OpenVINO", y advierte sobre la configuracion de KV cache para que las llamadas a herramientas sean fiables en GPU.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en CPU y GPU mediante OpenVINO GenAI y Optimum Intel.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional local en equipos Intel: el modelo puede desplegarse en CPU o GPU integrada mediante OpenVINO GenAI, sin necesidad de GPU de datacenter, para chatbots de escritorio o asistentes embebidos en aplicaciones.
- Tool calling en local: gracias al soporte de function calling y al notebook oficial de agente, puede integrarse en flujos donde el modelo decide que herramienta invocar (busqueda, calculo, APIs internas) ejecutandose en el propio portatil o servidor de borde.
- Prototipado de agentes multi-paso: la combinacion de MoE con 2,5B parametros activos reduce el coste por token, lo que permite iterar sobre pipelines de razonamiento encadenado sin grandes presupuestos de inferencia.
- Procesamiento de texto en ingles y chino: util para aplicaciones de traduccion, resumen o generacion de contenido bilingue en entornos donde no se requiere espanol.
- Evaluacion de modelos MoE en hardware Intel: investigadores pueden medir latencia y throughput de un MoE de 15B en CPU/GPU Intel usando el runtime OpenVINO, comparando con otras alternativas.
- Despliegue en entornos con restricciones de memoria: al estar comprimido a INT8 y ocupar 15,1 GB en disco, es viable en estaciones de trabajo con 16-32 GB de RAM, sin GPU dedicada.
- Integracion en pipelines de CI/CD para pruebas de calidad de generacion: al ser Apache 2.0 y ejecutable en CPU, puede incorporarse a tests automatizados de modelos sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio pesa 15,1 GB en INT8; se necesita al menos esa cantidad de memoria para cargar los pesos, mas overhead de KV cache y runtime (orientativamente 16-20 GB).
- GPU recomendadas: no especificadas en la informacion; el modelo esta pensado para el runtime OpenVINO, por lo que las GPU Intel (integradas o Arc) son el objetivo natural. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, en GPUs con 16 GB o mas de VRAM, aunque la informacion no confirma compatibilidad con GPUs NVIDIA via OpenVINO.
- Opciones de despliegue: OpenVINO GenAI (`LLMPipeline`) y Optimum Intel (`OVModelForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de software: OpenVINO nightly 2027.0.0.dev20261202 o superior, Optimum Intel desde `main`, transformers 5.25.1, openvino-tokenizers nightly.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y no se dispone de cifras verificables del modelo base para establecer una comparativa rigurosa. Como referencia estructural, el modelo se situa en la categoria de MoE de ~15B totales con ~2,5B activos, comparable en planteamiento a otros MoE de activacion dispersa, pero sin datos de benchmarks no es posible comparar rendimiento.

## Limitaciones y advertencias

- Modelo marcado como EXPERIMENTAL por el autor: no validado completamente con OpenVINO y dependiente de versiones nightly (desarrollo) de OpenVINO, Optimum Intel y OpenVINO GenAI, lo que implica riesgo de inestabilidad y cambios de API.
- Solo soporta ingles y chino; no hay soporte declarado de espanol.
- No se documentan sesgos conocidos, pero al ser un modelo de lenguaje cabe esperar sesgos presentes en sus datos de entrenamiento (no detallados).
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan metricas de fidelidad.
- El tool calling en GPU puede ser poco fiable con la KV cache por defecto (u4); se recomienda i8 con modo BY_TOKEN. En CPU no se soporta i8 en KV cache.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversion experimental conviene validar el comportamiento antes de desplegar en produccion.
- No se dispone de informacion sobre longitud de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- El modelo base es de OpenBMB; las limitaciones originales deben consultarse en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-15B-A2.5B-int8-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de tool calling local con MiniCPM5: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm5-agent
- OpenVINO Notebooks: https://github.com/openvinotoolkit/openvino_notebooks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
