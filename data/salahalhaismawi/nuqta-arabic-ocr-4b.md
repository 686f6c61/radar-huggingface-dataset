# SalahALHaismawi/Nuqta-Arabic-OCR-4B

## Resumen
Nuqta-Arabic-OCR 4B es un modelo de vision-lenguaje de pesos abiertos especializado en OCR de arabe, developed por Salah AlHaismawi (con Mohamed Saleh Tulib y Ahmed ElSayed Mohamed Ibrahim como contribuidores) y construido como un finetune de Qwen/Qwen3.5-4B. Convierte escaneos, fotos y PDFs en arabe (libros, documentos oficiales, articulos, tablas, formularios, DNI y pasaportes) en texto limpio o Markdown con tablas HTML, respetando el orden de lectura y copiando el tashkeel impreso en la pagina sin anadirlo apenas.

El problema que resuelve es la baja fidelidad del OCR arabe generico: los modelos multimodales generalistas y los OCR comerciales introducen diacriticos inventados, desordenan tablas mixtas y fallan en documentos oficiales. Nuqta declara 0,16 diacriticos inventados por cada 100 letras en texto sin vocalizar, CER de 0,106 en KITAB-Bench y MARS de 82,8 en Misraj-DocOCR, y puede desplegarse on-premises sobre una GPU de 16 GB, evitando que documentos sensibles salgan de la red.

