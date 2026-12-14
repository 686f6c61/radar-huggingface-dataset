# oneiron-dev/LightOnOCR-3-4B-ja-receipt

## Resumen

LightOnOCR-3-4B-ja-receipt es un ajuste fino (fine-tune) en BF16 fusionado del modelo `lightonai/LightOnOCR-3-4B`, desarrollado por Oneiron (`oneiron-dev`). Resuelve un problema muy concreto: leer recibos de compra minoristas japoneses y facturas cualificadas japonesas (適格請求書, el formato oficial con número de registro T) directamente desde imágenes y devolver JSON estricto, sin necesidad de un motor OCR separado. El modelo extrae los campos `issuer`, `t_number`, `date`, `total`, `tax`, `taxable_10`, `tax_10`, `taxable_8`, `tax_8` e `items`.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration` (un VLM basado en Qwen3.5), con 4.539.265.536 parámetros totales (aproximadamente 4,5B) y licencia Apache-2.0, lo que lo hace apto para uso comercial. El modelo se distribuye en safetensors con un tamaño de repositorio de 9,1 GB. Los idiomas soportados son japonés e inglés.

Su relevancia radica en el salto de rendimiento frente al checkpoint anterior del mismo autor (`Qwen3.5-4B-ja-receipt`): en el conjunto retenido BizDocVQA (114 facturas fiscales japonesas), el exact match de todos los campos críticos pasa del 0,9% al 74,56%, con un 99,12% de acierto en `t_number` y en `date`. Además, incorpora un calibrador de conformal prediction con gating Learn-Then-Test (LTT) que certifica cobertura de campos con control de error empírico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (VLM basado en Qwen3.5) |
| Parámetros totales | 4.539.265.536 (~4,5B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos distribuidos); FP8 mencionado en el drafter especulativo asociado; otras no disponibles |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | `lightonai/LightOnOCR-3-4B` |
| Tamaño del repositorio | 9,1 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino fusionado en BF16 sobre `lightonai/LightOnOCR-3-4B`, que emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un modelo de lenguaje y visión (VLM) con decodificador Qwen3.5. Al compartir la misma geometría de decodificador que Qwen3.5-4B, puede emparejarse directamente con el drafter especulativo dedicado del autor (`oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash`), lo que permite decodificación especulativa con aceleraciones de 3,67x en BF16 y 4,39x en FP8 (c=1) sobre JaWildText TEST.

Los datos de entrenamiento citados incluyen los conjuntos `llm-jp/jawildtext` (recibos minoristas japoneses reales) y `raihan-js/invoice-check-jp` (facturas japonesas). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es la integración de un calibrador de conformal prediction congelado en Python puro (`receipt_calibrator_v1.json` + `calibrate_receipt.py`), evaluado estrictamente fuera de muestra mediante `top_logprobs = 5` en la misma pasada de vLLM, con gating Learn-Then-Test (LTT) para certificar cobertura de campos con presupuesto de error controlado.

## Capacidades

- Extracción de información clave (KIE) desde imágenes de recibos y facturas japonesas a JSON estricto con esquema fijo.
- Lectura de facturas cualificadas japonesas (適格請求書): números de registro T de 13 dígitos y desglose de tipos de IVA al 10% y al 8%.
- Lectura de recibos minoristas japoneses reales (wild receipts), incluyendo logotipos de tienda y cabeceras de sucursal mediante el modo 2-View (imagen completa más recorte ampliado de la cabecera superior).
- Decodificación estructurada JSON con esquema estricto mediante vLLM (`temperature = 0`, greedy).
- Calibración de confianza con conformal prediction y gating LTT para certificar qué campos aceptar.
- Soporte de decodificación especulativa mediante drafter asociado (MMFlash).
- Capacidades multilingües limitadas a japonés e inglés.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Automatización de contabilidad de gastos: el modelo lee recibos de compra japoneses y devuelve JSON con `total`, `tax` y `date`, lo que permite alimentar directamente sistemas de gestión de gastos sin motor OCR intermedio. Su 99,40% de exactitud en `total` y 98,20% en `date` sobre JaWildText TEST lo hace adecuado para este flujo.
- Procesamiento de facturas cualificadas para cumplimiento fiscal: extrae el `t_number` (con validación de checksum NTA Mod-9) y los desgloses `taxable_10`/`taxable_8` exigidos por la normativa japonesa, con 99,12% de exactitud en `t_number` sobre BizDocVQA.
- Digitalización masiva de archivos de recibos: con 2,88 rec/s a concurrencia 16 en una sola RTX 4090, es viable procesar lotes grandes de imágenes en un único GPU de 24 GB.
- Integración en pipelines de document AI con control de calidad: el calibrador LTT certifica el 44,78% de cobertura de campos con solo 0,67% de error empírico, lo que permite aceptar automáticamente los campos certificados y derivar el resto a revisión humana.
- Extracción de líneas de detalle (`items`) para análisis de compras: el esquema JSON incluye el campo `items`, útil para sistemas de análisis de surtido o conciliación de tickets.
- Despliegue en infraestructura comercial: al ser Apache-2.0 y caber en una RTX 4090 con vLLM BF16 (VRAM pico de 20.492 MiB), se puede servir en producción sin dependencias de licencias restrictivas.
- Aceleración de inferencia en tiempo real: combinado con el drafter MMFlash, alcanza 3,67x en BF16 a c=1, adecuado para aplicaciones interactivas de captura de recibos.

## Benchmarks y rendimiento

Resultados retenidos del run `JO-155b-lo4b-heldout-bizdoc-test-cert` en una RTX 4090 (vLLM BF16, esquema JSON estricto, greedy, VRAM pico 20.492 MiB):

| Modelo | Licencia | BizDocVQA ACR (n=114) | BizDocVQA `t_number` | JaWildText TEST ACR (n=500) | TEST 1% LTT cov (err) | TEST c=16 rec/s |
|---|---|---:|---:|---:|---:|---:|
| `oneiron-dev/Qwen3.5-4B-ja-receipt` (1-View) | Apache-2.0 | 0,9% (1/114) | 2,6% | 48,8% (244/500) | 34,6% (0,6%) | 3,11 |
| **`oneiron-dev/LightOnOCR-3-4B-ja-receipt`** | **Apache-2.0** | **74,56% (85/114)** | **99,12% (113/114)** | **49,40% (247/500)** | **44,78% (0,67%)** | **2,88** |

Desglose por campo en conjuntos retenidos:

| Split retenido | Modo | Parse OK | Todos los críticos | issuer | date | total | tax | t_number | taxable_10 | taxable_8 | c=16 rec/s medio | c=1 rec/s mediana |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BizDocVQA (n=114) | 1-View | 113/114 | 74,56% | — | 99,12% | — | — | 99,12% | 80,53% | 92,11% | 3,2031 | 0,5399 |
| JaWildText TEST (n=500) | 2-View | 500/500 | 49,40% | 52,00% | 98,20% | 99,40% | 96,35% | — | — | — | 2,8771 | 0,5031 |

Notas de reproducibilidad: BizDocVQA a c=16 se ejecutó en dos rondas (3,1754 y 3,2308 rec/s, dispersión 1,73%); a c=1 en tres rondas sobre 25 facturas (0,5399 rec/s, dispersión 0,01%). JaWildText TEST a c=16 en dos rondas (2,8676 y 2,8867 rec/s, dispersión 0,66%); a c=1 en tres rondas sobre 30 recibos (mediana 0,5031 rec/s, dispersión 2,07%). El checksum NTA Mod-9 fue válido en 109 de 110 predicciones no nulas de `t_number`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20.492 MiB en BF16 con vLLM (VRAM pico medida en el run de certificación).
- GPU recomendadas: RTX 4090 (24 GB) validada en todos los runs; cabe en una sola GPU consumer de 24 GB. Para mayor concurrencia, A100 o H100.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16.
- Opciones de despliegue: vLLM con decodificación estructurada JSON (validado); decodificación especulativa con el drafter `oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: 3,2031 rec/s (BizDocVQA, c=16) y 2,8771 rec/s (JaWildText TEST, c=16) en una RTX 4090; a c=1, 0,5399 rec/s y 0,5031 rec/s respectivamente. Con el drafter MMFlash: 3,67x BF16 y 4,39x FP8 a c=1 en JaWildText TEST; 3,87x BF16 y 4,43x FP8 a c=1 en BizDocVQA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BizDocVQA ACR | JaWildText ACR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oneiron-dev/LightOnOCR-3-4B-ja-receipt` (este) | ~4,5B | no disponible | 74,56% | 49,40% | Apache-2.0 | Hugging Face |
| `oneiron-dev/Qwen3.5-4B-ja-receipt` | ~4B (no confirmado) | no disponible | 0,9% | 48,8% | Apache-2.0 | Hugging Face |
| `lightonai/LightOnOCR-3-4B` (base) | ~4,5B (heredado) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la información proporcionada; no se dispone de datos de benchmarks de otros modelos OCR/VLM japoneses para una comparación más amplia.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en recibos minoristas japoneses y facturas cualificadas japonesas; no es un OCR general ni un VLM de propósito general.
- Idiomas limitados a japonés e inglés; no se documenta soporte para otras lenguas.
- La longitud de contexto no está especificada, lo que dificulta planificar documentos de gran tamaño o múltiples páginas.
- El ACR global en JaWildText TEST es del 49,40%: aproximadamente la mitad de los recibos retenidos no obtienen todos los campos críticos correctos, por lo que se requiere revisión humana o el gating del calibrador.
- El campo `issuer` es el más débil (52,00% de exactitud en JaWildText TEST), lo que limita su uso para identificación automática de comercios.
- Riesgo de alucinación en campos no visibles o de baja calidad de imagen; el calibrador LTT mitiga parcialmente este riesgo certificando solo el 44,78% de los slots con 0,67% de error, pero el resto queda sin certificar.
- El calibrador (`receipt_calibrator_v1.json` + `calibrate_receipt.py`) está congelado y evaluado fuera de muestra; su validez fuera de las distribuciones evaluadas (BizDocVQA, JaWildText) no está garantizada.
- La licencia Apache-2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los datasets de entrenamiento (`llm-jp/jawildtext`, `raihan-js/invoice-check-jp`) para el caso de uso concreto.
- No se documentan sesgos específicos; al ser un modelo especializado en documentos japoneses, puede heredar sesgos de los datos de entrenamiento.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Checkpoint anterior del autor: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Drafter especulativo asociado: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
