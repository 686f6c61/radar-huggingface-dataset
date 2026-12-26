# tori29umai/rfdetr-seg-2xl-manga109s-panel-mask_v1

## Resumen
`rfdetr-seg-2xl-manga109s-panel-mask_v1` es un modelo de segmentación de instancias basado en RF-DETR Seg 2XL, desarrollado por tori29umai, especializado en extraer las viñetas (paneles) de páginas dobles de manga japonés como máscaras individuales. A diferencia de un detector de cajas, devuelve la forma real de cada viñeta, incluyendo paneles inclinados o en forma de L, junto con una caja envolvente y una puntuación de confianza.

El modelo se ha afinado sobre el corpus Manga109-s (87 obras separadas por serie entre entrenamiento, validación y prueba) con máscaras derivadas de MangaSegmentation, y está pensado para equipos con GPU que priorizan precisión sobre ligereza. Trabaja a una resolución fija de 1152 × 1632 (alto × ancho) y una única clase (`panel`), con pesos y código bajo Apache 2.0, lo que lo hace directamente reutilizable en pipelines de digitalización, análisis y reordenación de manga.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2XL (detector-transformer con rama de segmentación de instancias) |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar y el autor no publica cifra) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1152 × 1632 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | ja, en (etiquetas del modelo; el contenido reconocible es visual, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento
El modelo parte de los pesos COCO de RF-DETR Seg 2XL (roboflow/rf-detr, Apache 2.0) y se afina para una tarea de una sola clase (`panel`) con máscaras de instancia. Las etiquetas de entrenamiento se corrigieron mediante scripts: extensión de las líneas de marco para reconstruir zonas ocultas por viñetas superpuestas, personajes o bocadillos, alineación de los bordes al lado exterior del marco y eliminación de personajes sin marco y de falsos paneles en los márgenes. Como consecuencia, las máscaras de viñetas distintas pueden solaparse.

El conjunto de entrenamiento consta de 71 obras, 6.700 páginas dobles y 66.254 viñetas; la validación, 8 obras, 722 páginas y 8.000 viñetas; y la prueba, 8 obras, 702 páginas y 7.423 viñetas. Se emplearon 10 épocas con tasa de aprendizaje 2,5e-5 (3,75e-5 en el encoder) y decaimiento coseno hasta 1/20, batch 2 con 4 pasos de acumulación, semilla 0, sin recorte aleatorio ni jitter de escala, y se conservaron los pesos EMA del mejor epoch de validación. El entrenamiento se realizó en 1 × NVIDIA GB10.

## Capacidades
- Segmentación de instancias de viñetas en páginas dobles de manga japonés, con máscara, caja y confianza por detección.
- Conservación de la forma real de paneles inclinados, irregulares o en L, no solo la caja envolvente.
- Restauración de áreas ocultas: las viñetas tapadas por personajes, bocadillos o viñetas insertadas se reconstruyen con su forma original, por lo que las máscaras pueden solaparse.
- Tratamiento de personajes sin marco como fondo.
- No predice orden de lectura, orden de apilamiento entre viñetas, bocadillos, texto ni personajes.
- Entrada fija de 1152 × 1632 (alto × ancho) sin preservar la relación de aspecto.
- Script de inferencia (`infer.py`) con salida de imagen anotada, máscaras PNG por viñeta y JSON de detecciones, con umbral configurable (`--threshold`, por defecto 0,5).

## Casos de uso
- Digitalización y descomposición de manga: extraer cada viñeta como imagen recortada con su máscara real para crear archivos por panel en una biblioteca o aplicación de lectura, aprovechando la reconstrucción de zonas ocultas.
- Reordenación automática previa a lectura guiada: obtener las máscaras y cajas de todas las viñetas para alimentar un módulo posterior de ordenación de lectura, dado que el modelo no lo predice.
- Análisis de maquetación editorial: medir número, tamaño y solapamiento de viñetas por página doble en estudios de estilo o corpus de investigación sobre 66.000+ viñetas de referencia.
- Traducción y localización asistida: aislar cada panel para pasar después detección de texto y OCR sin contaminar el contexto entre viñetas.
- Etiquetado automático de datasets: generar máscaras de viñeta a escala sobre páginas nuevas y revisar solo los casos de baja confianza, usando `--threshold` para ajustar sensibilidad.
- Visión por computador aplicada a cómics: servir de modelo base para tareas derivadas (detección de bocadillos, personajes, orden de lectura) al proporcionar una capa de segmentación de paneles precisa (AP50 de máscara 98,71 % en validación).
- Procesado por lotes en GPU: el script incluido permite generar JSON y máscaras PNG por carpeta de páginas, adecuado para pipelines offline en máquinas con GPU dedicada.

## Benchmarks y rendimiento
| Conjunto / metrica | AP50-95 (mascara) | AP50 (mascara) | AP50-95 (caja) | AP50 (caja) |
|---|---:|---:|---:|---:|
| Validacion, 722 paginas dobles | 96,89 % | 98,71 % | 97,33 % | 98,76 % |

Precisión 98,44 % · Recuerdo 97,03 % (validación). Epoch 9/10.

Comparativa de entrada página doble frente a página simple (703 páginas de validación partidas, 7.920 viñetas, evaluación con código distinto al de la tabla anterior):

| Entrada | Imagenes | Viñetas | AP50-95 (mascara) | AP50 | AP75 | Recuerdo | Detecciones extra |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pagina doble | 703 | 7.920 | 96,83 % | 98,72 % | 97,68 % | 96,70 % | 98 |
| Pagina simple | 1.406 | 7.920 | 96,83 % | 98,68 % | 98,13 % | 96,16 % | 98 |

No se han publicado resultados de benchmarks frente a modelos de terceros en la información disponible. Las métricas se midieron contra etiquetas corregidas por scripts que pueden contener errores, y la validación se usó también para elegir el epoch, por lo que los valores pueden ser algo optimistas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El autor indica que el modelo prioriza precisión sobre ligereza y está pensado para equipos con GPU; el repo pesa 0,2 GB (safetensors), pero el tamaño en memoria de inferencia a 1152 × 1632 no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1 × NVIDIA GB10 (arquitectura de estación de trabajo con memoria unificada).
- Cabe en GPU de consumo: no confirmado en la información disponible; el autor no indica qué modelos consumer son suficientes.
- Opciones de despliegue: `rfdetr` (librería del modelo) con `infer.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| rfdetr-seg-2xl-manga109s-panel-mask_v1 | Segmentacion de viñetas de manga | no disponible | 1152 × 1632 px | AP50 mascara 98,71 % (validacion) | Apache 2.0 |
| RF-DETR Seg 2XL (COCO) | Segmentacion generica | no disponible | no disponible | Pesos COCO (sin cifras en la ficha) | Apache 2.0 |
| MangaSegmentation (anotaciones) | Dataset de segmentacion de manga | no aplica | no aplica | No es un modelo | Copyright de Minshan Xie |

No se dispone de datos de otros segmentadores de viñetas (por ejemplo, basados en Detectron2 o Mask R-CNN) en la información proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias
- Entrenado solo con páginas dobles: la entrada se deforma a 1152 × 1632 sin respetar la relación de aspecto. Las páginas simples recortadas de dobles funcionan de forma similar, pero las obras creadas originalmente como página simple no se han probado.
- Datos exclusivamente de manga japonés: no se ha validado en cómic a color, webtoons, cómic no japonés ni bocetos.
- En bordes sin línea de marco dibujada, los contornos pueden ondular.
- Las viñetas pequeñas insertadas sobre otra viñeta son escasas en los datos y pueden pasarse por alto.
- No predice orden de lectura, orden de apilamiento, bocadillos, texto ni personajes.
- Riesgo de sesgo por el corpus: el modelo hereda la distribución de estilos de las 87 obras de Manga109-s.
- Riesgo de alucinación visual: como todo detector, puede generar detecciones espurias en márgenes o fondos; el autor reporta 98 detecciones extra en la evaluación de 7.920 viñetas.
- Las etiquetas de referencia fueron corregidas con scripts y pueden contener errores; además, la validación se usó para seleccionar el epoch, lo que puede inflar ligeramente las métricas.
- Licencia Apache 2.0 para pesos y código, con atribución en NOTICE; las imágenes de manga y las anotaciones originales no se distribuyen, y el uso de Manga109-s está sujeto a sus propios términos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask_v1
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- Dataset manga109-segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Paper MangaSegmentation (CVPR 2025): Xie, Minshan et al., "Advancing Manga Analysis: Comprehensive Segmentation Annotations for the Manga109 Dataset", Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2025, pp. 8869–8878.
