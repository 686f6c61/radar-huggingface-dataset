# YAlgoG/raah-9b

## Resumen

Raah-9B es un modelo de decisión visual especializado en la clasificación de daños en carreteras indias. Desarrollado por Yashaswi Galhotra (YAlgoG), no genera texto ni descripciones: recibe una fotografía de una vía india y devuelve, en una sola pasada, una probabilidad calibrada para cada una de cuatro clases de daño: bache (D40), grieta longitudinal (D00), grieta transversal (D10) y fisuración de piel de cocodrilo (D20). El modelo está construido como un adaptador LoRA de rango 16 sobre el modelo base Cloudflare/clef-flash, con un cabezal de decisión conjunto y el codificador visual congelado, sumando 9.400 millones de parámetros.

La relevancia del modelo reside en su enfoque de calibración y en la evaluación comparativa publicada: sobre 1.160 fotos de salpicadero de RDD2022 India, el modelo alcanza un F1 de 0,693 y una precisión media de 0,790 en la detección de baches, superando a modelos propietarios como GPT-6 Luna y gpt-5-mini. Frente a alternativas que devuelven una etiqueta discreta, Raah ofrece probabilidades calibradas que permiten fijar umbrales operativos y derivar los casos de baja confianza a revisión humana.

El modelo se distribuye bajo licencia CC BY-SA 4.0, con pesos en safetensors y código personalizado (loader `raah.py`) para gestionar el modelo base, el adaptador, el cabezal de decisión y la calibración de forma conjunta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Clef-Flash) con adaptador LoRA r16 y cabezal de decisión conjunto |
| Parámetros totales | 9.400 millones (9,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Raah-9B parte del modelo Cloudflare/clef-flash, que según la model card corresponde a Qwen3.5-9B con un adaptador LoRA de rango 16 y un cabezal de decisión conjunto. El codificador visual permanece congelado durante el ajuste fino; solo se entrena el adaptador y el cabezal que produce las cuatro probabilidades de daño. La salida es una probabilidad por pregunta, no una secuencia de texto, lo que convierte al modelo en un clasificador calibrado en lugar de un generador.

El ajuste fino se realizó sobre RDD2022 India, BharatPotHole y fotografías de baches en primer plano. La model card documenta que los umbrales de decisión se congelaron sobre un conjunto de validación (0,3143 para bache en Raah-9B) y que los modelos propietarios comparados se usaron únicamente para evaluación, nunca como datos de entrenamiento. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Clasificación de daños en carreteras: devuelve una probabilidad calibrada para bache (D40), grieta longitudinal (D00), grieta transversal (D10) y fisuración de piel de cocodrilo (D20).
- Decisión de daño global: una foto se marca como dañada cuando la probabilidad de bache es al menos 0,3143 o cualquiera de las otras preguntas supera 0,5.
- Salida probabilística calibrada, apta para fijar umbrales operativos y derivar casos inciertos.
- Procesamiento en una sola pasada directa (forward pass) sobre la imagen.
- No genera texto ni descripciones: es un modelo de decisión, no un modelo de lenguaje generativo.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la metadata del modelo.

## Casos de uso

- Detección de baches en flotas de inspección: procesar fotos de salpicadero de vías indias y aplicar el umbral 0,3143 para marcar baches con alta sensibilidad, derivando los casos entre umbrales a revisión humana.
- Priorización de mantenimiento vial: usar las probabilidades de las cuatro clases para ordenar tramos por severidad y planificar reparaciones con datos cuantitativos en lugar de etiquetas binarias.
- Triaje automático en aplicaciones de reporte ciudadano: integrar el modelo en un pipeline que filtre fotos con alta confianza y envíe solo las inciertas a un operador, reduciendo coste de revisión.
- Auditoría de calidad de proveedores de mantenimiento: comparar las probabilidades del modelo sobre imágenes de antes y después de una reparación para verificar que el daño se ha corregido.
- Análisis de series temporales de carretera: ejecutar el modelo sobre capturas periódicas de la misma vía para medir la evolución de la fisuración y anticipar el deterioro.
- Despliegue en borde o servidor propio: al ser un adaptador abierto sobre Clef-Flash, puede ejecutarse en GPU propia con una versión fija del modelo, sin depender de APIs propietarias que cambian con el tiempo.
- Investigación en calibración de modelos visuales: servir como referencia reproducible para estudiar umbrales, precisión media y comportamiento de clasificadores probabilísticos en dominios específicos.

## Benchmarks y rendimiento

Resultados sobre 1.160 fotos de salpicadero de RDD2022 India (Delhi, Gurugram y Haryana), con 229 baches etiquetados. Umbrales congelados en validación.

Detección de baches:

| Modelo | Accuracy | Precision | Recall | F1 | Average precision |
|---|---:|---:|---:|---:|---:|
| Raah-9B | 87,5% | 67,2% | 71,6% | 0,693 | 0,790 |
| GPT-6 Luna | 84,7% | 63,0% | 55,0% | 0,587 | 0,575 |
| Clef-Flash | 83,7% | 61,4% | 47,2% | 0,533 | 0,588 |
| OneJev 1.6 27B | 81,6% | 54,2% | 45,0% | 0,492 | 0,533 |
| gpt-5-mini | 82,2% | 66,2% | 19,7% | 0,303 | no disponible |

Fisuración de piel de cocodrilo (261 fotos):

| Modelo | Accuracy | Precision | Recall | F1 | Average precision |
|---|---:|---:|---:|---:|---:|
| Raah-9B | 90,8% | 90,1% | 66,3% | 0,764 | 0,871 |
| OneJev 1.6 27B | 80,9% | 95,5% | 16,1% | 0,275 | 0,625 |
| GPT-6 Luna | 78,8% | 100% | 5,7% | 0,109 | 0,453 |
| Clef-Flash | 78,7% | 100% | 5,4% | 0,102 | 0,516 |

Grietas longitudinales (166 fotos):

| Modelo | Accuracy | Precision | Recall | F1 | Average precision |
|---|---:|---:|---:|---:|---:|
| Raah-9B | 88,7% | 80,7% | 27,7% | 0,413 | 0,585 |
| OneJev 1.6 27B | 82,8% | 41,5% | 50,0% | 0,454 | 0,493 |
| Clef-Flash | 86,9% | 76,9% | 12,0% | 0,208 | 0,429 |
| GPT-6 Luna | 86,1% | 53,3% | 24,1% | 0,332 | 0,374 |

Grietas transversales (9 fotos): precisión media de 0,047 para Raah y OneJev, 0,027 para Clef-Flash y 0,020 para GPT-6 Luna. Ningún modelo detecta esta clase de forma útil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 9,4B parámetros en precisión completa se necesitarían del orden de 19 GB solo para pesos, más memoria para el codificador visual y activaciones.
- GPU recomendadas: no disponible de forma explícita; por tamaño, una GPU de 24 GB o superior (RTX 4090, A100, H100) sería el entorno natural.
- ¿Cabe en GPU de consumo? No confirmado; probablemente requiere cuantización para GPUs de 24 GB o menos, pero no se documentan tipos de cuantización.
- Opciones de despliegue: el autor proporciona un loader propio (`raah.py`) que gestiona el modelo base, el adaptador, el cabezal y la calibración. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | F1 bache | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raah-9B | 9,4B | Clasificación calibrada de daños viales | 0,693 | CC BY-SA 4.0 | Abierto, GPU propia |
| Clef-Flash | no disponible | Modelo base multimodal | 0,533 | no disponible | Abierto (base de Raah) |
| OneJev 1.6 27B | 27B | Modelo visual general | 0,492 | no disponible | Ejecutado localmente en la evaluación |
| GPT-6 Luna | no disponible | Modelo propietario | 0,587 | Propietaria | API de pago |
| gpt-5-mini | no disponible | Modelo propietario | 0,303 | Propietaria | API de pago |

## Limitaciones y advertencias

- Especialización geográfica: entrenado y evaluado sobre vías indias; el rendimiento fuera de ese dominio no está documentado.
- Grietas transversales: ningún modelo evaluado, incluido Raah, detecta esta clase de forma útil (precisión media de 0,047).
- Grietas longitudinales: recall bajo (27,7%) con el umbral de 0,5; el modelo tiende a ser conservador en esta clase.
- Salida limitada: no genera descripciones ni texto; solo devuelve probabilidades por clase.
- Idioma: metadata limitada al inglés.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial propietario.
- Dependencia del modelo base: requiere Clef-Flash y el loader personalizado; la reproducibilidad depende de que la versión del base se mantenga disponible.
- Riesgo de calibración desajustada: los umbrales se congelaron sobre un conjunto de validación concreto; en otras distribuciones de imágenes pueden requerir recalibración.
- Sesgos: no documentados explícitamente; al entrenarse con datos de tres regiones indias, puede presentar sesgo hacia sus condiciones de iluminación, asfalto y climatología.
- Alucinación: al ser un clasificador probabilístico, el riesgo se manifiesta como falsos positivos con alta confianza, no como texto inventado.
- Los modelos propietarios comparados cambian con el tiempo; los resultados de la comparativa corresponden al 18 de octubre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YAlgoG/raah-9b
- Modelo base Clef-Flash: https://huggingface.co/Cloudflare/clef-flash
- Informe completo: `raah-9b-report.pdf` (incluido en el repositorio del modelo)
- Loader de referencia: `raah.py` (incluido en el repositorio del modelo)
