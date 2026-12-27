# Xylolabs/granite-docling-v2-2b-QC

## Resumen

Granite Docling V2 2B es un modelo de vision-lenguaje compacto de 2.000 millones de parametros desarrollado por el equipo Docling de IBM, disenado para convertir imagenes de paginas en DocLang, un lenguaje de marcado que registra tipo, posicion y orden de lectura de cada elemento junto con su contenido. Esta ficha corresponde a Xylolabs/granite-docling-v2-2b-QC, una cuantizacion de ese modelo empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm, distribuida por Xylolabs como proyecto comunitario independiente.

El modelo resuelve el problema de la conversion de documentos a formatos estructurados (Markdown, HTML, JSON via docling-core) en una sola generacion, cubriendo encabezados, parrafos, listas, tablas con celdas combinadas, formulas LaTeX, codigo, imagenes con descripcion y texto impreso dentro de ellas, y cabeceras y pies de pagina. Es relevante porque sustituye a SmolDocling y Granite-Docling 258M y, segun la model card, alcanza un 95,8% de contenido 1 - NED sobre 20.502 paginas de diez benchmarks, por delante de sistemas mas del doble de grandes.

La version QC mantiene el encoder de vision SigLIP de 512x512 en W8A16 (256 tokens visuales con DeepStack) y el decoder Granite GQA de 24 capas en W4A16 con shards de pesos compartidos AR=64/AR=1, cache KV UINT8, LM head W8A16 y ctx_len=1024. El repositorio ocupa 2,4 GB y la libreria es onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder de vision SigLIP 512x512 (256 tokens visuales, DeepStack) + decoder Granite GQA de 24 capas |
| Parametros totales | 2B (modelo base ibm-granite/granite-docling-v2-2b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el pack QC) |
| Tipos de cuantizacion | Vision: W8A16; decoder: W4A16 (shards AR=64/AR=1 con pesos compartidos); LM head: W8A16; cache KV: UINT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, heredada de ibm-granite/granite-docling-v2-2b |
| Formato de pesos | Binarios de contexto QNN (.bin para NPU Hexagon), consumidos via onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de vision SigLIP que procesa cada pagina como una imagen de 512x512 y la comprime en 256 tokens visuales con DeepStack, y un decoder Granite de 24 capas con atencion GQA (Grouped Query Attention). El pack QC aplica cuantizacion especifica para NPU Hexagon: W8A16 en el encoder de vision y en la LM head, W4A16 en el decoder con pesos compartidos entre los shards AR=64 y AR=1, y cache KV en UINT8. El modelo se entrenó para generar DocLang directamente: cada elemento de salida incluye su tipo y su bounding box, con tablas completas y marcado de matematicas en linea, subindices y superindices.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card enlaza un informe tecnico (arXiv:2611.37727) para mas detalles. El pack QC fue calibrado especificamente por Xylolabs para la NPU y, segun el changelog del 27 de diciembre de 2026, se recalibro con paginas reales, elevando el texto encontrado en 32 paginas del 2,3% al 16,6%.

## Capacidades

- Generacion de DocLang estructurado a partir de imagenes de paginas: encabezados, parrafos, listas, codigo, cabeceras y pies.
- Extraccion de tablas con celdas combinadas y celdas de cabecera, y reconstruccion de formulas LaTeX.
- Descripcion de imagenes incluidas en el documento, con su tipo, su pie de foto y el texto impreso dentro de ellas.
- Exportacion del resultado a Markdown, HTML o JSON mediante docling-core.
- OCR de documentos en ingles.
- Razonamiento visual sobre documentos en un unico paso de generacion.

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni procesamiento de audio.

## Casos de uso

- Digitalizacion de facturas: el pack incluye un ejemplo de factura y puede procesar facturas en una NPU local en dispositivos con QCS6490, extrayendo lineas, importes y estructura tabular sin conexion.
- Extraccion de tablas de informes: en produccion, la capacidad de mantener estructura completa de celdas permite convertir tablas complejas a JSON via docling-core para su carga en bases de datos.
- Conversion de formularios de oficina escaneados: adecuado cuando la densidad de texto es baja o media; la model card advierte de que en formularios escaneados encuentra como maximo el 9,3% del texto.
- Archivo documental en el borde: el repositorio pesa 2,4 GB y corre sobre la NPU Hexagon de QCS6490 con 274 MB de RSS, lo que permite integrar OCR y estructura de documentos en dispositivos empotrados sin nube.
- Pipelines de lectura de PDFs tecnicos: la extraccion de formulas LaTeX y sub/superindices hace que sea util para ingestir documentacion cientifica y tecnica hacia Markdown.
- Procesamiento de paginas de libros o articulos: la puntuacion de contenido 1 - NED (95,8% en el modelo base sobre 20.502 paginas) sustenta su uso en indexacion de corpus para busqueda y RAG, siempre que las paginas se dividan en recortes debido al contexto de 1024 tokens.

## Benchmarks y rendimiento

Rendimiento del pack QC medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, un nucleo Cortex-A78 con taskset -c 4, entrada 512x512, ctx_len=1024, AR=64/AR=1 con Vision PD aislado):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 V + W4A16 T | 753,0 + 1.095,0 MB | 1.489,6 ms | 218,78 tok/s | 12,58 tok/s | 274 MB / 51,2 °C |

