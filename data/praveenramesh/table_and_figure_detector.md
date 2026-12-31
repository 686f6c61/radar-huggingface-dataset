# praveenramesh/table_and_figure_detector

## Resumen

`praveenramesh/table_and_figure_detector` es un conjunto de cuatro modelos YOLO11 ajustados (fine-tuned) para localizar tablas y figuras en imágenes de páginas de documentos. Lo publica el usuario Praveen Ramesh en Hugging Face y deriva de los checkpoints oficiales de Ultralytics YOLO11 (nano, small, medium y large). El problema que resuelve es acotado pero critico en pipelines de procesamiento documental: aislar regiones de interes (tablas e imagenes) antes de tareas posteriores de parsing o captioning.

El repositorio ofrece cuatro variantes de la misma familia (5,46 MB, 19,2 MB, 40,5 MB y 51,2 MB) con la misma API y las mismas dos clases (`table` e `image`), de modo que el integrador solo cambia el fichero de pesos. Se entrenaron 100 epocas a 640 px, con batch 16 y sin mosaic augmentation, sobre Ultralytics 8.4.75. El modelo esta pensado para detectar bounding boxes de tablas y figuras en imagenes de pagina, no para extraer texto ni estructura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa, CNN) |
| Parametros totales | No disponible (no se publican recuentos de parametros; los ficheros de pesos oscilan entre 5,46 MB y 51,2 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible (los pesos son `.pt` de PyTorch; no se documentan exportaciones a ONNX, TensorRT ni cuantizaciones INT8) |
| Idiomas soportados | No disponible (no procesa texto; las etiquetas de clase son `table` e `image`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` de PyTorch (Ultralytics), cuatro ficheros: `yolo_11n.pt`, `yolo_11s.pt`, `yolo_11m.pt`, `yolo_11l.pt` |

Variantes publicadas:

| Variante | Fichero | Tamano | Modelo base |
|---|---|---|---|
| Nano (`n`) | `yolo_11n.pt` | 5,46 MB | `yolo11n.pt` |
| Small (`s`) | `yolo_11s.pt` | 19,2 MB | `yolo11s.pt` |
| Medium (`m`) | `yolo_11m.pt` | 40,5 MB | `yolo11m.pt` |
| Large (`l`) | `yolo_11l.pt` | 51,2 MB | `yolo11l.pt` |

Clases detectadas:

| ID | Etiqueta | Cobertura de la caja |
|---|---|---|
| 0 | `table` | La tabla completa: cabeceras, filas y bordes o lineas de rejilla |
| 1 | `image` | Figuras: fotografias, diagramas, graficos e ilustraciones |

## Arquitectura y entrenamiento

Los cuatro modelos son detectores YOLO11 de Ultralytics, una arquitectura CNN de deteccion en una sola etapa. Cada variante parte del checkpoint preentrenado equivalente de YOLO11 (`yolo11n.pt`, `yolo11s.pt`, `yolo11m.pt`, `yolo11l.pt`) y se ajusta con los mismos hiperparametros: 100 epocas, resolucion de imagen 640 px, batch 16, mosaic augmentation desactivada y Ultralytics 8.4.75.

No se publica informacion sobre el dataset de ajuste (numero de imagenes, procedencia, composicion, etiquetado, balance de clases) ni sobre tecnicas de aumento adicionales, perdidas o validacion. El modelo responde al pipeline `object-detection` y se carga con la libreria `ultralytics` a partir de ficheros `.pt` descargados con `huggingface_hub`. La unica innovacion descrita por el autor es operativa: las cuatro variantes comparten clases y API, y las cajas se disenan para excluir titulos, numeros de figura y leyendas.

## Capacidades

- Deteccion de regiones de tabla (`table`, id 0) en imagenes de pagina, con cajas que cubren cabecera, filas y bordes.
- Deteccion de figuras (`image`, id 1): fotografias, diagramas, graficos e ilustraciones.
- Filtrado por clase en inferencia (`classes=[0]` o `classes=[1]`) y umbral de confianza configurable (`conf`, por defecto 0,25 en los ejemplos).
- Recorte automatico de cada region detectada a PNG, con separacion de carpetas para tablas y figuras.
- Supresion no maxima agnostica a la clase (`agnostic_nms=True`) para evitar que una misma region se etiquete a la vez como tabla y figura.
- Procesamiento de paginas de PDF mediante conversion previa a imagen con `pdf2image` y Poppler.
- Guardado de imagenes anotadas con las cajas superpuestas (`result.save(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un detector de objetos puro.

## Casos de uso

- Preprocesado para extraccion de tablas: el detector localiza y recorta cada tabla de una pagina antes de pasarla a un parser de tablas (Camelot, Tabula, modelos de table structure recognition), reduciendo el ruido de texto y figuras alrededor.
- Enriquecimiento de pipelines de RAG documental: recortar figuras y tablas por separado permite enviar cada tipo de contenido a un modelo distinto (captioning de imagenes, OCR de tablas) y almacenar los recortes como nodos independientes del indice.
- Generacion de descripciones de figuras: las regiones `image` recortadas se pueden alimentar a un modelo vision-language para producir captions o descripciones indexables.
- Digitalizacion de informes financieros: localizar automaticamente los balances y graficos de paginas escaneadas antes de extraer series numericas o generar resumenes visuales.
- Curaduria de articulos cientificos: extraer figuras de PDFs de papers (via `pdf2image`) para construir galerias, buscar duplicados o generar dataset de imagenes con sus recortes.
- Control de calidad de maquetacion: detectar paginas donde las tablas o figuras no fueron detectadas o presentan cajas solapadas, como senal para revision humana en un proceso editorial.
- Indexacion visual de archivo historico: clasificar paginas con tablas o figuras en un corpus escaneado para priorizar su procesamiento o su digitalizacion manual.
- Etiquetado asistido: usar las detecciones como preanotaciones para acelerar la creacion de un dataset propio de layout documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor; por tamano de checkpoint (5,46 MB a 51,2 MB) el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, incluso en CPU para lotes pequenos. Las cifras exactas dependen de la variante, el tamano de lote y la resolucion.
- GPU recomendadas: no hay recomendaciones especificas del autor. Por tamano de pesos, cualquiera de las variantes es viable en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100); las variantes `n` y `s` son las apropiadas para entornos con poca memoria o CPU.
- Cabe en GPU consumer: si, todas las variantes; la `n` (5,46 MB) es la mas indicada para entornos limitados.
- Opciones de despliegue: la libreria `ultralytics` con los ficheros `.pt` (documentado en la model card). No se documentan exportaciones a ONNX, TensorRT, OpenVINO, vLLM ni integracion con Ollama o llama.cpp (no aplicables: es un detector de vision, no un LLM).
- Latencia y throughput: no disponibles. No se publican mediciones de FPS ni tiempos por imagen.
- Recomendacion del autor: empezar por la variante `n` y comparar variantes sobre los propios documentos antes de elegir una mayor.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, los checkpoints base de Ultralytics YOLO11 (n/s/m/l) son los antecesores directos, pero estan entrenados para deteccion generica de objetos (COCO) y no para tablas y figuras documentales; el ajuste especifico es el valor diferencial de este repositorio. No se dispone de datos de otros detectores de layout documental en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `praveenramesh/table_and_figure_detector` | No disponible | No aplica | No publicado | AGPL-3.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| YOLO11 base (Ultralytics) | No disponible en la informacion | No aplica | No disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros detectores de layout documental | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo localiza tablas y figuras: no lee texto ni recupera filas, columnas o celdas; el parsing interno debe hacerse con otra herramienta.
- Las cajas excluyen por diseno titulos, numeros de figura y leyendas; si se necesitan, hay que extraerlas por separado.
- El rendimiento puede degradarse en maquetaciones distintas a las del entrenamiento; se recomienda validar sobre documentos propios antes de produccion.
- No se documenta el dataset de entrenamiento ni evaluaciones cuantitativas, por lo que no hay evidencia publica de precision/recall.
- La etiqueta de clase para figuras es `image`, no `figure`; hay que mapearla al integrar.
- Las cajas son ajustadas y pueden recortar bordes de tabla; el autor sugiere expandirlas unos pixeles antes de recortar.
- El umbral por defecto es `conf=0.25`; subirlo si aparecen falsos positivos, bajarlo si se pierden detecciones.
- Licencia AGPL-3.0 heredada de los checkpoints de Ultralytics: implica obligaciones de copyleft sobre el codigo que la utilice en red; revisar la pagina de licencias de Ultralytics antes de uso comercial.
- El modelo se publica bajo un perfil con 0 descargas y 0 likes en el momento de la ficha: no hay validacion de la comunidad ni reportes independientes.
- No procesa PDF de forma directa; requiere conversion previa a imagen con Poppler.
- No se documentan sesgos ni evaluaciones multilingues (no aplica al ser un detector de vision).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praveenramesh/table_and_figure_detector
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Pagina de licencias de Ultralytics: https://ultralytics.com/license
- Poppler (conversion de PDF a imagen): https://poppler.freedesktop.org/
- Paper o memoria tecnica del ajuste: no disponible
- Demos o repositorios adicionales del autor: no disponibles en la informacion proporcionada
