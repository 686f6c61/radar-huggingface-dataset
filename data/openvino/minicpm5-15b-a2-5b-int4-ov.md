# OpenVINO/MiniCPM5-15B-A2.5B-int4-ov

## Resumen

MiniCPM5-15B-A2.5B-int4-ov es la version cuantizada a INT4 y convertida al formato OpenVINO IR del modelo MiniCPM5-15B-A2.5B, desarrollado originalmente por OpenBMB. Esta publicacion corre a cargo del equipo de OpenVINO (Intel) y su objetivo es permitir la inferencia eficiente del modelo sobre hardware Intel, tanto en CPU como en GPU integrada o discreta, sin necesidad de GPUs dedicadas de gran VRAM. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en computo.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, la arquitectura MoE que reduce el coste de inferencia activando solo una fraccion de los parametros; por otro, la compresion INT4 asimetrica aplicada mediante NNCF, que reduce el peso del repositorio a 8,4 GB. Esto permite desplegar un modelo de 15B en entornos de borde o en estaciones de trabajo sin aceleradores de gama alta.

No obstante, la propia model card advierte de que se trata de un modelo **experimental**: no ha sido validado completamente con OpenVINO y depende de versiones de desarrollo (nightly) tanto de OpenVINO como de Optimum Intel y OpenVINO GenAI. El modelo base esta publicado bajo licencia Apache 2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (expertos enrutados y embeddings de tokens, group_size 128); INT8_ASYM (resto de capas, group_size -1); ratio 1.0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF); repositorio de 8,4 GB |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura de tipo Mixture of Experts con 15B parametros totales y 2,5B activos por token, lo que reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamano. La model card de esta version no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de OpenBMB.

La innovacion tecnica de esta publicacion concreta es el pipeline de cuantizacion y conversion: se ha aplicado `nncf.compress_weights` con modo INT4_ASYM para los expertos enrutados y los embeddings de tokens (group_size 128), y INT8_ASYM para el resto de capas. El resultado es un artefacto OpenVINO IR listo para ejecutarse con Optimum Intel u OpenVINO GenAI. La model card incluye una recomendacion relevante para produccion: en GPU conviene usar una cache KV en precision i8 (`KV_CACHE_PRECISION: i8`, `KEY_CACHE_QUANT_MODE: BY_TOKEN`), ya que la configuracion por defecto u4 puede hacer poco fiables las llamadas a herramientas (tool calls). En CPU no se soporta i8.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la plantilla de chat incluida.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base MiniCPM5, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: la model card menciona explicitamente que la precision de la cache KV afecta a la fiabilidad de las tool calls, lo que confirma que el modelo soporta esta funcionalidad.
- Uso en agentes: existe un notebook oficial de OpenVINO ("Local tool calling with MiniCPM5 and OpenVINO") orientado a flujos de agente en local.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia en CPU y GPU mediante OpenVINO, incluyendo hardware Intel sin GPU dedicada.

## Casos de uso

- **Asistente conversacional en local sobre hardware Intel**: el modelo puede desplegarse en CPU o GPU integrada mediante OpenVINO GenAI, lo que permite ofrecer un chatbot privado sin enviar datos a la nube. Es adecuado por su tamano comprimido (8,4 GB) y su licencia Apache 2.0.
- **Tool calling y agentes locales**: el notebook oficial de OpenVINO demuestra el uso de MiniCPM5 para llamadas a herramientas en local. Encaja en flujos de automatizacion donde se requiere invocar APIs o funciones del sistema, siempre configurando la cache KV en i8 sobre GPU para mejorar la fiabilidad.
- **Procesamiento de documentos en ingles y chino**: al soportar ambos idiomas, puede emplearse para resumir, extraer o clasificar contenido bilingue en entornos corporativos con presencia en China o documentacion en chino.
- **Prototipado rapido en estaciones de trabajo sin GPU dedicada**: gracias a la cuantizacion INT4 y al backend OpenVINO, un equipo con CPU Intel moderna puede ejecutar el modelo para pruebas de concepto y evaluacion de calidad antes de escalar a produccion.
- **Generacion de codigo asistida en IDE**: integrable mediante Optimum Intel en pipelines de Python para autocompletado o generacion de fragmentos, con la ventaja de que la inferencia puede residir en el propio portatil.
- **Despliegue en entornos de borde (edge)**: el formato OpenVINO IR y el bajo peso permiten empaquetar el modelo en dispositivos Intel NUC, mini-PCs o sistemas embebidos con aceleracion integrada, para tareas de clasificacion, resumen o respuesta a preguntas.
- **Evaluacion comparativa de cuantizaciones**: util como referencia para medir el impacto de INT4 frente a INT8 en un MoE de 15B, ya que la model card documenta los parametros exactos de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta version no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas de latencia o throughput. Cualquier dato de rendimiento deberia consultarse en la model card del modelo base (OpenBMB/MiniCPM5-15B-A2.5B), que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- **VRAM / memoria estimada**: el repositorio pesa 8,4 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas el espacio para la cache KV y el estado de activaciones. En CPU se requiere RAM suficiente (orientativamente 10-12 GB o mas, sin dato oficial).
- **GPU recomendadas**: no se especifican modelos concretos. La model card menciona ejecucion en "CPU" o "GPU" a traves de OpenVINO, lo que abarca GPUs integradas Intel (iGPU) y GPUs discretas Intel Arc. No se confirma soporte para A100, H100 o RTX 4090 mediante este backend.
- **Consumer GPU**: el modelo esta pensado para hardware Intel con OpenVINO; no se documenta compatibilidad con GPUs NVIDIA de consumo en esta publicacion.
- **Opciones de despliegue**: OpenVINO GenAI (`LLMPipeline`), Optimum Intel (`OVModelForCausalLM`) y los notebooks de OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Requisitos de software**: OpenVINO nightly 2027.0.0.dev20261202 o superior, Optimum Intel desde la rama `main`, OpenVINO GenAI nightly y `transformers==5.25.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-int4-ov (esta ficha) | 15B | 2,5B | no disponible | Apache 2.0 | OpenVINO IR INT4, experimental |
| MiniCPM5-15B-A2.5B (OpenBMB) | 15B | 2,5B | no disponible | Apache 2.0 | Pesos originales (formato no detallado) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con otras alternativas. La comparacion mas directa es con el modelo base sin cuantizar, del que esta version hereda arquitectura y capacidades pero reduce el peso mediante compresion INT4/INT8.

## Limitaciones y advertencias

- **Modelo experimental**: la model card advierte explicitamente de que no ha sido validado completamente con OpenVINO y de que depende de versiones nightly (desarrollo) de OpenVINO, Optimum Intel y OpenVINO GenAI. No es recomendable para produccion sin validacion previa.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta publicacion.
- **Sesgos**: no se detallan sesgos conocidos en la informacion disponible; deben consultarse en la model card del modelo base.
- **Limitacion idiomatica**: solo soporta ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Fiabilidad de tool calling en GPU**: con la cache KV por defecto (u4) las llamadas a herramientas pueden ser poco fiables; se recomienda i8, que no esta disponible en CPU.
- **Licencia**: Apache 2.0 permite uso comercial, pero al ser un modelo experimental conviene revisar la model card original de OpenBMB para condiciones adicionales.
- **Contexto**: no se especifica la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- **Dependencia de hardware Intel**: el artefacto esta optimizado para OpenVINO; no es portable directamente a otros runtimes sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-15B-A2.5B-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de tool calling local con MiniCPM5: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm5-agent
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
