# thearyansingh/cattle-breed-classifier

## Resumen

El modelo `cattle-breed-classifier` es un clasificador de imágenes especializado en reconocer 16 razas de ganado bovino y bubalino de la India (8 razas de vaca y 8 de búfalo) a partir de una fotografía. Lo desarrolla el usuario de Hugging Face `thearyansingh` y se distribuye como un modelo ONNX de pequeño tamaño (0,1 GB) bajo licencia MIT, lo que permite su uso comercial sin restricciones. Su función es resolver la identificación automática de razas en contextos agrícolas y ganaderos, donde la certificación manual requiere experiencia veterinaria.

Técnicamente se apoya en una arquitectura ConvNeXt-Tiny preentrenada en ImageNet-22k y afinada sobre un conjunto de 3.383 imágenes procedentes de dos datasets públicos de Kaggle (CC0). El modelo incorpora un mecanismo de abstención: si la probabilidad máxima de la clase predicha cae por debajo de 0,45, devuelve la etiqueta "unsure" junto con las mejores conjeturas, lo que resulta útil para filtrar casos ambiguos en producción.

Es relevante ahora porque ofrece un pipeline ONNX ligero que se ejecuta sin PyTorch mediante `onnxruntime`, lo que facilita el despliegue en dispositivos de borde o entornos con recursos limitados. No obstante, sus métricas (72,0 % de accuracy y 90,3 % de top-3) y su limitación a 16 razas concretas lo sitúan como una herramienta de apoyo, no como un sustituto de la certificación experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`convnext_tiny.fb_in22k_ft_in1k`), preentrenada en ImageNet-22k y afinada |
| Parametros totales | no disponible (ConvNeXt-Tiny ronda los 28 M, pero no se confirma en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`breed_classifier.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ConvNeXt-Tiny, una arquitectura moderna que adopta diseño inspirado en transformers (bloques con convoluciones depthwise de 7×7, normalización LayerNorm y activación GELU) manteniendo la eficiencia de las CNN. Se parte de pesos preentrenados en ImageNet-22k y se realiza un ajuste fino para la clasificación de 16 clases. La entrada es una imagen RGB de 224×224 obtenida redimensionando el lado corto a 256 con interpolación bicúbica, recorte central y normalización con media y desviación estándar de ImageNet.

El entrenamiento se llevó a cabo sobre 3.383 imágenes tras un proceso de limpieza que incluyó verificación por contenido, eliminación de archivos diminutos y GIF, eliminación de casi duplicados mediante difference hash y descarte de 548 imágenes con ruido de etiqueta. La división fue 70/15/15 por raza tras la deduplicación. El umbral de "unsure" (0,45) se seleccionó sobre el conjunto de validación. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de aumento de datos más allá del preprocesado estándar.

## Capacidades

- Clasificación de imágenes de ganado en 16 razas (8 de vaca: Ongole, Hallikar, Kankrej, Gir, Malnad Gidda, Rathi, Sahiwal, Red Sindhi; 8 de búfalo: Toda, Jafarabadi, Mehsana, Nagpuri, Murrah, Nili-Ravi, Bhadawari, Surti).
- Detección de incertidumbre: devuelve "unsure" con las mejores conjeturas cuando la confianza máxima es inferior a 0,45.
- Ejecución mediante `onnxruntime` sin dependencia de PyTorch.
- Entrada de imagen RGB 224×224 con preprocesado específico (redimensionado a 256, recorte central, normalización ImageNet).
- Salida de logits para 16 clases en el orden definido por `labels.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- **Identificación de razas en explotaciones ganaderas**: un técnico agrícola puede fotografiar un animal y obtener una predicción con nivel de confianza, usando la abstención para derivar los casos dudosos a un experto. Es adecuado por su bajo coste computacional y su formato ONNX ligero.
- **Triaje en aplicaciones móviles de campo**: al ejecutarse con `onnxruntime` en dispositivos de borde, permite clasificar razas sin conexión a internet, útil en zonas rurales con conectividad limitada.
- **Preclasificación en censos ganaderos**: integrado en un pipeline de procesamiento por lotes, puede etiquetar automáticamente grandes volúmenes de fotos y reducir el trabajo manual de revisión, apoyándose en la accuracy top-3 del 90,3 % para priorizar revisiones.
- **Control de calidad en registros de razas**: como paso previo a la validación oficial, el modelo puede señalar discrepancias entre la raza declarada y la imagen, activando alertas cuando la predicción difiere de la etiqueta administrativa.
- **Investigación agropecuaria**: para estudios que requieran clasificar muestras fotográficas de ganado, el modelo ofrece una línea base reproducible con licencia MIT y pesos ONNX portables.
- **Educación y divulgación veterinaria**: aplicaciones didácticas que muestren las características de cada raza con retroalimentación visual inmediata, aprovechando la salida top-3 para ilustrar la incertidumbre del modelo.
- **Filtrado de imágenes en datasets**: antes de incorporar fotos a un conjunto de datos, el modelo puede descartar o marcar imágenes cuya raza no coincida con la etiqueta esperada, ayudando a mantener la calidad del corpus.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (508 fotos):

| Métrica | Valor |
|---|---|
| Accuracy | 72,0 % |
| Top-3 accuracy | 90,3 % |
| Macro-F1 | 0,71 |
| Fotos respondidas con umbral "unsure" (0,45) | 79 % |
| Precisión cuando responde | 81,5 % |

Rendimiento por raza (extracto; precision / recall / F1 / fotos de test):

| Raza | Tipo | Precision | Recall | F1 | Fotos |
|---|---|---|---|---|---|
| Ongole | vaca | 0,90 | 0,93 | 0,91 | 28 |
| Hallikar | vaca | 0,93 | 0,89 | 0,91 | 28 |
| Kankrej | vaca | 0,92 | 0,89 | 0,90 | 26 |
| Gir | vaca | 0,77 | 0,96 | 0,85 | 48 |
| Malnad Gidda | vaca | 0,82 | 0,88 | 0,85 | 16 |
| Toda | búfalo | 0,80 | 0,90 | 0,85 | 31 |
| Rathi | vaca | 0,82 | 0,82 | 0,82 | 22 |
| Sahiwal | vaca | 0,90 | 0,72 | 0,80 | 61 |
| Jafarabadi | búfalo | 0,75 | 0,71 | 0,73 | 55 |
| Mehsana | búfalo | 0,89 | 0,61 | 0,73 | 13 |
| Nagpuri | búfalo | 0,72 | 0,55 | 0,63 | 38 |
| Red Sindhi | vaca | 0,60 | 0,55 | 0,57 | 22 |
| Murrah | búfalo | 0,50 | 0,65 | 0,57 | 49 |
| Nili-Ravi | búfalo | 0,60 | 0,50 | 0,55 | 30 |
| Bhadawari | búfalo | 0,46 | 0,29 | 0,35 | 21 |
| Surti | búfalo | 0,28 | 0,45 | 0,35 | 20 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo ONNX de 0,1 GB con arquitectura ConvNeXt-Tiny, la huella de memoria es reducida; una estimación conservadora sitúa el uso en torno a 0,5-1 GB de VRAM, aunque no se proporciona una cifra oficial.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema. También es viable en CPU.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU de consumo moderna e incluso en modelos integrados.
- **Opciones de despliegue**: `onnxruntime` (CPU y GPU), integración en aplicaciones Python mediante el wrapper `BreedClassifier` del repositorio del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no se confirma.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de razas de ganado en la documentación proporcionada. Se puede señalar que, frente a clasificadores genéricos de ImageNet, este modelo está especializado en 16 clases concretas, pero no se han encontrado alternativas directas con métricas publicadas para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cattle-breed-classifier | no disponible | imagen 224×224 | 72,0 % accuracy, 90,3 % top-3 | MIT | Hugging Face (ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgo de dominio**: entrenado con fotos web; la precisión en fotos reales de granja no se ha medido, por lo que el rendimiento en condiciones de campo puede degradarse.
- **Razas de búfalo más débiles**: las razas bubalinas presentan peor rendimiento que las bovinas debido al ruido de etiquetas en las carpetas de origen. Confusiones frecuentes: Murrah ↔ Surti, Jafarabadi → Murrah, Sahiwal ↔ Red Sindhi / Gir.
- **Cobertura limitada**: solo reconoce las 16 razas listadas; cruces y otras razas se forzarán a una de ellas o se reportarán como "unsure".
- **Riesgo de alucinación**: en clasificación, el equivalente es una predicción errónea con alta confianza; el umbral de 0,45 mitiga parcialmente este riesgo, pero no lo elimina.
- **No sustituye la certificación experta**: el propio autor indica que no es un sustituto de la certificación de raza por parte de un experto.
- **Licencia**: MIT, permite uso comercial y modificación, pero sin garantías.
- **Caveat para producción**: el umbral de "unsure" se calibró sobre validación y puede no transferirse a otros dominios; conviene recalibrarlo con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thearyansingh/cattle-breed-classifier
- Dataset de razas bovinas indias (Kaggle, CC0): https://www.kaggle.com/datasets/lukex9442/indian-bovine-breeds
- Dataset de búfalos indios (Kaggle, CC0): https://www.kaggle.com/datasets/atharvadarpude/indian-buffalo-dataset
- Repositorio del proyecto (wrapper `BreedClassifier`): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
