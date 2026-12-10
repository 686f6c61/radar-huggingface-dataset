# tanphongsudo/qwen35-2b-vlm-ocr-soup3r-exp8-035-exp9-030

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup3r-exp8-035-exp9-030` es un ajuste fino (fine-tune) de tipo vision-language model (VLM) construido sobre `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario independiente tanphongsudo y esta especializado en extraccion estructurada de documentos vietnamitas, concretamente en dos tareas: extraccion guiada por esquema a JSON (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El modelo se distribuye como un merge de 16 bits en `bfloat16`.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, sin descargas ni interacciones en el momento de la consulta, orientado a un caso de uso muy concreto (OCR y extraccion de documentos en vietnamita). No obstante, resulta interesante como ejemplo de pipeline de ajuste fino sobre la familia Qwen3.5 con tecnicas de model soup, y por su tamano contenido (2.213.241.664 parametros, aproximadamente 2,2 mil millones), que lo hace desplegable en hardware modesto.

El modelo es multimodal (image-text-to-text), con capacidades de OCR y extraccion de documentos, y declara soporte para vietnamita e ingles. La informacion publica disponible es muy limitada: la model card es breve y no incluye detalles sobre datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada: 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportacion | merged (16-bit) |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de la familia Qwen3.5, y se ha ajustado para tareas de extraccion estructurada de documentos vietnamitas. La model card indica que el checkpoint distribuido es un merge de 16 bits en `bfloat16`, no un adaptador LoRA. El proceso de combinacion descrito es un "Model Soup" con reparacion en float32 sobre la misma cuenca (same-basin repaired3614 float32 Model Soup): una mezcla ponderada de dos experimentos, 0,35 * Exp8 (llm_full r32, 87,26 %) + 0,30 * Exp9 (llm_only r16 gentle), con alpha_sum = 0,65 y 16,78 MP S0. Los identificadores r32 y r16 sugieren rangos de LoRA de 32 y 16 respectivamente, aunque la model card no lo confirma explicitamente.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica metrica reportada es el 87,26 % asociado a Exp8, sin que se especifique a que metrica o conjunto de evaluacion corresponde. No se documentan innovaciones tecnicas adicionales mas alla del propio proceso de model soup.

## Capacidades

- Generacion de texto multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- OCR y extraccion de texto de documentos, orientado a documentos vietnamitas.
- Extraccion estructurada guiada por esquema: generacion de JSON a partir de un esquema predefinido (Part 1 Schema-Guided JSON).
- Induccion de esquema: inferencia de la estructura de un documento sin esquema previo (Part 2 Schema Induction).
- Soporte de conversacion multi-turno (tag conversational).
- Capacidades multilingues limitadas a vietnamita e ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, vision especializada mas alla de OCR, audio: no disponible.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON estructurado segun un esquema definido (campos como fecha, importe, proveedor), lo que permite alimentar directamente un sistema de contabilidad.
- Extraccion de datos de formularios administrativos: dado un esquema de campos, el modelo rellena los valores a partir de la imagen escaneada, reduciendo la introduccion manual en tramites con documentos en vietnamita.
- Procesamiento de documentos sin esquema previo: mediante la induccion de esquema, el modelo puede inferir la estructura de un documento desconocido y proponer un JSON, util para pipelines de ingestion de documentos heterogeneos.
- Enriquecimiento de archivos documentales: integrado en un pipeline de OCR, el modelo convierte imagenes de documentos en registros estructurados listos para indexar en una base de datos o motor de busqueda.
- Asistencia a la digitalizacion de archivos historicos o administrativos en vietnamita: el modelo puede procesar lotes de imagenes y generar representaciones JSON normalizadas para su posterior revision humana.
- Prototipado rapido en entornos con recursos limitados: con aproximadamente 2,2 mil millones de parametros y pesos en bfloat16 (4,4 GB de repositorio), el modelo se puede desplegar en una unica GPU consumer para pruebas de concepto de extraccion documental, aunque su licencia no esta confirmada.

## Benchmarks y rendimiento

La model card unicamente reporta un valor del 87,26 % asociado al experimento Exp8 (llm_full r32), sin especificar la metrica ni el conjunto de evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor | Notas |
|---|---|---|
| Exp8 (llm_full r32) | 87,26 % | Metrica y conjunto de evaluacion no especificados |
| Exp9 (llm_only r16 gentle) | no disponible | Sin valor reportado |
| MMLU, HumanEval, GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4-5 GB solo para los pesos, mas el overhead de activaciones y del procesador de vision; en la practica, se recomienda al menos 8-10 GB de VRAM para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 2,2 GB de pesos; a 4 bits: alrededor de 1,1-1,5 GB, aunque no se distribuyen checkpoints cuantizados oficiales y habria que generarlos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura multimodal concreta y requeririan verificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados que permitan una comparacion rigurosa. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (VLM de pequeno tamano para OCR y extraccion documental).

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup3r-exp8-035-exp9-030 | 2,2 mil millones | no disponible | vi, en | no disponible | OCR y extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | 2,2 mil millones | no disponible | multilingue (segun modelo base) | no disponible | VLM generalista |
| Alternativas de OCR/VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria y nicho para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar especializado en documentos vietnamitas, puede presentar sesgos hacia formatos y vocabulario de ese dominio.
- Riesgo de alucinacion: relevante en tareas de extraccion estructurada; el modelo puede generar campos JSON plausibles pero incorrectos cuando la imagen es de baja calidad o el esquema no se ajusta al documento.
- Limitaciones de contexto e idioma: solo declara vietnamita e ingles; el rendimiento fuera de estos idiomas no esta documentado. La longitud de contexto no se especifica.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Madurez: el modelo tiene 0 descargas y 0 interacciones, y la model card es muy escasa; no hay evidencia de validacion independiente.
- Proceso de entrenamiento opaco: no se detallan datos, tokens ni metodologia de evaluacion; la unica metrica (87,26 %) carece de contexto.
- Dependencia del modelo base: hereda las limitaciones y posibles restricciones de licencia de Qwen/Qwen3.5-2B.
- Despliegue: al ser un VLM multimodal, las herramientas de inferencia optimizada (vLLM, TGI) pueden no soportar esta configuracion concreta sin ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup3r-exp8-035-exp9-030
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Configuracion de la submission (`submission_config.json`): incluida en el repositorio del modelo en Hugging Face
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
