# oneiron-dev/Qwen3.5-4B-ja-receipt

## Resumen

Qwen3.5-4B-ja-receipt es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por Oneiron (usuario `oneiron-dev`), especializado en la extraccion de informacion estructurada de recibos y facturas japoneses directamente desde la imagen. El modelo convierte una fotografia de un ticket de compra o factura en JSON estricto con campos como emisor, numero de registro fiscal (T-number), fecha, total, impuestos desglosados por tipo (10% y 8%) y lineas de detalle, sin necesidad de un motor OCR separado.

Se distribuye como un checkpoint fusionado en BF16 con licencia Apache-2.0 y 4.539.265.536 parametros, lo que lo situa en el rango de 4B y permite ejecutarlo en GPUs de consumo de 8-12 GB o en lotes sobre una RTX 4090 de 24 GB. La version v2 anade dos componentes de produccion: un calibrador estadistico (conformal prediction / Learn-Then-Test) que emite marcas por campo de `sure`/`not_sure` con garantias de error, y un borrador especulativo (drafter) emparejado que acelera la decodificacion.

Su relevancia actual radica en que aborda una tarea concreta de document AI (key information extraction sobre documentos japoneses) con un modelo compacto y abierto, reportando mejoras medibles frente al modelo base en exactitud de campos criticos y en velocidad de inferencia, con cifras auditadas sobre particiones disjuntas por cadena comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune fusionado en BF16 de Qwen/Qwen3.5-4B, un modelo de vision-lenguaje (VLM) de la familia Qwen3.5. La tarea objetivo es key information extraction (KIE) sobre imagenes de recibos y facturas japoneses, con salida en JSON estricto que incluye los campos `issuer`, `t_number`, `date`, `total`, `tax`, `taxable_10`, `tax_10`, `taxable_8`, `tax_8` e `items`. El modelo procesa la imagen y emite el JSON en una sola pasada, sin pipeline OCR intermedio.

El entrenamiento emplea los conjuntos `llm-jp/jawildtext` y `raihan-js/invoice-check-jp`. Las evaluaciones se realizan sobre particiones disjuntas por cadena comercial (chain-disjoint), lo que evita fuga de informacion entre entrenamiento y test. La version v2 no modifica los pesos, sino que anade dos piezas: un calibrador en Python puro (`receipt_calibrator_v1.json` + `calibrate_receipt.py`) ajustado exclusivamente sobre la particion TRAIN, que aplica Learn-Then-Test (LTT) para fijar umbrales de cobertura con presupuesto de error; y un borrador especulativo emparejado (MMFlash) para decodificacion especulativa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada desde imagenes de recibos y facturas japoneses, con salida en JSON estricto.
- Reconocimiento de campos fiscales japoneses: numero de registro (T-number), desglose de impuestos al 10% y al 8%, bases imponibles y lineas de detalle.
- Procesamiento de imagen a texto en una sola pasada (sin OCR externo).
- Decodificacion con esquema JSON estricto (strict JSON schema decoding).
- Emision de marcas calibradas `sure`/`not_sure` por campo, con garantias de cobertura y error basadas en LTT.
- Soporte de decodificacion especulativa mediante el drafter MMFlash emparejado.
- Capacidades multilingues limitadas a japones e ingles.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de tickets de compra en comercio minorista: el modelo toma la foto del recibo y devuelve JSON con total, impuestos y lineas, apto para conciliacion contable automatica sin OCR intermedio.
- Automatizacion de gastos de empresa (expense management): procesamiento por lotes de facturas japonesas con desglose de impuestos al 10% y 8%, integrable en un flujo de aprobacion donde las marcas `sure`/`not_sure` dirigen los casos dudosos a revision humana.
- Contabilidad y cumplimiento fiscal en Japon: extraccion del T-number y de las bases imponibles para declaraciones, con gating calibrado que limita la tasa de error aceptada a un presupuesto configurable.
- Procesamiento masivo en GPU de consumo: con 4B parametros y BF16, cabe en GPUs de 8-12 GB y procesa lotes sobre una RTX 4090, adecuado para pequenas y medianas empresas sin infraestructura dedicada.
- Servicio de extraccion como API interna: el calibrador y el drafter permiten desplegar un endpoint con throughput de 4,57 rec/s en lote (c=16) y 1,62 rec/s en flujo unico con decodificacion especulativa, segun las cifras reportadas.
- Auditoria y control de calidad documental: las marcas por campo con cobertura garantizada permiten construir pipelines que aceptan automaticamente un porcentaje controlado de campos y derivan el resto a verificacion.
- Investigacion en document AI: punto de partida abierto (Apache-2.0) para experimentar con calibracion conformal y decodificacion especulativa sobre tareas KIE.

## Benchmarks y rendimiento

