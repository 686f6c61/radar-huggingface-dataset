# yuravolokitin/vv-field-coco80

## Resumen

VV Field v0.4.0 es un detector de objetos de alta resolucion desarrollado por yuravolokitin (proyecto volokitin-vision). Detecta las 80 clases de COCO en fotografias, con soporte declarado para imagenes de 4K y 8K mediante deteccion por mosaicos (tiled detection), y ofrece exportaciones listas para produccion en ONNX, TensorFlow Lite (LiteRT), Apple Core ML, PyTorch y SafeTensors.

El modelo tiene 5,90 millones de parametros y alcanza 40,77 box AP en COCO val2017 con una entrada de 640 x 640, lo que supone una mejora de 5,36 AP respecto a la version anterior (v0.2.0, 9,84M de parametros) con un 40% menos de parametros. Su interes practico radica en el equilibrio entre precision, tamano minimo (el paquete de la aplicacion y pesos ocupa 23,0 MiB y el kit W8 de despliegue 16,46 MB) y una bateria amplia de formatos de exportacion, lo que facilita ejecutarlo en CPU, GPU o dispositivos moviles.

Es un modelo de vision por computador, no un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto conversacional. La informacion disponible no indica idiomas soportados ni datos de entrenamiento multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos con backbone HGNetv2-B1 y fusion de cuatro mapas de caracteristicas (strides 4, 8, 16 y 32) |
| Parametros totales | 5.903.772 (de los cuales 2.197.004 pertenecen al extractor HGNetv2-B1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 640 x 640 y soporte declarado de imagenes 4K y 8K por mosaicos) |
| Tipos de cuantizacion | Pesos de 8 bits (perfiles W8 en ONNX, LiteRT y Core ML); FP16 en Core ML; 6 perfiles de pesos SafeTensors |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), SafeTensors, ONNX, TensorFlow Lite (LiteRT), Apple Core ML (.mlpackage) |
| Clases detectadas | 80 clases COCO |
| Pipeline | object-detection |
| Tamano del repositorio | 0,9 GB |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-18 |

## Arquitectura y entrenamiento

VV Field combina cuatro mapas de caracteristicas con strides de 4, 8, 16 y 32 pixeles. Una ruta separada extrae contraste RGB local y lo inyecta en el mapa mas fino. Los mapas intercambian informacion en ambas direcciones (fusion bidireccional). Cada cabeza de deteccion predice puntuaciones de clase y una distribucion de distancias para cada borde de la caja, en lugar de regresar directamente las coordenadas.

El entrenamiento partio de un clasificador ImageNet (hgnetv2_b1.ssld_stage2_ft_in1k de timm) y utilizo las 115.753 imagenes de COCO train2017 durante 100 epocas en cuatro RTX 3090 (361.800 actualizaciones, batch global de 32). La version publicada contiene la media movil exponencial de los pesos al final del entrenamiento. Entre v0.2.0 y v0.4.0 cambiaron la arquitectura, el entrenamiento y el preprocesado; v0.4.0 usa una entrada de 640 x 640, mientras que v0.2.0 anadia un borde de 64 pixeles en cada lado de su ventana de 640 pixeles. No se dispone de informacion sobre tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en las 80 clases de COCO (personas, vehiculos, animales, objetos cotidianos) en fotografias.
- Deteccion en imagenes de alta resolucion (4K y 8K) mediante deteccion por mosaicos, con las limitaciones documentadas por el autor para fotografia aerea.
- Exportacion de cajas en coordenadas de la imagen original.
- Ajuste fino (fine-tuning) sobre clases propias mediante las herramientas incluidas en el paquete de publicacion.
- Ejecucion offline en CPU, CUDA o MPS (Apple Silicon).
- Salidas estructuradas: `predictions.json`, `summary.json` e imagen con superposicion (`overlay.jpg`).
- Evaluador COCO incluido en el paquete de publicacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Analisis de fotografias en el navegador: el autor ofrece una demo web sin registro en la que las imagenes permanecen en el dispositivo; el modelo permite detectar personas y objetos localmente con un peso de 23,0 MiB.
- Procesado por lotes de archivos fotograficos en servidor: el CLI del ZIP (`predict photo.jpg --output result`) genera JSON de detecciones y superposicion, adecuado para catalogacion automatica de imagenes.
- Aplicaciones moviles y de escritorio: las exportaciones LiteRT y Core ML con pesos de 8 bits (kit W8 de 16,46 MB) permiten inferencia en Android, iOS y macOS sin conexion.
- Pipelines de vision en produccion con ONNX: los 11 grafos ONNX exportados facilitan la integracion en servicios de inferencia existentes y el despliegue en CPU o GPU segun el perfil elegido.
- Deteccion de personas y vehiculos en imagenes de alta resolucion: el soporte de 4K y 8K por mosaicos es util en vigilancia, analisis de trafico o revision de material fotografico, siempre respetando las advertencias del autor sobre fotografia aerea.
- Ajuste fino para dominios especificos: el paquete incluye herramientas de fine-tuning y evaluador COCO, de modo que un equipo puede reentrenar el detector sobre clases propias partiendo de los pesos publicados.
- Prototipado rapido en investigacion: con 5,90M de parametros y entrenamiento reproducible en cuatro RTX 3090, sirve como linea base ligera para experimentos de deteccion.

