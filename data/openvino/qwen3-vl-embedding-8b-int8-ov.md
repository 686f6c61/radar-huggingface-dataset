# OpenVINO/Qwen3-VL-Embedding-8B-int8-ov

## Resumen

OpenVINO/Qwen3-VL-Embedding-8B-int8-ov es la conversion al formato OpenVINO IR del modelo Qwen3-VL-Embedding-8B de Qwen, con los pesos comprimidos a INT8 mediante NNCF. No se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado para ejecutar el modelo de embeddings multimodales original sobre hardware Intel (CPU, GPU y NPU) con la herramienta OpenVINO de Intel. El modelo resuelve tareas de similitud semantica y recuperacion de informacion (sentence-similarity), generando embeddings densos a partir de texto e imagenes.

El modelo base, Qwen3-VL-Embedding-8B, pertenece a la familia Qwen3-VL de Qwen y esta disenado para producir representaciones vectoriales que permiten comparar consultas y documentos multimodales mediante similitud coseno. La version aqui descrita mantiene la arquitectura del modelo original (transformer multimodal con componente de vision y componente de lenguaje) pero reduce el peso del repositorio a 8,2 GB gracias a la cuantizacion INT8. Es relevante para equipos que necesitan desplegar un modelo de embeddings de 8B parametros en infraestructura Intel sin GPU dedicada de gran formato, aprovechando las optimizaciones de OpenVINO.

La ficha se centra en las caracteristicas verificables del artefacto OpenVINO y de la informacion disponible del modelo base. Los datos no publicados en la model card (idiomas, benchmarks, contexto exacto) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con componente de vision y componente de lenguaje; formato de despliegue OpenVINO IR |
| Parametros totales | 8B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimetrico (INT8_ASYM) para el modelo de lenguaje; INT8 simetrico (INT8_SYM) para embeddings y vision; group_size -1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido INT8 con NNCF) |

## Arquitectura y entrenamiento

El artefacto es una conversion del modelo Qwen3-VL-Embedding-8B al formato OpenVINO IR, con compresion de pesos mediante `nncf.compress_weights`. La cuantizacion aplica INT8_ASYM al modelo de lenguaje y INT8_SYM a los componentes de embedding y vision, con group_size -1 (compresion por canal sin agrupacion). No se ha realizado un reentrenamiento ni fine-tuning en esta conversion: se trata exclusivamente de una optimizacion de despliegue sobre los pesos del modelo original.

La arquitectura subyacente es la de Qwen3-VL, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje para producir representaciones conjuntas de texto e imagen. El modelo genera embeddings normalizados (la similitud se calcula mediante producto escalar de vectores normalizados, equivalente a similitud coseno). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base; esa informacion debe consultarse en la model card original de Qwen. La innovacion tecnica destacable de esta version es el pipeline de compresion INT8 de NNCF y la compatibilidad con OpenVINO 2026.5.0 y Optimum Intel 2.3.0.

## Capacidades

- Generacion de embeddings densos para texto, orientados a similitud semantica y recuperacion.
- Generacion de embeddings de imagen y comparacion texto-imagen (multimodal), como demuestra el ejemplo de la model card que calcula la similitud coseno entre una consulta textual y una imagen.
- Soporte de plantilla de chat (`apply_chat_template`) con mensajes de sistema y usuario para construir la entrada del embedding.
- Prompt de embedding configurable (`embedding_prompt`) para adaptar la representacion a la tarea.
- Inferencia en CPU, GPU y NPU mediante OpenVINO GenAI u Optimum Intel.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni generacion de texto libre; el pipeline declarado es exclusivamente `sentence-similarity`.

## Casos de uso

- Busqueda semantica multimodal: indexar un corpus de imagenes y textos y recuperar los documentos mas relevantes para una consulta en lenguaje natural, usando la similitud coseno entre embeddings normalizados.
- Busqueda visual por descripcion: dado un catalogo de imagenes (productos, fotos), permitir consultas textuales como "un gato en una caja de carton" y devolver las imagenes mas cercanas, tal como ilustra el ejemplo de la model card.
- Deduplicacion y clustering de contenido: calcular embeddings de documentos o imagenes y agrupar elementos similares para eliminar duplicados o organizar bibliotecas multimedia.
- Sistemas de recomendacion basados en contenido: representar items (texto e imagen) y usuarios para calcular afinidad mediante similitud vectorial en un motor de recomendacion.
- RAG multimodal en infraestructura Intel: usar el modelo como recuperador en pipelines de generacion aumentada, ejecutandolo en CPU o NPU de equipos Intel sin GPU dedicada gracias a la compresion INT8.
- Clasificacion zero-shot por prototipos: construir embeddings de etiquetas o prototipos y asignar la clase mas cercana a cada documento o imagen nueva.
- Moderacion y filtrado de contenido: comparar embeddings de contenido entrante contra embeddings de referencia de categorias prohibidas para detectar similitud semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, nDCG, MTEB) ni comparaciones con el modelo original en precision FP16/BF16.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 8,2 GB en INT8; la inferencia requiere al menos ese espacio en memoria, con margen adicional para activaciones y buffers.
- GPU recomendadas: no se especifican en la model card; el artefacto esta optimizado para dispositivos Intel (CPU, GPU integrada o dedicada Intel, NPU) mediante OpenVINO.
- Cabe en consumer GPU: no hay datos especificos; al ser un formato OpenVINO IR, el objetivo principal es la ejecucion en hardware Intel (CPU/NPU/GPU Intel) mas que en GPU NVIDIA.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.EmbeddingPipeline`) y Optimum Intel (`OVModelForFeatureExtraction`), con OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0 y transformers 5.0.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVINO/Qwen3-VL-Embedding-8B-int8-ov | 8B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen3-VL-Embedding-8B (original) | 8B | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card remite a la model card original de Qwen para las limitaciones del modelo base; no se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero los vectores pueden reflejar sesgos del corpus de entrenamiento original.
- Limitaciones de contexto e idioma: no disponibles; no se especifican la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de las dependencias (OpenVINO, NNCF, Optimum Intel).
- La cuantizacion INT8 puede degradar ligeramente la calidad de los embeddings frente al modelo original en precision completa; no se aportan metricas de esa perdida.
- El artefacto esta ligado a versiones concretas de software (OpenVINO >= 2026.5.0, Optimum Intel >= 2.3.0, transformers 5.0.0); incompatibilidades de version pueden impedir la carga.
- El modelo esta pensado para similitud semantica y recuperacion, no para generacion de texto; usarlo fuera de ese pipeline no esta soportado por la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen3-VL-Embedding-8B-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Instalacion de OpenVINO 2026.5: https://docs.openvino.ai/install
- OpenVINO Toolkit en Intel: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- OpenVINO en Wikipedia: https://en.wikipedia.org/wiki/OpenVINO
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de compresion de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de embeddings multimodales con Qwen3-VL: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen3-vl-embedding
- NNCF: https://github.com/openvinotoolkit/nncf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
