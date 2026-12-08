# weemed/IlhaEmbed

## Resumen

IlhaEmbed es una familia de modelos de embeddings semanticos orientados al dominio clinico, desarrollada por weemed, que cubre especificamente el chino tradicional taiwanes en notas clinicas, abreviaturas, registros de enfermeria y categorizacion de admision. El modelo se distribuye en dos variantes: una version insignia de 311M parametros con arquitectura ModernBERT y embeddings de 768 dimensiones, y una version ultraligera de 97M parametros basada en Granite ModernBERT con embeddings de 384 dimensiones. La ficha que sigue se centra en la variante publicada en el repositorio, IlhaEmbed-97M, que es la que corresponde al checkpoint de Hugging Face con 38,1 millones de parametros en safetensors.

El problema que resuelve es la brecha de representacion en el ambito sanitario taiwanes: los sistemas de recuperacion genericos no capturan jerga coloquial, expresiones en taigi, abreviaturas de prescripcion ni aposiciones bilingues que aparecen en la practica clinica real. IlhaEmbed se presenta como una solucion de recuperacion semantica para pipelines RAG clinicos, con un footprint INT8 ONNX de 36,78 MB que lo hace viable en hardware embebido y en estaciones de salud comunitarias.

La relevancia actual radica en su enfoque de eficiencia: un modelo de 97M parametros cuantizado a INT8 que mantiene el 96,25% de la capacidad de recuperacion clinica de la version FP32, con latencias de 1,06 ms en CPU de 4 hilos y 0,61 ms en GPU RTX 4080. Se deriva del modelo base ibm-granite/granite-embedding-97m-multilingual-r2 mediante destilacion con datos clinicos taiwaneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (Granite ModernBERT Lightweight) |
| Parametros totales | 38.123.136 (checkpoint publicado); la model card declara 97M para la variante edge |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica per-channel (ONNX); FP32 |
| Idiomas soportados | zh (chino tradicional taiwanes), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension del embedding | 384 |
| Modelo base | ibm-granite/granite-embedding-97m-multilingual-r2 |
| Tamano del repo | 2,6 GB |
| Footprint INT8 ONNX | 36,78 MB |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

IlhaEmbed-97M emplea una arquitectura ModernBERT ligera derivada de Granite, con 384 dimensiones de embedding y un diseno encoder bi-direccional propio de los modelos de similitud de frases. La model card indica que la variante insignia de 311M usa ModernBERT Base con 768 dimensiones, mientras que la variante edge aqui documentada utiliza la arquitectura Granite ModernBERT Lightweight. El modelo se distribuye con pesos en safetensors y una version ONNX cuantizada a INT8 mediante cuantizacion dinamica per-channel, que reduce el footprint un 75% respecto a FP32.

El entrenamiento se basa en destilacion desde el modelo base multilingue de IBM Granite, con ajuste sobre datos clinicos taiwaneses. La model card menciona cuatro registros clinicos de evaluacion (taigi, jerga coloquial, abreviaturas de prescripcion y aposiciones bilingues) y anclas de intencion de recursos FHIR de 16 categorias para el enrutamiento zero-shot. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de embeddings, el ajuste previsible es por pares de similitud y objetivos contrastivos, pero este detalle no se confirma en la documentacion.

Como innovacion destacable, el modelo incorpora compatibilidad con text-embeddings-inference y ONNX Runtime Web para despliegue en navegador mediante WebAssembly, ademas de un presupuesto estricto de tamano (inferior a 40 MB) para hardware embebido.

## Capacidades

- Generacion de embeddings de frases y similitud semantica para recuperacion densa.
- Recuperacion semantica en chino tradicional taiwanes con soporte de jerga coloquial, taigi y abreviaturas clinicas.
- Enrutamiento zero-shot de intenciones sobre 16 categorias de recursos FHIR (100% en la evaluacion declarada, 44/44).
- Re-ranking de candidatos en pipelines de recuperacion clinica.
- Procesamiento bilingue chino-ingles para aposiciones y terminos clinicos mixtos.
- Compatibilidad con text-embeddings-inference para servir embeddings via API.
- Ejecucion en navegador mediante ONNX Runtime Web y en gateways edge sin conexion.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Recuperacion aumentada en historiales clinicos: indexar notas de enfermeria y registros de admision en una base vectorial y recuperar fragmentos relevantes ante consultas en chino tradicional, aprovechando la capacidad del modelo para resolver abreviaturas y jerga local.
- Enrutamiento de admision en servicios de salud: clasificar la intencion de un paciente en una de las 16 categorias FHIR mediante similitud con anclas predefinidas, con el 100% de acierto declarado en la evaluacion zero-shot.
- Estaciones de salud comunitarias: desplegar el modelo INT8 ONNX de 36,78 MB en kioscos con hardware limitado para busquedas semanticas offline, gracias a su latencia de 1,06 ms en CPU de 4 hilos.
- Deduplicacion y normalizacion de terminos clinicos: agrupar variantes de un mismo concepto (por ejemplo, nombre coloquial y nombre formal de una enfermedad) mediante similitud de embeddings.
- Busqueda en navegador para profesionales sanitarios: ejecutar el modelo via ONNX Runtime Web en una aplicacion web sin enviar datos clinicos a un servidor, reduciendo la exposicion de informacion sensible.
- Re-ranking en pipelines RAG medicos: usar el modelo como segunda etapa de ordenacion sobre candidatos recuperados por un retriever mas rapido, mejorando la precision en preguntas biomedicales.
- Soporte a la codificacion clinica: sugerir codigos o categorias FHIR a partir de texto libre de admision, usando la similitud con descripciones canonicas de recursos.