## Benchmarks y rendimiento

Resultados en COCO val2017 (una vista por imagen, 5.000 imagenes, RTX 3090; box AP promedio sobre IoU 0,50-0,95 y todas las categorias):

| Modelo | Parametros | Box AP | AP50 | AP75 | Small | Medium | Large |
|:--|--:|--:|--:|--:|--:|--:|--:|
| VV Field v0.4.0 | 5,90M | 40,77 | 58,94 | 43,16 | 20,80 | 44,37 | 57,15 |
| VV Field v0.2.0 | 9,84M | 35,42 | 54,05 | 38,43 | 19,31 | 39,49 | 46,23 |

La mejora de v0.4.0 sobre v0.2.0 es de 5,36 AP con un 40% menos de parametros; el AP mejoro en 76 de las 80 clases y el AP de la clase persona paso de 51,40 a 54,90. Un bootstrap emparejado sobre imagenes (1.000 remuestreos) dio un intervalo de confianza del 95% de +4,87 a +6,01 AP, que mide solo la incertidumbre de muestreo de imagenes.

Resultados con modelos exportados (COCO val2017):

| Exportacion | Tamano | Box AP | AP50 | AP75 | Small | Medium | Large |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Core ML FP16 | 12,05 MB | 40,753 | 58,925 | 43,043 | (dato no disponible en la informacion proporcionada) | | |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros detectores externos (por ejemplo, familias YOLO o DETR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,90M de parametros el peso en FP32 ronda los 24 MB y en 8 bits unos 6 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: el autor evaluo en RTX 3090; el CLI admite `--device cpu`, `--device cuda` y `--device mps`.
- Cabe en cualquier GPU consumer actual y en CPU; el kit W8 (16,46 MB) esta pensado para dispositivos con recursos limitados, incluidos moviles via LiteRT y Core ML.
- Opciones de despliegue: PyTorch (script ZIP con CLI `predict` y `verify`), ONNX (11 grafos), TensorFlow Lite/LiteRT (11 grafos), Apple Core ML (8 paquetes), SafeTensors (6 perfiles de pesos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: 100 epocas sobre COCO train2017 en cuatro RTX 3090 con batch global de 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Box AP (COCO val2017) | Licencia | Disponibilidad |
|:--|--:|:--|--:|:--|:--|
| VV Field v0.4.0 | 5,90M | 640 x 640; soporte 4K/8K por mosaicos | 40,77 | Apache 2.0 | Hugging Face, ONNX, LiteRT, Core ML, PyTorch, SafeTensors |
| VV Field v0.2.0 | 9,84M | 640 x 640 con borde de 64 px | 35,42 | Apache 2.0 | Hugging Face (version anterior) |
| Otros detectores COCO (YOLO, DETR y similares) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion proporcionada es entre versiones del propio modelo. No hay datos de rendimiento de detectores externos en el material disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que se trata de una vista previa de investigacion y remite a la seccion sobre limites de la deteccion por mosaicos antes de usarlo en fotografia aerea.
- El AP en objetos pequenos es bajo (20,80), muy por debajo del AP medio (44,37) y del AP en objetos grandes (57,15).
- La deteccion en 4K y 8K depende de mosaicos; la informacion disponible no detalla el impacto en precision de ese modo.
- El CLI del repositorio en esta version solo soporta VV Field hasta v0.2.0; para v0.4.0 hay que usar el ZIP de publicacion.
- El texto de la model card aparece truncado en la informacion proporcionada (la tabla de exportaciones Core ML FP16 esta incompleta), por lo que faltan datos de algunas exportaciones.
- No hay informacion sobre sesgos por clase, riesgo de alucinacion (no aplica en el sentido de modelos de lenguaje, pero si falsos positivos y falsos negativos en deteccion) ni sobre el comportamiento con imagenes fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo esta entrenado exclusivamente con clases COCO; cualquier clase fuera de esas 80 no sera detectada salvo reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuravolokitin/vv-field-coco80
- Demo en navegador: https://yuravolokitin-vv-field.static.hf.space/
- Repositorio GitHub: https://github.com/yvolokitin/volokitin-vision
- Notas de version v0.4.0: https://github.com/yvolokitin/volokitin-vision/releases/tag/vv-field-coco80-v0.4.0
- Paquete de aplicacion y pesos (23,0 MiB): https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0.zip
- Solo pesos: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0.pt
- Codigo fuente Python: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-source.zip
- Kit W8: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-W8.zip
- Todas las exportaciones (36 perfiles): https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-exports.zip
- Herramientas Python: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-tools.zip
- Checksums: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/SHA256SUMS
- Checksums de exportaciones: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/SHA256SUMS-exports
- Metricas completas: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-metrics.json
- AP por clase: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-classes.csv
- Comparativa emparejada: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-comparison.csv
- Exportacion Core ML FP16: https://huggingface.co/yuravolokitin/vv-field-coco80/resolve/main/VV-Field-v0.4.0-fp16.mlpackage.zip
- Modelos individuales exportados: https://huggingface.co/yuravolokitin/vv-field-coco80/tree/main/exports/v0.4.0
- Clasificador base HGNetv2-B1 (timm): https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k/tree/ec7014d7f1d0dd1ea2bf3012bc51dc95c5919fd2
