# todo1111/drawing-ocr-reader-z29a

## Resumen

drawing-ocr-reader-z29a es un modelo de OCR especializado en planos de ingeniería, desarrollado por el usuario todo1111. Se trata de un fine-tuning mediante LoRA (rango 16) del modelo base Qwen/Qwen3.5-2B, con los pesos fusionados en el checkpoint final. El modelo recibe un recorte de un plano técnico y devuelve una respuesta estructurada en JSON con los campos `type` y `text`, clasificando el contenido como legible o `unreadable` cuando el recorte está demasiado degradado para su lectura fiable.

El modelo resuelve un problema concreto: la extracción automática de anotaciones en planos de ingeniería (tolerancias geométricas, cotas, rugosidades, chaflanes, datums y etiquetas de vistas), un dominio donde los OCR genéricos fallan por la densidad de símbolos técnicos y la variedad de formatos de anotación. Su relevancia radica en que combina un tamaño reducido (2.213.241.664 parámetros) con entrenamiento específico sobre datos sintéticos generados a partir de piezas de Zero-to-CAD, lo que permite desplegarlo en hardware modesto.

La versión z29a introduce mejoras sobre z28b en la detección de recortes ilegibles, en tolerancias unilaterales y de letra pequeña, en notaciones de chaflán y en la discriminación de caracteres únicos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA r16 sobre Qwen/Qwen3.5-2B, pesos fusionados) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se adapta mediante LoRA de rango 16, cuyos pesos se han fusionado en el checkpoint final. El entrenamiento se realizó exclusivamente sobre datos sintéticos derivados de piezas de Zero-to-CAD: tres lotes del generador v28 y tres lotes del generador v29, con un total de 26.792 filas, una época y aumento de datos de letra pequeña con probabilidad 0,6 y factores de escala entre el 30 % y el 100 %.

La versión z29a corrige la etiqueta `unreadable` respecto a z28b: la cantidad de recorte en los bordes de los caracteres se determina a partir de la altura de la letra sin margen (30-50 % para letras, 45-60 % para tolerancias geométricas); los elementos multilínea (con `/` o salto de línea) y las rugosidades no se recortan por arriba ni por abajo; y en los datums se conserva solo el 30-40 % del recuadro tras ampliar. El generador v29 añade tolerancias unilaterales (Φ70 -0.003), tolerancias de letra pequeña (R0.5 ±0.3, +0.2/0, 0/-0.03, ±0.2), notaciones de chaflán (C0.5, 2-C3, C2 ALL AROUND, 1-C2 según JIS B 0001), discriminación de caracteres únicos (nombres de vista sin marco como A, A-A, B部, globos de una letra, datums con línea de referencia y triángulo).

El modelo debe usarse con el modo de pensamiento desactivado y temperatura 0. El formato de pregunta y respuesta, así como los nombres de tipo, son idénticos a los de z28b e incluyen la categoría `unreadable`.

## Capacidades

- Lectura de recortes de planos de ingeniería y devolución de JSON con `type` y `text`.
- Clasificación del contenido en tipos de anotación técnica: tolerancias, cotas, rugosidades, chaflanes, datums, nombres de vista y globos.
- Detección de recortes ilegibles mediante la etiqueta `unreadable`.
- Reconocimiento de tolerancias unilaterales y de letra pequeña.
- Interpretación de notaciones de chaflán en varios formatos (incluido JIS B 0001).
- Discriminación de caracteres únicos en etiquetas de vista y datums.
- Salida estructurada en JSON, apta para integración en pipelines.
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso

- Digitalización de planos de ingeniería: el modelo procesa recortes de anotaciones y devuelve pares tipo/texto en JSON, lo que permite reconstruir una capa de metadatos estructurados sobre planos escaneados o exportados desde CAD.
- Control de calidad en inspección dimensional: al extraer automáticamente tolerancias y cotas de los planos, se pueden comparar con mediciones de metrología y detectar discrepancias en la especificación.
- Integración en pipelines de CAD/PDM: la salida JSON con `type` y `text` encaja directamente en un esquema de base de datos o en un sistema de gestión documental para indexar anotaciones por tipo.
- Detección de anotaciones ilegibles en escaneos de baja calidad: la etiqueta `unreadable` permite marcar recortes que requieren revisión humana, reduciendo falsos positivos en la extracción automática.
- Generación de inventarios de tolerancias geométricas: el modelo distingue tolerancias geométricas de cotas y rugosidades, lo que facilita construir listados de requisitos por pieza.
- Revisión de cumplimiento de normas de dibujo: la capacidad de reconocer notaciones de chaflán en formatos JIS B 0001 y otras convenciones permite auditar la adherencia de los planos a una norma concreta.
- Extracción de etiquetas de vista y datums para navegación de planos: la discriminación de caracteres únicos (A, A-A, B部) ayuda a vincular anotaciones con sus vistas correspondientes.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación sintético del generador v29 (50 planos), medidos como porcentaje de acierto conjunto de tipo y texto:

| Metrica | z28b | z29a (este modelo) |
|---|---|---|
| Recortes limpios (2.584 elementos) | 91,3 | 93,5 |
| Recortes degradados (2.557 elementos) | 89,9 | 92,7 |
| Recortes limpios, tolerancias (`tol`) | 81,2 | 89,8 |
| Recortes degradados, tolerancias (`tol`) | 82,2 | 89,6 |
| Recortes degradados, `unreadable` | 84,4 | 92,7 |
| Falsos `unreadable` en recortes legibles (limpios / degradados) | 30 / 18 | 11 / 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 2,2 mil millones de parámetros en precisión completa (fp32) ocuparía aproximadamente 8,8 GB de pesos; en bf16/fp16, unos 4,4 GB, coherente con el tamaño del repositorio (4,4 GB).
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090) en bf16, y con GPU de gama media mediante cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con al menos 6-8 GB de VRAM en bf16, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: no disponible. El formato safetensors es compatible con frameworks estándar de inferencia (Transformers, vLLM, TGI), pero el autor no especifica ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-z29a | 2.213.241.664 | no disponible | 93,5 % en recortes limpios (val sintética propia) | apache-2.0 | Hugging Face |
| drawing-ocr-reader-z28b | no disponible | no disponible | 91,3 % en recortes limpios (val sintética propia) | no disponible | no disponible |
| Qwen/Qwen3.5-2B (modelo base) | 2B (aprox.) | no disponible | no disponible para OCR de planos | no disponible en esta ficha | Hugging Face |

No se dispone de datos de modelos comparables de OCR de planos de ingeniería en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos generados a partir de piezas de Zero-to-CAD; el rendimiento sobre planos reales escaneados no está documentado.
- El conjunto de validación es sintético (50 planos del generador v29), por lo que las cifras de rendimiento pueden no trasladarse a datos reales.
- Debe usarse con el modo de pensamiento desactivado y temperatura 0; no se documenta el comportamiento con otros ajustes.
- El formato de pregunta y respuesta y los nombres de tipo están fijados por z28b; cambios en el esquema de entrada o salida pueden degradar el rendimiento.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse.
- No se documentan requisitos de hardware oficiales ni opciones de cuantización probadas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z29a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
