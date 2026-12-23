# oneiron-dev/Qwen3.5-4B-ja-receipt

## Resumen

Qwen3.5-4B-ja-receipt es un fine-tune del modelo base Qwen/Qwen3.5-4B desarrollado por oneiron-dev, especializado en la extracción de campos estructurados (OCR y key information extraction) de recibos y facturas japoneses, devolviendo directamente JSON sin necesidad de un pipeline OCR separado. El modelo recibe una fotografía del recibo y emite un objeto JSON con campos como emisor, fecha, total, impuesto, desglose de tipos impositivos (10 % y 8 %) e ítems.

El modelo está pensado para document AI en japonés, con 4.539.265.536 parámetros totales en formato safetensors (repo de 9,1 GB) y licencia Apache 2.0. Su principal valor diferencial es que incluye un calibrador de predicción conformal que clasifica cada campo extraído como "seguro" o "no seguro", lo que permite construir flujos de revisión humana selectiva en producción.

La model card advierte de forma explícita de que el modelo no lee los números de registro de factura (T-numbers) y de que el campo más débil es el nombre del emisor (acierto exacto del 51,8 % en el conjunto de test), por lo que recomienda revisión humana de ese campo y remite a un modelo más reciente (LightOnOCR-3-4B-ja-receipt) para facturas con T-numbers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida con Gated DeltaNet (según notas de la model card sobre vLLM) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (el ejemplo usa `bfloat16`) |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo de la familia Qwen3.5 que, según las notas de despliegue incluidas en la model card, emplea una arquitectura híbrida con Gated DeltaNet. Se trata de un fine-tune orientado a visión-lenguaje (VLM) para lectura de documentos: la model card indica que el modelo procesa imágenes de recibos y emite JSON estructurado sin etapa OCR intermedia, y el despliegue con vLLM utiliza `--limit-mm-per-prompt '{"image":1}'`, lo que confirma soporte multimodal de entrada de imagen.

Los datasets citados en las etiquetas del modelo son `llm-jp/jawildtext` (corpus japonés) y `raihan-js/invoice-check-jp` (facturas japonesas). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles. Como innovación destacable, el repositorio incluye un calibrador de predicción conformal (`calibrate_receipt.py`) con tres niveles de exigencia, pensado para marcar cada campo extraído como fiable o no fiable a partir de los logprobs de la respuesta. También se menciona un drafter especulativo complementario (Qwen3.5-4B-ja-receipt-MMFlash) que acelera la decodificación.

## Capacidades

- Extracción de campos de recibos japoneses a JSON: emisor, fecha (YYYY-MM-DD), total, impuesto, base e impuesto al 10 % y al 8 %, e ítems con nombre, precio y cantidad.
- Procesamiento directo de imagen a JSON (VLM), sin pipeline OCR separado.
- Salida restringida a un esquema JSON definido en el prompt, con soporte de valores nulos cuando un campo no aparece impreso.
- Calibración de confianza por campo mediante predicción conformal, con tres niveles de ajuste (el recomendado es `alpha_01pct`).
- Capacidad multilingüe limitada a japonés e inglés (etiquetas `ja`, `en`).
- Compatible con servidores OpenAI-style vía vLLM, incluyendo retorno de `logprobs` y `top_logprobs` necesarios para el calibrador.
- No soporta la lectura de números de registro de factura (T-numbers) de forma fiable, según la propia model card.

## Casos de uso

- Automatización de contabilidad de gastos: el modelo convierte fotografías de recibos de comercios japoneses en registros JSON con fecha, total e impuesto, listos para volcar en un ERP o sistema de reembolso. El calibrador permite enrutar automáticamente los campos marcados como "no seguros" a revisión humana.
- Procesamiento por lotes de archivo documental: con vLLM y lotes de 16, el modelo procesa unas 3,13 imágenes por segundo en una RTX 4090, adecuado para digitalizar lotes de cientos o miles de recibos históricos.
- Verificación de gastos en viajes de empresa: extracción del importe total y desglose impositivo (10 % y 8 %) para validar políticas de gasto, con el campo emisor sujeto a revisión manual por su menor fiabilidad.
- Extracción de ítems para analítica de compra: la salida incluye lista de `{name, price, qty}`, útil para estudios de consumo o control de inventario a partir de tickets de comercio minorista.
- Flujos de revisión humana selectiva: usando `alpha_01pct`, el 34,6 % de los campos se marcan como seguros con solo un 0,6 % de error entre ellos, lo que permite priorizar la carga de revisión sobre el resto.
- Integración en pipelines de document AI con vLLM: el modelo se sirve con la API compatible con OpenAI y un cliente Python que puntúa la respuesta con el calibrador incluido, encajando en arquitecturas de microservicios existentes.
- Aceleración de lectura en tiempo real con drafter especulativo: combinado con Qwen3.5-4B-ja-receipt-MMFlash, el tiempo por recibo individual baja de unos 2 segundos a aproximadamente tres veces menos manteniendo la precisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de JaWildText (500 recibos):

