# oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash

## Resumen

Qwen3.5-4B-ja-receipt-MMFlash es un modelo drafter de decodificacion especulativa (speculative decoding) publicado por oneiron-dev, construido sobre la familia Qwen3.5 y adaptado especificamente para acelerar la inferencia del modelo oneiron-dev/Qwen3.5-4B-ja-receipt en vLLM. No es un modelo generativo autonomo, sino un componente de servicio: un DFlasDraftModel de cinco capas que propone tokens candidatos para que el modelo objetivo (target) los verifique, reduciendo el coste por token generado en tareas de OCR de recibos japoneses.

El modelo resuelve un problema de eficiencia en produccion: la extraccion estructurada de campos de recibos (fecha, total, impuestos, emisor) bajo esquema JSON estricto es lenta con decodificacion autoregresiva convencional. Con este drafter, el autor reporta un incremento de velocidad de 3.37x en decodificacion de un solo recibo sobre una RTX 4090, manteniendo la precision del modelo objetivo (49.4% frente a 48.6% de control, diferencia no significativa con McNemar p = 0.125).

La relevancia actual radica en que demuestra que la decodificacion especulativa con drafters especializados por dominio puede dar ganancias sustanciales de throughput en cargas de trabajo de extraccion documental, sin sacrificar exactitud y manteniendo paridad de campos del 97.4%. El repo ocupa 1.1 GB y el checkpoint safetensors declara 537.427.200 parametros, coherente con un drafter de cinco capas y no con un modelo de 4B completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel de cinco capas (drafter de decodificacion especulativa sobre target Qwen3.5) |
| Parametros totales | 537.427.200 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); variante D-PACE v2 para target FP8; FP8 en el target |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de cinco capas del tipo DFlashDraftModel, disenado para emparejarse con el target oneiron-dev/Qwen3.5-4B-ja-receipt en vLLM. La decodificacion especulativa funciona proponiendo k tokens candidatos por paso que el modelo objetivo verifica en paralelo; el autor reporta longitudes medias aceptadas de 7.74 tokens por paso con concurrencia 1 y 8.14 con concurrencia 16, lo que explica la mayor parte de la ganancia. El drafter se sirve con k = 15 y --async-scheduling, ajustes que segun la model card elevan el rendimiento de 1.62 rec/s a 2.20 rec/s sin cambiar los pesos BF16 publicados (sha256 con prefijo f18c0e50358802f9).

Los datos de entrenamiento citados en la model card incluyen los datasets llm-jp/jawildtext y raihan-js/invoice-check-jp, orientados a texto japones y a verificacion de facturas. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Existe una variante separada del drafter, D-PACE v2 (sha256 con prefijo 6a5ceb6209eb004a), pensada para emparejarse con pesos target en FP8 y que alcanza 2.600 rec/s a concurrencia 1. El modelo base declarado es FSCCS/Qwen3.5-4B-MMFlash, con ajuste fino posterior sobre oneiron-dev/Qwen3.5-4B-ja-receipt.

## Capacidades

- Aceleracion de decodificacion especulativa para el target Qwen3.5-4B-ja-receipt en vLLM, con ganancias de hasta 3.37x en BF16 y 3.99x en FP8 a concurrencia 1.
- Extraccion estructurada de campos de recibos japoneses (fecha, total, impuestos, emisor) bajo esquema JSON estricto validado con xgrammar.
- Generacion compatible con decodificacion greedy (temperature = 0) y con calibracion top_logprobs = 5 en la misma pasada.
- Soporte de serving asincrono (--async-scheduling) y de atencion FLASH_ATTN en BF16 o TRITON_ATTN en FP8.
- Capacidades multilingues limitadas a japones e ingles segun los metadatos del modelo.
- No es un modelo de proposito general: no se documentan tool calling, agentes, vision ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion masiva de recibos japoneses: el drafter acelera la extraccion de los cuatro campos estructurados (fecha, total, impuestos, emisor) en pipelines de contabilidad, manteniendo paridad exacta del 97.4% con el target.
- Procesamiento por lotes en servidores con una sola GPU: con concurrencia 16 alcanza 4.586 rec/s en BF16 y 5.118 rec/s en FP8, adecuado para ingesta nocturna de lotes documentales.
- Servicio de baja latencia por documento: a concurrencia 1 logra 2.20 rec/s (unos 455 ms por recibo) en BF16, util para APIs interactivas de validacion de gastos.
- Verificacion de facturas y control de gastos: el modelo base se entreno con datos de invoice-check-jp, por lo que el drafter acelera flujos de auditoria y conciliacion.
- Despliegue en infraestructura FP8: la variante D-PACE v2 permite servir con pesos target FP8 y reducir latencia mediana a concurrencia 16 hasta 2.82x respecto al batching sin drafter.
- Calibracion de confianza en produccion: la integracion con top_logprobs = 5 permite obtener AUROC de campo de 0.9279 en la misma pasada de decodificacion, util para enrutar documentos dudosos a revision humana.

