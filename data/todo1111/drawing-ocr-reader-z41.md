# todo1111/drawing-ocr-reader-z41

## Resumen

drawing-ocr-reader-z41 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en recortes de planos de ingeniería mecánica, desarrollado por el usuario todo1111 y publicado en Hugging Face. Se trata de un fine-tune con LoRA (rango 16) sobre el modelo base Qwen/Qwen3.5-2B, con 2.213.241.664 parámetros totales y un tamaño de repositorio de 4,4 GB en formato safetensors. Su tarea concreta es recibir un recorte de un plano y devolver un objeto JSON con el tipo de elemento (`"type"`) y su texto transcrito (`"text"`), cubriendo más de treinta categorías de anotación como cotas, tolerancias, roscas, rugosidad, tablas de título, listas de piezas y marcos de tolerancia geométrica.

El modelo resuelve un problema muy específico del sector CAD y de la digitalización de documentación técnica: extraer de forma estructurada la información de planos de ingeniería, habitualmente en estilo chino GB, sin necesidad de pipelines OCR genéricos seguidos de reglas heurísticas. La versión z41 introduce cambios respecto a z40 en el conjunto de datos de entrenamiento (sustituyendo 6.600 de las 26.763 líneas), corrigiendo casos de límites unilaterales, cotas entre paréntesis, números de tres y cuatro dígitos, roscas multilínea y rugosidad sin valor, además de alinear el formato de Φ sin espacio posterior.

Es relevante ahora por dos motivos: por un lado, demuestra que un modelo de 2B de parámetros puede alcanzar un 90,7 % de precisión conjunta de tipo y texto en validación sintética cuando se especializa con datos cuidadosamente anotados; por otro, su licencia Apache 2.0 permite uso comercial sin restricciones, algo poco habitual en modelos OCR de dominio técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA r16 de Qwen/Qwen3.5-2B); detalles internos del base no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles como lista; el modelo se entrena con planos en estilo chino GB, aunque la instrucción de uso está en inglés y la salida son etiquetas predefinidas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se adapta mediante un ajuste LoRA de rango 16 consolidado en los pesos finales, ejecutado durante una única época. El conjunto de entrenamiento contiene 26.763 líneas de instrucción-respuesta, todas derivadas de un mismo prompt en inglés que describe la tarea y la taxonomía de tipos (basic_dim, ref_dim, limit_dim, fit, tol, hole, thread, dia, radius, angle, chamfer, dim_other, dim, general_tol, gdt, datum, rough, rough_general, treatment, weld, knurl_mark, local_note, note, title, bom, revision, spec_table, view, balloon y none).

Los datos de entrenamiento son exclusivamente sintéticos: los recortes de planos se generan a partir de piezas de Zero-to-CAD. En z41 se sustituyeron 6.600 líneas respecto a z40 con el objetivo de cubrir casos límite detectados en la versión anterior: límites unilaterales como Φ11.4MAX clasificados como limit_dim, cotas entre paréntesis como ref_dim, chaflanes con C y número aunque lleven tolerancia, cotas de tres y cuatro dígitos sin espacios internos, roscas con múltiples líneas de profundidad, rugosidad Ra/Rz transcrita literalmente y símbolos de rugosidad sin valor completados con √, √○ o √‾. También se añadieron anotaciones junto a elementos que no son tolerancia, manteniendo el tipo original a menos que aparezca un ±.

La inferencia debe realizarse con temperature 0, con el modo de razonamiento desactivado (etiquetas think desactivadas) y reutilizando la instrucción del prompt de entrenamiento literalmente. La salida es siempre un objeto JSON; para ítems como title, bom, revision, spec_table y general_tol se devuelve una estructura con `"fields"` y `"records"` en lugar de una sola cadena de texto.

## Capacidades

- Clasificación y transcripción de anotaciones OCR en recortes de planos de ingeniería, con salida JSON de dos campos: type y text.
- Reconocimiento de más de treinta tipos de elementos: cotas básicas, de referencia, límite, con ajuste, con tolerancia, taladros, roscas, diámetros, radios, ángulos, chaflanes, rugosidad, tratamiento, soldadura, marcas, notas locales y generales, tablas de título, listas de piezas, tablas de revisión, tablas de especificaciones, vistas y globos.
- Manejo de símbolos técnicos: Φ, ±, °, ×, ↧, ⌴, ⌵, □, así como las variantes √, √○ y √‾ para rugosidad sin valor.
- Procesamiento de bloques multilínea, como notas, tablas de título, BOM y tablas de especificaciones, con uniones mediante salto de línea y descomposición en campos y registros cuando corresponde.
- Detección explícita de recortes sin contenido textual: devuelve `{"type": "none", "text": ""}`.
- Capacidad declarada de filtrar caracteres espurios en los bordes del recorte (elementos vecinos que aparecen parcialmente) y de no inventar texto ausente.
- Tool calling, function calling y razonamiento multietapa no están documentados.

## Casos de uso

