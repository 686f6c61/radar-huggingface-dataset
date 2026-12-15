# OpenVINO/Qwen3-Embedding-0.6B-int4-cw-ov

## Resumen

OpenVINO/Qwen3-Embedding-0.6B-int4-cw-ov es la conversion al formato OpenVINO IR del modelo de embeddings Qwen3-Embedding-0.6B de Qwen, con los pesos comprimidos a INT4 simetrico mediante NNCF. No es un modelo nuevo: es un artefacto de despliegue optimizado para ejecutar extraccion de caracteristicas (generacion de embeddings de texto) sobre las NPU integradas en los procesadores Intel Core Ultra 200V y Core Ultra Series 3 / Core Series 3.

El modelo base es un transformer de 0,6 mil millones de parametros disenado para tareas de recuperacion de informacion, busqueda semantica y reranking, con una ventana de contexto de 8192 tokens segun el ejemplo de uso de la model card. La relevancia de esta variante radica en que permite ejecutar embeddings en local sobre hardware Intel con NPU, sin GPU dedicada, con un peso de repositorio de aproximadamente 0,8 GB.

La ficha se centra en el artefacto OpenVINO publicado; los detalles de arquitectura y entrenamiento del modelo original se resumen a partir de la informacion disponible y se remite a la model card de Qwen para lo no documentado aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B); artefacto convertido a OpenVINO IR |
| Parametros totales | 0,6 B (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_length usado en el ejemplo de la model card) |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), ratio 1.0, compresion channel-wise con NNCF |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |
| Pipeline | feature-extraction (text-embeddings-inference) |
| Tamano del repositorio | 0,8 GB |
| Runtime minimo | OpenVINO 2026.5.1 |
| Plataformas NPU objetivo | Intel Core Ultra 200V, Core Ultra Series 3, Core Series 3 |
| Driver NPU en Windows | Intel NPU Driver 32.0.100.4023 (minimo) |

## Arquitectura y entrenamiento

El artefacto es una conversion del modelo Qwen/Qwen3-Embedding-0.6B a la representacion intermedia de OpenVINO (OpenVINO IR), realizada con la herramienta de compresion de pesos `nncf.compress_weights` en modo INT4_SYM con ratio 1.0. La compresion es channel-wise, lo que reduce el error de cuantizacion respecto a una cuantizacion por tensor. El modelo resultante se ejecuta con el backend OpenVINO a traves de Optimum Intel (`OVModelForFeatureExtraction`) sobre dispositivo NPU.

La model card no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO o destilacion). Tampoco describe innovaciones tecnicas del transformer subyacente. Toda esa informacion debe consultarse en la model card original de Qwen3-Embedding-0.6B, enlazada en la seccion de enlaces. Lo unico verificable en esta ficha es que el modelo produce representaciones vectoriales normalizables L2 y que el pooling recomendado en el ejemplo es `last_token_pool` sobre `last_hidden_state`, con instruccion opcional antepuesta a la consulta (`Instruct: ...\nQuery: ...`).

## Capacidades

