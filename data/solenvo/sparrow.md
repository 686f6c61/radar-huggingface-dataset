# Solenvo/sparrow

## Resumen

Sparrow es un modelo de vision por computador desarrollado por Solenvo que combina deteccion de objetos e instancia de segmentacion en una unica pasada. Detecta 80 categorias del dataset COCO y predice una mascara binaria independiente para cada instancia, con un tamano muy reducido de 2,72 millones de parametros. Su propuesta es ofrecer segmentacion precisa en tiempo real sobre dispositivos de borde, moviles y navegador, donde los modelos de segmentacion habituales resultan demasiado pesados.

El modelo se distribuye con licencia Apache 2.0 junto a su SDK de Python (`sparrow-vision`), y ofrece exportaciones a ONNX, TensorRT y OpenVINO, ademas de ejemplos para Android, iOS y JavaScript. La familia incluye tres checkpoints: Sparrow (2,72 M de parametros, 34,86 mask AP), Sparrow-L (13,67 M, 39,82 mask AP) y Sparrow-Scratch (2,79 M, 32,73 mask AP, entrenado sin profesor).

Su relevancia actual radica en que iguala o supera a detectores-segmentadores compactos como YOLO26n-seg en los umbrales de IoU mas estrictos (0,65-0,95) manteniendo un coste computacional muy bajo, lo que lo hace adecuado para pipelines de inspeccion, analisis de video y aplicaciones de vision en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector-segmentador de instancias (arquitectura interna no detallada en la model card) |
| Parametros totales | 2,72 M (checkpoint Sparrow); 13,67 M (Sparrow-L); 2,79 M (Sparrow-Scratch) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | FP32, FP16 (exportaciones ONNX, TensorRT y OpenVINO; cuantizacion INT8 no detallada) |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (seis exportaciones disponibles) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del backbone ni del cabezal de prediccion; solo indica que es un modelo de deteccion de objetos e instancia de segmentacion que produce cajas y mascaras por instancia en una sola pasada. El checkpoint principal se selecciono entre 24 candidatos evaluados sobre COCO val2017, y su calibrador de cajas se ajusto sobre COCO train2017. Existe una variante Sparrow-Scratch entrenada sin profesor, lo que sugiere que el checkpoint principal empleo destilacion o aprendizaje guiado por un modelo mayor, aunque el proceso no se describe.

El entrenamiento se realizo sobre el dataset COCO (80 categorias). La evaluacion oficial se hace sobre las 5.000 imagenes de COCO val2017 con una vista de 640 x 640. La version Sparrow 1.1 anade calibracion de confianza y persistencia de tracks ante huecos breves en las detecciones.

## Capacidades

- Deteccion de objetos en 80 categorias COCO con cajas delimitadoras y puntuaciones de confianza.
- Segmentacion de instancias: una mascara binaria independiente por objeto detectado.
- Generacion de recortes con fondo transparente (cutouts) agrupados por clase.
- Seguimiento de objetos en video con persistencia de tracks ante detecciones intermitentes (Sparrow 1.1).
- Ejecucion en tiempo real en CPU, GPU, moviles Android/iOS y navegador (JavaScript).
- Exportacion a ONNX (incluida una variante de doble vista con flip), TensorRT y OpenVINO.
- API de Python con inferencia directa desde URL o imagen local y parametros de tamano de entrada y umbral de confianza.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Inspeccion visual en linea de produccion: el modelo detecta y segmenta defectos o piezas en imagenes de camara industrial a 640 x 640; su tamano de 2,72 M de parametros permite desplegarlo en GPU de borde o incluso CPU junto a la linea.
- Analisis de video en tiempo real en moviles: el ejemplo Android procesa 9.003 fotogramas en cinco minutos (30 fps) en un OnePlus 15 con el detector de 416 x 416, lo que habilita aplicaciones de camara en vivo con segmentacion por instancia.
- Recorte automatico de objetos para catalogos o comercio electronico: la funcion `crops(mask_cutout=True)` genera PNG transparentes por objeto agrupados por clase, util para fondos de producto o etiquetado masivo.
- Seguimiento de objetos en grabaciones de vigilancia o trafico: el tracking con persistencia de tracks de Sparrow 1.1 mantiene la identidad de cada objeto pese a oclusiones breves, reduciendo saltos de ID.
- Procesamiento en el navegador sin servidor: la exportacion ONNX y el ejemplo JavaScript permiten crear recortes transparentes en el dispositivo del usuario, evitando enviar imagenes a un backend.
- Etiquetado asistido y preanotacion de datasets: las cajas y mascaras de alta precision en IoU estricto (mejor que YOLO26n-seg a partir de 0,65) sirven como pseudoetiquetas para entrenar modelos mayores o para revision humana.
- Control de calidad en agricultura o ganaderia: la deteccion de las 80 clases COCO cubre personas, animales y vehiculos, suficiente para conteo y monitorizacion en escenarios de campo con hardware de bajo consumo.

## Benchmarks y rendimiento

Resultados sobre COCO val2017 (5.000 imagenes, vista unica de 640 x 640, AP para IoU 0,50-0,95):

| Modelo | Parametros | Tamano (MiB) | Mask AP | Box AP |
|---|---:|---:|---:|---:|
| Sparrow | 2,72 M | 12,1 | 34,86 | 40,37 |
| Sparrow-L | 13,67 M | 56,4 | 39,82 | 45,92 |
| Sparrow-Scratch | 2,79 M | 12,1 | 32,73 | 38,32 |
| YOLO26n-seg (con NMS, CPU FP32) | No disponible | No disponible | 34,32 | 40,36 |