## Benchmarks y rendimiento

Resultados del run JO-149c-q4b-mmflash-v2-frontier-heldout sobre una RTX 4090, split de test JaWildText receipt_kie con 500 recibos, esquema JSON estricto y decodificacion greedy:

| Configuracion de serving | Parse OK | rec/s a c=1 (mediana) | Aceleracion vs BF16 | rec/s a c=16 | ACR en TEST | Paridad exacta de cuatro campos | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B-ja-receipt BF16 sin drafter | 499/500 | 0.652 | 1.00x | 3.234 | 48.6% | control | 20514 |
| BF16 + este drafter (k=15, async) | 499/500 | 2.200 | 3.37x | 4.586 | 49.4% | 97.4% | 21980 |
| FP8 + drafter D-PACE v2 (k=15, async) | 497/500 | 2.600 | 3.99x | 5.118 | 48.8% | 84.6% | 22864 |
| FP8 control async batch (c=48) | 499/500 | no aplica | no aplica | 5.085 | 48.8% | 84.4% | 22760 |

Datos adicionales reportados: longitud media aceptada de 7.74 tokens por paso a c=1 y 8.14 a c=16; AUROC de campo de 0.9279 con el calibrador congelado receipt_calibrator_v1.json; latencia p50 end-to-end de 2755.6 ms a c=16 con FP8 + D-PACE v2. La comparacion de exactitud entre control y drafter no es estadisticamente significativa (McNemar bilateral p = 0.125). No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM pico medida: 21980 MiB en BF16 con drafter, 22864 MiB en FP8 con D-PACE v2 y 20514 MiB en BF16 sin drafter, es decir, en torno a 21-23 GB.
- GPU recomendadas: RTX 4090 (unica GPU usada en los benchmarks publicados); se desconoce el comportamiento en A100 o H100.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM (por ejemplo, RTX 4080 o 4070) segun los picos medidos.
- Opciones de despliegue: vLLM con decodificacion especulativa, k = 15, --async-scheduling y --no-enable-prefix-caching; backend de atencion FLASH_ATTN en BF16 o TRITON_ATTN en FP8.
- Throughput estimado: 2.20 rec/s a c=1 y 4.586 rec/s a c=16 en BF16; 2.600 rec/s a c=1 y 5.118 rec/s a c=16 en FP8 con D-PACE v2.
- No se dispone de datos de latencia para llama.cpp, Ollama o TGI; el modelo esta pensado para vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-ja-receipt-MMFlash (este) | 537.427.200 | Drafter especulativo de 5 capas | no disponible | 2.20 rec/s a c=1 en BF16 | apache-2.0 | Hugging Face, 37 descargas |
| Qwen3.5-4B-ja-receipt (target) | no disponible | Modelo generativo de OCR de recibos | no disponible | 0.652 rec/s a c=1 en BF16 | no disponible | Hugging Face |
| Qwen3.5-4B-MMFlash (base) | no disponible | Modelo base de la familia Qwen3.5 | no disponible | no disponible | no disponible | Hugging Face |
| Drafter D-PACE v2 (variante del autor) | no disponible | Drafter para target FP8 | no disponible | 2.600 rec/s a c=1 en FP8 | no disponible | Hugging Face |

No se dispone de datos publicados de otros drafters especializados en OCR japones con los que comparar directamente.

## Limitaciones y advertencias

- El modelo no es autonomo: requiere el target oneiron-dev/Qwen3.5-4B-ja-receipt y vLLM con decodificacion especulativa; no funciona como modelo de chat o generacion por si solo.
- Las ganancias de velocidad dependen de la configuracion de serving (k = 15, --async-scheduling); con otros ajustes el rendimiento cae, como muestra la diferencia entre 1.62 rec/s y 2.20 rec/s con los mismos pesos.
- La exactitud del pipeline completo es del 49.4% en ACR sobre el split de test, por lo que se requiere validacion y revision humana en produccion.
- La variante FP8 con D-PACE v2 reduce la paridad exacta de cuatro campos al 84.6% frente al 97.4% en BF16, un compromiso relevante para flujos con requisitos estrictos de exactitud.
- El ambito linguistico se limita a japones e ingles; no se documenta soporte para castellano ni otros idiomas.
- Existen riesgos de alucinacion inherentes al target en la extraccion de campos, aunque el esquema JSON estricto y la calibracion con top_logprobs mitigan parte del problema.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el target tienen condiciones propias que deben verificarse por separado.
- Un recibo del conjunto de test fallo el parseo en la mayoria de configuraciones (499/500 en BF16, 497/500 en FP8), lo que indica fragilidad ante entradas atipicas.
- El rendimiento publicado se midio en una unica RTX 4090 con carga de host variable; la reproducibilidad en otros entornos no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Modelo target: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset JaWildText: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset invoice-check-jp: https://huggingface.co/datasets/raihan-js/invoice-check-jp
