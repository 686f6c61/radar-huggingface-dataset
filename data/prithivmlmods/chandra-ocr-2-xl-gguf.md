# prithivMLmods/chandra-ocr-2-XL-GGUF

## Resumen

Chandra-OCR-2 es un modelo de OCR multimodal desarrollado por Datalab que convierte imagenes y PDFs en Markdown, HTML o JSON estructurado preservando la disposicion exacta del documento original (tablas, ecuaciones, formularios, diagramas). Este repositorio, publicado por prithivMLmods, ofrece una repack en formato GGUF del modelo base `datalab-to/chandra-ocr-2`, optimizada para inferencia local con llama.cpp y compatible con decodificacion especulativa mediante Multi-Token Prediction (MTP).

El modelo base cuenta con aproximadamente 4.326 millones de parametros (4,3B) y esta disenado para procesar documentos reales complejos: estados financieros, articulos cientificos, escaneos historicos y formularios multilingues. Segun la model card, alcanza un 85,9% en el benchmark olmocr y un 77,8% en la puntuacion multilingue, con mejoras notables en reconocimiento de escritura manual, reconstruccion de tablas con celdas combinadas y extraccion de ecuaciones matematicas.

Esta version GGUF es relevante porque permite ejecutar un OCR de ultima generacion en hardware de consumo, con cuantizaciones desde 1,68 GB (IQ2_XXS) hasta 5,52 GB (Q8_K_XL), e incluye la matriz de importancia (imatrix) para generar cuantizaciones de baja perplejidad. El repo tambien distribuye el proyector multimodal en BF16 (`mmproj`) necesario para el pipeline de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | Ingles (etiqueta del repo); la model card del modelo base menciona 90+ idiomas |
| Licencia | openrail |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj-bf16.gguf; imatrix.gguf |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de tipo image-text-to-text (pipeline `image-text-to-text`), con un proyector multimodal separado (`chandra-ocr-2.mmproj-bf16.gguf`, 676 MB) que traduce las caracteristicas visuales al espacio de tokens del modelo de lenguaje. El modelo integra Multi-Token Prediction (MTP): cabezas adicionales dentro de la arquitectura principal predicen varios tokens futuros en un solo forward pass, lo que habilita decodificacion especulativa sin necesidad de un modelo draft separado. Esta optimizacion es la que permite acelerar la inferencia local en llama.cpp.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card del modelo base menciona mejoras significativas respecto a Chandra 1 en reconocimiento de escritura manual, reconstruccion de tablas complejas, ecuaciones matematicas y extraccion de diagramas, pero no detalla el proceso de entrenamiento. El repo incluye un archivo `imatrix.gguf` (6,28 MB) generado mediante calibracion con importance matrix, que se usa como referencia para producir cuantizaciones IQ de baja perplejidad.

## Capacidades

- OCR de imagenes y PDFs con salida en Markdown, HTML o JSON estructurado.
- Preservacion de layout: reconstruccion de tablas (incluidas celdas combinadas), columnas multiples y documentos de gran formato.
- Reconocimiento de escritura manual.
- Extraccion de ecuaciones matematicas.
- Deteccion de elementos de formulario como casillas de verificacion.
- Generacion de descripciones de imagenes y extraccion de diagramas.
- Soporte multilingue segun la model card del modelo base (90+ idiomas), aunque el repo etiqueta solo ingles.
- Decodificacion especulativa mediante MTP para acelerar la inferencia local.
- Compatibilidad con llama.cpp, llama-cli, text-generation-inference y endpoints compatibles.
- Capacidad conversacional (etiqueta `conversational`).

## Casos de uso

