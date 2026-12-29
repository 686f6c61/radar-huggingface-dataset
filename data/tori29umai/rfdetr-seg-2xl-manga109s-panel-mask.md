# tori29umai/rfdetr-seg-2xl-manga109s-panel-mask

## Resumen

RF-DETR Seg 2XL Manga109-s Panel Mask v1 es un modelo de segmentacion de instancias basado en RF-DETR Seg 2XL, desarrollado por tori29umai, que identifica y recorta cada vineta (panel) de una doble pagina de manga japones con una mascara de instancia, una caja delimitadora y una puntuacion de confianza. Resuelve la extraccion automatica de paneles en paginas escaneadas, una tarea previa al OCR, la traduccion o el reordenado de lectura.

El modelo parte de los pesos COCO de RF-DETR Seg 2XL (Apache-2.0) y se ajusta durante 10 epocas sobre 71 libros de Manga109-s (6.700 dobles paginas, 66.254 paneles). Trabaja con una unica clase, `panel`, y una resolucion fija de 1152 x 1632 (alto x ancho), priorizando la precision sobre el tamano: el repositorio ocupa 0,2 GB y se plantea para equipos con GPU.

Su relevancia actual radica en las metricas declaradas sobre validacion (AP50-95 de mascara del 96,89 % y AP50 del 98,71 % en 722 dobles paginas) y en que maneja paneles inclinados, en forma de L y parcialmente ocultos, restaurando la forma real cuando un panel pequeno, un personaje o un globo de dialogo tapa otro panel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2XL (detector transformer con cabecera de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1152 x 1632, alto x ancho) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | ja, en (etiquetas del modelo; la salida es visual, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: clase unica `panel`, pipeline `image-segmentation`, libreria `rfdetr`, tamano del repositorio 0,2 GB, SHA-256 de los pesos `433da7bc8b22044de81271959b35a0907d7e60bd73f6fffe0d96b58d791363dc`. Incluye `infer.py` y `requirements.txt` para inferencia por linea de comandos.

## Arquitectura y entrenamiento

El modelo es un ajuste del RF-DETR Seg 2XL de Roboflow (Apache-2.0), inicializado desde pesos COCO. La figura de entrenamiento fue de 10 epocas con batch efectivo de 2 x 4 pasos de acumulacion, semilla 0, tasa de aprendizaje de 2,5e-5 para el modelo y 3,75e-5 para el encoder, con decaimiento coseno hasta 1/20. No se aplicaron recortes aleatorios, jitter de escala ni multi-escala. Se guardaron pesos EMA del mejor epoca segun validacion y el entrenamiento se ejecuto en una unica NVIDIA GB10, completando la epoca 9 de 10.

Los datos proceden de Manga109-s (87 libros, 71 de entrenamiento, 8 de validacion y 8 de test, separados por obra y manteniendo cada serie en un solo lado). Las mascaras de panel derivan de MangaSegmentation a traves de mayocream/manga109-segmentation v3.0.0 y se corrigieron principalmente con scripts: extension de lineas de marco para restaurar zonas ocultas, alineacion de fronteras al borde exterior de las lineas de marco y eliminacion de personajes sin marco y de falsos paneles en los margenes. La etiqueta restaura las areas tapadas por paneles insertados, personajes o globos, de modo que las mascaras de paneles distintos pueden solaparse; las figuras sin marco se tratan como fondo. No se documenta uso de RLHF ni de DPO, al tratarse de un modelo de vision.

## Capacidades

- Segmentacion de instancias de paneles de manga: devuelve mascara, caja delimitadora y confianza por panel.
- Forma real de paneles inclinados y en forma de L, no solo rectangulos envolventes.
- Restauracion de areas ocultas: paneles pequenos, personajes y globos que tapizan otro panel no impiden recuperar su forma original.
- Eleccion de umbral de confianza (`--threshold`, por defecto 0,5) para ajustar el compromiso entre deteccion y precision.
- Entrada de dobles paginas a resolucion fija de 1152 x 1632 con reescalado que no conserva la relacion de aspecto.
- Salida opcional de imagen anotada (`--draw`) y de mascaras PNG por panel (`--masks`), mas un JSON con cajas, mascaras y confianzas.
- No predice orden de lectura, orden de apilamiento (arriba/abajo), globos de dialogo, texto ni personajes.

## Casos de uso

- Extraccion de paneles para traduccion automatica: el modelo genera una mascara por panel que permite recortar regiones limpias antes de pasar cada una por OCR y traduccion, con soporte para paneles inclinados y en L que un simple recorte rectangular rompe.
- Digitalizacion de bibliotecas de manga: procesar lotes de dobles paginas escaneadas y generar un indice de paneles con coordenadas y confianza, util para catalogar y buscar contenido por pagina.
- Reordenado de lectura y visor web: las mascaras y cajas sirven como entrada para un segundo modulo que ordene los paneles y construya un lector guiado panel a panel en navegador.
- Preprocesado para modelos de vision-lenguaje: aislar paneles individuales reduce ruido y permite alimentar a un VLM solo la region relevante, con una calidad de recorte medida por las metricas de validacion del propio modelo.
- Investigacion en analisis de manga: el modelo actua como linea base reproductible (pesos Apache-2.0, inferencia incluida) para comparar experimentos de segmentacion sobre Manga109-s separados por obra.
- Control de calidad editorial: detectar paginas cuyo recuento de paneles se desvia de lo esperado, revisando las detecciones de baja confianza con el umbral ajustable.
- Datos sinteticos y aumentacion: usar las mascaras para remontar paneles y crear composiciones nuevas para entrenar otras tareas de comprension de manga.

## Benchmarks y rendimiento

Metricas declaradas por el autor sobre validacion (722 dobles paginas):

| Metrica | Mask | Box |
|---|---:|---:|
| AP50-95 | 96,89 % | 97,33 % |
| AP50 | 98,71 % | 98,76 % |

Precision 98,44 % y recall 97,03 %.

Comparacion entre dobles paginas y paginas simples (703 dobles paginas partidas por la mitad, 7.920 paneles, umbral 0,5, recall con IoU >= 0,5; evaluador distinto al de la tabla anterior):

| Entrada | Imagenes | Paneles | Mask AP50-95 | AP50 | AP75 | Recall | Detecciones extra |
|---|---:|---:|---:|---:|---:|---:|---:|
| Doble pagina | 703 | 7.920 | 96,83 % | 98,72 % | 97,68 % | 96,70 % | 98 |
| Pagina simple | 1.406 | 7.920 | 96,83 % | 98,68 % | 98,13 % | 96,16 % | 98 |

Advertencia del autor: las etiquetas de validacion se corrigieron con scripts y se usaron tambien para elegir la mejor epoca, por lo que las cifras pueden ser algo optimistas. No hay en la informacion disponible resultados para el split de test ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El autor indica que el modelo esta pensado para equipos con GPU y prioriza precision sobre ligereza; el repositorio ocupa 0,2 GB, pero la memoria de inferencia de RF-DETR Seg 2XL a 1152 x 1632 no se documenta.
- GPU recomendadas: no disponible; el ajuste se realizo en 1 x NVIDIA GB10 con batch efectivo de 8 y 10 epocas.
- Encaje en GPU de consumo: no disponible; el autor solo precisa que se concibe para PC con GPU.
- Opciones de despliegue: script `infer.py` con `requirements.txt` (libreria `rfdetr`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de otros modelos de segmentacion de paneles de manga ni comparaciones directas.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rfdetr-seg-2xl-manga109s-panel-mask | no disponible | imagen 1152 x 1632 | Mask AP50-95 96,89 % (val.) | Apache-2.0 | Hugging Face (43 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con dobles paginas japonesas en blanco y negro; las paginas simples creadas originalmente como tal no estan probadas (solo se probaron paginas simples recortadas de dobles paginas).
- La entrada se deforma a 1152 x 1632 sin conservar la relacion de aspecto.
- Sin validacion en manga a color, webtoons de lectura vertical, comics no japoneses ni bocetos o bocetos preliminares.
- Los paneles cuyos bordes no tienen linea de marco pueden presentar contornos ondulados.
- Los paneles insertados de tamano pequeno son poco frecuentes en los datos y pueden perderse; para reducir falsos negativos puede bajarse el umbral, a costa de mas falsos positivos.
- Las mascaras de paneles distintos pueden solaparse por diseno, al restaurar areas ocultas; un consumidor debe gestionar el apilamiento si necesita un etiquetado disjunto.
- Las etiquetas de entrenamiento y evaluacion se corrigieron con scripts y pueden contener errores; la validacion se uso ademas para elegir la epoca, por lo que las metricas pueden estar algo infladas.
- El modelo no predice orden de lectura, orden de apilamiento, globos, texto ni personajes.
- Riesgo de alucinacion: no aplica como tal, aunque si puede generar detecciones espurias en margenes o paginas atipicas; el autor reporta 98 detecciones extra en el conjunto de comparacion.
- Sesgos: el dominio es exclusivamente Manga109-s, con la estetica y la distribucion de paneles de esas 87 obras; el comportamiento en publicaciones fuera de ese corpus no esta medido.
- Licencia Apache-2.0 permite uso comercial de pesos y codigo, pero las imagenes y anotaciones originales no se incluyen en el repositorio y MangaSegmentation tiene atribucion a Minshan Xie (ver NOTICE); deben respetarse las condiciones de Manga109-s.

## Enlaces

- Hugging Face: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask
- Pesos: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask/blob/main/model.safetensors
- Configuracion: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask/blob/main/config.json
- Script de inferencia: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask/blob/main/infer.py
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- Dataset mayocream/manga109-segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Articulo MangaSegmentation (CVPR 2025): https://openaccess.thecvf.com/content/CVPR2025/html/Xie_Advancing_Manga_Analysis_Comprehensive_Segmentation_Annotations_for_the_Manga109_Dataset_CVPR_2025_paper.html
