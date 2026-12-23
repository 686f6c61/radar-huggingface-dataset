# oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash

## Resumen

LightOnOCR-3-4B-ja-receipt-MMFlash es un modelo "drafter" (borrador) de decodificación especulativa desarrollado por oneiron-dev, diseñado para acelerar la inferencia de LightOnOCR-3-4B-ja-receipt, un modelo OCR especializado en recibos y facturas japonesas. No es un modelo OCR autónomo: su función es predecir los próximos tokens del modelo objetivo para que este los verifique en un solo paso, reduciendo la latencia de decodificación.

El modelo se construye sobre FSCCS/Qwen3.5-4B-MMFlash (arquitectura Qwen3.5) y emplea el método de decodificación especulativa "dflash" integrado en vLLM. Con aproximadamente 537 millones de parámetros en pesos y un tamaño de repositorio de 1,1 GB, está pensado para ejecutarse junto al modelo objetivo en una única GPU de 24 GB.

Su relevancia radica en que ofrece una aceleración medida de 3,70x en la lectura de un documento a la vez (recibos japoneses, modo 2-View) y 3,84x en facturas (modo 1-View), manteniendo una concordancia del 98,8% en los cuatro campos clave de recibos y del 100% en facturas respecto a la inferencia sin drafter. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (modelo drafter para decodificacion especulativa dflash) |
| Parametros totales | 537.427.200 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de servicio del modelo objetivo usa `--max-model-len 6144`) |
| Tipos de cuantizacion | FP8 (configuracion de servicio del drafter); el modelo objetivo soporta BF16, W4A16 y FP8 |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa construido sobre FSCCS/Qwen3.5-4B-MMFlash, con el modelo base adicional oneiron-dev/LightOnOCR-3-4B-ja-receipt. Opera con el método "dflash" de vLLM: el drafter propone los siguientes tokens y el modelo objetivo (LightOnOCR-3-4B-ja-receipt) verifica las propuestas en un solo paso, aceptando las coincidencias. La configuración de servicio recomienda `num_speculative_tokens: 15`, cuantización FP8 para el drafter y `use_local_argmax_reduction: true`.

Los datasets listados en los metadatos son llm-jp/jawildtext (corpus japonés) y raihan-js/invoice-check-jp (facturas japonesas). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está optimizado específicamente para el modelo objetivo LightOnOCR ja-receipt y su build de 4 bits; con otros modelos Qwen3.5 4B la tasa de aceptación de propuestas es menor.

## Capacidades

- Decodificación especulativa: predice los próximos tokens del modelo objetivo LightOnOCR-3-4B-ja-receipt para acelerar la generación.
- Aceleración de OCR de recibos y facturas japonesas en modo de un documento a la vez (3,70x en recibos, 3,84x en facturas).
- Integración con vLLM mediante el método dflash y el runner V2 (vLLM 0.31.0).
- Soporte de procesamiento de imágenes en el pipeline del modelo objetivo (1 imagen para facturas, 2 para recibos minoristas).
- No es un modelo de propósito general: no genera texto, código ni razonamiento de forma autónoma; su única función es asistir al modelo objetivo.
- Idiomas: japonés e inglés (heredados del modelo base y los datasets).

## Casos de uso

- Digitalización de recibos japoneses en tiempo real: el drafter acelera la extracción de campos clave (cuatro campos verificados) de recibos minoristas en modo 2-View, reduciendo la latencia en despliegues de un documento a la vez.
- Procesamiento de facturas cualificadas (qualified invoices): en modo 1-View alcanza 3,84x de aceleración con concordancia del 100% en 114 facturas, adecuado para pipelines de contabilidad que procesan documentos individualmente.
- Servicios de OCR con requisitos de latencia estricta: al ejecutarse en una sola GPU de 24 GB junto al modelo objetivo, permite despliegues en tarjetas consumer como la RTX 4090.
- Procesamiento por lotes moderados: con 16 documentos simultáneos la ganancia baja a 1,35x en recibos y 1,41x en facturas; sigue siendo útil en colas de trabajo con concurrencia baja o media.
- Integración con el build de 4 bits: combinado con LightOnOCR-3-4B-ja-receipt-W4A16 alcanza 4,71x, útil cuando el espacio de VRAM es limitado y se tolera que aproximadamente un recibo de cada diez difiera en algún campo.
- Evaluación y benchmarking de pipelines OCR: sirve para medir el impacto de la decodificación especulativa en la precisión y el rendimiento de sistemas de extracción documental japonesa.

