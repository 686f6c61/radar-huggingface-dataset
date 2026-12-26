# todo1111/drawing-ocr-reader-z41v

## Resumen
Todo1111/drawing-ocr-reader-z41v es un modelo de OCR especializado en dibujos técnicos de ingeniería mecánica (estilo GB chino), derivado por ajuste fino de Qwen/Qwen3.5-2B. Lee un recorte que contiene un único ítem de texto y devuelve un objeto JSON con la forma `{"type": ..., "text": ...}`, donde `type` es una de 28 categorías definidas en la model card (dim, tol, hole, thread, rough, gdt, title, bom, etc.) y `text` reproduce literalmente lo impreso, incluyendo símbolos como Φ, ±, °, ×, ↧, ⌴, ⌵ o □.

El modelo tiene 2.213.241.664 parámetros en pesos completos (un modelo de 2B denso, sin parámetros activos por ser denso) y se distribuye en safetensors bajo licencia Apache 2.0. El ajuste se realizó con LoRA de rango 16 durante una época sobre 26.763 líneas de entrenamiento, aplicando LoRA tanto al componente lingüístico como a la parte de imagen (atención, MLP y merger), y fusionando después los pesos.

Su relevancia radica en que aborda una tarea de extracción estructurada muy poco cubierta por modelos generalistas: la lectura de acotaciones normalizadas en planos (tolerancias apiladas, roscas con líneas de taladro, rugosidades con o sin valor, marcos de tolerancia geométrica, tablas de título, lista de piezas y cajetín de revisiones) devolviendo directamente JSON tipado en lugar de texto libre. Se publica con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen/Qwen3.5-2B, ajustada con LoRA (r=16) y pesos fusionados |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente (los pesos safetensors son compatibles con cuantización estándar del ecosistema transformers/GGUF, no documentada por el autor) |
| Idiomas soportados | no disponible como lista; la model card está redactada en japonés y la instrucción de inferencia en inglés, con datos de entrenamiento en chino GB en los campos de texto |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 4.4 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un modelo multimodal de aproximadamente 2,21 mil millones de parámetros. El autor indica que se ajustó con LoRA de rango 16 durante 1 época, aplicando adaptadores tanto al lado lingüístico como al lado de imagen (atención, MLP y merger), y que posteriormente los pesos se fusionaron en el checkpoint final.

El conjunto de entrenamiento consta de 26.763 líneas con la misma configuración, preguntas y número de filas que los modelos previos z29a y z40 de la misma serie. Las imágenes empleadas son exclusivamente dibujos sintéticos generados a partir de piezas de Zero-to-CAD. Respecto a z40, el autor reemplazó 6.600 líneas: límites de un solo lado como Φ11.4MAX pasan a `limit_dim`; tolerancias entre paréntesis como (24 ±0.2) a `ref_dim`; C seguido de número con tolerancia pasa a `chamfer`; añadió dimensiones de 3 a 4 dígitos para evitar lecturas tipo 293→29.3 y evitar espacios dentro de números; añadió hilos de múltiples líneas (taladro previo y profundidad efectiva), valores Ra/Rz tal cual se imprimen y símbolos de rugosidad sin valor completados con su valor; y añadió texto contiguo a ítems que no son `tol` manteniendo el tipo original. La principal diferencia de z41v frente a z41 es precisamente haber aplicado LoRA también en la parte de imagen.

No se especifican tamaño de vocabulario, número de tokens de entrenamiento, tratamiento de datos de visión adicionales, ni técnicas de decodificación especulativa o RLHF/DPO. La model card recomienda inferencia con el razonamiento desactivado (etiquetas think desactivadas) y temperatura 0.

## Capacidades
- Lectura de un recorte con un único ítem de texto y salida en JSON estricto con campos `type` y `text` (28 tipos definidos).
- Clasificación fina de acotaciones: `basic_dim`, `ref_dim`, `limit_dim`, `fit`, `tol`, `hole`, `thread`, `dia`, `radius`, `angle`, `chamfer`, `dim_other`, `dim`, `general_tol`, `gdt`, `datum`, `rough`, `rough_general`, `treatment`, `weld`, `knurl_mark`, `local_note`, `note`, `title`, `bom`, `revision`, `spec_table`, `view` y `balloon`.
- Lectura literal de símbolos y operatoria de tolerancias: Φ, ±, °, ×, ↧, ⌴, ⌵, □, tolerancias apiladas tipo `20 +0.02/0`, rugosidad sin valor como √, √○ o √‾.
- Salida estructurada para tablas (title, bom, revision, spec_table, general_tol) con campos `title`, `fields`, `records` y `text`.
- Gestión de múltiples líneas dentro de un mismo ítem (bloques de notas, hilos con taladro previo y profundidad efectiva), unidas con salto de línea en `text`.
- Detección de recortes sin ítem textual: `{"type": "none", "text": ""}`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión general más allá del OCR de planos, ni audio.
- Capacidad multilingüe no documentada; los textos de entrenamiento provienen de planos de estilo GB chino, con instrucciones de inferencia en inglés.

