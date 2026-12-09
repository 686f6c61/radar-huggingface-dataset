# staccs/granite-docling-v2-2b-Qwencoin

## Resumen

`staccs/granite-docling-v2-2b-Qwencoin` es un derivado empaquetado del modelo `ibm-granite/granite-docling-v2-2b` de IBM, un modelo multimodal de tipo image-text-to-text especializado en conversion y analisis de documentos (OCR, reconocimiento de tablas, reconocimiento de formulas y analisis de layout). El autor del repositorio, `staccs`, mantiene intactos los pesos originales en bfloat16 (721 tensores, 0 bits modificados) y anade dos shards adicionales con circuitos de consenso y firmware Lean 4, empaquetados mediante su herramienta TensorFold.

El modelo base resuelve el problema de convertir documentos visuales (PDF, imagenes de paginas, tablas, formulas matematicas) en representaciones estructuradas tipo DocLang, y es relevante para pipelines de ingestion documental, RAG y digitalizacion de archivos. Este derivado concreto no modifica las capacidades del modelo base: su interes esta en el formato de empaquetado (dual-index estricto compatible con vLLM, SGLang y Transformers) y en los circuitos adicionales que el autor asocia al ecosistema Qwencoin.

El modelo tiene 2.683.522.544 parametros totales y un repo de 8,4 GB. La licencia es Apache 2.0, heredada del modelo base de IBM. La longitud de contexto no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteDoclingForConditionalGeneration` (`model_type: granite_docling`), multimodal image-text-to-text |
| Parametros totales | 2.683.522.544 (721 tensores en bfloat16) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona 8.192 tokens para calculo de KV, pero no se confirma como contexto maximo) |
| Tipos de cuantizacion | ninguno en este repo; solo safetensors bfloat16 (5,00 GiB en 1 fichero) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16); shards adicionales `model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de IBM para conversion de documentos, empaquetado bajo la clase `GraniteDoclingForConditionalGeneration`. La model card del derivado no detalla el numero de capas, el tamano oculto ni el vocabulario (los campos `hidden_size`, `layers` y `vocab_size` aparecen como `n/a`), ni tampoco los datos de entrenamiento, el numero de tokens o si hubo RLHF/DPO. Toda esa informacion deberia consultarse en la model card del modelo base de IBM.

La innovacion de este repositorio no esta en el entrenamiento sino en el empaquetado: mantiene los 721 tensores base bit-identicos y anade un shard de circuitos de consenso (252 tensores: 164 `sha256.*` F32/I32, 72 `qwork.v1.*` I16 y 16 `qwencoin.aichat_fyi.*` U64/I32/U8, 505,08 MiB) y un shard Leanify/1 (242 tensores: 240 `leanify.chip.*` BF16 y 2 `leanify.fw.*` U32/U8, 2394,03 MiB). El layout de indices es triple (`model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json` y `leanify-circuits.safetensors.index.json`) mas un indice unificado de inspeccion con 1215 tensores en total. El autor declara un veredicto de cualificacion `PASS` con 53 vectores SHA-256 probados y 0 discrepancias.

## Capacidades

- Conversion de documentos a texto estructurado (DocLang): parseo de paginas, secciones y jerarquia documental.
- OCR multilingue en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Reconocimiento de tablas y extraccion de su estructura.
- Reconocimiento de formulas matematicas.
- Analisis de layout de pagina (image-text-to-text).
- Soporte de tool calling mediante plantilla de chat horneada con sintaxis `openai_tools_jinja` (61 herramientas Qwencoin + aichat.fyi + birth-image + canal Leanify/1).
- Capacidades conversacionales multi-turno (tag `conversational`).
- Compatibilidad de despliegue con vLLM y MLX declarada en tags; el autor indica que los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y que todavia no se ha generado ningun token desde esos checkpoints.

## Casos de uso

- Digitalizacion de archivos PDF: el modelo convierte paginas escaneadas en DocLang estructurado, adecuado para pipelines de ingestion masiva donde se necesita preservar la jerarquia del documento.
- Extraccion de tablas financieras: reconocimiento de tablas y su estructura para volcar datos a bases de datos o hojas de calculo en procesos contables y de auditoria.
- Conversion de papers cientificos: reconocimiento de formulas y secciones para alimentar repositorios de investigacion o sistemas RAG sobre literatura tecnica.
- Pipeline RAG documental: el modelo actua como etapa de parsing previa al chunking y la indexacion vectorial, con soporte multilingue para corpus en 12 idiomas.
- Atencion al cliente sobre documentacion: combinado con tool calling, puede responder consultas multi-turno citando contenido extraido de manuales y contratos.
- Procesamiento de facturas y albaranes: OCR mas analisis de layout para extraer campos estructurados en sistemas ERP.
- Traduccion asistida de documentos: al soportar 12 idiomas, puede normalizar contenido documental entre idiomas antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,37 GiB en total con pesos bfloat16 (5,00 GiB) mas KV en fp16 a 8.192 tokens (0,38 GiB), segun la tabla del autor; el estado de atencion lineal no se contabiliza.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) y de 36 GB; tambien en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 segun el calculo del autor; A100 y H100 sobradas para lotes grandes.
- Opciones de despliegue: transformers, vLLM y SGLang con safetensors; MLX declarado en tags pero con loaders en PR abierto y sin tokens generados aun; no hay GGUF en el repo, por lo que llama.cpp y Ollama no estan soportados de serie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `staccs/granite-docling-v2-2b-Qwencoin` | 2.683.522.544 | no disponible | apache-2.0 | Hugging Face, safetensors |
| `ibm-granite/granite-docling-v2-2b` (base) | no disponible en la informacion | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base de IBM, que comparte pesos y licencia. No se han proporcionado datos de otros modelos de parsing documental para una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no incluye cuantizaciones GGUF ni otros formatos de baja precision; el despliegue en CPU o en GPUs pequenas requiere convertir los pesos por cuenta propia.
- Los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y el autor reconoce que no se ha generado ningun token desde esos checkpoints: no son aptos para produccion.
- Los shards de circuitos y Leanify no forman parte del modelo base y su semantica no esta documentada de forma verificable; tratarlos como metadatos del empaquetado, no como capacidades adicionales.
- La model card no detalla sesgos, datos de entrenamiento ni riesgos de alucinacion; como modelo de OCR y parsing, puede producir transcripciones incorrectas en documentos de baja calidad o layouts atipicos.
- La longitud maxima de contexto no esta confirmada; el calculo de KV a 8.192 tokens no implica que ese sea el limite del modelo.
- Aunque la licencia es Apache 2.0, conviene verificar la model card del modelo base de IBM para condiciones adicionales de uso comercial.
- El repo tiene 68 descargas y 0 likes en el momento de la consulta: es un artefacto poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/granite-docling-v2-2b-Qwencoin
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- TensorFold (motor de empaquetado): https://github.com/staccDOTsol/TensorFold
- PR de loaders ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
