# TextLayerAI/qwen3.5-9b-signature-detection-lora

## Resumen

El adaptador LoRA `qwen3.5-9b-signature-detection-lora`, publicado por TextLayerAI (TextLayer Labs), convierte el modelo multimodal Qwen/Qwen3.5-9B en un modelo de decisión especializado para documentos escaneados: determina si una página contiene una firma manuscrita y devuelve su caja delimitadora en JSON. Resuelve una tarea concreta de automatización documental (detección de firmas) que suele requerir pipelines de visión por computador dedicados; aquí se aborda mediante un adaptador ligero sobre un modelo visión-lenguaje de propósito general.

Tecnicamente es un adaptador PEFT de rango 16 (43,3 M parámetros entrenables) que se aplica sobre las proyecciones de atención, atención lineal y MLP del modelo de lenguaje, manteniendo congelado el torreón visual. El modelo base, Qwen3.5-9B, aporta la arquitectura multimodal y la ventana de contexto; el adaptador añade la especialización en detección de firmas con salida estructurada (grounding con coordenadas normalizadas 0-1000).

Es relevante porque demuestra una vía de bajo coste (adaptador de 0,3 GB, entrenado en unas 7 horas en un Apple M5 Pro) para convertir un VLM genérico en un extractor de información documental fiable, con métricas publicadas sobre conjuntos de test concretos y una interfaz de salida JSON directamente consumible por pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo visión-lenguaje Qwen3.5-9B; LoRA rank 16, alpha 32, aplicado a proyecciones de atención, atención lineal y MLP del LM; torreón visual congelado |
| Parametros totales | 43,3 M parámetros entrenables en el adaptador (tamaño del modelo base no disponible en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y probado en bf16; existe variante en formato MLX) |
| Idiomas soportados | No disponible (entrenado con escaneos mayoritariamente en inglés de los años 80-90; sin probar en escrituras no latinas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y formato mlx-vlm en la carpeta `mlx/` |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-9B, un modelo visión-lenguaje que combina un torreón visual con un transformer de lenguaje que incluye capas de atención lineal. El LoRA (rank 16, alpha 32) se inserta únicamente en las proyecciones de atención, atención lineal y MLP del modelo de lenguaje, sumando 43,3 M parámetros entrenables; el torreón visual permanece congelado durante todo el entrenamiento.

El conjunto de entrenamiento consta de 3.637 páginas: el split de entrenamiento de tech4humans/signature-detection (1.980 páginas, unas 396 fuentes aumentadas cinco veces cada una) más 1.657 páginas de SignverOD, tras eliminar duplicados cercanos a los splits de test y validación. Solo 438 páginas no contienen firma. Se entrenó durante 2 épocas (7.274 pasos con batch 1 y acumulación de 8), optimizador AdamW con tasa 1e-4, scheduler coseno y pérdida calculada únicamente sobre los tokens de respuesta. El checkpoint publicado corresponde al paso 3.000, seleccionado sobre el split de validación antes de usar el de test. El entrenamiento se realizó con mlx-vlm 0.8.0 en un Apple M5 Pro durante aproximadamente 7 horas. Como innovación destacable, la tarea se formula como decisión con salida JSON fija (booleano más caja delimitadora normalizada), lo que simplifica el postprocesado en producción.

## Capacidades

- Detección de presencia de firma manuscrita en páginas escaneadas, con respuesta booleana.
- Localización de la firma mediante una caja delimitadora en coordenadas normalizadas 0-1000 sobre la página.
- Salida estructurada en JSON fijo: `{"signed": true|false, "bbox_2d": [x1, y1, x2, y2] | null}`.
- Grounding visual: distingue firmas de notas manuscritas, iniciales de rúbrica, fechas, nombres impresos, marcas mecanografiadas `/s/`, sellos, logotipos y encabezados caligráficos.
- Procesamiento de imágenes a resolución fija de 640x640.
- Funciona con decodificación greedy y thinking desactivado en la plantilla de chat.
- Despliegue en transformers + PEFT y en MLX (mlx-vlm) sobre macOS.
- No es un verificador de autenticidad de firmas: solo detecta presencia y ubicación.

## Casos de uso

- Digitalización de archivos jurídicos y notariales: el adaptador permite etiquetar automáticamente qué páginas de un lote escaneado están firmadas y extraer la posición de la firma para recortes o indexación, con una precisión de caja del 95,6% en el test publicado.
- Clasificación de expedientes administrativos: en pipelines de gestión documental, filtra páginas firmadas frente a anexos sin firma (1 error en 36 páginas no firmadas en el test) para dirigir cada documento al flujo de validación correspondiente.
- Indexación y búsqueda documental: la caja delimitadora normalizada permite generar miniaturas o metadatos de posición de firma que alimentan motores de búsqueda internos o sistemas de gestión de contenidos.
- Preprocesado para OCR y extracción de campos: al aislar la región de la firma, se evita que el OCR confunda rúbricas con texto y se mejora la extracción de nombres y fechas en formularios escaneados.
- Automatización en macOS con MLX: equipos con Apple Silicon pueden ejecutar el adaptador con unos 18 GB de memoria en bf16 y aproximadamente 3 segundos por página en un M5 Pro, lo que permite procesar lotes en estaciones de trabajo sin GPU dedicada.
- Control de calidad en digitalización masiva: detectar páginas que deberían estar firmadas y no lo están (por ejemplo, contratos sin rúbrica) para alertar antes del archivado definitivo.
- Investigación en document AI: servir como referencia reproducible de adaptación LoRA de un VLM para tareas de grounding documental, con datasets públicos y métricas de evaluación definidas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de tech4humans/signature-detection (419 páginas: 383 firmadas, 36 sin firma), a 640x640. Una caja se considera correcta si cada uno de sus cuatro bordes queda dentro del 5% del ancho o alto de la página respecto a la firma etiquetada.

| Medida | Este adaptador | Mismo modelo base sin adaptador |
|---|---|---|
| Exactitud balanceada de presencia | 0,982 | 0,938 |
| Páginas sin firma clasificadas como firmadas | 1 / 36 | 4 / 36 |
| Cajas correctas (una por página firmada) | 95,6% | 61,1% |

Resultados adicionales reportados: 0 falsos positivos sobre 239 páginas sin firma de DocLayNet; sobre 642 páginas firmadas de SignverOD no vistas en entrenamiento, detectó las 642 y el 90,8% de las cajas quedaron dentro del 5%. En páginas con múltiples firmas, la caja fue correcta en el 86,7% de los casos del test.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para GPU; en bf16 el modelo base de 9B requiere del orden de 18 GB de memoria (dato reportado para MLX en Apple Silicon, incluyendo el adaptador).
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con al menos 24 GB (RTX 4090, A100 40 GB, H100) sería necesaria para bf16 sin cuantizar. No confirmado en la información disponible.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16; en GPUs con menos VRAM requeriría cuantización, no documentada por el autor.
- Despliegue: transformers 5.24 + peft 0.22 (probado), y mlx-vlm 0.8.0 en macOS con Apple Silicon. El soporte de LoRA en vLLM sobre las capas de atención lineal de Qwen3.5 no está probado; el autor recomienda fusionar el adaptador en el modelo base si el servidor lo rechaza.
- Latencia: aproximadamente 3 segundos por página en un Apple M5 Pro con MLX en bf16. Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TextLayerAI/qwen3.5-9b-signature-detection-lora | LoRA sobre VLM 9B | 43,3 M entrenables | No disponible | Detección y localización de firmas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (sin adaptador) | VLM base | 9B (aprox.) | No disponible | Multimodal general | No disponible | Hugging Face |
| Pipelines clásicos de detección de firmas (p. ej. basados en detección de objetos) | Modelo de visión dedicado | Variable | No aplica | Detección de firmas | Variable | Variable |

La información proporcionada no incluye comparaciones con otros adaptadores o modelos especializados en detección de firmas; los únicos datos comparativos publicados son frente al modelo base sin adaptador (ver sección de benchmarks).

## Limitaciones y advertencias

- Conjunto de test sin firma muy pequeño: solo 36 páginas; un error en 36 implica un intervalo de confianza del 95% que llega hasta aproximadamente el 8%.
- Los errores restantes corresponden a escritura manual que no es una firma: notas que terminan con un nombre garabateado, anotaciones de enrutamiento o iniciales al margen. La regla de etiquetado considera firma a las iniciales usadas como rúbrica y no al resto de escritura.
- Devuelve una sola caja por página: en páginas con varias firmas solo localiza una (caja correcta en el 86,7% de las páginas multi-firma del test).
- Datos de entrenamiento estrechos: mayoritariamente escaneos empresariales y legales de los años 80-90 (linaje Tobacco800) más SignverOD; sin probar en formularios, recibos, cheques, fotografías ni escrituras no latinas.
- No es verificación de firmas: indica si la página está firmada, no si la firma es auténtica.
- El prompt está fijado: el adaptador se entrenó con una formulación exacta y otras variantes no están probadas.
- Configuración de generación delicada: el repositorio base no incluye generation config, por lo que hay que pasar `eos_token_id` explícitamente para evitar que la generación continúe tras la respuesta; se recomienda decodificación greedy, máximo 160 tokens nuevos y thinking desactivado.
- Soporte de vLLM no verificado sobre las capas de atención lineal de Qwen3.5; puede requerir fusionar el adaptador.
- Datos personales: los conjuntos de entrenamiento son públicos pero contienen escaneos de firmas de personas reales; el adaptador no almacena imágenes, pero conviene revisar implicaciones de privacidad en despliegues reales.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B, no indicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TextLayerAI/qwen3.5-9b-signature-detection-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset tech4humans/signature-detection: https://huggingface.co/datasets/tech4humans/signature-detection
- Dataset SignverOD: https://huggingface.co/datasets/ondrs/signverod
- Variante MLX del modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-bf16
