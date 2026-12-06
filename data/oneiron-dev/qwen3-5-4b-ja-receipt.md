# oneiron-dev/Qwen3.5-4B-ja-receipt

## Resumen

Qwen3.5-4B-ja-receipt es un fine-tune del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por Oneiron (oneiron-dev), especializado en la extraccion de informacion estructurada (KIE, key information extraction) a partir de imagenes de recibos y facturas japonesas. El modelo recibe una fotografia del documento y devuelve directamente un JSON estricto con campos fiscales y de lineas de detalle, sin necesidad de un motor OCR separado en el pipeline.

El checkpoint se distribuye en BF16 con licencia Apache-2.0 y 4.539 millones de parametros, lo que lo situa en el rango de 4B y permite desplegarlo en GPUs de consumo de 8-12 GB, o en lotes sobre una RTX 4090 de 24 GB. Su relevancia practica radica en que unifica OCR y extraccion en una sola pasada, simplificando la arquitectura de sistemas de contabilidad automatizada y digitalizacion de gastos en el mercado japones.

La especializacion es estrecha: el modelo esta entrenado con LoRA sobre las particiones de entrenamiento de JaWildText (receipt_kie) y un subconjunto filtrado de invoice-check-jp, con enfasis en los campos criticos (issuer, date, total, tax). Esto se traduce en una mejora medible frente al modelo base en la tarea concreta, aunque con limitaciones claras en dominios fuera de distribucion como facturas corporativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (linear attention + self-attention), basado en Qwen3.5 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible (repo en BF16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con modulos de atencion hibrida que combina linear attention y self-attention, ademas de un vision merger para procesar imagenes. Sobre esta base se aplico un fine-tune con LoRA de rango r=16 y alpha=32, cubriendo los modulos de linear attention, self-attention, MLP y vision merger. Los adaptadores se fusionaron posteriormente en pesos BF16, de modo que el checkpoint distribuido no requiere cargar adaptadores por separado.

Los datos de entrenamiento proceden exclusivamente de fuentes con licencia que permite uso comercial: la particion TRAIN de llm-jp/jawildtext (receipt_kie, Apache-2.0) y un subconjunto limpio y filtrado de raihan-js/invoice-check-jp (CC BY 4.0), complementado con recibos y facturas japonesas sinteticas que cubren desgloses de IVA estandar y reducido. La perdida durante el entrenamiento pondero mas los campos criticos (issuer, date, total, tax). No se menciona uso de RLHF o DPO. El autor advierte que en vLLM 0.31 debe desactivarse la decodificacion especulativa ngram con estos modelos hibridos Gated DeltaNet.

## Capacidades

- Extraccion de informacion de recibos y facturas japonesas directamente desde imagen, devolviendo JSON con los campos issuer, t_number, date, total, tax, taxable_10, tax_10, taxable_8, tax_8 e items (name, price, qty).
- Comprension de documentos con vision integrada, sin pipeline OCR externo.
- Generacion de JSON estricto conforme a un esquema proporcionado en el prompt.
- Manejo de desgloses de IVA japones (tipo estandar al 10% y reducido al 8%).
- Capacidad multilingue limitada a japones e ingles.
- Modo thinking desactivable mediante enable_thinking: False, adecuado para extraccion determinista.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de tickets de compra para contabilidad: el modelo procesa lotes de imagenes y devuelve JSON con total, IVA y lineas, eliminando el paso de OCR separado y reduciendo la latencia del pipeline; con 3,13 rec/s en batch sobre una RTX 4090 es viable para volumenes medios.
- Gestion de gastos corporativos (expense management): integracion en una aplicacion movil donde el empleado fotografia un recibo y el modelo extrae los campos fiscales para rellenar el formulario automaticamente, gracias a la ventana de 8.192 tokens y a la salida estructurada.
- Automatizacion de la conciliacion fiscal en pymes japonesas: extraccion de taxable_10, tax_10, taxable_8 y tax_8 para generar asientos contables con el desglose correcto de IVA estandar y reducido.
- Extraccion de datos de facturas de proveedores para ERP: uso del campo t_number (numero de registro fiscal) y de las lineas de detalle para dar de alta facturas, aunque con la cautela de que el rendimiento en t_number es bajo en dominios fuera de distribucion.
- Verificacion y auditoria documental: el modelo puede marcar recibos como "sure" mediante un umbral de confianza calibrado (T=0,93640), permitiendo enrutar solo los casos dudosos a revision humana.
- Procesamiento en el borde o en equipos modestos: al caber en GPUs de 8-12 GB, permite desplegar la extraccion en estaciones de trabajo locales sin depender de la nube, util para datos financieros sensibles.
- Indexacion de archivos historicos de recibos: conversion de un repositorio de imagenes a una base de datos consultable con campos estructurados para busquedas y analitica de gasto.

## Benchmarks y rendimiento

Resultados medidos en la ejecucion JO-108c-qwen35-4b-ja-receipt-heldout sobre una RTX 4090, con decodificacion greedy (temperature=0) y el mismo scorer de coincidencia exacta.

| Modelo | Licencia | Uso comercial | DEV ACR | TEST ACR (held-out) | BizDocVQA ACR | Velocidad batch en caliente |
|---|---|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (zero-shot base) | Apache-2.0 | Si | 43,0% | no disponible | no disponible | 2,25 rec/s |
| oneiron-dev/Qwen3.5-4B-ja-receipt | Apache-2.0 | Si | 52,0% | 48,8% | 0,9% | 3,13 rec/s |

Desglose por campo:

| Split | Todos los criticos | issuer | date | total | tax | t_number | taxable_10 | taxable_8 | rule_sure |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JaWildText DEV | 52,0% | 54,0% | 99,0% | 98,0% | 95,9% | no disponible | no disponible | no disponible | 81,0% |
| JaWildText TEST | 48,8% | 51,8% | 98,2% | 98,6% | 95,9% | no disponible | no disponible | no disponible | 81,6% |
| BizDocVQA | 0,9% | no disponible | 99,1% | no disponible | no disponible | 2,6% | 88,5% | 89,5% | 95,6% |

En JaWildText TEST (n=500), el umbral de confianza ajustado en DEV (T=0,93640) marca 6 de 500 recibos como seguros (1,2% de cobertura, 2 erroneos entre los seguros, cota superior de error CP95 unilateral del 72,9%). El reparto A/A de dos rondas muestra una dispersion del 2,98% y un pico de VRAM de 19,44 GiB.

## Requisitos de hardware

- VRAM estimada: el pico medido en inferencia con vLLM en BF16 es de 19,44 GiB con la configuracion del autor; en GPUs de 8-12 GB cabe si se reduce el contexto o se cuantiza, aunque no se publican pesos cuantizados.
- GPU recomendadas: RTX 4090 (24 GB) para lotes en batch; A100 o H100 para mayor throughput; GPUs de 8-12 GB para inferencia single-stream.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en gamas de 12 GB o superiores con contexto reducido.
- Opciones de despliegue: vLLM (probado con vLLM 0.31); llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 3,13 rec/s en batch en caliente y 0,57 rec/s en single-stream sobre una RTX 4090.
- Nota de despliegue: desactivar la decodificacion especulativa ngram en vLLM 0.31 con estos modelos hibridos Gated DeltaNet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento en la tarea |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-4B-ja-receipt | 4,54B | 8.192 | KIE de recibos japoneses | Apache-2.0 | 48,8% ACR en JaWildText TEST |
| Qwen/Qwen3.5-4B (base) | 4,54B | no disponible | VLM generalista | Apache-2.0 | 43,0% ACR en JaWildText DEV |
| Pipeline OCR + verificador (multi-etapa, no publicado) | no disponible | no disponible | OCR + verificacion | no disponible | no disponible |

El autor menciona un futuro lanzamiento de pipeline multi-etapa con mejor coincidencia exacta de nombres de tienda en logotipos estilizados, pero no hay datos publicados. No se dispone de comparaciones con otros modelos especializados en OCR japones en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en facturas corporativas fuera de distribucion: 0,9% de coincidencia exacta en todos los campos criticos en BizDocVQA, y solo 2,6% en t_number, lo que desaconseja su uso directo en facturacion B2B sin revision.
- El dominio de entrenamiento son recibos de comercio minorista japones; el rendimiento en otros tipos de documento o en otros idiomas no esta evaluado.
- Riesgo de alucinacion en campos no impresos: el esquema permite null, pero el modelo puede inventar valores, especialmente en t_number y en lineas de detalle.
- Cobertura de confianza muy baja: con el umbral calibrado solo el 1,2% de los recibos se marcan como seguros, lo que limita el ahorro en revision humana.
- Idiomas limitados a japones e ingles; no se garantiza comportamiento en castellano ni en otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de los datasets de entrenamiento (Apache-2.0 y CC BY 4.0) deben respetarse en la redistribucion.
- Requiere un prompt y un esquema JSON exactos para un rendimiento optimo; desviaciones en el prompt pueden degradar la extraccion.
- En vLLM 0.31 hay que desactivar la decodificacion especulativa ngram con este modelo hibrido.
- El checkpoint se publico en diciembre de 2026 y no registra descargas ni likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://oneiron.dev
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
- Benchmark BizDocVQA: https://huggingface.co/datasets/icoxfog417/biz-doc-vqa
