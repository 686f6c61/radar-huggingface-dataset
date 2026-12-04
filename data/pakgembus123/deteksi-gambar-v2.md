# pakgembus123/deteksi-gambar-v2

## Resumen

DenseNet121 - Deteksi AI-generated vs Foto Real es un clasificador binario de imágenes desarrollado por el usuario pakgembus123 y publicado en Hugging Face. Su tarea es distinguir entre imágenes generadas por modelos de IA (clase `fake`) y fotografías reales (clase `real`). Se trata de un reentrenamiento de DenseNet121 con 7.039.554 parámetros, pensado específicamente para corregir un fallo de su versión anterior: el modelo original había aprendido un atajo espurio (shortcut learning) que asociaba "nitidez = real", de modo que cualquier foto ligeramente borrosa o recompresionada caía en la categoría `fake`.

La relevancia de este modelo reside en su enfoque de entrenamiento con degradación controlada: durante el entrenamiento se aplican aleatoriamente desenfoque gaussiano, reducción de escala y recodificación JPEG, y la selección del checkpoint y del umbral de decisión se realiza sobre validación deliberadamente degradada. Esto reduce la dependencia de artefactos de compresión y mejora la robustez ante imágenes reales de baja calidad, un escenario habitual en fotos de móvil.

El modelo se distribuye con licencia MIT, en formato safetensors, con pesos para PyTorch, y está etiquetado para detección de imágenes generadas por IA y deepfakes. No se trata de una herramienta forense: el propio autor advierte que probabilidades de `real` entre 0,40 y 0,60 deben interpretarse como incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (CNN con conexiones densas), clasificador lineal de 2 clases |
| Parametros totales | 7.039.554 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es DenseNet121, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores mediante conexiones densas. El clasificador original se sustituye por un bloque `Dropout(0.3) + Linear(in_features, 2)`, con índice 0 para `fake` y índice 1 para `real`. La entrada es una imagen RGB de 224x224 píxeles normalizada con estadísticas de ImageNet.

El entrenamiento se realizó sobre el dataset de Kaggle `ai-generated-images-vs-real-images`, con 24.000 imágenes por clase. La innovación principal es la augmentación `RandomDegrade(p=0,5)`, que aplica de forma aleatoria desenfoque gaussiano, reducción de escala y recodificación JPEG. El checkpoint se seleccionó maximizando una puntuación combinada de `0,5 x AUC limpia + 0,5 x AUC degradada`, y el umbral de decisión (0,4667) se fijó sobre validación degradada en lugar de usar el valor por defecto de 0,5. No se documenta uso de RLHF, DPO ni datos adicionales más allá del dataset citado.

## Capacidades

- Clasificación binaria de imágenes en `fake` (generada por IA) y `real` (fotografía).
- Detección de imágenes sintéticas y deepfakes en el dominio cubierto por el dataset de entrenamiento.
- Robustez ante degradaciones: desenfoque, reducción de escala y recompresión JPEG.
- Preprocesamiento específico documentado e implementado en `infer.py` (`prepare_pil`).
- Salida de probabilidad calibrada con umbral configurable en `deploy_config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas subidas por usuarios antes de su publicación, usando la probabilidad de `real` y el umbral 0,4667 como criterio de descarte.
- Verificación de autenticidad en medios: preclasificar lotes de imágenes recibidas de agencias o colaboradores para priorizar la revisión manual de las marcadas como `fake`.
- Detección de deepfakes en imágenes de perfil: comprobar fotos de registro o avatares en servicios online, aprovechando la robustez ante recompresión típica de las subidas web.
- Triaje en pipelines de investigación periodística: procesar grandes volúmenes de imágenes descargadas y ordenar por probabilidad de ser sintéticas para que un analista revise solo los casos dudosos.
- Control de calidad en datasets: detectar contaminación por imágenes generadas por IA en colecciones destinadas a entrenar otros modelos, usando el clasificador como filtro previo.
- Análisis de imágenes de móvil: clasificar fotos reales que llegan comprimidas o ligeramente borrosas, escenario para el que el reentrenamiento con degradación fue diseñado y donde el modelo anterior fallaba.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| AUC test limpio | 0,9807 |
| Exactitud test limpio | 0,9306 |
| AUC test con `real` recodificado a JPEG q50 | 0,9758 |
| Exactitud test con `real` recodificado a JPEG q50 | 0,9229 |
| Recall clase `real` en condición degradada | 0,9143 |

La caída de AUC entre datos limpios y degradados es de 0,005. No se publican comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (7 millones de parámetros), apta para cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, incluidas GTX 1050, RTX 3050, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: PyTorch nativo con safetensors, TorchScript o exportación a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pakgembus123/deteksi-gambar-v2 | 7.039.554 | Clasificación fake/real | 224x224 px | MIT | Hugging Face |
| Alternativas de detección de imágenes IA | no disponible | Clasificación fake/real | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con un dataset concreto de Kaggle y puede no generalizar a generadores de imagen distintos de los presentes en los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el autor recomienda tratar probabilidades de `real` entre 0,40 y 0,60 como "no concluyente".
- Limitaciones de dominio: fuera de cobertura quedan capturas de pantalla, ilustraciones dibujadas a mano, fotos de resolución muy baja y generadores muy alejados de los datos de entrenamiento.
- Dependencia del preprocesamiento: omitir la recodificación JPEG q92 puede desviar los resultados, ya que las fotos de móvil traen artefactos de compresión distintos a los del entrenamiento.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveat para producción: no es una herramienta forense; sus salidas deben considerarse indicios y no pruebas concluyentes.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que limita la validación externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakgembus123/deteksi-gambar-v2
- Dataset de entrenamiento (Kaggle): `ai-generated-images-vs-real-images` (no se proporciona URL directa en la información disponible)
- Repositorio de código o paper: no disponible
