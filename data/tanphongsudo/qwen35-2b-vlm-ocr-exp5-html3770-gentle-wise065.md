# tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-wise065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-wise065` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, desarrollado por el usuario tanphongsudo. Se trata de un modelo de vision-lenguaje (VLM) orientado a la extraccion estructurada de documentos en vietnamita, especificamente para dos tareas: extraccion de JSON guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El modelo se distribuye como un checkpoint fusionado (merged) en precision de 16 bits (`bfloat16`), con un total de 2.213.241.664 parametros.

El modelo parte de la arquitectura de Qwen3.5-2B, que combina un codificador visual con un decodificador de lenguaje de tipo transformer, y ha sido especializado mediante un ajuste fino supervisado con atencion de bajo rango (LoRA con r=16) sobre un conjunto de datos de documentos HTML y vietnamitas. La nomenclatura del checkpoint (exp5, html3770, gentle-wise065) indica una configuracion experimental concreta: tasa de aprendizaje 8e-5, weight decay 0.10, dropout 0.10, semilla 2026, fusion con alpha=0.65 y soporte nativo de hasta 16.78 megapixeles de resolucion de imagen.

Su relevancia radica en que aborda una tarea practica y poco cubierta por los modelos generalistas: la conversion de documentos visuales en vietnamita a estructuras JSON validadas segun un esquema predefinido, lo que resulta util para pipelines de digitalizacion de facturas, formularios y documentos administrativos. Al estar basado en un modelo de solo 2B parametros, es desplegable en hardware modesto, aunque su especializacion estrecha limita su uso fuera del dominio de extraccion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-2B: codificador visual + decodificador de lenguaje |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en bfloat16; se puede cuantizar a GGUF/AWQ mediante herramientas externas, no documentado por el autor) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un modelo de vision-lenguaje que empareja un codificador de imagenes con un decodificador de lenguaje autorregresivo de tipo transformer. El ajuste fino se realizo sobre el checkpoint fusionado (`merged`) del modelo base fijado en la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, y se exporto en `bfloat16`. La configuracion de entrenamiento documentada por el autor es: LoRA con rango r=16, tasa de aprendizaje 8e-5, weight decay 0.10, dropout 0.10, semilla 2026, fusion con alpha=0.65, y entrenamiento sobre un dataset denominado HTML30+V2 con 3770 ejemplos. El autor indica que el ajuste fue "llm_only", es decir, que solo se actualizaron los pesos del decodificador de lenguaje y no el codificador visual.

Una innovacion tecnica destacable es el soporte nativo de imagenes de hasta 16.78 megapixeles, lo que permite procesar documentos escaneados de alta resolucion sin perdida de detalle en el texto. El modelo esta especializado en dos subtareas de extraccion estructurada: la generacion de JSON guiada por un esquema proporcionado en la entrada, y la induccion de esquema (inferir la estructura JSON a partir del documento sin esquema previo). No se documentan detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a partir de imagenes de documentos.
- Conversion de documentos visuales a JSON validado segun un esquema proporcionado (schema-guided JSON extraction).
- Induccion de esquema: inferencia de la estructura JSON a partir del documento sin esquema previo.
- Procesamiento de imagenes de alta resolucion (hasta 16.78 MP) para OCR y extraccion de texto.
- Capacidades multilingues limitadas a vietnamita e ingles.
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso explicito.
- No se documenta modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de facturas y recibos en vietnamita: el modelo recibe la imagen del documento y un esquema JSON con los campos a extraer (numero de factura, fecha, importe, proveedor), devolviendo un JSON estructurado listo para insertar en un sistema de contabilidad.
- Extraccion de datos de formularios administrativos: adecuado para procesar formularios escaneados de alta resolucion gracias al soporte nativo de hasta 16.78 MP, preservando la legibilidad de campos pequenos.
- Induccion de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento y generar un JSON con los campos detectados, util para exploracion inicial de corpus documentales.
- Pipeline de ingestion documental en empresas vietnamitas: al ser un modelo de 2B parametros, puede desplegarse en infraestructura modesta y procesar lotes de documentos en paralelo con coste reducido.
- Enriquecimiento de bases de datos documentales: conversion de archivos PDF escaneados a registros JSON estructurados para su indexacion y busqueda posterior.
- Prototipado rapido de sistemas de OCR estructurado: el modelo sirve como componente base para validar la viabilidad de un pipeline de extraccion antes de invertir en modelos mayores o en anotacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para los pesos (2,21 mil millones de parametros a 2 bytes por parametro), mas el coste del codificador visual y las activaciones, que puede elevar el total a 6-8 GB segun la resolucion de imagen.
- Cuantizacion a 8 bits: aproximadamente 2,5-3 GB de pesos; a 4 bits: aproximadamente 1,5-2 GB, aunque el autor no distribuye versiones cuantizadas.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100 para despliegues de produccion; tambien cabe en GPUs consumer de gama media como RTX 4070 (12 GB) o RTX 3060 (12 GB) en bfloat16.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM para inferencia en bfloat16.
- Opciones de despliegue: transformers (libreria indicada por el autor), vLLM y TGI para servir el modelo con el pipeline `image-text-to-text`; llama.cpp y Ollama requeririan conversion a GGUF no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp5 | 2,21 B | no disponible | vi, en | no disponible | Extraccion documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingue | no disponible | VLM generalista |
| Qwen2.5-VL-3B | ~3 B | 32k (tipico) | multilingue | Apache 2.0 (tipico) | VLM generalista con OCR |
| Donut (base) | ~200 M | no disponible | en (principalmente) | MIT (tipico) | Extraccion documental |

La comparativa con Qwen2.5-VL-3B y Donut se ofrece como referencia de categoria; los datos de contexto y licencia de esos modelos no proceden de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards. El modelo ajustado se distingue por su especializacion en vietnamita y en las dos tareas de extraccion estructurada, a costa de una menor generalidad frente a los VLM generalistas.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para extraccion documental en vietnamita; su rendimiento en otras tareas o idiomas puede degradarse notablemente.
- Idiomas limitados: solo se declaran vietnamita e ingles; no hay soporte documentado para castellano ni otras lenguas.
- Licencia no disponible: no se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente con documentos de baja calidad o esquemas ambiguos; se recomienda validacion posterior contra el esquema.
- Sin benchmarks publicados: no hay datos objetivos de precision, recall ni exactitud en la extraccion, por lo que su calidad debe evaluarse empiricamente antes de adoptarlo.
- Sin versiones cuantizadas oficiales: el autor solo distribuye el checkpoint fusionado en bfloat16, lo que limita el despliegue en hardware muy restringido sin trabajo adicional de conversion.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar el procesamiento de documentos muy extensos o conversaciones largas.
- Modelo con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
