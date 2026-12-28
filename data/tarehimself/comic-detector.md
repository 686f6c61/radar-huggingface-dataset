# TareHimself/comic-detector

## Resumen

comic-detector es un modelo de deteccion de objetos desarrollado por TareHimself, disenado especificamente para localizar bocadillos de dialogo (speech bubbles) y texto en paginas de comics y manga. Forma parte del ecosistema de comic-localizer, una herramienta de localizacion de comics, y resuelve el problema de identificar regiones de texto e globos de dialogo en imagenes de comics para su posterior procesamiento.

El modelo esta basado en la arquitectura YOLOX-s, un detector de objetos de la familia YOLO que parte de pesos preentrenados en COCO y se ha ajustado con paginas de comics generadas sinteticamente. Detecta dos clases: `bubble` (el cuerpo del bocadillo o caja de texto, sin la cola) y `text` (letras con espacio alrededor, dentro y fuera de bocadillos). El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato `torch.export` (`.pt2`) para inferencia y pesos YOLOX-s (`.pth`) para reentrenamiento.

Su relevancia radica en que ofrece un detector ligero, de licencia Apache 2.0 y multilingue (13 idiomas declarados), pensado como componente de un pipeline de traduccion y localizacion de comics, con un rendimiento reportado de AP50 de 0,99 para bocadillos y 0,96 para texto total en paginas etiquetadas de comics reales no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-s (detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, en, es, fr, he, ja, ko, pl, ru, th, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt2` (torch.export), `model.pth` (YOLOX-s), `config.json` |

Datos adicionales relevantes: entrada de imagenes RGB `uint8` de 640 x 640, forma `[pages, 3, 640, 640]`; salida de forma `[pages, 8400, 6]` (izquierda, arriba, derecha, abajo en pixeles, mas puntuaciones de `bubble` y `text` de 0 a 1).

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOX-s, un detector de objetos de una etapa con cabeza desacoplada, que parte de pesos preentrenados en el conjunto COCO (fotos) y se ajusta posteriormente para la deteccion de bocadillos y texto en comics. El modelo se exporta con `torch.export` a un fichero `model.pt2` que solo requiere PyTorch para su ejecucion, y se proporcionan tambien los pesos `model.pth` en formato YOLOX-s para continuar el entrenamiento.

El entrenamiento se realizo exclusivamente con paginas generadas sinteticamente: bocadillos y texto aleatorios dibujados sobre imagenes con licencia CC0 o de dominio publico. No se utilizo ninguna pagina de comic real durante el entrenamiento. El texto se dibujo con fuentes incluidas en Windows y una fuente de comic, y ninguna fuente forma parte de los ficheros distribuidos. No se dispone de informacion sobre el numero de tokens, el numero de imagenes sinteticas ni sobre el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de bocadillos de dialogo y cajas de texto (`bubble`) en paginas de comics y manga.
- Deteccion de texto (`text`) tanto dentro como fuera de bocadillos.
- Deteccion por lotes: acepta cualquier numero de paginas en una sola pasada, con forma `[pages, 3, 640, 640]`.
- Salida con cajas delimitadoras y puntuaciones por clase, compatible con supresion de no maximos (NMS) mediante `torchvision.ops.batched_nms`.
- Multilingue en cuanto a los idiomas declarados (13 idiomas: arabe, aleman, ingles, espanol, frances, hebreo, japones, coreano, polaco, ruso, tailandes, vietnamita y chino), aunque el modelo no lee el texto, solo lo localiza.
- No realiza reconocimiento optico de caracteres (OCR), no segmenta la forma exacta del bocadillo y no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Localizacion de comics para traduccion: el modelo detecta bocadillos y texto en paginas de comics, lo que permite aislar las regiones que contienen dialogo para su posterior OCR y traduccion dentro de un pipeline como comic-localizer.
- Digitalizacion y archivado de comics: extraccion automatica de las regiones de texto para indexar contenido o generar metadatos de paginas escaneadas.
- Preprocesamiento para OCR especializado: al localizar las cajas de texto con AP50 de 0,96, se pueden recortar esas regiones y pasarlas a un motor de OCR, reduciendo el coste computacional frente a procesar la pagina completa.
- Deteccion de texto fuera de bocadillos: util para identificar rotulos, cartelas y texto suelto (aunque con menor precision, AP50 de 0,73), relevante en comics con narrativa fuera de globo.
- Integracion en herramientas de lectura asistida: localizar bocadillos para resaltarlos, ampliarlos o aplicarles traduccion superpuesta en visores de comics.
- Filtrado y limpieza de paginas: el modelo tambien detecta marcas de agua, numeros de pagina y algunos efectos de sonido, lo que puede aprovecharse para localizar y eliminar elementos no deseados en procesos de restauracion.
- Entrenamiento adicional: los pesos `model.pth` en formato YOLOX-s permiten reentrenar el detector con datos propios para adaptarlo a un estilo de comic concreto o a nuevas clases.

## Benchmarks y rendimiento

Resultados reportados por el autor en paginas etiquetadas de comics reales no vistas durante el entrenamiento:

| Clase | Etiquetados | Encontrados | Cajas correctas | AP50 |
|---|---|---|---|---|
| Bocadillos | 232 | 99% | 98% | 0,99 |
| Texto total | 290 | 91% | 92% | 0,96 |
| Texto fuera de bocadillos | 57 | 61% | 60% | 0,73 |

Notas del autor: "Encontrados" y "correctas" cuentan solo cajas por encima de un umbral de 0,75 a 0,85, elegido para cada comic a partir de los demas. Un umbral mas bajo encuentra mas cajas y falla mas a menudo. AP50 cuenta todas las cajas, empezando por las mas seguras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLOX-s con entrada de 640 x 640 y un repositorio de 0,1 GB, el modelo es muy ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por el tamano de la arquitectura (YOLOX-s) es adecuado para GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, asi como para GPU de datacenter (A100, H100) si se procesan lotes grandes de paginas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifica el minimo exacto.
- Opciones de despliegue: inferencia directa con PyTorch mediante `torch.export.load` sobre `model.pt2`; reentrenamiento con los pesos YOLOX-s (`model.pth`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor indica que el modelo parte de YOLOX-s (Megvii), pero no se ofrecen metricas de otros detectores de texto en comics para comparar.

## Limitaciones y advertencias

- El texto fuera de bocadillos es mucho mas dificil de detectar que los bocadillos (AP50 de 0,73 frente a 0,99).
- El modelo tambien detecta marcas de agua, numeros de pagina y algunos efectos de sonido, lo que puede generar falsos positivos si no se filtra.
- Las tiras largas deben cortarse en piezas antes de la inferencia: al reducirse a 640 pixeles, los bocadillos quedan demasiado pequenos.
- Devuelve cajas delimitadoras, no la forma exacta del bocadillo, y no lee el texto (no hace OCR).
- Entrenado solo con paginas sinteticas; no se uso ninguna pagina de comic real, por lo que el dominio de entrenamiento puede diferir del de comics reales.
- El umbral de confianza afecta al equilibrio entre detecciones encontradas y errores; el autor recomienda umbrales entre 0,75 y 0,85.
- Licencia Apache 2.0: permite uso comercial, con atribucion a YOLOX (Megvii Inc.) y al autor.
- No se dispone de informacion sobre sesgos especificos, riesgo de alucinacion (no aplica a un detector) ni sobre el numero de imagenes de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/TareHimself/comic-detector
- Repositorio comic-localizer: https://github.com/TareHimself/comic-localizer
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