- Generacion de embeddings de texto para recuperacion de informacion y busqueda semantica.
- Soporte de instrucciones por consulta: el ejemplo de la model card antepone una descripcion de tarea a la query, lo que permite adaptar el espacio de embeddings a tareas concretas de retrieval.
- Pooling de ultimo token con manejo de padding a izquierda y derecha (`last_token_pool`).
- Normalizacion L2 de embeddings y calculo de similitud por producto escalar.
- Procesamiento de lotes con truncado a 8192 tokens.
- Ejecucion en NPU integrada de Intel, sin GPU dedicada.
- Compatibilidad con endpoints de text-embeddings-inference (tag `endpoints_compatible`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; el pipeline es exclusivamente `feature-extraction`.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de manuales y consultar con embeddings normalizados; la ventana de 8192 tokens permite indexar pasajes largos sin trocear en exceso.
- RAG sobre corpus privados en portatiles con Core Ultra: al ejecutarse en NPU con pesos INT4, permite construir el indice vectorial y consultarlo en local sin depender de la nube.
- Reranking de resultados de busqueda: usar la similitud coseno entre query y candidatos para reordenar las primeras N respuestas de un motor lexical.
- Clasificacion y deduplicacion de textos: comparar embeddings de titulares, tickets o incidencias para agrupar duplicados o etiquetar por similitud a prototipos.
- Filtrado de contenido en el borde: ejecutar el modelo en el NPU de un equipo cliente para puntuar similitud de mensajes contra listas de referencia antes de enviarlos a un servidor.
- Recuperacion multilingue en aplicaciones de atencion al cliente: si el modelo base soporta varios idiomas (dato no confirmado en esta ficha), permitiria consultas en un idioma contra documentos en otro; conviene validarlo con el modelo original antes de produccion.
- Deteccion de similitud entre consultas de soporte para enrutado: calcular el embedding de la consulta entrante y asignarla al cluster de tickets mas cercano para dirigirla al equipo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye tablas de MMLU, MTEB, BEIR ni metricas de retrieval; solo remite a la model card del modelo original para limitaciones y detalles. Tampoco se publican cifras de latencia o throughput en NPU.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta pensado para ejecutarse en NPU Intel. El repositorio ocupa 0,8 GB, lo que da una cota superior del espacio de pesos en disco y en memoria.
- GPU recomendadas: no se documentan; el artefacto esta optimizado para NPU, no para GPU NVIDIA o AMD.
- NPU objetivo: Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- Requisitos de software: OpenVINO 2026.5.1 o superior; en Windows, Intel NPU Driver 32.0.100.4023 o superior.
- Despliegue: Optimum Intel con backend OpenVINO (`OVModelForFeatureExtraction`), dispositivo `NPU`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto; el tag `text-embeddings-inference` sugiere compatibilidad con endpoints de TEI, pero no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-Embedding-0.6B-int4-cw-ov | 0,6 B | 8192 tokens (segun ejemplo) | OpenVINO IR INT4 | Apache 2.0 | NPU Intel |
| Qwen/Qwen3-Embedding-0.6B | 0,6 B | no disponible en esta ficha | safetensors (modelo original) | Apache 2.0 | GPU/CPU |
| Otros modelos de embeddings de ~0,5-1 B (p. ej. familia BGE o E5) | no disponible | no disponible | safetensors, GGUF | variable | GPU/CPU |

La comparativa cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados en la informacion proporcionada para esta variante ni para el modelo original en esta ficha. La diferencia principal frente al modelo original es el formato y la cuantizacion: el artefacto OpenVINO esta pensado para NPU Intel con INT4, mientras que el original se distribuye en safetensors y se ejecuta en GPU/CPU con PyTorch.

## Limitaciones y advertencias

- La model card remite explicitamente a la model card del modelo original para limitaciones; esta variante no las detalla.
- La cuantizacion INT4 introduce perdida de precision frente al modelo en punto flotante; no se publican metricas de degradacion en tareas de retrieval.
- El modelo esta optimizado para NPU Intel; su ejecucion en otras plataformas no esta documentada y puede requerir reexportacion o no funcionar.
- Requiere OpenVINO 2026.5.1 o superior y, en Windows, un driver NPU concreto; versiones anteriores pueden fallar.
- No es un modelo generativo: no sirve para chat, razonamiento ni generacion de codigo; solo produce embeddings.
- El soporte multilingue no esta confirmado en la informacion disponible; debe validarse antes de usarlo en produccion con varios idiomas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes enganosas en dominios muy especializados o con textos muy cortos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo original Qwen3-Embedding-0.6B.
- El tag `text-generation` aparece en los metadatos de Hugging Face junto a `feature-extraction`; el pipeline declarado es `feature-extraction` y el uso documentado es de embeddings, no de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-Embedding-0.6B-int4-cw-ov
- Modelo original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel y OpenVINO: https://docs.openvino.ai/2025/openvino-workflow-generative/inference-with-optimum-intel.html
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
