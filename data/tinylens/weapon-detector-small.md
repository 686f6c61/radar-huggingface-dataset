# tinylens/weapon-detector-small

## Resumen

tinylens/weapon-detector-small es un detector de objetos especializado en armas, desarrollado por tinylens. Identifica pistolas, rifles, escopetas y cuchillos (incluidos cuchillos de cocina y dagas) en fotografías. Se trata de un fine-tuning del modelo D-FINE nano de COCO (ustc-community/dfine-nano-coco), con 3,7 millones de parámetros, lo que lo convierte en un modelo extremadamente ligero apto para despliegue en CPU y entornos con recursos limitados.

El modelo parte de la arquitectura D-FINE, un detector transformer con decodificación de cajas basada en distribución, y se ha ajustado sobre el split de entrenamiento de Open Images V7, utilizando únicamente anotaciones de cajas verificadas por humanos para las clases de arma. Se distribuye en formato ONNX (fp32 de 18 MB e int8 de 7 MB) y safetensors compatible con la clase `DFineForObjectDetection` de transformers, sin necesidad de código remoto.

Su relevancia radica en la combinación de tamaño mínimo (3,7 M de parámetros), licencia Apache-2.0 y un rendimiento que supera a alternativas comparables en las métricas publicadas por el autor, con una latencia de 22-23 ms por imagen en CPU. Es un componente útil para pipelines de moderación de contenido o triaje automatizado, siempre entendiendo que detecta la presencia de objetos con apariencia de arma y no evalúa intención, amenaza ni legalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con decodificacion de cajas) |
| Parametros totales | 3.748.761 (3,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 (ONNX, 18 MB) e int8 (ONNX, 7 MB, pesos por canal simetricos) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo se basa en D-FINE nano, un detector de objetos de tipo transformer que refina las cajas predichas mediante decodificación basada en distribución. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 640x640 sin mantener la relación de aspecto. La salida consta de `scores` con forma (1, 300, 2), probabilidades sigmoideas para las clases gun y knife, y `boxes` con forma (1, 300, 4) en formato centro x, centro y, ancho y alto relativos a la imagen.

El ajuste fino se realizó durante 4.000 pasos con lotes de 16, optimizador AdamW con lr 0,0002 y 400 pasos de warmup, sobre una RTX 5070 Ti. Se aplicaron recortes aleatorios (70-100 % por lado) en la mitad de las imágenes y volteos horizontales, conservando el checkpoint con mejor AP de validación. El conjunto de entrenamiento consta de 4.152 imágenes del split de train de Open Images V7 con presencia o ausencia de armas verificada por humanos, que contienen 3.118 cajas de pistola y 1.363 cajas de cuchillo. La cuantización int8 almacena los pesos de convolución y multiplicación matricial como int8 simétrico por canal de salida, con cálculo en fp32.

## Capacidades

- Detección de pistolas, rifles y escopetas, agrupados bajo la clase gun.
- Detección de cuchillos, cuchillos de cocina y dagas, agrupados bajo la clase knife.
- Salida de hasta 300 detecciones por imagen con puntuación de confianza y caja delimitadora.
- Ejecución en CPU con latencia de 22-23 ms por imagen en ONNX Runtime.
- Compatibilidad con transformers mediante `DFineForObjectDetection` y `AutoImageProcessor`, sin código remoto.
- Compatibilidad con ONNX Runtime para despliegue ligero.
- Capacidad de servir como etapa de triaje en pipelines de moderación de contenido.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la detección de objetos.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede actuar como primer filtro sobre imágenes subidas por usuarios para marcar aquellas que contienen objetos con apariencia de arma, derivando los positivos a revisión humana. Su latencia de 22 ms en CPU permite procesar grandes volúmenes sin GPU.
- Triaje en sistemas de videovigilancia: integrado en un pipeline que muestrea fotogramas, el detector puede generar alertas preliminares sobre presencia de armas en escenas cotidianas, con la revisión humana como paso obligatorio antes de cualquier actuación.
- Análisis forense y revisión de evidencias: permite indexar grandes colecciones de imágenes por presencia de armas, facilitando la búsqueda y clasificación previa al análisis manual.
- Filtrado en marketplaces y clasificados: detección automática de anuncios que incluyan imágenes de armas para aplicar las políticas de la plataforma o derivar a revisión.
- Despliegue en dispositivos de borde: con 7 MB en int8 y ejecución en CPU, puede embeberse en sistemas con recursos limitados, como cámaras inteligentes o dispositivos sin GPU, para precribado local.
- Investigación en seguridad y visión por computador: sirve como baseline ligero y reproducible (licencia Apache-2.0) para experimentos de detección especializada y comparación de técnicas de fine-tuning sobre D-FINE.
- Etiquetado asistido de datasets: el modelo puede preanotar imágenes con cajas de armas para acelerar la creación de conjuntos de datos supervisados, con verificación humana posterior.

## Benchmarks y rendimiento

Datos publicados por el autor sobre imágenes de test de Open Images V7 (382 imágenes y 483 cajas para gun; 267 imágenes y 354 cajas para knife), con AP estilo COCO (IoU 0,50:0,95) y AP50:

| Modelo | Parametros | Licencia | Gun AP (AP50) | Knife AP (AP50) | ms/imagen en CPU |
|---|---|---|---|---|---|
| weapon-detector-small, fp32 ONNX | 3,7 M | Apache-2.0 | 55,77 (70,05) | 63,52 (69,36) | 23 |
| weapon-detector-small, int8 ONNX | 3,7 M | Apache-2.0 | 55,62 (70,00) | 62,55 (68,40) | 22 |
| weapon-detector-base, fp32 ONNX | 10,2 M | Apache-2.0 | 62,09 (75,42) | 64,30 (70,07) | 55 |
| weapon-detector-base, int8 ONNX | 10,2 M | Apache-2.0 | 61,99 (75,22) | 63,92 (69,69) | 55 |
| akhil0238 YOLOv8n | 3,0 M | MIT | 31,56 (53,35) | 8,27 (18,97) | 12 |
| lag25 LibreYOLO9P2-s | 7,8 M | no declarada | 0,01 (0,02) | 0,00 (0,00) | 108 |
| D-FINE small (COCO, cuchillo) | 10,3 M | Apache-2.0 | no aplica | 41,21 (46,04) | 70 |
| D-FINE nano (COCO, cuchillo) | 3,8 M | Apache-2.0 | no aplica | 39,93 (46,31) | 32 |

El autor advierte que el conjunto de test es pequeño (unos cientos de imágenes por clase), por lo que diferencias de uno o dos puntos son ruido, y que este modelo se entrenó sobre Open Images, por lo que tiene ventaja en ese dominio frente a los modelos comparados, entrenados sobre otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; ejecutable en CPU. En GPU, el modelo ocupa menos de 1 GB en fp32 y menos de 500 MB en int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de gama alta. Una RTX 4090 o A100 no aportan ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado para producción ligera), transformers con `DFineForObjectDetection`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia: 22-23 ms por imagen en CPU según el autor (ONNX Runtime para este modelo, PyTorch para los comparados). El throughput en GPU no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Gun AP | Knife AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/weapon-detector-small | 3,7 M | 640x640 | 55,77 | 63,52 | Apache-2.0 | Hugging Face (ONNX y safetensors) |
| tinylens/weapon-detector-base | 10,2 M | 640x640 | 62,09 | 64,30 | Apache-2.0 | Hugging Face |
| akhil0238 YOLOv8n | 3,0 M | 640x640 | 31,56 | 8,27 | MIT | Hugging Face |
| D-FINE nano (COCO) | 3,8 M | 640x640 | no aplica | 39,93 | Apache-2.0 | Hugging Face |

