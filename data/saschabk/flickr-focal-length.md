# saschabk/flickr-focal-length

## Resumen

El modelo `saschabk/flickr-focal-length` es un estimador de distancia focal a partir de los píxeles de una fotografía. Desarrollado por el usuario saschabk, predice la longitud focal equivalente en formato de 35 mm (de 8 a 2000 mm) que se usó al capturar una imagen, sin necesidad de leer los metadatos EXIF. Se trata de un fine-tuning completo del backbone DINOv2 ViT-B/14 de timm, con 86,2 millones de parámetros, que produce una distribución de probabilidad sobre 48 longitudes focales discretas.

El modelo resuelve un problema práctico de análisis forense y de catalogación de imágenes: recuperar información de captura cuando los metadatos han sido eliminados, modificados o nunca estuvieron presentes. En lugar de una única predicción puntual, devuelve una estimación central, un intervalo del 80% y una etiqueta cualitativa de confianza, lo que lo hace útil en pipelines donde se necesita cuantificar la incertidumbre.

Es relevante por su enfoque metodológico: entrena sobre el dataset FlickrExif (Ramos et al., ICCV 2025) con 31.534 fotos de entrenamiento y 3.703 de validación, excluyendo imágenes recortadas, y evalúa la generalización con una partición por fotógrafo (ningún autor aparece en train y test). La versión publicada es la "shareable", entrenada solo con fotos cuyas licencias permiten redistribución; la versión principal, entrenada también con fotos no comerciales y sin derivadas, no se publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) preentrenado con DINOv2, fine-tuning completo |
| Parametros totales | 86.167.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 392 px en inferencia, 224 px en fase inicial) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer ViT-B/14 (patch de 14×14) preentrenado con DINOv2 en el checkpoint `timm/vit_base_patch14_dinov2.lvd142m` (Apache-2.0), sobre el que se realiza un fine-tuning de todos los parámetros. La cabeza de salida produce 48 logits correspondientes a longitudes focales discretas entre 8 y 2000 mm; a partir de esa distribución se calcula la estimación puntual, el intervalo del 80% (con temperatura de calibración 1,7) y la confianza.

El entrenamiento usa 31.534 fotos de FlickrExif (Ramos et al., ICCV 2025) y 3.703 de validación, con la focal registrada por la cámara convertida a equivalente de 35 mm y descartando imágenes cuyo aspecto indica recorte. La receta consiste en 6 pasadas a 224 px seguidas de 3 pasadas a 392 px; la ronda final se selecciona con el conjunto de validación, que también calibra los intervalos del 80%. En inferencia cada foto se procesa también en espejo y se promedian ambas respuestas. El conjunto de test (10.294 fotos de 1.421 fotógrafos) está separado por autor y nunca se usó para entrenamiento ni para decisiones de diseño.

## Capacidades

- Estimación de longitud focal equivalente en 35 mm a partir únicamente de los píxeles, en el rango de 8 a 2000 mm.
- Salida probabilística sobre 48 valores discretos de focal, no una regresión puntual.
- Intervalo de confianza del 80% calibrado sobre el conjunto de validación.
- Etiqueta cualitativa de confianza derivada de umbrales configurables en `config.json`.
- Clasificación implícita en seis rangos focales: ultra-wide (<24 mm), wide (24-34 mm), standard (35-69 mm), short tele (70-134 mm), telephoto (135-299 mm) y super-tele (300 mm+).
- Procesamiento de imagen individual con preprocesado de orientación (`open_upright`) y aumento por espejo promediado.
- No soporta tool calling, agentes, texto ni multimodalidad; es un modelo puramente visual de una sola tarea.

## Casos de uso

- Catalogación de archivos fotográficos: recuperar la focal de captura en colecciones donde los EXIF se han perdido o eliminado, alimentando bases de datos de metadatos reconstruidos.
- Verificación forense de imágenes: contrastar la focal declarada o inferida con la estimada por el modelo para detectar inconsistencias en la cadena de custodia.
- Organización automática por estilo fotográfico: agrupar fotos en categorías (ultra-wide, standard, tele) para motores de búsqueda visual o sistemas de recomendación.
- Análisis de tendencias en fotografía amateur: procesar corpus de Flickr para estudiar la distribución de focales por época, cámara o autor, dado el entrenamiento sobre fotos de 2000 a 2025.
- Preprocesado en pipelines de visión por computador: enriquecer los metadatos de entrada de otros modelos (detección, segmentación) con información de perspectiva y campo de visión.
- Herramientas de asistencia al fotógrafo: aplicaciones que, dada una foto de referencia, estiman la focal empleada para reproducir el encuadre con otro equipo.
- Investigación en percepción visual: estudiar qué señales de la imagen permiten inferir la geometría de captura, usando el modelo como sonda entrenada.