Precision de extraccion sobre 32 escaneos y fotos de paginas (hasta 400 tokens cada una; Found = proporcion del texto de la pagina presente en la salida; Right = proporcion de la salida que aparece en la pagina):

| Modelo | Imagen de entrada | Found | Right |
| --- | --- | ---: | ---: |
| Original, BF16 | pagina dividida en recortes | 62,6% | 70,9% |
| Original, BF16 | una imagen 512x512 | 17,9% | 31,1% |
| Este pack, QCS6490 DragonWing | una imagen 512x512 | 16,6% | 27,0% |

En los ocho formularios de oficina escaneados el pack encuentra como maximo el 9,3% del texto; en dos tablas simples alcanza el 97,0% y el 100%. La model card del modelo base reporta un 95,8% de contenido 1 - NED agrupado sobre 20.502 paginas de diez benchmarks, frente a un 23,3% de distancia de edicion en Granite-Docling 258M (4,2% en V2).

## Requisitos de hardware

- Hardware objetivo del pack: NPU Hexagon de Qualcomm, validado en QCS6490 DragonWing (HTP v68), con onnxruntime-qnn.
- Tamano de binarios: 753,0 MB (vision) mas 1.095,0 MB (texto), 2,4 GB de repositorio.
- Memoria en ejecucion: 274 MB de RSS en el caso medido, con temperatura de 51,2 °C.
- El pack esta pensado para SoC con NPU Hexagon; no se indica soporte de inferencia en GPU consumer del tipo RTX 4090 ni en A100/H100. Para el modelo original en BF16, la model card no detalla requisitos de VRAM.
- Opciones de despliegue documentadas: onnxruntime y onnxruntime-qnn con el script run_granite_docling_qcs6490.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: vision 1.489,6 ms por pagina, prefill 218,78 tok/s y decode 12,58 tok/s con las condiciones indicadas (un nucleo Cortex-A78, ctx_len=1024, AR=64/AR=1).
- Aviso de despliegue: la model card recomienda fijar un nucleo con taskset -c 4 para reproducir las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada de pagina | Found | Right | Licencia | Disponibilidad |
| --- | --- | --- | ---: | ---: | --- | --- |
| Granite Docling V2 2B original (BF16) | 2B | recortes de pagina | 62,6% | 70,9% | Apache 2.0 | Hugging Face (ibm-granite) |
| Granite Docling V2 2B original (BF16) | 2B | una imagen 512x512 | 17,9% | 31,1% | Apache 2.0 | Hugging Face (ibm-granite) |
| Este pack QC | 2B | una imagen 512x512 | 16,6% | 27,0% | Apache 2.0 | Hugging Face (Xylolabs) |
| Granite-Docling 258M (predecesor) | 258M | no disponible | no disponible | no disponible | no disponible en la informacion | enlazado en la model card |
| SmolDocling-256M-preview (predecesor) | 256M | no disponible | no disponible | no disponible | no disponible en la informacion | enlazado en la model card |
| Hermano de 500M | 500M | no disponible | no disponible | no disponible | no disponible en la informacion | enlazado en la model card |

El modelo base supera en el agregado de 1 - NED (95,8%) a Granite-Docling 258M (23,3% de distancia de edicion, frente al 4,2% de V2) y a sistemas mas del doble de grandes, aunque los numeros concretos de esos sistemas no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El pack ve cada pagina como una sola imagen de 512x512, por lo que el texto pequeno se pierde: en los ocho formularios escaneados encuentra como maximo el 9,3% del texto. Para paginas densas, divida la pagina en recortes o use el modelo original en BF16.
- Frente al original con recortes (Found 62,6% / Right 70,9%), el pack obtiene 16,6% / 27,0% en el mismo tipo de pagina: la cuantizacion y el empaquetado penalizan sensiblemente la exactitud de OCR.
- Contexto limitado a 1024 tokens: las paginas o generaciones largas pueden truncarse; la model card usa max_new de 400 tokens en el ejemplo.
- Idiomas: el modelo y el pack solo declaran ingles.
- Riesgo de alucinacion: se indica que el pack reproduce texto de la pagina con un 27,0% de precision (Right), por lo que parte de la salida puede no existir en la imagen.
- Calibracion reciente: los archivos de pesos se reemplazaron el 2026-12-27 tras una calibracion con paginas reales; hay que descargar de nuevo si se tenia una copia anterior.
- Licencia: Apache 2.0, igual que el modelo base; no se declaran restricciones adicionales, pero el proyecto es comunitario y no cuenta con el respaldo de Qualcomm Incorporated (marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm).
- Cero descargas y cero likes en el repositorio en el momento de la consulta: el despliegue en produccion no tiene aun validacion de la comunidad.
- En la model card aparecen etiquetas de moat desactivadas: el pack solo expone las capacidades documentadas (DocLang, OCR, vision-lenguaje); no asuma tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/Xylolabs/granite-docling-v2-2b-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Modelo base (revision citada): https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-qc/
- Benchmarks de NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Informe tecnico (arXiv:2611.37727): https://arxiv.org/abs/2611.37727
- Explorador de benchmarks Docling: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Biblioteca docling-core: https://github.com/docling-project/docling-core
- Articulo arXiv citado en los tags (arXiv:2305.03393): https://arxiv.org/abs/2305.03393