Notas de evaluacion:

- Sparrow usa el scorer v5 de PyTorch; los otros checkpoints usan v4.
- Frente a YOLO26n-seg, YOLO gana en IoU 0,50-0,60 y Sparrow gana desde 0,65 en adelante, con una diferencia maxima de 1,68 puntos en IoU 0,85.
- Exportacion ONNX por defecto: 34,40 mask AP y 39,98 box AP. Exportacion de doble vista con flip: 35,65 mask AP y 41,04 box AP.
- En RTX 4090, con FP16 y CUDA graphs, Sparrow tarda 0,550-0,645 ms por imagen con batch size 1 (la medicion comienza con la entrada ya en GPU).
- Rendimiento movil: 9.003 fotogramas procesados en cinco minutos a 30 fps con el detector de 416 x 416 en GPU de un OnePlus 15 (medicion de deteccion de cajas).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16/FP32 para el checkpoint Sparrow (12,1 MiB de pesos); Sparrow-L requiere aproximadamente 56 MiB de pesos, tambien por debajo de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y GPUs integradas. En RTX 4090 alcanza 0,550-0,645 ms por imagen en FP16.
- GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en CPU; el ejemplo de inicio rapido funciona en CPU con PyTorch.
- Moviles: probado en Android (OnePlus 15) a 30 fps con entrada de 416 x 416; hay proyectos para iPhone y navegador.
- Opciones de despliegue: SDK `sparrow-vision` (PyTorch), ONNX Runtime, TensorRT, OpenVINO y JavaScript en navegador. No se mencionan vLLM, llama.cpp ni Ollama por tratarse de un modelo de vision.
- Latencia y throughput: 0,550-0,645 ms por imagen en RTX 4090 (FP16, CUDA graphs, batch 1); 30 fps en movil con GPU; el resto de configuraciones no dispone de datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mask AP (COCO) | Box AP (COCO) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Sparrow | 2,72 M | No aplica | 34,86 | 40,37 | Apache 2.0 | Hugging Face, PyPI, ONNX, movil |
| Sparrow-L | 13,67 M | No aplica | 39,82 | 45,92 | Apache 2.0 | Hugging Face |
| Sparrow-Scratch | 2,79 M | No aplica | 32,73 | 38,32 | Apache 2.0 | Hugging Face |
| YOLO26n-seg (con NMS) | No disponible | No aplica | 34,32 | 40,36 | No disponible en la informacion | No disponible en la informacion |

La comparativa directa publicada es con YOLO26n-seg en CPU FP32: Sparrow obtiene 0,54 puntos mas de mask AP y 0,01 puntos mas de box AP, con ventaja en umbrales de IoU estrictos. No se han publicado comparativas con otros modelos de segmentacion en la informacion disponible.

## Limitaciones y advertencias

- Solo detecta las 80 categorias de COCO; objetos fuera de ese vocabulario no se reconocen.
- En objetos solapados, la mascara del modelo compacto puede incluir parte del objeto ocluyente (el ejemplo de la planta y la taza muestra que Sparrow incluye buena parte de la taza en la mascara de la planta); Sparrow-L traza mejor el borde visible.
- Los resultados de mask AP y box AP son de validacion (val2017) y el checkpoint se selecciono entre 24 candidatos sobre ese mismo conjunto, por lo que puede existir un sesgo optimista respecto a datos nuevos.
- El calibrador de cajas se ajusto sobre train2017; la calibracion de confianza solo esta disponible desde Sparrow 1.1.
- La arquitectura interna no esta documentada en la model card, lo que dificulta auditar el diseno o reproducir el entrenamiento.
- No se detallan sesgos por clase ni el equilibrio del dataset de entrenamiento; el rendimiento por categoria puede variar y existe un CSV publico con las puntuaciones de las 80 clases.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero no se especifican condiciones adicionales sobre los pesos exportados a TensorRT u OpenVINO.
- No es un modelo de lenguaje: no soporta generacion de texto, agentes ni tool calling; cualquier uso conversacional queda fuera de su ambito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solenvo/sparrow
- Documentacion: https://sparrow.solenvo.com/docs/
- Demo: https://sparrow.solenvo.com/#inspection
- Repositorio GitHub: https://github.com/Solenvo/sparrow
- Pesos: https://huggingface.co/Solenvo/sparrow/tree/main
- Licencia: https://huggingface.co/Solenvo/sparrow/blob/main/LICENSE
- Paquete PyPI: https://pypi.org/project/sparrow-vision/
- SDK de Python: https://sparrow.solenvo.com/docs/python/
- Seguimiento en video: https://sparrow.solenvo.com/docs/tracking/
- Fine-tuning: https://sparrow.solenvo.com/docs/training/
- Exportacion ONNX: https://sparrow.solenvo.com/docs/onnx/
- Ajustes de evaluacion: https://sparrow.solenvo.com/docs/validation/
- Benchmarks: https://sparrow.solenvo.com/docs/benchmarks/
- Puntuaciones por categoria (CSV): https://sparrow.solenvo.com/docs/assets/coco-category-scores.csv
- Modelos y mascaras: https://sparrow.solenvo.com/docs/models/
- Movil Android: https://sparrow.solenvo.com/docs/mobile/
- Movil iOS: https://sparrow.solenvo.com/docs/mobile/ios/
- Navegador: https://sparrow.solenvo.com/docs/mobile/web/
- Ejemplo web: https://sparrow.solenvo.com/examples/web/
- Novedades Sparrow 1.1: https://sparrow.solenvo.com/docs/whats-new/
