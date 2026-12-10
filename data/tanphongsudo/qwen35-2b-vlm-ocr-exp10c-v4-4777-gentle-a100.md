# tanphongsudo/qwen35-2b-vlm-ocr-exp10c-v4-4777-gentle-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp10c-v4-4777-gentle-a100` es un ajuste fino (fine-tune) de tipo vision-language model (VLM) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario tanphongsudo en Hugging Face. Su proposito concreto es la extraccion estructurada de documentos vietnamitas, combinando reconocimiento optico de caracteres (OCR) con generacion de JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El modelo se distribuye como un merge en 16 bits (`bfloat16`), es decir, pesos fusionados listos para inferencia con la libreria `transformers`.

Con 2.213.241.664 parametros totales (aproximadamente 2,2 mil millones) y un tamano de repositorio de 4,4 GB, se posiciona en la gama de modelos pequenos orientados a tareas especificas de documento. El pipeline declarado es `image-text-to-text` y los idiomas soportados segun la model card son vietnamita (`vi`) e ingles (`en`). Es relevante para desarrolladores que necesitan extraer datos estructurados de documentos escaneados en vietnamita con un modelo ligero, aunque su naturaleza de experimento (nombre con sufijos `exp10c-v4-4777-gentle-a100`) y la ausencia de benchmarks publicos exigen cautela antes de usarlo en produccion.

La informacion disponible es limitada: no hay licencia declarada, no hay resultados de benchmarks y no se detalla la composicion del dataset de entrenamiento. La model card se limita a indicar el modelo base, la revision fijada (`15852e8c16360a2fea060d615a32b45270f8a8fc`), el tipo de exportacion (`merged`) y una nota sobre la configuracion del candidato final (S0, 16.78MP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aprox. 2,2 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en `bfloat16` (merged 16-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (`vi`) e ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLM `Qwen/Qwen3.5-2B`, del que hereda la arquitectura multimodal (procesamiento de imagen y texto) y el tokenizador. El autor lo distribuye como un merge en `bfloat16`, lo que implica que los pesos del adaptador se han fusionado con los del modelo base para producir un checkpoint unico listo para inferencia. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La model card menciona una configuracion de candidato final con la etiqueta `exp10c-v4-4777-gentle-a100` y una resolucion de imagen de 16.78MP (S0), lo que sugiere un entrenamiento orientado a documentos de alta resolucion. El sufijo `r16` en las notas apunta probablemente a un rango LoRA de 16, aunque no se confirma explicitamente el metodo de ajuste. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y extraccion de informacion a partir de imagenes de documentos (pipeline `image-text-to-text`).
- OCR y reconocimiento de texto en documentos vietnamitas.
- Extraccion estructurada de documentos en formato JSON guiado por esquema (Schema-Guided JSON).
- Induccion de esquema (Schema Induction): generacion de un esquema a partir de un documento sin esquema previo.
- Soporte bilingue vietnamita-ingles segun la model card.
- Conversacional (tag `conversational`), apto para interacciones multi-turno.
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de datos de facturas vietnamitas: el modelo recibe la imagen de una factura y devuelve un JSON con campos como numero de factura, fecha, importe e impuestos, siguiendo un esquema predefinido.
- Digitalizacion de formularios administrativos: conversion de formularios escaneados en vietnamita a registros estructurados para su volcado en bases de datos.
- Procesamiento de recibos y tickets de compra: extraccion automatica de lineas de detalle, totales y datos del comercio en un pipeline de contabilidad.
- Induccion de esquema para documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos relevante a partir del documento, util para catalogar lotes heterogeneos.
- Enriquecimiento de archivos documentales: extraccion de metadatos clave (fechas, entidades, referencias) de documentos escaneados para indexacion y busqueda.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 2,2 mil millones de parametros, puede desplegarse en una sola GPU consumer para pruebas de concepto de OCR estructurado en vietnamita.
- Preprocesamiento para pipelines de RAG: conversion de documentos escaneados en vietnamita a JSON estructurado que alimente un sistema de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4,5 GB solo para pesos (2,2 mil millones de parametros x 2 bytes), mas memoria para el procesador de vision, cache KV y overhead, lo que situa el uso real en torno a 6-8 GB segun la resolucion de imagen y la longitud de contexto.
- GPU recomendadas: tarjetas con al menos 12-16 GB de VRAM para trabajar con comodidad en `bfloat16` (RTX 4080, RTX 4090, L4, A10); A100 o H100 no son necesarias por tamano, aunque el sufijo del nombre (`a100`) sugiere que el entrenamiento se realizo en A100.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se gestione la resolucion de imagen (16.78MP es elevada y aumenta el uso de memoria del encoder visual).
- Opciones de despliegue: `transformers` (libreria declarada), y previsiblemente vLLM o TGI si el soporte de Qwen3.5-VL esta disponible en esas herramientas; no se confirma soporte de llama.cpp u Ollama para la parte multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp10c-v4-4777-gentle-a100 | 2,2 mil millones | No disponible | No disponible | VLM OCR y extraccion de documentos en vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | 2,2 mil millones | No disponible | No disponible | VLM generalista multilingue |
| Qwen2.5-VL-3B | 3 mil millones (aprox.) | No disponible en esta ficha | Apache 2.0 (segun publicaciones de Qwen) | VLM generalista con OCR multilingue |
| Donut (base) | ~200 millones | No disponible | MIT (segun publicaciones de Clova AI) | OCR y extraccion de documentos sin OCR externo |

La comparativa con Qwen2.5-VL-3B y Donut se ofrece como referencia de categoria; los datos de licencia y contexto de esos modelos no proceden de la informacion proporcionada en esta busqueda y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido; es un riesgo legal relevante antes de integrarlo en produccion.
- El modelo es un experimento de ajuste fino con nombre que incluye identificadores de ejecucion (`exp10c-v4-4777-gentle-a100`); no hay evidencia de validacion independiente ni benchmarks publicados.
- El alcance linguistico declarado es vietnamita e ingles; el rendimiento en otros idiomas no esta garantizado.
- La extraccion estructurada puede producir JSON invalido o campos alucinados si el documento de entrada es de baja calidad, esta rotado o contiene ruido; se recomienda validacion de esquema posterior.
- La resolucion de imagen de entrenamiento (16.78MP) es elevada; imagenes muy grandes o muy pequenas pueden degradar el rendimiento y aumentar el consumo de memoria.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- No se confirma soporte en herramientas de inferencia populares (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay senales de adopcion ni de mantenimiento por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp10c-v4-4777-gentle-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