- Digitalizacion de estados financieros: el modelo puede convertir informes anuales con tablas complejas y celdas combinadas en JSON estructurado para alimentar pipelines de analisis financiero, aprovechando su capacidad de reconstruccion de tablas.
- Procesamiento de articulos cientificos: extraccion de texto, ecuaciones y figuras de papers en PDF a Markdown, util para construir bases de conocimiento o repositorios de investigacion indexables.
- Automatizacion de formularios: deteccion de casillas de verificacion, campos y estructura de formularios multilingues para sistemas de gestion documental o back-office.
- Digitalizacion de archivos historicos: reconocimiento de escritura manual y escaneos de baja calidad en bibliotecas y archivos, con salida estructurada para catalogacion.
- Pipeline de RAG documental: conversion de PDFs corporativos a Markdown/JSON limpio que alimenta sistemas de recuperacion aumentada, manteniendo la estructura semantica del documento.
- Extraccion de diagramas y figuras: generacion de descripciones y extraccion de diagramas en documentacion tecnica, manuales o patentes.
- Procesamiento local sin conexion: despliegue en hardware de consumo mediante llama.cpp con cuantizaciones IQ4_XS o Q4_K_XL para entornos con requisitos de privacidad o sin acceso a API.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| olmocr | 85,9% | Segun la model card del modelo base |
| Puntuacion multilingue | 77,8% | +12% respecto a Chandra 1 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible para esta repack GGUF. Los datos anteriores corresponden al modelo base `datalab-to/chandra-ocr-2` y no necesariamente reflejan el rendimiento de las cuantizaciones concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con IQ2_XXS/IQ3_XS, 3-4 GB con IQ4_XS/Q4_K_XL, 4-5 GB con Q5_K_XL/Q6_K_XL y 6-7 GB con Q8_K_XL, sumando el proyector multimodal (~676 MB en BF16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cualquier GPU con 6-8 GB de VRAM puede ejecutar cuantizaciones IQ4 o Q4_K_XL.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o superiores usando cuantizaciones de 4 a 6 bits.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama (via GGUF), text-generation-inference (endpoints compatibles), vLLM (mencionado para el modelo base en la model card).
- Latencia y throughput: no disponible. La decodificacion especulativa MTP reduce la latencia respecto a la inferencia estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandra-ocr-2 (GGUF, este repo) | 4,3B | No disponible | 85,9% olmocr; 77,8% multilingue | openrail | Hugging Face |
| Chandra 1 | No disponible | No disponible | Base de referencia (-12% multilingue respecto a v2) | No disponible | Hugging Face (Datalab) |
| Otros OCR multimodales (p. ej. modelos tipo Nougat, Donut) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La etiqueta del repo indica solo ingles, aunque la model card del modelo base menciona 90+ idiomas; verificar el rendimiento real en castellano antes de usarlo en produccion.
- Las cuantizaciones IQ2 e IQ3 tienen perdida de calidad notable segun la propia model card; para produccion se recomienda IQ4_XS, Q4_K_XL o superiores.
- Riesgo de alucinacion en documentos de baja calidad, escaneos degradados o escritura manual dificil; validar salidas en pipelines criticos.
- Licencia openrail: revisar los terminos del enlace de licencia del modelo base antes de uso comercial; no es una licencia permisiva sin restricciones.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- La repack GGUF no incluye garantia de equivalencia numerica con el modelo base en BF16; las cuantizaciones pueden afectar a la precision en tablas y ecuaciones.
- El proyector multimodal (`mmproj`) debe descargarse por separado; sin el, el modelo no procesa imagenes.
- El tamano del repo (38,5 GB) incluye todas las cuantizaciones; descargar solo los archivos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/chandra-ocr-2-XL-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
- Archivo de cuantizacion recomendado (IQ4_XS): https://huggingface.co/prithivMLmods/chandra-ocr-2-IQ-GGUF/blob/main/chandra-ocr-2.IQ4_XS.gguf
- Proyector multimodal: https://huggingface.co/prithivMLmods/chandra-ocr-2-IQ-GGUF/blob/main/chandra-ocr-2.mmproj-bf16.gguf
- Matriz de importancia: https://huggingface.co/prithivMLmods/chandra-ocr-2-IQ-GGUF/blob/main/chandra-ocr-2.imatrix.gguf
