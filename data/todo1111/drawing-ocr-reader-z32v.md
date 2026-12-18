# todo1111/drawing-ocr-reader-z32v

## Resumen

`drawing-ocr-reader-z32v` es un modelo de visión-lenguaje especializado en OCR de planos técnicos de ingeniería, desarrollado por el usuario `todo1111`. Se trata de un fine-tune con LoRA (rango 16) sobre el modelo base Qwen3.5-2B, orientado a leer un recorte de un plano y devolver un JSON con el tipo de elemento y el texto reconocido. El modelo está pensado para un pipeline muy acotado: clasificar y transcribir anotaciones de planos (tolerancias, cotas, GD&T, datums, etc.) en una sola pasada.

La relevancia de esta variante (z32v) respecto a la anterior (z30) es que incorpora adaptadores LoRA también en la torre de visión (ViT de 24 capas: qkv, proj, linear_fc1/2 y merger), mientras que z30 solo adaptaba el lado del lenguaje. Mantiene el mismo dataset de entrenamiento (26.790 filas sintéticas derivadas de piezas de Zero-to-CAD, 1 época). Los pesos están fusionados, por lo que la velocidad de inferencia y el uso son idénticos a z30.

El modelo tiene 2.213.241.664 parámetros totales, un tamaño de repositorio de 4,4 GB y licencia Apache 2.0. No se dispone de información sobre longitud de contexto, idiomas soportados ni cuantizaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5-2B modificado, ViT 24 capas + LLM) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el prompt de inferencia está en inglés; el README está en japonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un modelo de visión-lenguaje con una torre de visión ViT de 24 capas y un backbone de lenguaje. Sobre esta base se aplicó un fine-tune con LoRA de rango 16, extendido en esta versión a los módulos de atención y MLP de la torre de visión (qkv, proj, linear_fc1/2) y al merger, además del lado del lenguaje. Los adaptadores se fusionaron en los pesos finales (safetensors), por lo que no se requiere cargar LoRA por separado en inferencia.

Los datos de entrenamiento son exclusivamente sintéticos: recortes generados a partir de piezas de Zero-to-CAD, con 26.790 filas y una época de entrenamiento. No se reporta el número de tokens totales ni detalles sobre composición del dataset más allá de la fuente. El formato de salida esperado es JSON con las claves `type` y `text`, incluyendo la categoría `unreadable` para elementos que no se pueden leer. La inferencia recomendada es con pensamiento desactivado y temperatura 0.

## Capacidades

- OCR especializado de recortes de planos técnicos de ingeniería, devolviendo un JSON con `type` y `text`.
- Clasificación del tipo de anotación: tolerancias (`tol`), GD&T (`gdt`), cotas (`dim`), cotas límite (`limit_dim`), ajustes (`fit`), datums (`datum`) y elementos ilegibles (`unreadable`).
- Reconocimiento de texto en anotaciones de ingeniería, incluyendo símbolos y formatos propios de tolerancias y GD&T.
- Procesamiento de recortes con ruido o degradación que simula planos reales ("汚した切り出し").
- Salida estructurada estricta en JSON, adecuada para integrarse en pipelines automatizados.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni visión general fuera del dominio de planos.

## Casos de uso

- Digitalización de planos de ingeniería: el modelo recibe recortes de anotaciones y devuelve el tipo y el texto en JSON, permitiendo construir un pipeline de extracción estructurada de cotas y tolerancias sin revisión manual de cada anotación.
- Control de calidad en fabricación: integrado en un sistema que procesa planos de piezas y verifica que las tolerancias y datums extraídos coinciden con las especificaciones del CAD, usando la salida JSON como entrada de validación automática.
- Generación de metadatos para archivos CAD/PLM: al procesar recortes de planos, el modelo alimenta bases de datos de propiedades (tipo de cota, valor, tolerancia) que luego se asocian a las entidades del modelo CAD.
- Auditoría de documentación técnica: extracción masiva de anotaciones de un lote de planos para detectar elementos ilegibles (`unreadable`) o incoherentes y priorizar la revisión humana.
- Asistencia a delineantes: el modelo puede pretranscribir anotaciones de un plano escaneado o fotografiado y presentar el resultado estructurado para que el delineante lo confirme o corrija.
- Extracción de GD&T para inspección: identificación de llamadas GD&T y datums en recortes para alimentar sistemas de inspección dimensional o CMM con los requisitos de tolerancia geométrica.
- Pipeline de OCR en documentos históricos de ingeniería: procesamiento de planos antiguos degradados, donde el modelo está entrenado para recortes con ruido, para recuperar texto de cotas y tolerancias.

## Benchmarks y rendimiento

Resultados en el conjunto de validación sintético (generador v30, 50 imágenes), porcentaje de acierto conjunto de tipo y texto, en recortes limpios / recortes con ruido:

| Categoría | z30 (limpio / ruido) | z32v (limpio / ruido) |
|---|---|---|
| Global | 94,5 / 93,6 | 96,8 / 96,0 |
| tol | 91,0 / 91,5 | 94,7 / 93,8 |
| gdt | 97,7 / 95,6 | 98,3 / 96,9 |
| dim | 91,4 / 90,3 | 95,8 / 94,7 |
| limit_dim | 88,0 / 80,0 | 100 / 96,0 |
| fit | 77,3 / 76,2 | 86,4 / 81,0 |
| datum | 100 / 100 | 100 / 100 |

Recuento de errores (limpio / ruido):

| Error | z30 | z32v |
|---|---|---|
| Inventó un 0.0x inexistente | 3 / 5 | 1 / 2 |
| Añadió tolerancia a una cota sin tolerancia | 5 / 1 | 1 / 1 |
| Marcó `unreadable` algo legible | 2 / 11 | 12 / 5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2,21 mil millones de parámetros y pesos en safetensors (repo de 4,4 GB), una estimación razonable en fp16 sería del orden de 4,5-5 GB de VRAM, pero no está confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) si se confirma la estimación anterior, aunque el autor no lo especifica.
- Opciones de despliegue: no disponible. El modelo es un vision-language con safetensors; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-z32v | 2,21 B | no disponible | 96,8 % / 96,0 % (val sintético propio) | Apache 2.0 | Hugging Face |
| drawing-ocr-reader-z30 | no disponible | no disponible | 94,5 % / 93,6 % (mismo val) | no disponible | Hugging Face (versión previa) |
| Qwen3.5-2B (base) | ~2 B | no disponible | no disponible para OCR de planos | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de OCR de planos técnicos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos derivados de Zero-to-CAD; el rendimiento en planos reales fuera de esa distribución no está validado.
- En recortes limpios, la tasa de falsos `unreadable` aumentó respecto a z30 (de 2 a 12 casos), lo que puede provocar pérdida de anotaciones legibles en producción.
- El prompt de inferencia debe usarse literalmente como se indica en la model card; variaciones en el texto pueden degradar el resultado.
- Se recomienda temperatura 0 y pensamiento desactivado; no se documenta el comportamiento con otras configuraciones.
- Riesgo de alucinación de valores numéricos: el modelo puede inventar cotas (0.0x) o añadir tolerancias donde no las hay, aunque en menor medida que z30.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; el modelo está orientado a anotaciones en un formato concreto y no a texto libre.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene sus propios términos que deben verificarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z32v
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
