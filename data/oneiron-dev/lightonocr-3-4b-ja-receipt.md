# oneiron-dev/LightOnOCR-3-4B-ja-receipt

## Resumen

LightOnOCR-3-4B-ja-receipt es un ajuste fino (fine-tune) en BF16 de tipo merged del modelo base lightonai/LightOnOCR-3-4B, desarrollado por Oneiron (oneiron-dev) y publicado bajo licencia Apache-2.0. Su proposito es leer directamente desde imagenes tanto recibos minoristas japoneses como facturas cualificadas japonesas (適格請求書) y convertirlos en JSON estricto con los campos issuer, t_number, date, total, tax, taxable_10, tax_10, taxable_8, tax_8 e items, sin necesidad de un motor OCR separado.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4,5 mil millones) y una arquitectura basada en qwen3_5 (vision-language model), segun los metadatos del Hub. Se distribuye en formato safetensors con un tamano de repositorio de 9,1 GB. El contexto maximo no esta especificado en la informacion disponible.

Su relevancia radica en que cierra la brecha en facturas cualificadas japonesas: en el conjunto de evaluacion retenido BizDocVQA (n=114 facturas fiscales japonesas) eleva el acierto exacto de todos los campos criticos del 0,9% al 74,56%, con un 99,12% de exactitud en t_number y date, manteniendo un rendimiento competitivo en recibos minoristas del mundo real (JaWildText TEST, 49,40% ACR). Ademas incluye un calibrador de Python puro para conformal prediction mediante Learn-Then-Test (LTT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basada en qwen3_5 (tag: qwen3.5) |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16 merged); no se documentan otras cuantizaciones |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lightonai/LightOnOCR-3-4B |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune merged en BF16 de lightonai/LightOnOCR-3-4B, un vision-language model basado en la arquitectura Qwen 3.5, orientado a tareas de OCR y extraccion de informacion clave (KIE) sobre documentos. La tarea objetivo es la conversion directa de imagenes de recibos y facturas japonesas a JSON estricto con un esquema de campos fijo (issuer, t_number, date, total, tax, taxable_10, tax_10, taxable_8, tax_8, items), sin pipeline OCR intermedio.

Los datasets citados en la model card son llm-jp/jawildtext (recibos japoneses del mundo real) y raihan-js/invoice-check-jp (facturas japonesas). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion tecnica destacable es la inclusion de un calibrador congelado en Python puro (receipt_calibrator_v1.json y calibrate_receipt.py) que aplica conformal prediction mediante Learn-Then-Test (LTT) en la misma pasada de vLLM usando top_logprobs = 5. Este mecanismo permite certificar cobertura de campos con control empirico de error (0,67% de error empirico con una cota del 1% LTT). El modelo admite dos modos de vision: 1-View (pagina completa) para facturas fiscales y 2-View (imagen completa mas recorte ampliado de la cabecera) para recibos minoristas.

## Capacidades

- Extraccion de informacion clave (KIE) de recibos japoneses y facturas cualificadas japonesas (適格請求書) a JSON estricto.
- Generacion de JSON con esquema fijo: issuer, t_number, date, total, tax, taxable_10, tax_10, taxable_8, tax_8, items.
- Lectura de numeros de registro T de 13 digitos con validacion de checksum NTA Mod-9 (99,09% de validez de checksum en predicciones no nulas).
- Desglose de tipos impositivos japoneses del 10% y del 8% (taxable_10, tax_10, taxable_8, tax_8).
- Procesamiento de imagenes de documentos con dos modos de vista: 1-View (pagina completa) y 2-View (pagina completa mas recorte ampliado de cabecera).
- Decodificacion estructurada JSON en vLLM con esquema estricto.
- Calibracion conforme con Learn-Then-Test (LTT) para certificar cobertura de campos con control de error.
- Capacidades multilingues limitadas a japones e ingles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Digitalizacion masiva de recibos minoristas japoneses: el modelo procesa imagenes de recibos en modo 2-View (imagen completa mas recorte de cabecera) para leer logotipos de tienda y cabeceras de sucursal con precision, generando JSON con total, fecha e impuestos (99,40% de exactitud en total y 98,20% en fecha en JaWildText TEST).
- Gestion de facturas cualificadas japonesas: en modo 1-View extrae t_number, date, taxable_10 y taxable_8 con un 74,56% de acierto exacto en todos los campos criticos y un 99,12% en t_number, lo que lo hace adecuado para sistemas de contabilidad que requieren el numero de registro T.
- Automatizacion de contabilidad y presentacion de impuestos: el desglose de tipos impositivos del 10% y 8% permite alimentar directamente sistemas de calculo de IVA japones sin post-procesado manual.
- Procesamiento en produccion con control de calidad calibrado: el calibrador LTT incluido certifica un 44,78% de cobertura de campos criticos con un 0,67% de error empirico, permitiendo derivar automaticamente los campos no certificados a revision humana.
- Despliegue en una unica GPU de 24 GB: con vLLM en BF16 y decodificacion JSON estructurada, el modelo alcanza 3,2031 rec/s en facturas (c=16) y 2,8771 rec/s en recibos (c=16) en una RTX 4090, adecuado para pipelines de alto volumen.
- Integracion en sistemas de document AI: al no requerir un motor OCR separado y devolver JSON estricto con esquema fijo, se integra directamente en pipelines de ingestion documental y ERPs.
- Extraccion de items de linea: el campo items del esquema permite recuperar el detalle de productos de cada recibo o factura para analitica de gasto.

