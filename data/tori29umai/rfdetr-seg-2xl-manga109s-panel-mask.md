# tori29umai/rfdetr-seg-2xl-manga109s-panel-mask

## Resumen

RF-DETR Seg 2XL Manga109-s Panel Mask es un modelo de segmentacion de instancias basado en RF-DETR (familia de detectores transformer de Roboflow) especializado en extraer las viñetas de paginas dobles de manga japones. Lo publica el usuario tori29umai en Hugging Face, con pesos y codigo bajo licencia Apache 2.0, y esta afinado sobre el subconjunto Manga109-s mas anotaciones de segmentacion derivadas de MangaSegmentation.

El problema que resuelve es la separacion automatica de paneles con su forma real (incluidos paneles inclinados o en L), no solo su caja envolvente. Se ha entrenado sobre 6.700 spreads de 71 obras de Manga109-s y prioriza la precision frente al tamano del modelo, orientado a maquinas con GPU. La resolucion de entrada es de 1152 x 1632 pixeles (alto x ancho) con una unica clase `panel`.

Es relevante para pipelines de digitalizacion, traduccion automatica y analisis de manga, donde la deteccion de paneles es el primer paso antes de OCR, inpainting de texto o reordenacion de lectura. El modelo no predice orden de lectura, bocadillos ni personajes: solo las mascaras de las viñetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg 2XL (detector y segmentador transformer con backbone DINO/DETR, familia RF-DETR de Roboflow) |
| Parametros totales | no disponible (la model card no indica el recuento; el repositorio ocupa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 1152 x 1632 alto x ancho, sin mantener relacion de aspecto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; en la informacion no se publican versiones cuantizadas) |
| Idiomas soportados | ja, en (etiquetas del repositorio); el contenido de imagen analizado es manga japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`), con `config.json` y `infer.py` |
| Clases detectadas | 1 clase: `panel` |
| Datasets de entrenamiento | hal-utokyo/Manga109-s, MS92/MangaSegmentation, mayocream/manga109-segmentation (v3.0.0) |
| Pipeline | image-segmentation (instance-segmentation) |

## Arquitectura y entrenamiento

El modelo parte de los pesos COCO de RF-DETR Seg 2XL (Apache 2.0, github.com/roboflow/rf-detr) y se afina durante 10 epochs (se publica el mejor epoch de validacion, epoch 9) con batch 2 y 4 pasos de acumulacion, semilla 0. El learning rate es 2.5e-5 para el decoder y 3.75e-5 para el encoder, con decaimiento coseno hasta 1/20. No se usa random crop, scale jitter ni multi-escala en la aumentacion. Las metricas se calculan sobre pesos EMA y el entrenamiento se realizo en una NVIDIA GB10.

Los datos vienen de Manga109-s (87 obras divididas por obra para evitar fuga entre series: 71 de entrenamiento con 6.700 spreads y 66.254 paneles, 8 de validacion con 722 spreads y 8.000 paneles, 8 de test con 702 spreads y 7.423 paneles). Las mascaras de paneles se derivan de MangaSegmentation a traves de mayocream/manga109-segmentation v3.0.0 y se corrigieron principalmente con scripts: extension de lineas de marco para restaurar zonas ocultas, alineacion de bordes al exterior del marco y eliminacion de personajes sin marco y de falsos paneles en los margenes. Las etiquetas de entrenamiento reconstructan areas tapadas por paneles superpuestos, personajes o bocadillos, por lo que las mascaras de distintos paneles pueden solaparse.

## Capacidades

- Segmentacion de instancias de paneles en spreads de manga: devuelve mascara, caja envolvente y puntuacion de confianza por cada viñeta.
- Forma real de la viñeta: mantiene paneles inclinados y en forma de L en lugar de reducirlos a rectangulos.
- Reconstruccion de areas ocultas: las mascaras reponen zonas tapadas por paneles pequenos, personajes o bocadillos.
- Salida de mascaras binarias por panel y JSON con la lista de detecciones mediante `infer.py`.
- Tratamiento de personajes sin marco como fondo (no los segmenta como panel).
- Sin soporte de tool calling ni de agentes: es un modelo estrictamente de vision, no de lenguaje.
- No detecta orden de lectura, apilamiento (arriba/abajo), bocadillos, texto ni personajes.
- Entrada por linea de comandos con umbral ajustable (`--threshold`, por defecto 0,5) para reducir falsos negativos.
- Trabaja igual de bien sobre spreads que sobre paginas individuales cortadas por el centro (ver benchmarks), aunque el entrenamiento fue solo con spreads.

## Casos de uso

- Digitalizacion y estructuracion de catalegos de manga: ejecutar `infer.py` sobre cada spread escaneado para obtener las mascaras de las viñetas y alimentar una base de datos por panel; la precision de mascara (AP50-95 del 96,89 %) y el soporte de formas inclinadas o en L lo hacen adecuado para paginas escaneadas complejas.
- Pipeline de traduccion automatica de manga: segmentar primero los paneles y despues aplicar OCR y traduccion panel a panel; el modelo da cajas y mascaras, que se usan para recortar regiones de texto antes de inpainting.
- Reordenacion de lectura: combinar las mascaras y cajas de este modelo con una heuristica de ordenacion posterior; el modelo no predice el orden, pero proporciona las regiones exactas necesarias para inferirlo.
- Deteccion de paneles anidados y recortados: las mascaras reconstruidas de areas ocultas permiten recuperar la forma completa de viñetas que quedan tapadas por otras, util en catalogacion y en reconstruccion de paginas.
- Analisis de estilo y maquetacion: extraer geometria de paneles (inclinacion, formas en L, solapamientos) para estudios de composicion o entrenamiento de modelos de generacion de manga.
- Preprocesado en herramientas de edicion o limpieza: generar mascaras por panel para separar contenido, aplicar colorizacion o eliminar paneles concretos en un editor.
- Validacion de escaneos de calidad: usar la confianza por panel para detectar paginas mal escaneadas o con deteccion incompleta antes de pasar a etapas posteriores.

## Benchmarks y rendimiento

Metricas de validacion publicadas en la model card (722 spreads de validacion, con correcciones de etiquetas hechas por scripts):

| Metrica | Valor |
|---|---|
| Mask AP50-95 | 96,89 % |
| Mask AP50 | 98,71 % |
| Box AP50-95 | 97,33 % |
| Box AP50 | 98,76 % |
| Precision | 98,44 % |
| Recall | 97,03 % |

Comparativa spread frente a pagina individual (703 spreads de validacion partidos en 1.406 paginas, excluyendo 19 con panel a caballo del pliegue, IoU >= 0,5 con umbral 0,5, codigo de evaluacion distinto al de la tabla anterior):

| Entrada | Imagenes | Paneles | Mask AP50-95 | AP50 | AP75 | Recall | Detecciones extra |
|---|---:|---:|---:|---:|---:|---:|---:|
| Spread | 703 | 7.920 | 96,83 % | 98,72 % | 97,68 % | 96,70 % | 98 |
| Pagina individual | 1.406 | 7.920 | 96,83 % | 98,68 % | 98,13 % | 96,16 % | 98 |

Advertencias sobre estas cifras: las etiquetas de validacion son las corregidas por scripts y pueden conservar errores; el conjunto de validacion se uso tambien para seleccionar el epoch, por lo que los valores son ligeramente optimistas. No se han publicado benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor indica que el modelo esta pensado para equipos con GPU y que prioriza la precision sobre el tamano.
- La informacion no proporciona cifras de VRAM; el repositorio ocupa 0,2 GB, pero no se debe inferir el tamano de los pesos ni la VRAM a partir de ese dato.
- Entrenado en 1 x NVIDIA GB10; para inferencia se recomienda una GPU con capacidad suficiente para una entrada de 1152 x 1632 y el modelo 2XL.
- No se confirma compatibilidad con GPU de consumo en la informacion disponible; debe verificarse por medicion propia.
- Despliegue: inferencia oficial con `infer.py` (libreria `rfdetr`), requirements.txt del repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Seg 2XL Manga109-s Panel Mask (este) | Segmentacion de instancias de paneles | no disponible | 1152 x 1632 | Mask AP50-95 96,89 %, AP50 98,71 % | Apache 2.0 | Hugging Face, codigo y `infer.py` incluidos |
| RF-DETR Seg 2XL base (COCO) | Segmentacion de instancias general | no disponible | no disponible | no disponible para paneles de manga | Apache 2.0 | github.com/roboflow/rf-detr |
| Modelos de segmentacion de manga entrenados en Manga109 | Deteccion/segmentacion de paneles | no disponible | no disponible | no disponible en la informacion | no disponible | Datasets MangaSegmentation y mayocream/manga109-segmentation |
| Deteccion de paneles con heuristicas clasicas o modelos no transformers | Deteccion basica de marcos | no aplica | variable | no disponible | variable | no disponible |

No se han encontrado en la informacion proporcionada cifras comparativas directas con otras implementaciones de deteccion de paneles (por ejemplo, enfoques clasicos basados en lineas o modelos de segmentacion genericos), por lo que la comparativa numerica se limita a este modelo.

## Limitaciones y advertencias

- Entrenado unicamente con spreads de dos paginas. Las entradas se redimensionan a 1152 x 1632 sin mantener la relacion de aspecto. Las paginas individuales obtenidas cortando spreads dan una precision casi identica, pero las obras creadas originalmente como paginas sueltas no se han probado.
- Los datos son solo manga japones: la precision en comics a color, webtoons, comics no japoneses y bocetos o manuscritos sin entintar no se ha verificado.
- Los contornos pueden ondear en bordes sin linea de marco dibujada.
- Los paneles pequenos superpuestos son escasos en el conjunto de datos y pueden pasarse por alto: conviene bajar `--threshold` si se observan falsos negativos.
- Las mascaras de distintos paneles pueden solaparse porque las etiquetas reconstruyen areas ocultas; no son un mosaico estricto de regiones disjuntas.
- No predice orden de lectura, orden de apilamiento, bocadillos, texto ni personajes: cualquier aplicacion que necesite estos datos requiere etapas adicionales.
- Riesgo de sesgo: el modelo esta afinado sobre Manga109-s (obras japonesas clasicas) y se espera menor rendimiento fuera de ese dominio; existe riesgo de alucinacion de paneles en regiones sin marco o en margenes.
- Las cifras de benchmark se midieron sobre etiquetas corregidas por scripts que pueden contener errores, y la validacion se uso para seleccionar el epoch, por lo que pueden ser ligeramente optimistas.
- Las imagenes de manga y las anotaciones originales no se distribuyen con el modelo; los derechos de Manga109-s pertenecen a sus titulares y MangaSegmentation es Copyright de Minshan Xie. La licencia Apache 2.0 cubre pesos y codigo, con aviso de atribucion en NOTICE.
- No se publican datos de latencia, throughput ni requisitos de VRAM medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tori29umai/rfdetr-seg-2xl-manga109s-panel-mask
- Repositorio RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Dataset MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- Dataset mayocream/manga109-segmentation: https://huggingface.co/datasets/mayocream/manga109-segmentation
- Cita del paper MangaSegmentation (CVPR 2025): Xie et al., "Advancing Manga Analysis: Comprehensive Segmentation Annotations for the Manga109 Dataset", paginas 8869-8878
- Cita de Manga109-v2026: Baek et al., ICML Workshop 2026
- Ficheros del repositorio: `model.safetensors`, `config.json`, `infer.py`, `requirements.txt`, `LICENSE`, `NOTICE`
