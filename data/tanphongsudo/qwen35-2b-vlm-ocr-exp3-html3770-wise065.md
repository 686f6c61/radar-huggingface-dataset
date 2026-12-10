# tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise065

## Resumen

Este modelo es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B, publicado por el usuario tanphongsudo en Hugging Face. Se trata de un modelo de vision-lenguaje (VLM, image-text-to-text) especializado en extraccion de documentos estructurados en vietnamita, concretamente en dos tareas: extraccion de JSON guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El modelo se distribuye como checkpoint fusionado (merged) en precision de 16 bits (bfloat16).

El modelo parte de la arquitectura Qwen3.5-2B, con 2.213.241.664 parametros totales segun los pesos en safetensors, y anade capacidades de procesamiento de imagen para OCR y extraccion de documentos. Segun la model card, el ajuste se realizo con 150 capas de las cuales 18 son DeltaNet, con un rango LoRA de 32 y el codificador visual (ViT) congelado durante el entrenamiento. El entrenamiento se realizo sobre 3.770 registros HTML30+V2 y se aplico WiSE-FT con alpha=0.65 para fusionar los pesos.

Es relevante por su enfoque especifico en extraccion de documentos vietnamitas con salida JSON estructurada, un nicho con poca cobertura en modelos abiertos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no esta disponible, lo que limita su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida), basada en Qwen3.5-2B; VLM con ViT congelado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bfloat16) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un transformer de 2.2 mil millones de parametros con arquitectura hibrida que incluye capas DeltaNet (18 de 150 capas segun la model card). Sobre esta base se anadio un codificador visual (ViT) que permanecio congelado durante el ajuste fino, mientras que el resto del modelo se entreno con LoRA de rango 32 (r=32). El resultado se fusiono con los pesos originales mediante WiSE-FT con alpha=0.65, una tecnica de interpolacion de pesos que busca preservar las capacidades del modelo base mientras se incorporan las del ajuste.

El entrenamiento se realizo sobre 3.770 registros del dataset denominado HTML30+V2, orientado a extraccion de documentos estructurados en vietnamita. El preprocesador de imagen opera a 16,78 megapixeles nativos, lo que sugiere que el modelo procesa documentos escaneados o capturas de alta resolucion. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona las tareas de "Schema-Guided JSON" e "Schema Induction", lo que indica un entrenamiento orientado a generar JSON conforme a un esquema dado y a inferir el esquema a partir del documento.

## Capacidades

- Extraccion de documentos estructurados: genera JSON a partir de imagenes de documentos siguiendo un esquema proporcionado (Schema-Guided JSON).
- Induccion de esquema: infiere la estructura de un documento sin esquema previo (Schema Induction).
- OCR y comprension de documentos en vietnamita e ingles.
- Procesamiento de imagenes de alta resolucion (hasta 16,78 MP segun el preprocesador).
- Generacion de texto conversacional (hereda la capacidad del modelo base Qwen3.5-2B).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a vietnamita e ingles segun los tags del repositorio.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema JSON de campos (numero de factura, fecha, importe, proveedor) y devuelve el JSON relleno, lo que permite automatizar la entrada de datos en sistemas contables.
- Extraccion de datos de formularios administrativos: para tramites con campos fijos, se proporciona el esquema y el modelo extrae los valores de cada campo de la imagen escaneada, reduciendo la transcripcion manual.
- Procesamiento de documentos sin esquema previo: mediante la induccion de esquema, el modelo puede analizar un tipo de documento nuevo y proponer su estructura de campos, util para construir plantillas de extraccion en pipelines de datos.
- Enriquecimiento de archivos historicos: digitalizacion de documentos vietnamitas antiguos o heterogeneos donde el esquema no esta definido, usando la induccion de esquema para descubrir la estructura y luego la extraccion guiada.
- Preprocesamiento para RAG documental: convertir documentos escaneados en JSON estructurado antes de indexarlos en un sistema de recuperacion, mejorando la precision de las busquedas sobre campos concretos.
- Validacion de documentos en onboarding digital: extraer los campos de un documento de identidad o contrato en vietnamita y compararlos contra los datos introducidos por el usuario para detectar discrepancias.
- Automatizacion de back-office en banca o seguros: procesar lotes de documentos en vietnamita con un modelo pequeno (2,2 B) desplegable en infraestructura modesta, generando JSON listo para sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos (2,21 B parametros x 2 bytes), mas overhead de activaciones y del procesador de imagen de alta resolucion; en la practica se recomienda al menos 8-10 GB de VRAM para imagenes de 16,78 MP.
- Cuantizacion: no se distribuyen versiones GGUF ni cuantizadas en el repositorio; el checkpoint es merged 16-bit. Para cuantizar habria que convertir manualmente.
- GPU recomendadas: RTX 3090/4090 (24 GB) o superiores para inferencia comoda en bfloat16 con imagenes grandes; A100/H100 para despliegue por lotes o mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, aunque el procesamiento de imagenes de alta resolucion puede requerir mas memoria.
- Opciones de despliegue: transformers (libreria indicada en el repositorio); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura hibrida con DeltaNet.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise065 | 2,21 B | no disponible | vi, en | no disponible | Extraccion de documentos vietnamitas (JSON guiado e induccion de esquema) |
| Qwen/Qwen3.5-2B (modelo base) | 2,21 B aprox. | no disponible | multilingue | no disponible | Modelo general de texto |
| Otros VLM de ~2 B para OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo importante para produccion.
- Modelo experimental: el nombre incluye "exp3" y el repositorio tiene 0 descargas y 0 likes, lo que sugiere un artefacto de investigacion sin validacion externa.
- Idiomas limitados a vietnamita e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en la extraccion: al generar JSON, el modelo puede inventar campos o valores si la imagen es de baja calidad o el esquema es ambiguo; se recomienda validacion posterior.
- Entrenado sobre un dataset pequeno (3.770 registros), lo que puede limitar la generalizacion a tipos de documento no vistos.
- El codificador visual esta congelado, lo que puede restringir la adaptacion a dominios visuales muy distintos de los del entrenamiento.
- Arquitectura hibrida con DeltaNet: la compatibilidad con herramientas de inferencia habituales (vLLM, llama.cpp, TGI) no esta confirmada y puede requerir transformers con soporte especifico.
- Contexto maximo no documentado: no se puede planificar el procesamiento de documentos muy largos sin conocer la ventana real.
- Sin informacion sobre sesgos: no hay documentacion sobre sesgos en los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Configuracion de envio: submission_config.json (en el repositorio)
