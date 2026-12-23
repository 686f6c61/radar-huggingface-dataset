# oneiron-dev/LightOnOCR-3-4B-ja-receipt

## Resumen

LightOnOCR-3-4B-ja-receipt es un ajuste fino (fine-tune) del modelo de visión-lenguaje LightOnOCR-3-4B, desarrollado por oneiron-dev, especializado en la extracción estructurada de campos de recibos de comercio minorista japoneses y facturas cualificadas (適格請求書) a formato JSON. El modelo recibe directamente la fotografía del documento y devuelve campos como emisor, fecha, total, impuestos, número de registro y líneas de detalle, sin necesidad de un paso OCR separado.

Con 4.539.265.536 parámetros y licencia Apache-2.0, el modelo está construido sobre la arquitectura Qwen3.5 (etiqueta `qwen3_5`) y se distribuye en formato safetensors con un tamaño de repositorio de 9,1 GB. Su relevancia radica en que aborda un problema real de automatización documental en Japón: la extracción fiable de campos críticos de facturas cualificadas, donde el modelo base y el ajuste previo del mismo autor (Qwen3.5-4B-ja-receipt) obtienen resultados muy inferiores.

El modelo incluye además un calibrador de confianza (`receipt_calibrator_v1.json`) basado en predicción conforme (conformal prediction) que permite marcar cada campo como seguro o no seguro, lo que facilita la integración en flujos de producción con revisión humana selectiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (visión-lenguaje, etiqueta `qwen3_5`) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuración de vLLM usa `--max-model-len 6144`) |
| Tipos de cuantización | BF16 (servido por defecto); existe una build W4A16 publicada por el autor |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lightonai/LightOnOCR-3-4B`, un modelo de visión-lenguaje basado en la familia Qwen3.5. La arquitectura concreta (transformer denso, atención lineal, etc.) no se detalla en la información disponible; la etiqueta `qwen3_5` y el tamaño de 4,5 mil millones de parámetros son los únicos datos arquitectónicos confirmados. El modelo procesa imágenes de documentos directamente y genera JSON estructurado mediante decodificación con esquema JSON estricto.

El entrenamiento se realizó sobre los datasets `llm-jp/jawildtext` y `raihan-js/invoice-check-jp`, según las etiquetas del repositorio. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se documenta una innovación destacable: un calibrador de confianza basado en predicción conforme (conformal prediction) con presupuesto de error del 1 % (gate `alpha_01pct`), que permite filtrar campos dudosos en producción. El autor también publica un drafter de decodificación especulativa (MMFlash) para acelerar la inferencia.

## Capacidades

- Extracción de campos de recibos y facturas japonesas a JSON con esquema estricto: emisor, fecha (YYYY-MM-DD), total, impuesto, base imponible al 10 % y 8 %, cuota de impuesto al 10 % y 8 %, número de registro T + 13 dígitos y líneas de detalle (nombre, precio, cantidad).
- Procesamiento de múltiples vistas de imagen en un mismo prompt (hasta dos imágenes por prompt según la configuración de vLLM): imagen completa más recorte ampliado de la cabecera para recibos.
- Salida de probabilidades de log (log probabilities) por token, que el cliente recoge para aplicar el calibrador de confianza.
- Decodificación con esquema JSON estricto.
- Capacidad de visión integrada (modelo VLM) sin paso OCR intermedio.
- Soporte de japonés e inglés.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Automatización contable de facturas cualificadas japonesas: el modelo extrae los cuatro campos clave (emisor, fecha, total, número de registro) con una tasa de acierto completa de 85 sobre 114 facturas de test, lo que permite reducir drásticamente la introducción manual en sistemas de contabilidad.
- Procesamiento de recibos de comercio minorista con doble vista: enviando la foto completa y un recorte ampliado de la cabecera, el modelo obtiene un 49,40 % de coincidencia exacta en recibos de test de JaWildText, útil para digitalización masiva de tickets.
- Verificación de cumplimiento fiscal: el número de registro se extrae correctamente en 113 de 114 facturas del test, lo que permite ejecutar la comprobación Mod-9 de la NTA (Agencia Tributaria Nacional japonesa) de forma automatizada.
- Flujos con revisión humana selectiva: aplicando el calibrador `receipt_calibrator_v1.json` con el gate `alpha_01pct`, el sistema marca cada campo como seguro o no seguro, de modo que solo se revisan manualmente los campos dudosos (pasa algo menos de la mitad de los campos con un presupuesto de error del 1 %).
- Integración en pipelines de CI/CD de sistemas de gestión documental: el modelo se sirve con vLLM y se consume mediante un cliente OpenAI-compatible, lo que facilita su despliegue como microservicio de extracción documental.
- Validación cruzada aritmética en producción: el modelo permite comprobar automáticamente que `taxable_10 + tax_10 + taxable_8 + tax_8 == total`, detectando extracciones incoherentes antes de persistir el JSON.
- Aceleración mediante decodificación especulativa: en entornos con requisitos de latencia estrictos, se puede añadir el drafter MMFlash o usar la build W4A16, que según el autor es aproximadamente el doble de rápida sin drafter.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| BizDocVQA, facturas cualificadas japonesas (n = 114), coincidencia exacta de todos los campos críticos | LightOnOCR-3-4B-ja-receipt | 74,56 % |
| BizDocVQA, facturas cualificadas japonesas (n = 114), coincidencia exacta de todos los campos críticos | Qwen3.5-4B-ja-receipt | 0,9 % |
| JaWildText TEST, recibos, coincidencia exacta | LightOnOCR-3-4B-ja-receipt | 49,40 % (frente a 48,8 % del modelo de referencia) |
| Facturas (n = 114), los cuatro campos clave correctos | LightOnOCR-3-4B-ja-receipt | 85 de 114 |
| Facturas (n = 114), los cuatro campos clave correctos | Qwen3.5-4B-ja-receipt | 1 de 114 |
| Facturas (n = 114), número de registro correcto | LightOnOCR-3-4B-ja-receipt | 113 de 114 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el autor indica que se ejecutó con vLLM en una GPU de 24 GB, con `--gpu-memory-utilization 0.88` y `--max-model-len 6144`, por lo que hay que planificar al menos 24 GB de VRAM para la versión BF16.
- GPU recomendadas: no se especifican modelos concretos; una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) es el mínimo documentado por el autor.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090, según la configuración de vLLM indicada por el autor.
- Opciones de despliegue: vLLM (comando documentado con `--dtype bfloat16`, `--max-model-len 6144`, `--gpu-memory-utilization 0.88`, `--max-num-seqs 16`, `--limit-mm-per-prompt '{"image":2}'`, `--no-enable-prefix-caching` y `--trust-remote-code`); existe una build W4A16 publicada por el autor para mayor velocidad.
- Latencia y throughput estimados: aproximadamente un documento cada dos segundos procesando de uno en uno; la build W4A16 es aproximadamente el doble de rápida sin drafter; el drafter MMFlash permite acelerar aún más mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en facturas japonesas (campos críticos exactos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-ja-receipt | 4.539.265.536 | no disponible | 74,56 % (n = 114) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-ja-receipt | no disponible | no disponible | 0,9 % (n = 114) | no disponible | Hugging Face |
| LightOnOCR-3-4B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información proporcionada; no hay datos de benchmarks de otros modelos comparables.

## Limitaciones y advertencias

- El nombre de la tienda solo es exacto aproximadamente la mitad de las veces en recibos de comercio minorista; el autor recomienda revisión humana de ese campo.
- En facturas, la base imponible al 10 % (`taxable_10`) es incorrecta aproximadamente una vez de cada cinco, y el modelo se muestra confiado cuando falla: las probabilidades de token no avisan del error. Se recomienda validar aritméticamente que `taxable_10 + tax_10 + taxable_8 + tax_8 == total` y ejecutar la comprobación Mod-9 de la NTA sobre el número de registro.
- El calibrador de confianza debe aplicarse manualmente sobre las puntuaciones brutas; el script cliente solo recoge las puntuaciones. El gate del 5 % superó su presupuesto de error en cadenas de tiendas no vistas durante el test; el autor recomienda usar el gate más estricto (`alpha_01pct`).
- La configuración de vLLM requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene revisarlo antes de desplegar.
- Riesgo de alucinación en campos no impresos en el documento: el esquema JSON admite `null` para campos ausentes, pero no se documenta la tasa de falsos positivos.
- Limitaciones de idioma: el modelo está orientado a japonés e inglés; no se documenta rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se detallan condiciones adicionales del modelo base.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá del `--max-model-len 6144` usado en la configuración de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Modelo previo del autor: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Drafter MMFlash: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Build W4A16: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Metadatos de release en JSON: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt/resolve/main/oneiron-release.json