## Benchmarks y rendimiento

| Escenario | Configuracion | Aceleracion | Concordancia |
|---|---|---|---|
| Recibos JaWildText TEST, 2-View, 1 documento (30) | BF16 + MMFlash vs BF16 | 3,70x | 98,8% en 500 recibos (cuatro campos) |
| Facturas BizDocVQA, 1-View, 1 documento (25) | BF16 + MMFlash vs BF16 | 3,84x | 100,00% en 114 facturas |
| Recibos, lote de 16 | BF16 + MMFlash | 1,35x | no disponible |
| Facturas, lote de 16 | BF16 + MMFlash | 1,41x | no disponible |
| Recibos + build W4A16 | W4A16 + MMFlash | 4,71x | ~90% (aprox. 1 de cada 10 difiere) |

Tasa de decodificación medida en una RTX 4090 con vLLM (caché de imagen y prefijo desactivadas, c=1, 30 recibos JaWildText TEST en modo 2-View, k=15): 0,4951 rec/s sin drafter frente a 1,8337 rec/s con drafter.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa aproximadamente 1 GB de descarga; el par completo (modelo objetivo BF16 + drafter) se ejecutó en una única GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el par completo en BF16; el modelo objetivo con FP8 o W4A16 reduce el consumo para configuraciones por lotes.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB como la RTX 4090 según las pruebas publicadas.
- Opciones de despliegue: vLLM (con `--speculative-config` método dflash, runner V2 de vLLM 0.31.0, `--trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,8337 rec/s (BF16 + drafter) frente a 0,4951 rec/s (BF16 sin drafter) en RTX 4090, un documento a la vez.
- Configuración de servicio recomendada: `--dtype bfloat16 --max-model-len 6144 --gpu-memory-utilization 0.90 --max-num-seqs 24 --max-num-batched-tokens 16384`, atención FLASH_ATTN, cudagraphs FULL_AND_PIECEWISE, `--async-scheduling`, `--no-enable-prefix-caching`, `--limit-mm-per-prompt '{"image":2}'`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt-MMFlash (este) | Drafter especulativo | 537 M | no disponible | Apache 2.0 | Hugging Face |
| LightOnOCR-3-4B-ja-receipt | Modelo OCR objetivo | no disponible (4B nominal) | no disponible | no disponible en la informacion | Hugging Face |
| LightOnOCR-3-4B-ja-receipt-W4A16 | Modelo OCR objetivo cuantizado 4 bits | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| FSCCS/Qwen3.5-4B-MMFlash | Modelo base | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros drafters de decodificación especulativa (por ejemplo, drafters EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- El drafter está optimizado para LightOnOCR-3-4B-ja-receipt y su build de 4 bits; con otros modelos Qwen3.5 4B la tasa de aceptación de propuestas disminuye.
- Con el build de 4 bits o pesos FP8, la concordancia de los cuatro campos clave baja a aproximadamente nueve recibos de cada diez; si se necesita exactitud idéntica a la inferencia sin drafter, hay que prescindir de la decodificación especulativa.
- La aceleración se reduce notablemente en lotes grandes (1,35x en recibos y 1,41x en facturas con 16 documentos simultáneos).
- Requiere mantener `--no-enable-prefix-caching`, enviar el esquema JSON estricto y dejar activado el runner V2 de vLLM (por defecto en vLLM 0.31.0); desactivar el runner reduce drásticamente la ganancia.
- La configuración de servicio usa `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene revisarlo antes en entornos sensibles.
- No es un modelo autónomo: no debe usarse como OCR independiente, sino siempre junto al modelo objetivo.
- No se dispone de información sobre sesgos, tasas de alucinación del modelo objetivo ni limitaciones de contexto más allá de los 6144 tokens configurados en el servicio.
- Idiomas limitados a japonés e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Modelo objetivo LightOnOCR-3-4B-ja-receipt: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Build de 4 bits LightOnOCR-3-4B-ja-receipt-W4A16: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo base FSCCS/Qwen3.5-4B-MMFlash: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash/resolve/main/oneiron-release.json
- Dataset llm-jp/jawildtext: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset raihan-js/invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