## Casos de uso
- Digitalización de planos heredados: recortar cada acotación de un plano en imagen o PDF y pasar el recorte por el modelo para obtener JSON tipado que alimente una base de datos de metrología; es adecuado porque la salida está normalizada en 28 tipos y reproduce literalmente el texto impreso.
- Control de calidad en inspección: extraer tolerancias (tol, fit, limit_dim) y marcos de tolerancia geométrica (gdt) de un plano para generar automáticamente listas de control dimensional; el modelo distingue explícitamente tolerancias stacked y límites de un solo lado.
- Población automática de tablas de piezas y cajetines de revisión: con un recorte de la tabla completa, el modelo devuelve `records` con columnas y valores, evitando alucinar contenido en celdas al emitir `table` en lugar de `text`.
- Extracción de requisitos técnicos: leer bloques de notas y requisitos técnicos multi-línea (`note`, `local_note`, `treatment`) para construir la lista de especificaciones de fabricación del plano.
- Análisis de llamadas a rosca y taladros: leer acotaciones `thread` con taladro previo y profundidad, extraer dimensiones `hole` con profundidad y avellanado, y alimentar una BOM de utillaje.
- Enriquecimiento de bases CAD/MES: clasificar recortes de vistas y etiquetas (`view`, `balloon`, `datum`) para reconstruir la estructura de secciones y detalles de un plano junto a la información dimensional.
- Preprocesado de planos antes de un RAG documental: convertir cada ítem textual en un registro tipado, permitiendo consultas del tipo «todos los agujeros Φ8 con profundidad 15» o «rugosidades Ra superiores a 3.2».

## Benchmarks y rendimiento
Resultados publicados por el autor sobre validación sintética (porcentaje de coincidencia simultánea de tipo y texto). z41 y z41v se evaluaron con transformers; z29a y z40, con vLLM.

| Metrica | z29a | z40 | z41 | z41v (este) |
|---|---|---:|---:|---:|
| Global limpio / degradado | 93.8 / 93.3 | 90.7 / 90.5 | 90.7 / 89.8 | 93.1 / 91.9 |
| dim limpio / degradado | — | 84.5 / — | 87.2 / 86.4 | 94.5 / 92.2 |
| rough limpio / degradado | 97.1 / — | — | 89.5 / 87.5 | 94.7 / 92.4 |
| tol con texto añadido al lado (429 casos) | — | 90.9 | 89.5 | 93.0 |
| Val de tipo nuevo (241 casos) | — | 56.0 | 98.8 | 99.2 |
| Val de ítems no-tol con texto añadido (400 casos) | — | 69.8 | 93.5 | 95.0 |
| Legibles marcados como unreadable (casos) limpio / degradado | 4 / 5 | 22 / 6 | 6 / 0 | 9 / 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 2.213.241.664 parámetros en pesos completos, en bf16/fp16 se sitúa aproximadamente en el entorno de 4,4 GB solo de pesos, más el componente visual y overhead de activaciones y KV cache.
- Cuantización: no documentada por el autor; al ser un modelo safetensors compatible con transformers, es habitual cuantizarlo en el ecosistema local, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; por tamaño (2B) debería caber en GPU de consumo modernas (p. ej. RTX 4090) y previsiblemente en gamas medias con cuantización, pero esta afirmación no está confirmada por el autor.
- Opciones de despliegue: la model card menciona evaluación con transformers y con vLLM (para z29a y z40). No se citan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.
- El repositorio del modelo pesa 4,4 GB, lo que es relevante para almacenamiento y descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| todo1111/drawing-ocr-reader-z41v (este) | 2.213.241.664 | no disponible | Val sintética global 93.1 / 91.9 (limpio / degradado) | apache-2.0 | Hugging Face |
| todo1111/drawing-ocr-reader-z41 | no disponible | no disponible | Val sintética global 90.7 / 89.8 | no disponible | Hugging Face |
| todo1111/drawing-ocr-reader-z40 | no disponible | no disponible | Val sintética global 90.7 / 90.5 | no disponible | Hugging Face |
| todo1111/drawing-ocr-reader-z29a | no disponible | no disponible | Val sintética global 93.8 / 93.3 | no disponible | Hugging Face |

Los únicos comparadores documentados son versiones anteriores de la misma serie del autor. No se dispone de datos publicados de modelos comparables de otros autores para esta tarea específica de OCR tipado de dibujos técnicos.

## Limitaciones y advertencias
- La instrucción de inferencia debe utilizarse literalmente igual que en entrenamiento; cualquier variación en la formulación puede degradar la salida.
- Recomendación explícita del autor: razonamiento desactivado (etiquetas think off) y temperatura 0.
- Todos los datos de entrenamiento son dibujos sintéticos generados a partir de piezas de Zero-to-CAD, no planos reales; el propio autor advierte que las métricas sintéticas pueden no coincidir con el rendimiento en planos reales (cita el caso de z32v, que mejoró en sintético y no cambió en real), y pide priorizar la verificación con planos reales.
- Diseñado para recortes con un único ítem textual; los recortes con varios ítems o texto en los bordes pueden provocar errores de clasificación, aunque la instrucción pide ignorar elementos vecinos.
- Riesgo de alucinación mitigado parcialmente por la instrucción de no inventar texto y la salida `none`, pero no eliminado: en la validación se observaron 9 casos limpios y 3 degradados en los que el modelo marcó como `unreadable` un texto legible.
- Los datos de texto aparecen en estilo GB chino; el rendimiento en planos con normas ISO, DIN o ANSI no está documentado.
- No hay información sobre sesgos; el autor no publica análisis de sesgo ni evaluación multilingüe.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), no se documentan garantías ni auditorías; el modelo debe considerarse experimental para producción sin validación previa con muestras reales.
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que la planificación de despliegue está sujeta a medición empírica.

## Enlaces
- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z41v
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han proporcionado en la búsqueda otros enlaces a papers, blogs, repositorios de código o demos.
