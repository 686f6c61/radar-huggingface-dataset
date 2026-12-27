# todo1111/drawing-ocr-reader-z44

## Resumen

`drawing-ocr-reader-z44` es un modelo de visión-lenguaje afinado para una tarea muy concreta: la lectura OCR de recortes de planos mecánicos, devolviendo un objeto JSON tipificado con la categoría y el texto exacto del ítem reconocido. Lo publica el usuario `todo1111` en Hugging Face y parte del modelo base `Qwen/Qwen3.5-2B`, sobre el que se aplica un ajuste fino con LoRA (rango 16) entrenado durante una época y fusionado posteriormente en los pesos.

El modelo distingue hasta 26 tipos de anotación habituales en planos de ingeniería (cotas básicas, tolerancias dimensionales y geométricas, roscas, taladros, rugosidades, tratamientos, bloques de título, tablas BOM, entre otros) y está pensado para planos con estilo chino GB. El repositorio ocupa 4,4 GB y contiene 2.213.241.664 parámetros en formato safetensors, con licencia Apache 2.0.

Su interés actual reside en la especialización: en lugar de un OCR genérico, el modelo aplica una taxonomía cerrada y estricta sobre cada recorte, lo que facilita integrarlo en pipelines de digitalización de planos. El autor advierte de que las mejoras observadas en validación sintética no garantizan mejoras equivalentes en planos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) derivado de Qwen/Qwen3.5-2B; LoRA r16 aplicado en el lado del lenguaje y en atención, MLP y merger del lado de imagen, fusionado en los pesos |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponibles en metadatos; el prompt y las etiquetas están en inglés y el dominio incluye anotaciones en chino (por ejemplo 通, 穿, 其余) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-2B`, un modelo multimodal de la familia Qwen3.5 con 2.213 millones de parámetros. Sobre el modelo base se aplica un LoRA de rango 16 que, además de afectar al bloque de lenguaje, se extiende a los módulos de atención, MLP y merger del codificador de imagen. El adaptador se fusiona en los pesos finales, de modo que el repositorio contiene un único conjunto de safetensors listo para inferencia.

El entrenamiento consiste en una única época sobre 26.763 líneas de datos de instrucción, con el mismo formato de pregunta y configuración que las versiones anteriores z29a, z40 y z42. Los datos de plano son sintéticos, generados a partir de piezas de Zero-to-CAD. Respecto a z42, la versión z44 incorpora 3.000 nuevos planos sintéticos (v40) con 2.600 marcos de tolerancia geométrica, 500 tolerancias angulares apiladas en dos líneas, 400 tolerancias entre paréntesis, 800 tolerancias con símbolo de diámetro, 500 con radio y 300 con tolerancias distintas de cero arriba y abajo. También se aplican aumentos de datos degradando la imagen: en el 30 % de las líneas de tolerancia y tolerancia geométrica se reduce la altura tipográfica a 5-10 píxeles y en otro 30 % se dibujan las líneas en gris fino.

## Capacidades

- Reconocimiento OCR de texto impreso en recortes individuales de planos mecánicos, con salida en JSON estricto de la forma `{"type": ..., "text": ...}`.
- Clasificación en 26 tipos: `basic_dim`, `ref_dim`, `limit_dim`, `fit`, `tol`, `hole`, `thread`, `dia`, `radius`, `angle`, `chamfer`, `dim_other`, `dim`, `general_tol`, `gdt`, `datum`, `rough`, `rough_general`, `treatment`, `weld`, `knurl_mark`, `local_note`, `note`, `title`, `bom`, `revision`, `spec_table`, `view` y `balloon`.
- Manejo de símbolos de ingeniería en la cadena de texto: Φ, ±, °, ×, ↧, ⌴, ⌵, □, √, √○, √‾.
- Soporte de tolerancias apiladas (formato `20 +0.02/0`), agujeros con profundidad, roscado, avellanado, mandrinado y diámetros P.C.D.
- Lectura de tablas completas (`title`, `bom`, `revision`, `spec_table`, `general_tol`) con estructura `{"title": ..., "fields": {...}, "records": [{...}], "text": [...]}`.
- Detección de ausencia de texto en el recorte mediante `{"type": "none", "text": ""}`, con instrucción explícita de no inventar texto.
- Capacidad de bloques de notas multilínea unidos con salto de línea en un único ítem.

## Casos de uso

- Digitalización masiva de planos mecánicos heredados: cada recorte pasa por el modelo con el prompt fijo y la salida JSON se agrega en una base de datos estructurada; la clasificación por tipo permite después filtrar por cotas, tolerancias o notas y recomponer el plano digital sin revisión manual de cada ítem.
- Extracción de tolerancias para control de calidad: los ítems `tol`, `gdt`, `limit_dim` y `fit` se comparan contra las tablas de tolerancia de la empresa; las geometrías geométricas con dos niveles de apilamiento, cubiertas desde la versión z44, son los casos que más mejoran en validación sintética.
- Control de recepción de piezas: lectura de llamadas de taladro (`hole`), roscado (`thread`) y recubrimiento (`treatment`) sobre planos del proveedor para verificar que las especificaciones coinciden con el pedido.
- Revisión de planos en entornos de baja resolución: el ajuste de la versión degrada las imágenes a letras de 5-10 píxeles y líneas grises finas, por lo que es candidato para escaneos de baja calidad o planos fotografiados con teléfono.
- Tratamiento documental de notas técnicas: el ítem `note` agrupa varios renglones en un mismo registro, útil para convertir requisitos generales de un plano en texto revisable o indexable en un buscador.
- Generación de inventario de componentes a partir de `bom` y `spec_table`: el modelo devuelve registros con cabecera de columna y celda, lo que evita un paso posterior de segmentación de tablas.
- Preprocesado hacia CAD: los valores de `dim`, `dia`, `radius` y `angle` con el texto literal permiten alimentar la generación automática de bocetos o comprobaciones de consistencia con `basic_dim` y `ref_dim`.
- Revisión de bloques de plano: clasificación de `title`, `revision`, `view` y `balloon` para reconstruir la estructura documental del plano y enlazar vistas y números de pieza con la lista de materiales.

## Benchmarks y rendimiento

El autor publica métricas de validación sobre datos sintéticos, calculando la proporción de casos en los que coinciden tanto el tipo como el texto (en porcentaje), mediante `transformers`. Se comparan z42 y z44:

| Prueba de validación sintética | z42 | z44 |
|---|---|---|
| tol limpio (conjunto de 800) | 93,8 | 95,0 |
| tol con letra reducida a 5-10 px | 93,0 | 94,8 |
| tol reducida con línea gris | 93,5 | 94,7 |
| gdt limpio / reducido / reducido con gris | 96,8 / 96,8 / 96,3 | 98,2 / 98,2 / 98,6 |
| val nuevo v40 (tolerancia geométrica, ángulo en dos niveles, tolerancia entre paréntesis; 437 casos) | 95,2 | 99,8 |
| dim limpio / degradado | 89,1 / 85,4 | 90,9 / 88,5 |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio pesa 4,4 GB en safetensors con 2,21 mil millones de parámetros, de modo que la inferencia en precisión nativa exige aproximadamente 5-6 GB de memoria contando overh/s y caché, y bajaría de forma notable con cuantización dinámica.
- GPU recomendadas: no disponibles. A partir del tamaño de pesos, encajan GPU de 16 GB o más (RTX 4080, RTX 4090, L4, A10) en precisión nativa.
- Cabe en GPU de consumo: sí, por tamaño de pesos; las comprobaciones concretas por modelo no están disponibles.
- Opciones de despliegue: el autor menciona `transformers` como framework de evaluación; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.
- Aviso de uso: el modelo debe invocarse con el prompt exacto de entrenamiento, con razonamiento desactivado y `temperature 0`; no se especifica el parámetro de muestreo ni otra configuración de decodificación.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada; se resume a continuación lo conocido frente al modelo base.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| drawing-ocr-reader-z44 | 2,21 mil millones | no disponible | Apache 2.0 | OCR de planos mecánicos con taxonomía de 26 tipos vía LoRA fusionado |
| Qwen/Qwen3.5-2B (base) | aproximadamente 2 mil millones | no disponible | Apache 2.0 (según el modelo base) | Modelo multimodal generalista no especializado en planos |
| Alternativas genéricas de OCR de planos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El entrenamiento usa exclusivamente planos sintéticos generados a partir de piezas de Zero-to-CAD; el autor indica explícitamente que las mejoras en validación sintética pueden no trasladarse a planos reales y recomienda verificarlas sobre ellos.
- Estilo de plano acotado al formato GB chino: el prompt alude a "Chinese GB style" y las etiquetas incluyen anotaciones en chino, por lo que su comportamiento con planos ISO, ANSI o de otras convenciones no está documentado.
- Riesgo de alucinación de texto: el modelo está instruido para no inventar texto y devolver `{"type": "none", "text": ""}` cuando el recorte no contiene ítems, pero no hay métricas publicadas sobre la tasa de invención.
- Dependencia crítica del prompt: se pide usar el texto de la pregunta exactamente como en entrenamiento; pequeñas variaciones, así como activar el razonamiento o alterar la temperatura, pueden degradar la salida.
- Los datos del prompt exigen que un ítem sea una única instrucción y que se ignore lo que aparece en los bordes del recorte; recortes mal delimitados o con dos ítems en el centro están fuera de las condiciones contempladas.
- Para los tipos de tabla (`title`, `bom`, `revision`, `spec_table`, `general_tol`) el modelo devuelve `table` en lugar de `text`; los consumidores deben anticipar ese cambio de esquema.
- Limitaciones de idioma y contexto no documentadas: no hay información sobre ventana de contexto máxima ni sobre respuestas a consultas fuera de la tarea de OCR.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; no se ha verificado la licencia del modelo base ni la de los datos de entrenamiento más allá de lo indicado en la tarjeta.
- Publicación muy reciente (creado y actualizado el 26 de diciembre de 2026) con 0 descargas y 0 likes, sin comunidad que valide resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z44
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset citado en la tarjeta (Zero-to-CAD): no disponible
