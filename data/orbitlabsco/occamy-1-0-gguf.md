# OrbitLabsCo/occamy-1.0-GGUF

## Resumen

Occamy-1.0 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Accio-Lab, distribuido en este repositorio por OrbitLabsCo en formato GGUF cuantizado para su uso con llama.cpp. Con 34.660.610.688 parametros totales (aproximadamente 34,7 mil millones), el modelo sigue la arquitectura Qwen3.5 MoE, lo que indica que emplea capas de atencion y expertos dispersos heredados de la familia Qwen. Su pipeline declarado es image-text-to-text, lo que lo habilita para tareas de vision-lenguaje ademas de generacion de texto puro.

La relevancia de esta publicacion radica en que ofrece 17 cuantizaciones GGUF distintas, desde IQ2_M (10,86 GiB) hasta Q8_0 (34,37 GiB), mas un proyector de vision opcional en F16 (0,84 GiB). Esto permite desplegar un modelo MoE de casi 35 mil millones de parametros en hardware de consumo, algo inviable con los pesos originales en BF16. Ademas, el modelo esta orientado explicitamente al uso de herramientas (tool-use), lo que lo hace atractivo para pipelines de agentes.

El modelo base es Accio-Lab/occamy-1.0, publicado bajo licencia Apache 2.0, y cuenta con un paper asociado (arXiv:2609.11977), una coleccion de modelos y un explorador de checkpoints interactivo. La fecha de creacion del repositorio es el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.5 MoE |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_0, Q5_K_M, Q6_K, Q8_0 (17 opciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision F16 separado |

## Arquitectura y entrenamiento

Occamy-1.0 emplea una arquitectura Mixture of Experts (MoE) etiquetada como qwen3_5_moe, lo que sugiere que reutiliza el diseno de capas y el esquema de enrutamiento de la familia Qwen3.5. Al tratarse de un modelo MoE, solo un subconjunto de los 34,7 mil millones de parametros totales se activa por token, aunque el numero exacto de parametros activos no se especifica en la informacion disponible. El modelo incluye un proyector de vision (mmproj) separado, lo que confirma su naturaleza multimodal image-text-to-text.

En cuanto al entrenamiento, los datos concretos sobre numero de tokens, composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. El paper asociado (arXiv:2609.11977) probablemente contiene estos detalles, pero no se ha incluido su contenido. Una innovacion tecnica destacable es la disponibilidad de perfiles APEX GGUF adicionales con asignaciones de precision mixta calibradas para MoE, que ofrecen siete perfiles extra (tres planos y cuatro calibrados de tipo I, incluido Mini), lo que eleva el total a 24 opciones GGUF comparables en el explorador de checkpoints.

## Capacidades

- Generacion de texto y razonamiento general, con soporte nativo para conversaciones multi-turno.
- Generacion de codigo, incluyendo funciones en Python y otros lenguajes, segun el ejemplo de la model card.
- Salida estructurada en JSON y soporte de tool calling / function calling, indicado por la etiqueta tool-use y el flag --jinja de llama.cpp.
- Capacidades de agente y razonamiento multi-paso, adecuadas para pipelines que requieren invocacion de herramientas.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector de vision opcional en F16.
- Capacidades multilingues: no se especifican los idiomas soportados en la informacion disponible.
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server (ruta /v1/chat/completions).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto moderado (el ejemplo de despliegue configura 8192 tokens) y tool calling para consultar sistemas de ticketing o bases de conocimiento, lo que permite resolver incidencias sin escalar a un humano.
- Generacion de codigo en produccion: gracias a su soporte de tool calling y salida JSON, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, ejecutandose localmente con llama.cpp sin depender de APIs externas.
- Agentes autonomos con vision: al combinar el proyector de vision con tool calling, el modelo puede interpretar capturas de pantalla o documentos escaneados y decidir la siguiente accion en un flujo de automatizacion (por ejemplo, rellenar formularios o extraer datos de facturas).
- Asistente de documentacion tecnica: con su capacidad de procesar imagenes y texto, puede responder preguntas sobre manuales que incluyen diagramas, generando explicaciones en formato Markdown y citando las fuentes recuperadas.
- Extraccion de datos estructurados: el modelo puede transformar texto libre o imagenes en JSON validado, util para ingestion de datos en pipelines ETL donde se requiere consistencia de esquema y bajo coste por inferencia.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones Q4_K_M (19,71 GiB) y Q3_K_M (15,61 GiB) permiten ejecutar el modelo en GPUs consumer de 24 GB o 16 GB respectivamente, facilitando experimentacion local sin infraestructura cloud.
- Procesamiento por lotes de imagenes y texto: el modelo puede clasificar o resumir lotes de imagenes con texto asociado (por ejemplo, catalogos de producto) usando el proyector de vision y la ventana de contexto configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las nuevas cuantizaciones fueron evaluadas para texto, codigo, JSON y tool use, pero no se incluyen cifras numericas de MMLU, HumanEval, GSM8K ni otras metricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): desde ~10,86 GiB (IQ2_M) hasta ~34,37 GiB (Q8_0). El tamano del fichero no es el pico de RAM/VRAM; hay que anadir KV cache, contexto y concurrencia.
- Cuantizaciones para GPUs consumer de 24 GB: Q4_K_M (19,71 GiB), Q4_K_S (18,52 GiB), IQ4_XS (17,44 GiB) y Q3_K_L (16,87 GiB) dejan margen para KV cache con contexto moderado.
- Cuantizaciones para GPUs de 16 GB: Q3_K_M (15,61 GiB) e IQ3_M (14,38 GiB) son las opciones mas ajustadas; Q3_K_S (14,14 GiB) e IQ3_XS (13,49 GiB) ofrecen mas holgura.
- Cuantizaciones para GPUs de 12 GB: Q2_K (12,05 GiB) e IQ2_M (10,86 GiB), con calidad reducida.
- GPUs recomendadas: A100 (40/80 GB) y H100 para Q6_K/Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_M; RTX 4080/4070 Ti Super (16 GB) para Q3_K_M.
- El proyector de vision anade 0,84 GiB en F16 y es opcional para uso solo de texto.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen3.5 MoE; se valido con la revision CUDA 972d2313bc0bf0a45f634f77d95c9fb03aeab12c. No se probaron ejecuciones solo CPU ni Apple Silicon en esa validacion.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Occamy-1.0 (este) | ~34,7 B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors (base) | Multimodal, tool-use, 17+7 cuantizaciones |
| Qwen3.5 MoE (referencia arquitectonica) | no disponible | no disponible | no disponible | no disponible | Arquitectura base declarada en las etiquetas |
| Alternativas de ~30-35 B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos concretos. La informacion proporcionada solo identifica la arquitectura Qwen3.5 MoE como referencia, sin especificar modelos comparables con sus parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles; al no documentarse la composicion del dataset de entrenamiento, no se pueden evaluar sesgos especificos.
- Idiomas soportados no especificados, lo que impide garantizar un rendimiento adecuado fuera del ingles o los idiomas mayoritariamente representados en el entrenamiento.
- Longitud de contexto no documentada; el ejemplo de despliegue usa 8192 tokens, pero el maximo real no se indica. Configurar contextos mayores requiere validacion propia.
- El modelo requiere una build reciente de llama.cpp con soporte de Qwen3.5 MoE; versiones antiguas pueden fallar o producir resultados incorrectos.
- Es necesario normalizar el contenido del prompt a NFC antes de enviarlo, segun la model card; de lo contrario pueden producirse discrepancias con el tokenizer.
- Las etiquetas de cuantizacion describen precision mixta, no bits uniformes por tensor; el rendimiento puede variar entre cuantizaciones con el mismo nombre generico.
- No se probo la ejecucion solo CPU ni en Apple Silicon en la validacion registrada; el soporte en esas plataformas es incierto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el paper y la model card del modelo base para condiciones adicionales no reflejadas aqui.
- El proyector de vision es opcional y debe descargarse por separado; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OrbitLabsCo/occamy-1.0-GGUF
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Perfiles APEX GGUF: https://huggingface.co/Accio-Lab/occamy-1.0-APEX-GGUF
- Coleccion de modelos: https://huggingface.co/collections/Accio-Lab/occamy-10-6ac00729659e8a86ec11e216
- Explorador de checkpoints: https://huggingface.co/spaces/Accio-Lab/Occamy-Explorer
- Proyecto: https://accio-lab.github.io/occamy/
- Paper: https://arxiv.org/abs/2609.11977
- llama.cpp: https://github.com/ggml-org/llama.cpp
