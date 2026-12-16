# quinha10/pi4-pill-counting-captured5

## Resumen

`quinha10/pi4-pill-counting-captured5` es un paquete de despliegue ONNX en FP32 orientado a Raspberry Pi 4 que implementa un sistema de vision por computador para contar, reconocer y detectar defectos en pastillas. Lo desarrolla el usuario de Hugging Face `quinha10` y combina tres etapas encadenadas: deteccion de objetos (YOLO11n con refinamiento por ROI por defecto, o YOLOv7), reconocimiento de clase entre cinco tipos de pastillas (DINOv2-S por defecto, con alternativas MobileCLIP2-S0 y DINOv2-B) y clasificacion de defectos (EfficientNet-B2 por defecto, o EfficientNetV2-S).

El objetivo es ejecutarse en Raspberry Pi OS de 64 bits con Python 3.11 o superior usando unicamente ONNX Runtime en CPU, sin CUDA ni PyTorch. El repositorio ocupa 2,7 GB e incluye siete modelos ONNX FP32 que suman unos 725 MiB, aunque en cada ejecucion solo se cargan el detector, un modelo de reconocimiento y un modelo de defectos, de forma secuencial.

Es relevante como ejemplo de pipeline de vision embebida de bajo coste, pero su estado de validacion es preliminar: el autor indica explicitamente que no se han medido velocidad, RAM pico ni precision sobre la camara de una Raspberry Pi 4 real, y que el reconocimiento se limita a las cinco clases de pastillas aprendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision: detector YOLO11n (con ROI) o YOLOv7; reconocedor DINOv2-S, MobileCLIP2-S0 o DINOv2-B; clasificador de defectos EfficientNet-B2 o EfficientNetV2-S |
| Parametros totales | no disponible (el autor solo publica tamanos de fichero ONNX: 725 MiB en total, 10 MiB YOLO11n, 85 MiB DINOv2-S, 29 MiB EfficientNet-B2, entre otros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX); el autor no documenta variantes INT8 ni FP16 |
| Idiomas soportados | vi (vietnamita, segun la metadata del repositorio) |
| Licencia | no disponible |
| Formato de pesos | ONNX (FP32); el repositorio se distribuye como directorio `pill-ai-pi4/` sin comprimir |

## Arquitectura y entrenamiento

El sistema es un pipeline modular de tres etapas con modelos independientes en ONNX. La primera etapa detecta objetos con YOLO11n y un mecanismo heuristico de refinamiento por ROI que puede invocar el detector hasta tres veces adicionales por imagen; como alternativa se ofrece YOLOv7. La segunda etapa recorta cada objeto detectado y lo clasifica entre cinco clases de pastillas usando DINOv2-S por defecto, con MobileCLIP2-S0 o DINOv2-B como alternativas. La tercera etapa evalua cada recorte con EfficientNet-B2 (por defecto) o EfficientNetV2-S para etiquetar el objeto como sano o defectuoso.

El autor no publica detalles sobre el dataset de entrenamiento, el numero de imagenes, el proceso de anotacion ni si hubo ajuste fino o tecnicas de regularizacion. Si menciona que el reconocimiento se entreno con cinco tipos de pastillas fotografiadas por el propio autor y que existen 14 imagenes multipildora usadas solo para desarrollo. El runtime carga y libera cada sesion ONNX de forma secuencial, reutiliza la misma sesion para todos los recortes de una etapa y procesa cada recorte con batch 1. Incluye un fichero `parity-report.json` que documenta la verificacion de las salidas ONNX frente a PyTorch.

## Capacidades

- Deteccion de objetos en imagenes fijas mediante YOLO11n con refinamiento por ROI o YOLOv7.
- Conteo de pastillas y fragmentos sueltos, con opcion `--count-only` para omitir reconocimiento y control de defectos.
- Reconocimiento de clase entre cinco tipos de pastillas previamente aprendidos.
- Clasificacion binaria de estado sano o defectuoso por objeto.
- Supresion opcional de polvo o particulas mediante el parametro `suppress_dust`.
- Salida en JSON con total, conteo por clase predicha y estado de cada objeto, mas imagen anotada opcional.
- Ejecucion en CPU sobre Raspberry Pi OS 64-bit con ONNX Runtime, sin GPU ni CUDA.
- Interfaz programatica mediante `predict(image, bundle_path)` con imagenes PIL RGB.
- No incluye control de actuadores, motores, servos ni compuertas de dispensacion.