Tiene ~4B de parametros, licencia Apache-2.0, soporte de imagenes de hasta 2,4 megapixeles en entrenamiento, artifact de GGUF para llama.cpp y una libreria propia (`pip install nuqta-ocr`) que anade proteccion frente a bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (Qwen/Qwen3.5-4B) con codificador de imagen y decodificador de texto, entrada image-text-to-text |
| Parametros totales | 4B (segun nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (referencia); GGUF mediante llama.cpp (variantes no detalladas) |
| Idiomas soportados | arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio Nuqta-Arabic-OCR-4B-GGUF |

## Arquitectura y entrenamiento
Es un finetune de Qwen/Qwen3.5-4B para la tarea image-text-to-text aplicada a OCR arabe. El modelo procesa imagenes de pagina y genera texto o Markdown en orden de lectura, con tablas en HTML y celdas combinadas, y con lectura de campos de tarjetas de identidad y pasaportes incluyendo validacion del digito de control ICAO del MRZ.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Si indica que el tamano de entrada de entrenamiento es de 2,4 megapixeles y que las paginas se reescalan a ese tamano (las recortes de linea y palabra se leen tal cual). Tambien reporta que no hay solapamiento con los conjuntos de evaluacion de DNI y pasaportes retenidos, y que el modelo presenta practicamente sin bucles de repeticion. La libreria `nuqta-ocr` incorpora ademas un guard de bucles.

## Capacidades
- OCR de texto impreso y manuscrito en arabe, incluyendo tashkeel (diacriticos) y diacritizacion fiel al original.
- Salida en texto plano o Markdown, con tablas convertidas a HTML respetando el orden de dibujo (izquierda-derecha o derecha-izquierda) y celdas combinadas.
- Reconocimiento de tablas y reconstruccion de estructura (benchmark TEDS).
- Extraccion de campos estructurados de DNI y pasaportes, con validacion ICAO del MRZ.
- Conversion de PDF y fotos escaneadas a Markdown.
- Capacidad conversacional declarada en los tags del modelo.
- Procesamiento on-premises sin salida de documentos a terceros.
- No hay informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Digitalizacion de libros y articulos academicos en arabe: se pasa cada pagina como imagen al modelo y se obtiene Markdown con orden de lectura correcto, manteniendo el tashkeel original de ediciones vocalizadas y evitando la insercion de diacriticos espurios (0,16 por 100 letras en texto sin vocalizar).
- Gestion documental de administraciones publicas: conversion de PDFs escaneados y formularios oficiales a texto estructurado sobre infraestructura propia, sin enviar documentos fuera de la red gracias a la licencia Apache-2.0 y al despliegue en GPU de 16 GB.
- Extraccion de datos de DNI y pasaportes en procesos de onboarding o control de fronteras: el modelo devuelve campo a campo con 85,7 % de acierto en DNI reales y 87,2 % en pasaportes, y valida el digito de control ICAO del MRZ para marcar lecturas sospechosas.
- Procesamiento de tablas en documentos de investigacion: las paginas con tablas se convierten a HTML con TEDS 76,1 y orden de columnas correcto en el 98 % de las tablas mixtas direccionales renderizadas, lo que permite ingestarlos en pipelines RAG o en hojas de calculo.
- Ingesta para sistemas RAG en arabe: el modelo alimenta un pipeline de chunking en Markdown limpio, mejorando la recuperacion respecto a OCR generalista que degrada el texto con diacriticos inventados y desorden de bloques.
- Zurcos de atencion al cliente con backlog escaneado: procesamiento por lotes de contratos, justificantes o expedientes con vLLM a unos 1,8 segundos por pagina de documento en bf16, suficiente para volumenes medios en una unica GPU.
- Digitalizacion de manuscritos y libretas de campo: el modelo esta entrenado y etiquetado para handwriting arabe, lo que permite convertir notas manuscritas a texto con revision humana posterior.
- Trazabilidad y archivado legal: despliegue local con `nuqta-ocr` en entornos sin conexion usando los builds GGUF y llama.cpp en portatiles o equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (sin verificar):

| Conjunto | Metrica | Nuqta-Arabic-OCR 4B | Referencias declaradas | Fuente |
|---|---|---|---|---|
| KITAB-Bench (OCR, 13 datasets) | CER macro (recommended input size) | 0,106 | Gemini-2.0-Flash 0,13; AIN-7B 0,20; GPT-4o 0,31; 0,111 con imagenes tal cual | KITAB-Bench |
| Misraj-DocOCR | CER | 0,121 | no disponible en la informacion | Misraj-DocOCR / Baseer |
| Misraj-DocOCR | chrF | 89,4 | no disponible en la informacion | Misraj-DocOCR / Baseer |
| Misraj-DocOCR | TEDS (tablas) | 76,1 | no disponible en la informacion | Misraj-DocOCR / Baseer |
| Misraj-DocOCR | MARS | 82,8 (81,0 con imagenes tal cual) | Baseer v2 77,8; Gemini-2.5-Pro 70,8; GPT-5 54,8 | Misraj-DocOCR / Baseer |

Notas de metodologia declaradas: la puntuacion en KITAB-Bench se hizo con el codigo de evaluacion original de KITAB-Bench; para Misraj-DocOCR se siguio la receta del paper de Baseer (seccion 7.1) sobre ese mismo codigo, ya que Misraj no publico su codigo de evaluacion. Las cifras de los competidores provienen de sus cifras publicadas.

## Requisitos de hardware
- GPU de 16 GB suficiente en bf16 para servir el modelo, con un consumo aproximado de 1,8 segundos por pagina de documento en vLLM con batching.
- Tarjetas objetivo razonables: RTX 4080/4090 (16-24 GB), A10G, A100 40/80 GB, H100. Tarjetas de 8 GB no son suficientes en bf16, pero deberian poder usar las versiones GGUF en llama.cpp (tamano de cuantizacion no detallado).
- Despliegue local sin GPU: builds GGUF para llama.cpp en el repositorio Nuqta-Arabic-OCR-4B-GGUF.
- Frameworks de despliegue: transformers, vLLM y llama.cpp (via GGUF); la libreria `nuqta-ocr` actua como capa de uso y anade guard de bucles.
- Repositorio de pesos: 9,8 GB (incluye el modelo en safetensors y artefactos adicionales).

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | CER KITAB-Bench | MARS Misraj-DocOCR | Disponibilidad |
|---|---|---|---|---|---|
| Nuqta-Arabic-OCR 4B | 4B | Apache-2.0 | 0,106 (recommended size) / 0,111 (as given) | 82,8 (81,0 as given) | Open weights (HF, GGUF) |
| Gemini-2.5-Pro | no disponible | propietaria | no disponible | 70,8 | API |
| GPT-5 / GPT-4o | no disponible | propietaria | 0,31 (GPT-4o) | 54,8 (GPT-5) | API |
| Baseer v2 | no disponible | no disponible | no disponible | 77,8 | no disponible |
| AIN-7B | 7B | no disponible | 0,20 | no disponible | no disponible |

Numeros tomados de las cifras publicadas y de los resultados declarados por Nuqta. No hay datos publicados en la informacion disponible para comparar contexto, latencia o coste de despliegue de los modelos alternativos.

## Limitaciones y advertencias
- Los benchmarks son resultados propios del autor y aparecen como no verificados en el model-index; no se han reproducido de forma independiente en la informacion disponible.
- Modelo especializado en arabe (tag `ar`): no hay soporte declarado de otros idiomas ni se recomienda su uso para OCR multilingue.
- Longitud de contexto y behavior en documentos largos (multiples paginas por llamada) no estan documentados.
- El rendimiento en OCR depende del tratamiento de la imagen: el autor declara diferencias entre `recommended input size` (2,4 MP) e `images as given` (0,111 frente a 0,106 en KITAB-Bench; 81,0 frente a 82,8 en Misraj-DocOCR).
- Riesgo de alucinacion presente en toda tarea de vision-lenguaje: aunque el sesgo de inventar tashkeel es muy bajo (0,16/100 letras), no se documentan tasas de error por tipo de documento o por calidad de escaneo.
- DNI y pasaportes: aunque no hay solapamiento de entrenamiento en los conjuntos retenidos, el 85,7 % / 87,2 % de campos correctos implica revisión humana obligatoria en entornos regulados.
- No hay informacion sobre sesgos demograficos, dialectales ni de documento historico.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de redistribucion de datos de terceros de los modelos base y datasets de entrenamiento no estan detalladas en la informacion disponible.
- El tratamiento de documentos sensibles debe ajustarse a la normativa aplicable (RGPD en Espana), aunque el despliegue on-premises ayuda a cumplirla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- GGUF: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B-GGUF
- Modelo hermano 0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Coleccion Nuqta OCR: https://huggingface.co/collections/SalahALHaismawi/nuqta-ocr-6ad4af255195b706ac93d1d4
- Demo (Space): https://huggingface.co/spaces/SalahALHaismawi/Nuqta-Arabic-OCR
- Web del proyecto: https://salahalhaismawi.github.io/nuqta-ocr/
- Codigo y benchmark: https://github.com/SalahAlHaismawi/nuqta-ocr
- Paper (arXiv:2612.03484): https://arxiv.org/abs/2612.03484
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Tabla de resultados Misraj (septiembre 2026): https://misraj.ai/en/blogs/baseer-arabic-document-ocr-vlm-misraj
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
