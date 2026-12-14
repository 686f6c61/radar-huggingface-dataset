# small-models-for-glam/historic-newspaper-photo-detector-rfdetr

## Resumen

El Historic Newspaper Photograph Detector es un modelo de detección de objetos especializado en localizar fotografías impresas en páginas escaneadas de periódicos de los siglos XIX y XX. Lo desarrolla el colectivo small-models-for-glam, un grupo centrado en modelos pequeños para el sector GLAM (galerías, bibliotecas, archivos y museos). El modelo resuelve un problema muy concreto de las hemerotecas digitalizadas: separar las fotografías reales (medios tonos, rotograbado y fotograbado) de otros elementos gráficos como grabados, xilografías, caricaturas, mapas o gráficos, que suelen coexistir en la misma página.

Técnicamente es un RF-DETR-Medium, un detector transformer con backbone DINOv2 ViT que opera a resolución 896×896 y una única clase (`photograph`). Se ha afinado desde pesos preentrenados en COCO y se distribuye en dos formatos: un checkpoint PyTorch (EMA) y un ONNX FP32 de 128 MB que permite inferencia en CPU sin GPU. El modelo se ha utilizado para extraer 99.086 fotografías del corpus Europeana, lo que da una idea de su madurez operativa.

Es relevante ahora porque buena parte del patrimonio periodístico digitalizado carece de metadatos a nivel de ilustración, y este modelo permite enriquecer automáticamente esos corpus con recortes y cajas delimitadoras fiables, con una tasa de falsos positivos muy baja en páginas sin fotografías (0 falsos positivos en 261 páginas austriacas y japonesas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Medium (detector transformer con backbone DINOv2 ViT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, resolución de entrada 896×896) |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (modelo visual, independiente del idioma del texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_ema.pth`) y ONNX (`onnx/rfdetr-medium.onnx`, 128 MB) |

## Arquitectura y entrenamiento

El modelo es un RF-DETR-Medium, un detector basado en transformer con backbone DINOv2 ViT, configurado para una sola clase (`photograph`) y una resolución de entrada de 896×896. Se ha afinado desde pesos preentrenados en COCO bajo licencia Apache-2.0, lo que reduce el coste de entrenamiento y aporta una base robusta de representación visual.

El conjunto de entrenamiento combina páginas de periódicos históricos estadounidenses y europeos: anotaciones humanas del proyecto de la Library of Congress `biglam/loc_beyond_words` y páginas etiquetadas automáticamente de Europeana, `Teklia/Newspapers-finlam`, `ai-historian/german-newspaper-pages`, `biglam/britannica-illustrated-pages` y NewsEye. Se incluyeron más de 4.900 páginas de negativos duros (páginas en blanco, escaneos degradados y páginas con bordes oscuros de escáner), además de aumentaciones sintéticas de desvanecimiento, binarización a 1 bit y dobles páginas. El modelo se distribuye con un script `predict.py` que incorpora `apply_photo_guardrails`, una función de posprocesado que elimina cajas duplicadas o anidadas y filtra cajas grandes que cubren zonas en blanco.

## Capacidades

- Detección de fotografías en páginas de periódico escaneadas, devolviendo caja delimitadora (`box_xyxy` en píxeles de la imagen original) y puntuación de confianza por cada fotografía.
- Reconocimiento de fotografías en medios tonos, rotograbado y fotograbado, incluidas las de escaneos de microfilm en blanco y negro.
- Inclusión de reproducciones de pinturas y otras obras de arte impresas en medios tonos dentro de las páginas.
- Exclusión explícita de xilografías, grabados, dibujos lineales, caricaturas, mapas y gráficos.
- Funcionamiento en CPU mediante el modelo ONNX, sin requisito de GPU.
- Posprocesado integrado para eliminar duplicados, cajas anidadas y cajas sobre zonas en blanco.
- Umbral de confianza configurable, con valores recomendados de 0,45 como punto de partida y 0,65–0,70 para escaneos ruidosos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Enriquecimiento de hemerotecas digitales: procesar lotes de páginas escaneadas para generar recortes de fotografías con coordenadas, alimentando visores IIIF o catálogos con metadatos a nivel de ilustración. El modelo ya se usó para extraer 99.086 fotografías del corpus Europeana.
- Construcción de corpus de investigación histórica: extraer automáticamente fotografías de prensa para estudios de historia visual, propaganda o fotoperiodismo, filtrando grabados y caricaturas que distorsionarían el análisis.
- Indexación y búsqueda visual en archivos: combinar las detecciones con embeddings de imagen para permitir búsqueda por similitud sobre el conjunto de fotografías extraídas de una colección completa.
- Digitalización con priorización de revisión humana: usar el modelo como primer filtro en flujos de catalogación, de modo que solo las páginas con fotografías detectadas pasen a revisión manual, reduciendo el coste del proceso.
- Procesamiento de colecciones multilingües y multinacionales: al ser un detector visual independiente del idioma del texto, funciona sobre prensa francesa, alemana, austriaca, japonesa o estadounidense sin adaptación, como muestran las evaluaciones por archivo.
- Detección sobre escaneos degradados o binarizados: útil en proyectos con microfilm de baja calidad o imágenes a 1 bit, donde el modelo mantiene AP@50 de 0,9760 en el conjunto ICPR 2020 NewsEye.
- Despliegue en infraestructura sin GPU: el ONNX de 128 MB permite ejecutar la detección en CPU dentro de pipelines de digitalización modestos, sin depender de aceleradores.

## Benchmarks y rendimiento

| Archivo | Páginas | Fotos etiquetadas | AP@50 | Max F1 | Notas |
|---|---:|---:|---:|---:|---|
| EU-360 (6 bibliotecas Europeana) | 360 | 52 | 0,9436 | 0,9126 | 0 falsos positivos en páginas anteriores a 1890 a umbral 0,30 |
| US Beyond Words val (LoC, 1900–1922) | 712 | 879 | 0,8469 | 0,8276 | AP50:95 0,7230; AP@50 sin posprocesado 0,8586 |
| Francés (`Teklia/Newspapers-finlam`) | 98 | 71 | 0,9319 | 0,9265 | Títulos franceses no vistos en entrenamiento |
| Alemán (`ai-historian/german-newspaper-pages`) | 152 | 29 | 0,8091 | 0,8148 | Incluye fragmentos de 1945–1964 no vistos, con 0 falsos positivos |
| Periódicos ilustrados (Britannica 1900–29) | 100 | 23 | 0,8268 | 0,8780 | Láminas fotográficas junto a grabados |
| Austriaco binarizado (ICPR 2020 NewsEye) | 20 | 6 | 0,9760 | 0,9231 | Detectó una séptima foto real ausente en las etiquetas |
| Austriaco sin fotos (NewsEye-AT) | 161 | 0 | — | — | 0 falsos positivos a 0,30 y 0,50 |
| Japonés (test NDL) | 100 | 0 | — | — | 0 falsos positivos a 0,30 y 0,50 |
| Cinco colecciones adicionales combinadas | 470 | 129 | 0,8893 | 0,8880 | Francés, alemán, Britannica, ICPR y NDL |

Verificación manual adicional: sobre 1.207 recortes de Europeana extraídos a umbral 0,45 se encontraron 3 falsos positivos (0,25 %), todos con puntuación inferior a 0,55.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ONNX FP32 de 128 MB sugiere un consumo moderado, apto para GPUs de gama media y CPU.
- GPU recomendadas: no se especifican en la documentación; por el tamaño del modelo, cualquier GPU con al menos 4–8 GB de VRAM debería ser suficiente, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: ONNX Runtime en CPU mediante `predict.py`, o la librería `rfdetr` en Python (`RFDETRMedium`) con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: no disponibles. La model card solo indica que la alternativa D-FINE es más rápida en CPU (75 MB frente a 128 MB de ONNX), sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (RF-DETR-Medium) | RF-DETR + DINOv2 ViT | ONNX 128 MB | 896×896 | AP@50 0,81–0,98 según archivo | Apache-2.0 | Hugging Face |
| Historic Newspaper Photo Detector D-FINE | D-FINE | ONNX 75 MB | no disponible | no disponible en la información | no disponible | Hugging Face (`small-models-for-glam/historic-newspaper-photo-detector-dfine`) |
| Detectores genéricos COCO (p. ej. YOLO, Faster R-CNN) | CNN / transformer | variable | variable | no comparable directamente: no están especializados en fotografías de prensa histórica | variable | amplia |

La model card solo compara de forma cualitativa con la variante D-FINE del mismo autor: D-FINE carga directamente con `transformers` y es más rápida en CPU, mientras que RF-DETR obtuvo la mayor precisión en las pruebas y se usó para la extracción a gran escala. No se aportan datos cuantitativos de esa comparación.

## Limitaciones y advertencias

- El modelo solo detecta una clase (`photograph`); no distingue tipos de fotografía ni proporciona descripciones de contenido.
- Puede incluir reproducciones de pinturas y obras de arte en medios tonos como fotografías, lo que puede no ser deseable en algunos flujos.
- Umbrales altos (0,65–0,70) reducen falsos positivos pero pueden omitir fotografías desvaídas; es necesario validar sobre una muestra de la colección antes de procesar un archivo completo.
- La evaluación incluye algunos títulos de periódico presentes tanto en entrenamiento como en evaluación en años distintos, lo que puede inflar ligeramente las métricas en esos casos.
- El ground truth del conjunto Beyond Words (2017, crowdsourcing) omite algunas fotografías, por lo que las métricas reales podrían ser mejores o distintas de las reportadas.
- No se documentan sesgos demográficos ni geográficos más allá de la composición del corpus (prensa estadounidense y europea, con pruebas en japonés); el rendimiento en otras tradiciones tipográficas no está evaluado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero no se ofrece garantía ni soporte; conviene conservar el aviso de licencia y atribución.
- No hay información sobre idiomas soportados a nivel de texto porque el modelo no procesa texto; cualquier limitación lingüística deriva únicamente de las características visuales de la página.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr
- Variante D-FINE: https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-dfine
- Dataset de fotografías extraídas: https://huggingface.co/datasets/biglam/europeana-newspaper-photographs
- Dataset de anotaciones LoC: https://huggingface.co/datasets/biglam/loc_beyond_words
- Dataset Europeana Newspapers: https://huggingface.co/datasets/biglam/europeana_newspapers_images
- Dataset Teklia Newspapers-finlam: https://huggingface.co/datasets/Teklia/Newspapers-finlam
- Dataset German Newspaper Pages: https://huggingface.co/datasets/ai-historian/german-newspaper-pages
- Dataset Britannica Illustrated Pages: https://huggingface.co/datasets/biglam/britannica-illustrated-pages
- Script de inferencia: https://huggingface.co/small-models-for-glam/historic-newspaper-photo-detector-rfdetr/resolve/main/predict.py