## Benchmarks y rendimiento

Resultados sobre 10.294 fotos de test de 1.421 fotógrafos no vistos en entrenamiento:

| Metrica | Este modelo | Modelo principal (no publicado) |
|---|---|---|
| Error típico (mediana) | 12,9% (IC 95%: 11,8-14,0) | 12,2% |
| Rango focal correcto (uno de seis) | 71,0% | 73,1% |
| Intervalos del 80% que contienen el valor real | 79,7% | 81,3% |

Desglose por rango focal real:

| Rango real | Fotos de test | Error típico | Rango correcto |
|---|---|---|---|
| Ultra-wide (<24 mm) | 300 | 21,1% | 56% |
| Wide (24-34 mm) | 3.459 | 5,9% | 78% |
| Standard (35-69 mm) | 3.069 | 14,3% | 70% |
| Short tele (70-134 mm) | 2.009 | 19,6% | 71% |
| Telephoto (135-299 mm) | 924 | 31,4% | 56% |
| Super-tele (300 mm+) | 533 | 39,3% | 66% |

La diferencia de error típico frente al modelo principal es de +0,7 puntos (IC 95%: +0,2 a +1,3), calculada por remuestreo de fotógrafos completos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,35 GB en fp32 para los 86,2 M de parámetros; menos de 0,2 GB en fp16. El repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090 o RTX 3060 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3050 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el modelo se carga con `timm` y `safetensors` mediante el paquete `flickrfocal` (GitHub del autor). No hay integración publicada con vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; la entrada es de 392 px y el forward es el de un ViT-B/14, por lo que en GPU moderna la inferencia por imagen es del orden de milisegundos, aunque no se ha publicado una medición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estimación de focal a partir de píxeles en la documentación proporcionada. El modelo se apoya en DINOv2 ViT-B/14 como backbone, pero no se han publicado comparaciones directas con otros estimadores.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saschabk/flickr-focal-length | 86,2 M | no aplica | Focal desde píxeles | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La salida es la focal equivalente en 35 mm, no los milímetros impresos en el objetivo; en sensores pequeños el mismo objetivo produce un valor equivalente mayor.
- Las fotos recortadas y el zoom digital aparentan una focal más larga que la registrada por la cámara.
- Los teleobjetivos largos son el punto débil: el error típico supera el 30% en telephoto y el 39% en super-tele, y en esos rangos los intervalos del 80% contienen el valor real con menos frecuencia de la prometida.
- Los sujetos planos (un cartel, una pared) se ven igual a cualquier focal; el modelo devuelve entonces un intervalo amplio.
- Entrenado con fotos de Flickr de 2000 a 2025 bajo licencias Creative Commons, con sesgo hacia fotografía de aficionado; puede generalizar peor en otros dominios (prensa, móvil, fotografía técnica).
- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero las obras derivadas deben compartirse bajo la misma licencia y con atribución; parte de las fotos de entrenamiento son CC BY-SA, lo que motiva esta elección.
- No procesa texto ni metadatos: solo píxeles; no es un modelo multimodal.
- Riesgo de sobreajuste a las distribuciones de focal más frecuentes en FlickrExif (wide y standard), con menor cobertura en los extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saschabk/flickr-focal-length
- Demo (Space): https://huggingface.co/spaces/saschabk/flickr-focal-length
- Código, informe y detalles de entrenamiento: https://github.com/saschabk/flickr-focal-length
- Dataset FlickrExif: https://huggingface.co/datasets/CTU-OU/FlickrExif
- Paper FlickrExif (Ramos et al., ICCV 2025): https://arxiv.org/abs/2508.10637
- Paper DINOv2 (Oquab et al., 2023): https://arxiv.org/abs/2304.07193
- Checkpoint base en timm: https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