## Benchmarks y rendimiento

Resultados retenidos en una RTX 4090 (vLLM BF16, esquema JSON estricto, temperature = 0, VRAM pico 20492 MiB), run JO-155b-lo4b-heldout-bizdoc-test-cert:

| Modelo | Licencia | BizDocVQA ACR (n=114) | BizDocVQA t_number | JaWildText TEST ACR (n=500) | TEST 1% LTT cov (err) | TEST c=16 rec/s |
|---|---|---:|---:|---:|---:|---:|
| oneiron-dev/Qwen3.5-4B-ja-receipt (1-View) | Apache-2.0 | 0,9% (1/114) | 2,6% | 48,8% (244/500) | 34,6% (0,6%) | 3,11 |
| oneiron-dev/LightOnOCR-3-4B-ja-receipt (este modelo) | Apache-2.0 | 74,56% (85/114) | 99,12% (113/114) | 49,40% (247/500) | 44,78% (0,67%) | 2,88 |

Desglose por campo en conjuntos retenidos:

| Split retenido | Modo | Parse OK | Todos criticos | issuer | date | total | tax | t_number | taxable_10 | taxable_8 | c=16 rec/s medio (dispersion) | c=1 rec/s mediano (dispersion) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BizDocVQA (n=114) | 1-View | 113/114 | 74,56% | — | 99,12% | — | — | 99,12% | 80,53% | 92,11% | 3,2031 (1,73%) | 0,5399 (0,01%) |
| JaWildText TEST (n=500) | 2-View | 500/500 | 49,40% | 52,00% | 98,20% | 99,40% | 96,35% | — | — | — | 2,8771 (0,66%) | 0,5031 (2,07%) |

Datos adicionales: 113/114 JSON validos en BizDocVQA, 99,09% de checksum NTA Mod-9 valido (109/110 predicciones no nulas), y calibracion LTT single_pass_plv con 892/1992 slots criticos certificados (44,78%) y 6 errores en 892 slots aceptados (0,67%).

## Requisitos de hardware

- VRAM estimada para inferencia: 20492 MiB de pico en BF16 con vLLM (segun la model card, medido en RTX 4090). No se documentan estimaciones para cuantizaciones de menor precision.
- GPU recomendadas: una unica GPU de 24 GB (RTX 4090) es suficiente para BF16 con vLLM y esquema JSON estricto.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con VRAM pico de 20492 MiB.
- Opciones de despliegue: vLLM (metodo validado en la model card, con decodificacion JSON estructurada y top_logprobs = 5 para el calibrador). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: en RTX 4090, BizDocVQA a c=16: 3,2031 rec/s (dispersion 1,73%); a c=1: 0,5399 rec/s (dispersion 0,01%). JaWildText TEST a c=16: 2,8771 rec/s (dispersion 0,66%); a c=1: 0,5031 rec/s (dispersion 2,07%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BizDocVQA ACR | JaWildText TEST ACR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt (este modelo) | ~4,5B | No disponible | 74,56% | 49,40% | Apache-2.0 | Hugging Face |
| oneiron-dev/Qwen3.5-4B-ja-receipt | No disponible | No disponible | 0,9% | 48,8% | Apache-2.0 | Hugging Face |
| lightonai/LightOnOCR-3-4B (modelo base) | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

El modelo supera a su predecesor de Oneiron en facturas cualificadas japonesas (74,56% frente a 0,9%) y mejora ligeramente en recibos minoristas (49,40% frente a 48,8%), con una cobertura LTT del 44,78% frente al 34,6%. No se dispone de datos de rendimiento del modelo base en los mismos conjuntos.

## Limitaciones y advertencias

- Riesgo de alucinacion en campos no presentes o ilegibles en la imagen: aunque el 99,12% de t_number y date son exactos en BizDocVQA, el acierto en todos los campos criticos simultaneamente es del 74,56%, por lo que conviene usar el calibrador LTT para derivar campos no certificados a revision humana.
- Rendimiento limitado en recibos minoristas del mundo real: el ACR en JaWildText TEST es del 49,40%, con un 52,00% en el campo issuer, lo que indica dificultades con logotipos y cabeceras.
- Cobertura calibrada parcial: el gate LTT al 1% solo certifica el 44,78% de los slots criticos; el resto no esta garantizado.
- Idiomas limitados a japones e ingles; no se documenta soporte para otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia (atribucion y aviso de cambios).
- Dependencia de vLLM y decodificacion JSON estructurada para los resultados reportados; el rendimiento puede variar con otros motores de inferencia.
- El modelo esta especializado exclusivamente en recibos y facturas japonesas; no es un VLM de proposito general.
- Fecha de creacion del repositorio: 14 de diciembre de 2026; el modelo es reciente y cuenta con 30 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Modelo predecesor: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Sitio del autor: https://oneiron.dev
- Dataset llm-jp/jawildtext: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset raihan-js/invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