Frente a YOLOv8n de akhil0238, este modelo obtiene un AP notablemente superior en ambas clases, aunque YOLOv8n es más rápido en CPU (12 ms frente a 22 ms). Frente a D-FINE nano de COCO, que solo detecta cuchillos entre las clases comparadas, el fine-tuning supone una mejora sustancial en AP de cuchillo (63,52 frente a 39,93) y añade la clase gun.

## Limitaciones y advertencias

- El modelo detecta objetos con apariencia de arma; no evalúa intención, amenaza ni legalidad. Cualquier uso para decisiones automatizadas debe acompañarse de revisión humana.
- Riesgo de falsos positivos y negativos: objetos similares a armas (juguetes, herramientas, utensilios) pueden generar detecciones, y armas parcialmente ocultas o en ángulos poco habituales pueden pasar desapercibidas.
- El conjunto de test es pequeño (cientos de imágenes por clase), por lo que la variabilidad de las métricas es alta.
- El modelo se entrenó sobre Open Images, con ventaja en ese dominio; en imágenes de otros dominios (vigilancia nocturna, cámaras de seguridad, imágenes sintéticas) el rendimiento puede degradarse.
- La entrada se redimensiona a 640x640 sin mantener la relación de aspecto, lo que puede distorsionar objetos muy alargados o en imágenes con formato extremo.
- La cuantización int8 reduce ligeramente el AP (alrededor de 0,1-1 punto) frente a fp32.
- No se han documentado sesgos específicos, pero al entrenarse sobre Open Images puede heredar sesgos de representación de ese conjunto (composición demográfica, geográfica y de estilos fotográficos).
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- No debe utilizarse como único criterio en sistemas de seguridad o vigilancia sin supervisión humana y sin cumplir la normativa aplicable de protección de datos y videovigilancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/weapon-detector-small
- Modelo hermano (base): https://huggingface.co/tinylens/weapon-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/weapon-detector
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Comparado akhil0238 YOLOv8n: https://huggingface.co/akhil0238/Weapon_Detection
- Comparado lag25 LibreYOLO9P2-s: https://huggingface.co/lag25/libreyolo9p2-s-thieves-gun-knife-mask