Resultados reportados por el autor en la ejecucion `JO-108c-qwen35-4b-ja-receipt-heldout` sobre una RTX 4090 con vLLM en BF16, decodificacion greedy y esquema JSON identico:

| Benchmark | Metrica | Resultado |
|---|---|---|
| JaWildText receipt_kie TEST (n=500, chain-disjoint) | Exact match de todos los campos criticos (issuer, date, total, tax) | 48,8% (244/500) |
| JaWildText DEV (n=100) | Exact match de campos criticos, modelo base zero-shot | 43,0% (43/100) |
| JaWildText DEV (n=100) | Exact match de campos criticos, fine-tune | 52,0% (52/100), +9,0 pp |
| BizDocVQA invoice (n=114, held-out) | Exact match de campos criticos (date, t_number, taxable_10, taxable_8) | 0,9% (1/114) |

Rendimiento y calibracion (run `JO-139b-q4b-mmflash-calibrator-heldout`, RTX 4090):

| Metrica | Valor |
|---|---|
| Throughput DEV, c=16, BF16 (media de 2 rondas) | 3,13 rec/s (VRAM pico 19,44 GiB) |
| Throughput TEST, c=16, una pasada | 3,53 rec/s |
| Throughput DEV, c=1 (16 de 100 recibos) | 0,57 rec/s |
| AUROC a nivel de documento (single_pass_plv) | 0,7523 (frente a 0,7242 con prob minima bruta) |
| AUROC a nivel de campo | 0,9289 (frente a 0,9272) |
| Cobertura de campos con umbral LTT 1% | 34,6% (error empirico 0,6%, 4 errores en 689 slots) |
| Cobertura con umbral LTT 5% | 87,3% (error empirico 6,4%, fuera de presupuesto en TEST) |
| Cobertura con umbral LTT 10% | 89,8% (error empirico 7,3%, dentro de presupuesto) |

Con el drafter MMFlash (solo sobre recibos JaWildText):

| Metrica | Sin drafter | Con drafter |
|---|---|---|
| c=1, BF16, 30 de 500 TEST | 0,55 rec/s (mediana de 3 rondas) | 1,62 rec/s (2,96x) |
| c=16, 500 TEST, top_logprobs=5 | 3,11 rec/s (mediana de 3 rondas) | 4,57 rec/s (1,47x) |
| Exactitud TEST (n=500) | 48,8% | 48,8% (McNemar p=1,0000) |

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 9 GB solo para pesos; el autor indica que cabe en GPUs de 8-12 GB y que el despliegue en lote sobre RTX 4090 registra un pico de 19,44 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para lotes; GPUs de 8-12 GB para inferencia individual.
- Cabe en GPU de consumo: si, en el rango de 8-12 GB segun el autor.
- Opciones de despliegue: vLLM en BF16 (stack usado en las mediciones); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: 3,13 rec/s en lote (c=16) y 0,57 rec/s en flujo unico sin drafter; 1,62 rec/s en flujo unico y 4,57 rec/s en lote con el drafter MMFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Exactitud reportada |
|---|---|---|---|---|---|
| Qwen3.5-4B-ja-receipt (este) | 4,54B | no disponible | Apache-2.0 | VLM KIE recibos japoneses | 48,8% TEST (campos criticos) |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | Apache-2.0 | VLM generalista | 43,0% DEV zero-shot |
| Qwen3.5-4B-ja-receipt-MMFlash | no disponible | no disponible | no disponible | Drafter especulativo emparejado | Mantiene 48,8% con 1,47x-2,96x velocidad |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en facturas BizDocVQA: 0,9% de exact match en campos criticos (1/114), con problemas especificos en el campo `t_number`; el modelo esta optimizado para recibos minoristas, no para facturas genericas.
- El umbral LTT al 5% queda fuera de presupuesto en TEST (error empirico 6,4% frente al 5% objetivo), por lo que no debe asumirse esa garantia en produccion.
- La mejora de exactitud frente al modelo base se mide en DEV (n=100); el dato de TEST es absoluto (48,8%) sin comparacion directa con el base en esa particion.
- Cobertura limitada con umbral estricto del 1%: solo el 34,6% de los campos se aceptan automaticamente, lo que implica alta tasa de derivacion a revision.
- El drafter MMFlash solo se midio sobre recibos JaWildText, no sobre facturas BizDocVQA.
- Idiomas limitados a japones e ingles; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion en campos no visibles o en documentos con logotipos estilizados; el autor remite a una pipeline multi-etapa OCR + verificador para mayor exactitud en nombres de comercio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Drafter especulativo MMFlash: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Arbol tecnologico ja-ocr: https://huggingface.co/datasets/oneiron-dev/ja-ocr-tech-tree
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
- Dataset BizDocVQA: https://huggingface.co/datasets/icoxfog417/biz-doc-vqa
- Sitio del autor: https://oneiron.dev