## Casos de uso

- Conteo de pastillas en lineas de envasado manual: el pipeline procesa una imagen capturada por una camara fija y devuelve el total de objetos y el desglose por clase, lo que permite verificar el contenido de un bliser antes de sellarlo.
- Control de calidad en farmacia hospitalaria: la etapa de defectos con EfficientNet-B2 marca cada pastilla como sana o defectuosa, de modo que el operario puede revisar solo los objetos senalados en la imagen anotada.
- Prototipado de dispensadores automaticos: el JSON de salida con conteo por clase sirve como senal de verificacion para un sistema de dispensacion que el propio cliente implementa por separado, ya que el paquete no controla actuadores.
- Auditoria de inventario en pequenos almacenes: con una Raspberry Pi 4 y una camara USB se pueden fotografiar bandejas de medicamentos y obtener un recuento reproducible sin infraestructura de servidor.
- Educacion e investigacion en vision embebida: el repositorio sirve como referencia completa de un pipeline ONNX multi-etapa con verificacion de paridad frente a PyTorch y manifiesto SHA-256 de ficheros.
- Integracion en estaciones de inspeccion con iluminacion controlada: la opcion de detector YOLOv7 y de reconocedor DINOv2-B permite ajustar el compromiso entre precision y coste computacional segun la Raspberry Pi disponible.
- Verificacion de recetas o kits de medicacion: el desglose por clase permite comprobar que un conjunto fotografiado contiene las cinco categorias esperadas y detectar mezclas no previstas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han medido velocidad, RAM pico ni precision sobre la camara de una Raspberry Pi 4, y que las mediciones realizadas en PC CPU no deben extrapolarse a la Pi.

## Requisitos de hardware

- VRAM: no aplica, el paquete esta disenado para inferencia en CPU con ONNX Runtime.
- RAM: no confirmada para cada version de Raspberry Pi 4; el autor advierte que el consumo en ejecucion supera el tamano de los ficheros y que no ha verificado que quepa en todas las configuraciones de RAM de la Pi 4.
- Almacenamiento: el repositorio completo ocupa 2,7 GB; los siete modelos ONNX FP32 suman aproximadamente 725 MiB.
- GPU recomendadas: no aplica para el despliegue objetivo; el autor no documenta aceleracion por GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime en CPU sobre Raspberry Pi OS 64-bit con Python 3.11 o superior; descarga mediante `huggingface_hub` (`hf download`); ejecucion con `infer.py` o mediante la funcion `predict`.
- Latencia y throughput: no disponibles; el autor senala que el refinamiento por ROI puede invocar el detector hasta tres veces adicionales por imagen y que cada llamada a `infer.py` anade el coste de carga de modelos, reportado por separado en el JSON.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El reconocimiento solo cubre las cinco clases de pastillas aprendidas; no identifica medicamentos desconocidos.
- El estado de validacion es preliminar: solo se ha comprobado la paridad ONNX frente a PyTorch en PC CPU, no en la Raspberry Pi 4 objetivo.
- No hay mediciones de velocidad, RAM pico ni precision sobre la camara de la Pi, y el autor advierte contra extrapolar tiempos desde el PC.
- El mecanismo de refinamiento por ROI es una heuristica de desarrollo y puede multiplicar hasta por cuatro las llamadas al detector por imagen.
- El conjunto de desarrollo de imagenes multipildora es de solo 14 imagenes, insuficiente para una validacion independiente.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin garantia legal hasta confirmarla con el autor.
- El paquete no controla motores, servos ni compuertas de dispensacion; cualquier automatizacion fisica debe implementarse aparte.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- La metadata declara vietnamita como idioma, aunque el modelo es de vision y no procesa texto; la documentacion del autor esta en vietnamita.
- El pipeline asume imagenes capturadas por el usuario; no abre la camara por si mismo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quinha10/pi4-pill-counting-captured5
