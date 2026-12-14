# x8bu/gidi-finance

## Resumen

Gidi-finance es un clasificador ligero para notas financieras personales en vietnamita, desarrollado por el usuario independiente x8bu. El modelo recibe una nota corta del estilo `mượn chú hai 5 xị` ("tomé prestados 5 xị del tío Hai") y devuelve tres campos estructurados: el tipo de transacción (gasto, ingreso, préstamo recibido, préstamo concedido, devolución entrante, devolución saliente, transferencia o reembolso), el span del interlocutor y el span del importe tal como lo escribió el usuario.

La versión actual, `gidi-finance-v3` (release 3.0.0), es un encoder transformer de 4 capas y 768 dimensiones con un vocabulario recortado a 8.338 tokens, exportado a ONNX en INT8. El diseño es deliberadamente on-device: el bundle INT8 ocupa 29,3 MB y la latencia p50 es de aproximadamente 1,4 ms en CPU de un solo hilo sobre Apple Silicon con batch 1. Esto lo sitúa en la categoría de modelos para ejecución local en navegador o dispositivos móviles.

El interés técnico reside en su arquitectura híbrida: la red neuronal solo predice `type` y `target`, mientras que la extracción del importe se delega a un parser determinista basado en reglas (`gidi.value_parser`), sin cabeza neuronal ni CRF. El modelo está publicado con licencia Apache 2.0 y su pipeline es `text-classification`, aunque incorpora etiquetado de spans.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (4 capas, 768 dimensiones), exportado a ONNX |
| Parámetros totales | no disponible (el autor no publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens para el encoder; el parser de reglas procesa la nota completa |
| Tipos de cuantización | INT8 (recomendado) y FP32 (referencia de paridad) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`) más tokenizer y `config.json` en un bundle |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas encadenadas. Primero, un encoder transformer de 4 capas y 768 dimensiones con vocabulario truncado a 8.338 tokens, empaquetado en un grafo ONNX, que predice la etiqueta `type` y el span de `target`. Segundo, un paso de *word snap* que expande el span de `target` hasta los límites de la palabra completa (por ejemplo, `pbank` dentro de `rut tien vpbank 1tr` pasa a `vpbank`). Tercero, un parser determinista basado en reglas (`gidi.value_parser`, versión 1) que extrae el importe de la nota original; el `config.json` registra la versión del parser y el runtime rechaza cargar el bundle si no coincide.

El texto se normaliza a NFC y se trunca a 32 tokens para el encoder, mientras que el parser lee la nota completa, incluido el texto posterior al punto de corte. No hay cabeza neuronal para el importe: la versión anterior usaba una cabeza con CRF y la v3 la sustituyó por reglas, lo que elimina la puntuación de confianza (`value_confidence` es siempre `null`). El autor no detalla el volumen de datos de entrenamiento, la composición del corpus ni si hubo ajuste por RLHF o DPO. La model card menciona un conjunto de anotación específico (`docs/annotation-v3.md`) con reglas para deudas y regalos, y advierte que los datos de entrenamiento de esta versión no aplican aún la regla de regalos.

## Capacidades

- Clasificación de tipo de transacción en ocho categorías: expense, income, borrow, lend, repayment_in, repayment_out, transfer y refund.
- Extracción del span del interlocutor (`target`) con word snap y offsets en puntos de código.
- Extracción del span del importe (`value`) mediante parser determinista, incluido texto más allá de los 32 tokens del encoder.
- Detección de truncamiento mediante el campo `truncated` en la salida.
- Inferencia on-device en navegador con onnxruntime-web en INT8, según la demo del autor.
- Procesamiento de notas cortas en vietnamita con normalización NFC.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Registro automático de gastos en apps de finanzas personales: el usuario escribe una nota libre y el modelo devuelve tipo, interlocutor e importe para poblar la base de datos sin formularios.
- Clasificación de movimientos bancarios importados: las descripciones de transacciones se procesan en lote para asignar categoría y contraparte antes de la revisión manual.
- Ejecución local en el navegador: con el bundle INT8 de 29,3 MB y onnxruntime-web, la clasificación ocurre en el cliente sin enviar datos financieros a un servidor.
- Aplicaciones móviles offline: la latencia de 1,4 ms p50 permite clasificar mientras el usuario escribe, con feedback inmediato en un dispositivo de gama media.
- Preprocesado para asistentes conversacionales de finanzas: el modelo estructura la nota y el sistema posterior puede decidir si pide confirmación o registra directamente.
- Normalización de datos para análisis: convertir notas heterogéneas en registros tabulares (tipo, contraparte, importe) para agregaciones y presupuestos.
- Filtrado previo en pipelines de contabilidad doméstica: descartar o etiquetar entradas ambiguas antes de un paso de revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto `human-value-02` (200 notas, 190 evaluadas, etiquetas generadas por dos LLM independientes y arbitradas; no son etiquetas humanas). La columna v2 corresponde al bundle `gidi-finance-v2` ejecutado sin cambios sobre las mismas 190 notas.

| `human-value-02` (n = 190) | gidi-finance-v3 | gidi-finance-v2 |
|---|---|---|
| `type` correcto | 92,11 % | 75,79 % |
| `target` coincidencia exacta | 85,26 % | 74,74 % |
| `value` coincidencia exacta | 100,00 % | 98,42 % |
| end-to-end | 78,95 % | 59,47 % |

Conjuntos más antiguos, que solo evalúan `type` y `target`:

| Conjunto | `type` v3 | `type` v2 | `target` v3 | `target` v2 |
|---|---|---|---|---|
| Test congelado (n = 105) | 94,29 % | 94,29 % | 92,38 % | 88,57 % |
| probe-v1 (n = 81) | 82,72 % | 77,78 % | 85,19 % | 81,48 % |

El autor indica que las cifras provienen de una única evaluación con semilla 1 fijada antes del entrenamiento y que, con conjuntos tan pequeños, diferencias de pocos puntos porcentuales pueden no ser significativas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en INT8 (bundle de 29,3 MB) y en torno a 0,5 GB en FP32 (114 MB de pesos); no requiere GPU.
- CPU: cualquier procesador moderno de escritorio o móvil; el autor reporta 1,4 ms p50 en CPU de un solo hilo sobre Apple Silicon con batch 1.
- GPU: no necesaria; puede ejecutarse en GPU integrada o dedicada sin requisitos relevantes.
- Cabe holgadamente en cualquier GPU de consumo, incluida una RTX 3050 o inferior, y en dispositivos móviles.
- Despliegue: onnxruntime (Python >= 3.12, onnxruntime >= 1.30.0, tokenizers >= 0.23.2, numpy >= 2.0) con el paquete `gidi`; en navegador, onnxruntime-web con el bundle INT8.
- Throughput: no disponible más allá de la latencia p50 indicada para batch 1.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (clasificación de notas financieras en vietnamita, on-device, con extracción de spans y licencia permisiva). Como referencia de categoría, cabría contrastar con clasificadores multilingües genéricos tipo XLM-R o PhoBERT ajustados, pero no se dispone de datos de rendimiento de esas alternativas sobre este dominio concreto, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente para vietnamita; no generaliza a otros idiomas.
- El encoder trunca a 32 tokens; las notas más largas pierden contexto en la predicción de `type` y `target`, aunque el importe se extrae de la nota completa.
- La regla de regalos (el receptor como `target`) no está aplicada en los datos de entrenamiento de esta versión; las notas sobre regalos son un punto débil reconocido por el autor.
- `value_confidence` es siempre `null` porque el parser es determinista; no hay señal de incertidumbre para el importe.
- Las métricas publicadas usan etiquetas generadas por LLM, no etiquetas humanas, y se basan en conjuntos pequeños (81 a 190 ejemplos), con una única evaluación.
- Riesgo de alucinación de spans: el word snap puede expandir un span a una palabra contigua incorrecta en casos límite.
- El modelo depende del paquete `gidi` para el parser de reglas; no es autónomo solo con el grafo ONNX.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un proyecto experimental personal.
- Sin datos publicados sobre sesgos demográficos o geográficos en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x8bu/gidi-finance
- Demo: https://gidi.8bu.dev
- Documentación de anotación (referenciada): `docs/annotation-v3.md` en el repositorio del autor
- Releases con bundles INT8 y FP32 y manifiestos de checksums: página de releases del repositorio del autor (GitHub)