- Digitalización de planos históricos a base de datos estructurada: cada recorte se pasa al modelo con el prompt de entrenamiento y devuelve un JSON con tipo y texto, que puede almacenarse en una tabla de anotaciones. Es adecuado porque el modelo está entrenado específicamente para esta taxonomía y evita reglas ad hoc.
- Extracción automática de tolerancias para análisis de capacidad: los ítems tol, fit y limit_dim se identifican con precisión cercana al 91 % en validación sintética, lo que permite generar automáticamente listados de tolerancias por pieza para estudios de capabilidad.
- Reconstrucción de listas de piezas (BOM) y tablas de título: el modelo devuelve estructuras `records` y `fields`, listas para volcar a un ERP o PLM sin postproceso adicional.
- Migración de librerías de planos CAD a normativa actual: los elementos clasificados como datum, gdt y rough se pueden revisar frente a la norma vigente (ISO/GB) para identificar anotaciones obsoletas.
- Asistente de revisión de planos previo a fabricación: se recorta cada anotación, el modelo la clasifica y se comprueba que no falten llamadas de taladro, roscas o cotas obligatorias en cada vista.
- Generación de conjuntos de test para otros modelos OCR: al devolver tipo y texto estructurados, la salida del modelo permite construir automáticamente pares etiqueta-valor para validar sistemas de inspección documental.
- Extracción de información para cotización rápida en talleres: identificar rápidamente tratamientos térmicos, recubrimientos, soldaduras y tolerancias en lotes de planos recibidos de clientes con estilos heterogéneos, aunque el entrenamiento se haya hecho solo con planos GB.

## Benchmarks y rendimiento

Porcentaje de acierto conjunto (tipo y texto exactos) en validación sintética. Los valores de z41 se obtuvieron con transformers; los de z29a y z40 con vLLM:

| Métrica | z29a | z40 | z41 |
|---|---|---|---|
| Global, imágenes limpias / degradadas | 93,8 / 93,3 | 90,7 / 90,5 | 90,7 / 89,8 |
| tol (frente a verdad sin notas) | 90,1 / 90,2 | 91,4 / 92,4 | 90,6 / 91,5 |
| tol con texto añadido al lado (429 casos) | — | 90,9 | 89,5 |
| Validación de tipos nuevos (241 casos) | — | 56,0 | 98,8 |
| Elementos no tol con texto añadido al lado (400 casos) | — | 69,8 | 93,5 |
| Legibles pero marcados unreadable, limpios / degradados (recuento) | 4 / 5 | 22 / 6 | 6 / 0 |

No hay resultados de benchmarks sobre planos reales, y el propio autor advierte de que los valores sintéticos pueden no coincidir con el comportamiento en planos reales. No se dispone de comparaciones publicadas con otros modelos OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de repositorio es de 4,4 GB en safetensors bf16, por lo que la inferencia completa requiere aproximadamente entre 5 y 6 GB de VRAM con overhead de contexto, y por debajo de 3 GB si se cuantiza a 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o más, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090, A10, L4, A100 o H100; el modelo cabe holgadamente en todas ellas y no se requieren GPUs de centro de datos.
- GPUs de consumo: el modelo de 2,2B en bf16 cabe en tarjetas con 8 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en GTX 1080 Ti o superiores con cuantización de 4 bits.
- Despliegue: el autor recomienda ejecutar la inferencia en transformers para reproducir las cifras de validación reportadas y menciona vLLM como alternativa; llama.cpp y Ollama no están documentados, aunque deberían ser viables con la conversión correspondiente a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato | Benchmark publicado |
|---|---|---|---|---|---|---|
| todo1111/drawing-ocr-reader-z41 | 2,21B | no disponible | OCR de planos mecánicos con taxonomía de 30+ tipos | Apache 2.0 | safetensors | 90,7 % conjunto en val sintética |
| todo1111/drawing-ocr-reader-z40 | no disponible | no disponible | misma tarea, versión previa | no disponible | safetensors | 90,7 % conjunto en val sintética |
| Qwen/Qwen3.5-2B | 2B aprox. | no disponible | modelo de propósito general | no disponible en la información | safetensors | no disponible |
| OCR genéricos (por ejemplo PaddleOCR, Tesseract) | no aplica | no aplica | OCR de texto general | Apache 2.0 / Apache 2.0 | varios | no disponible en esta información |

La diferencia esencial de z41 frente a un OCR genérico es que clasifica cada anotación en la taxonomía de ingeniería y serializa el resultado en JSON; su coste es que exige el prompt exacto de entrenamiento y muestra dependencia de la sintetización de los datos.

## Limitaciones y advertencias

- Los datos de entrenamiento son exclusivamente sintéticos, generados a partir de piezas de Zero-to-CAD. El autor advierte explícitamente de que los valores de validación sintética pueden no coincidir con el rendimiento en planos reales; conviene validar antes de usar en producción.
- El modelo espera el prompt de entrenamiento literalmente, con la lista de tipos en el mismo orden y redacción. Cambiar el prompt o la lista de tipos puede degradar considerablemente el resultado.
- El formato de instrucción incluye etiquetas think del modelo base; deben mantenerse desactivadas en inferencia y usarse temperature 0 para reproducir el comportamiento reportado.
- La precisión global en validación degradada es del 89,8 %, y los tipos nuevos bajan del 98,8 % (limpio) al 89,5 % (con ruido). En planes reales con escaneos de baja calidad, bordes difuminados o rotaciones, la degradación previsible es mayor.
- El estilo de planos cubierto es GB (chino) y el entrenamiento se ha focalizado en elementos de mecánica; planos anglosajones (ASME), ISO europeos con formatos de nota distintos o electrónica pueden quedar fuera de la distribución.
- Se recomienda comprobar los datos de licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial; la cargadora declara Apache 2.0, pero las condiciones del base no se detallan en la información disponible.
- El tamaño de salida es fijo y estructurado: no es un modelo conversacional ni admite preguntas arbitrarias. Los casos de uso fuera del prompt de OCR devolverán salidas sin sentido útil.
- No hay información sobre el hardware o la cuantización exacta empleada en las validaciones, lo que limita la reproducibilidad literal de las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z41
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datos sintéticos de referencia (Zero-to-CAD): no se ha facilitado URL específica en la información disponible
- Paper, blog, demo y repositorio asociados: no disponibles en la información proporcionada
