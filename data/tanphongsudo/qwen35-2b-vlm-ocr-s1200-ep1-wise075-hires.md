# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise075-hires

## Resumen

`tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise075-hires` es un modelo de vision-lenguaje (VLM) de 2.213 millones de parametros, resultado de un fine-tuning del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen. Lo desarrolla el usuario tanphongsudo y esta orientado especificamente a la extraccion estructurada de documentos en vietnamita, cubriendo dos tareas: extraccion guiada por esquema (schema-guided JSON) y induccion de esquema (schema induction) a partir de imagenes de documentos.

El modelo se distribuye como un merge de pesos en `bfloat16` (16 bits), no como adaptadores LoRA separados, de modo que puede cargarse directamente con la libreria `transformers` sin pasos adicionales de fusion. Segun la model card, el proceso de entrenamiento empleo una estrategia WiSE-FT con alpha=0.75 (interpolacion de pesos entre el modelo ajustado y el base para preservar capacidades generales) sobre un conjunto de datos a escala 1200, con una sola epoca (EP1) y un componente "LLM-only 96L".

Su relevancia actual reside en la combinacion de un tamano reducido (apto para GPU de consumo) con una tarea de alta especializacion como es la digitalizacion de documentos vietnamitas a JSON estructurado, un nicho con pocos modelos publicos dedicados. El repositorio ocupa 4,4 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivada de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (~2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16 (merged 16-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merge 16-bit) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un VLM de la familia Qwen3.5 con codificador visual y decodificador de lenguaje, y se ha ajustado mediante fine-tuning supervisado para dos tareas de extraccion documental: generacion de JSON guiado por un esquema proporcionado y generacion del propio esquema a partir de la imagen del documento. La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica documentada es el uso de WiSE-FT (Weight-Space Ensembling for Fine-Tuning) con alpha=0.75, una tecnica que interpola linealmente los pesos del modelo ajustado y del modelo base para mitigar la perdida de capacidades generales tras el fine-tuning. El checkpoint corresponde a la escala de datos 1200 con una epoca, exportado como merge completo en bfloat16 y con un componente anotado como "LLM-only 96L" (presumiblemente 96 capas del decodificador de lenguaje), aunque la model card no aclara el significado exacto de esa anotacion ni si el codificador visual fue congelado durante el ajuste.

## Capacidades

- Extraccion de informacion estructurada: genera JSON a partir de imagenes de documentos, guiado por un esquema de campos proporcionado en el prompt.
- Induccion de esquema: infiere la estructura de campos de un documento sin esquema previo.
- Comprension de imagen y texto (image-text-to-text) mediante el pipeline multimodal heredado del modelo base.
- Procesamiento de documentos en vietnamita como idioma principal, con soporte secundario de ingles.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, modo thinking, audio ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema de campos (numero de factura, fecha, importe, NIF) y devuelve el JSON relleno, lo que permite alimentar sistemas de contabilidad sin OCR manual.
- Extraccion de datos de formularios administrativos: adecuado para procesar documentos oficiales vietnamitas con estructura variable, usando la tarea de induccion de esquema para descubrir los campos antes de extraerlos.
- Procesamiento por lotes en infraestructura modesta: con 2,21 mil millones de parametros en bf16 (unos 4,4 GB de pesos), cabe en GPUs de consumo de 8-12 GB de VRAM, lo que permite desplegar pipelines de digitalizacion en estaciones de trabajo sin clúster.
- Construccion de bases de datos documentales: conversion de archivos escaneados a registros JSON normalizados para su carga en sistemas de gestion documental o busquedas estructuradas.
- Prototipado de pipelines RAG sobre documentos: el JSON extraido puede indexarse y consultarse, usando el modelo como etapa de parsing previa a la recuperacion.
- Investigacion en extraccion de informacion multilingue: punto de partida para comparar estrategias de fine-tuning (WiSE-FT, merge de pesos) en tareas de document understanding de bajo recursos.
- Automatizacion de onboarding documental en banca o seguros en Vietnam: extraccion de campos de contratos y solicitudes con validacion posterior contra el esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,4-5 GB solo para pesos, mas el coste del codificador visual y la cache KV (dependiente de la longitud de contexto, no documentada).
- En cuantizacion de 8 bits: alrededor de 2,2-2,5 GB de pesos; en 4 bits, aproximadamente 1,2-1,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, L40S o A100/H100 para despliegues de alto throughput; cualquier GPU con 8 GB o mas deberia poder cargar el modelo en bf16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB el margen es ajustado y depende de la resolucion de imagen de entrada.
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con endpoints de Hugging Face, y previsiblemente vLLM o TGI si soportan la arquitectura qwen3_5; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise075-hires | 2,21 B | no disponible | vi, en | no disponible | OCR y extraccion documental en vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingue | no disponible | VLM generalista |
| Donut (clase base, ~0,2 B) | ~0,2 B | no disponible | multilingue | MIT (version original) | Document understanding y OCR estructurado |
| Florence-2-base | ~0,23 B | no disponible | en (principal) | MIT | Vision generalista con tareas de OCR y deteccion |

La comparacion con Donut y Florence-2 es orientativa por categoria de tarea (document understanding de bajo tamano); no se dispone de resultados comparativos de rendimiento publicados para este checkpoint.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio: no se puede asumir uso comercial permitido sin consultar al autor o al modelo base.
- El fine-tuning esta especializado en vietnamita; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en la extraccion de campos: los VLM pequenos pueden inventar valores cuando el documento es ilegible o el esquema no encaja; se recomienda validacion posterior contra el esquema.
- Entrenado con una sola epoca sobre un dataset de escala 1200: posible infraajuste o sobreajuste al dominio y formato de los documentos de entrenamiento.
- No se documentan sesgos conocidos, pero al derivar de un modelo base multilingue puede heredar sesgos de sus datos de preentrenamiento.
- Sin descargas ni evaluaciones de terceros: el checkpoint no ha sido validado de forma independiente.
- La model card es muy escueta y no especifica contexto maximo, resolucion de imagen soportada ni formato exacto de prompt, lo que complica su integracion en produccion sin pruebas previas.
- El componente "LLM-only 96L" sugiere que el ajuste pudo afectar solo al decodificador de lenguaje, pero no se detalla si el codificador visual conserva los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise075-hires
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen en GitHub: https://github.com/QwenLM/Qwen3.5
- Paper de WiSE-FT: https://arxiv.org/abs/2109.01903