## Benchmarks y rendimiento

Resultados declarados en la model card para la variante de 97M (INT8 ONNX y FP32 GPU) sobre conjuntos clinicos retenidos:

| Metrica | IlhaEmbed-97M INT8 | IlhaEmbed-97M FP32 | Umbral de release |
|---|---:|---:|---:|
| Enrutamiento zero-shot FHIR (16 categorias) | 100,0% (44/44) | 100,0% (44/44) | >= 95,0% |
| Semantica medica taigi (n=141) | 98,58% (139/141) | 100,0% (141/141) | >= 90,0% |
| Recuperacion de jerga coloquial (n=62) | 91,94% (57/62) | 98,39% (61/62) | >= 85,0% |
| Abreviaturas de prescripcion (n=399) | 93,23% (372/399) | 98,50% (393/399) | >= 90,0% |
| Aposiciones bilingues (n=371) | 95,42% (354/371) | 97,04% (360/371) | >= 80,0% |
| Media macro clinica | 94,79% | 98,48% | >= 88,0% |

Comparativa MTEB v2.21.0 en tareas biomedicas chinas frente a BAAI/bge-small-zh-v1.5:

| Tarea | Metrica | IlhaEmbed-97M | BAAI/bge-small-zh |
|---|---|---:|---:|
| MedicalRetrieval | MAP@10 | 0,4498 | 0,4475 |
| MedicalRetrieval | NDCG@10 | 0,5187 | 0,5284 |
| MedicalRetrieval | Recall@10 | 69,74% | 72,91% |
| CMedQAv1-reranking | MRR@10 | 0,4719 | 0,5255 |
| CMedQAv1-reranking | Hit Rate@10 | 70,70% | 76,70% |
| CMedQAv1-reranking | MAP@100 | 0,4089 | 0,4578 |
| PAWSX | Cosine Spearman | 0,1139 | 0,0973 |

Rendimiento de inferencia declarado:

| Plataforma | Latencia single | Latencia batch-16 / QPS |
|---|---:|---:|
| CPU 4 hilos (INT8) | 1,06 ms | 0,82 ms |
| GPU RTX 4080 (FP32) | 0,61 ms | 1.627,2 QPS |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint de 38M parametros; el modelo completo de 97M en FP32 ocupa aproximadamente 388 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; la model card reporta mediciones en RTX 4080 con 0,61 ms de latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Despliegue en CPU: 1,06 ms por texto en un procesador de 4 hilos con INT8, lo que permite despliegue en hardware embebido y kioscos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, ONNX Runtime (incluido ONNX Runtime Web para navegador), llama.cpp no aplica al no ser un modelo generativo.
- Throughput: 1.627,2 QPS en RTX 4080 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|---|
| IlhaEmbed-97M | 97M (38M en checkpoint) | 384 | no disponible | Apache 2.0 | Clinico zh/en, edge |
| IlhaEmbed-311M | 311M | 768 | no disponible | Apache 2.0 | Clinico zh/en, insignia |
| BAAI/bge-small-zh-v1.5 | no disponible en la informacion | no disponible | no disponible | no disponible | Chino general |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97M | no disponible | no disponible | no disponible | Multilingue general |

En MTEB chino, IlhaEmbed-97M supera ligeramente a bge-small-zh en MAP@10 de recuperacion biomedica (0,4498 frente a 0,4475) pero queda por debajo en NDCG@10, Recall@10 y en las metricas de re-ranking de CMedQAv1. La ventaja principal de IlhaEmbed es su tamano reducido y su especializacion en registros clinicos taiwaneses, no un rendimiento global superior.

## Limitaciones y advertencias

- El checkpoint publicado en Hugging Face declara 38,1 millones de parametros en safetensors, mientras que la model card describe la variante edge como de 97M; esta discrepancia debe verificarse antes de dimensionar el despliegue.
- El modelo esta especializado en chino tradicional taiwanes y en el dominio clinico; su rendimiento fuera de ese ambito o en chino simplificado no esta documentado.
- Los benchmarks declarados proceden del propio autor y se basan en conjuntos de evaluacion propios, sin validacion independiente.
- El rendimiento en PAWSX es bajo (Spearman 0,1139), lo que indica limitaciones en tareas de parafrasis adversarial y permutacion de orden de palabras.
- En re-ranking medico (CMedQAv1) queda por debajo de bge-small-zh en todas las metricas reportadas.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero los resultados de recuperacion pueden ser erroneos ante terminologia fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el tratamiento de datos clinicos exige cumplimiento normativo adicional (proteccion de datos de salud) que la licencia no cubre.
- No se especifican sesgos demograficos ni linguisticos evaluados; la cobertura de variantes dialectales del taiwanes puede ser limitada.
- La longitud maxima de contexto no esta publicada, lo que impide garantizar el comportamiento en documentos clinicos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weemed/IlhaEmbed
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Modelo de comparacion: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