| Metrica | Valor |
|---|---|
| Fecha correcta | 98,2 % |
| Total correcto | 98,6 % |
| Impuesto correcto | 95,9 % |
| Nombre del emisor correcto (coincidencia exacta) | 51,8 % |
| Los cuatro campos clave correctos a la vez | 48,8 % |

En el conjunto de desarrollo (100 recibos), el modelo base Qwen3.5 4B acertó los cuatro campos clave en 43 casos frente a 52 del fine-tune. En velocidad, con vLLM BF16 y lotes de 16 en una RTX 4090, el modelo base procesó 2,25 recibos por segundo y este fine-tune 3,13 recibos por segundo (media de dos rondas para el fine-tune).

Calibrador conformal: con el ajuste estricto `alpha_01pct`, el 34,6 % de los campos se marcaron como seguros y solo el 0,6 % de esos campos seguros resultaron erróneos. La model card advierte de que el ajuste intermedio dejó pasar más errores de los prometidos en cadenas de tiendas no vistas en entrenamiento.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecutó en una única RTX 4090 de 24 GB con vLLM en `bfloat16` y `--gpu-memory-utilization 0.85`; con 4.539 millones de parámetros en BF16, los pesos ocupan aproximadamente 9 GB, por lo que cabe holgadamente en GPU de 16-24 GB.
- GPU recomendadas: RTX 4090 (probado por el autor), A100, H100 y GPUs de 24 GB o superiores en general.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en GPUs de 16 GB o más con cuantización (no se documentan cuantizaciones específicas en la información disponible).
- Opciones de despliegue: vLLM (comando de ejemplo incluido en la model card, con `--dtype bfloat16 --max-model-len 8192 --limit-mm-per-prompt '{"image":1}'`); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: unos 3,13 recibos por segundo en lotes de 16 en RTX 4090; aproximadamente 2 segundos por recibo en modo individual; con el drafter MMFlash, unas tres veces más rápido en modo individual a la misma precisión.
- Nota de despliegue: en vLLM 0.31 debe desactivarse la decodificación especulativa `ngram` para modelos Qwen3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recibos JP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-4B-ja-receipt | 4,54 B | no disponible (ejemplo con 8192) | Total 98,6 %, fecha 98,2 %, impuesto 95,9 %, emisor 51,8 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Cuatro campos clave correctos en 43/100 (dev) frente a 52/100 del fine-tune | no disponible en la información | Hugging Face |
| oneiron-dev/LightOnOCR-3-4B-ja-receipt | no disponible | no disponible | Lee facturas con T-numbers y al menos igual en recibos, según la model card | no disponible en la información | Hugging Face |

La model card no incluye una comparativa sistemática con otros modelos OCR japoneses de terceros; los únicos puntos de comparación documentados son el modelo base y el modelo hermano LightOnOCR-3-4B-ja-receipt.

## Limitaciones y advertencias

- El campo emisor (nombre de tienda y sucursal) es poco fiable: solo un 51,8 % de coincidencia exacta en el conjunto de test; la model card recomienda revisión humana de ese campo.
- No lee números de registro de factura (T-numbers); para facturas con T-numbers el autor remite a LightOnOCR-3-4B-ja-receipt.
- El calibrador conformal no garantiza sus tasas de error en cadenas de tiendas no vistas en entrenamiento con el ajuste intermedio; se recomienda el ajuste estricto `alpha_01pct`.
- Riesgo de alucinación en campos ausentes: el esquema admite `null`, pero no se documentan tasas de falsos positivos en campos no impresos.
- Sesgos específicos de dominio: entrenado sobre corpus japoneses (JaWildText, invoice-check-jp), por lo que su comportamiento fuera de recibos japoneses de comercio minorista no está caracterizado.
- Idiomas limitados a japonés e inglés; no se documenta soporte para otras lenguas.
- En vLLM 0.31, la decodificación especulativa `ngram` debe permanecer desactivada para modelos Qwen3.5, lo que afecta a configuraciones de producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B, no detalladas en la información disponible.
- El repositorio ocupa 9,1 GB, lo que debe tenerse en cuenta en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano para facturas con T-numbers: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Drafter especulativo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt/resolve/main/oneiron-release.json
- Dataset JaWildText: llm-jp/jawildtext (referenciado en la model card, sin URL directa en la información disponible)
- Dataset invoice-check-jp: raihan-js/invoice-check-jp (referenciado en la model card, sin URL directa en la información disponible)
