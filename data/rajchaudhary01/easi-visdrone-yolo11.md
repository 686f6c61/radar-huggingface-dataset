# RajChaudhary01/easi-visdrone-yolo11

## Resumen

EASI VisDrone YOLO11 es una coleccion de dos checkpoints de deteccion de objetos basados en la arquitectura YOLO11s de Ultralytics, entrenados especificamente sobre el conjunto de datos VisDrone2019-DET para la deteccion de objetos pequenos en imagenes aereas capturadas por drones. El autor, RajChaudhary01, los publica como modelos de referencia (baseline) libres de fuga de datos para comparar de forma justa distintas librerias de inferencia por teselas (sliced inference), en concreto su propia herramienta EASI (Edge-Aware Sliced Inference) frente a alternativas como SAHI o supervision.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un detector convolucional YOLO11 en su variante "small" (yolo11s), reentrenado durante solo 30 epocas sobre las teselas de VisDrone para servir de pesos identicos en comparaciones cruzadas entre librerias. Su relevancia radica en que proporciona un punto de referencia reproducible para medir el rendimiento real de tecnicas de inferencia por trozos en escenarios de vision aerea, donde los objetos ocupan pocos pixeles.

El repositorio ocupa aproximadamente 0,1 GB e incluye dos ficheros de pesos: uno entrenado con teselas de 640x640 con solapamiento y otro con teselas de 320x320 reescaladas. Ambos se distribuyen bajo licencia "other" que remite a las condiciones de Ultralytics (AGPL-3.0) y de VisDrone (uso exclusivamente investigador no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector convolucional de una etapa, Ultralytics) |
| Parametros totales | no disponible (variante "small" de YOLO11; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 en inferencia (EASI por defecto); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | other (pesos base YOLO11 bajo AGPL-3.0; datos VisDrone solo para investigacion no comercial) |
| Formato de pesos | .pt (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 en su variante small, un detector de objetos de una sola etapa con backbone convolucional y cabecera de prediccion densa. Se parte de los pesos preentrenados `yolo11s.pt` de Ultralytics y se realiza un ajuste fino sobre VisDrone2019-DET-train (10 clases, imagenes de drones). El primer checkpoint (`yolo11s-visdrone-tiles.pt`) se entrena con teselas de 640x640 con solapamiento 0.2 y ratio minimo de area 0.1, combinadas con las imagenes completas, a `imgsz=640`. El segundo (`yolo11s-visdrone-tiles320.pt`) usa teselas de 320x320 ampliadas 2x a `imgsz=640`.

Ambos se entrenaron durante solo 30 epocas con `val=False` y guardando los pesos de la ultima epoca, de modo que no hay seleccion sobre el conjunto de validacion ni fuga por early stopping. El autor indica explicitamente que estos pesos son una referencia limpia para comparaciones entre librerias, no modelos optimizados para maxima precision; recomienda entrenamientos mas largos (80-150+ epocas), backbones mayores o ajuste multi-escala para despliegue real.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron sobre 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Deteccion de objetos pequenos mediante inferencia por teselas (sliced inference) con solapamiento configurable.
- Integracion con la libreria EASI (`pip install easi-cv`) para prediccion con un solo comando.
- Compatibilidad con el ecosistema Ultralytics (formato .pt cargable con la libreria `ultralytics`).
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues, vision generativa, audio ni modo de razonamiento; es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia con drones en tiempo real: el checkpoint de 640 px alcanza 35,4 FPS en una Tesla T4 con EASI en FP16, lo que permite procesar video aereo en directo en hardware de gama media para conteo de vehiculos y personas.
- Analisis de trafico urbano desde el aire: las 10 clases de VisDrone cubren coches, furgonetas, camiones, autobuses y motos, lo que permite generar estadisticas de ocupacion y flujo por tipo de vehiculo.
- Deteccion de objetos diminutos en imagenes de alta resolucion: el checkpoint de teselas de 320 px esta pensado para objetos de pocos pixeles, adecuado para inspeccion de infraestructuras o conteo de peatones en escenas densas.
- Benchmarking de librerias de sliced inference: los pesos estan disenados para comparar EASI frente a SAHI, supervision y Ultralytics con teselas sobre los mismos pesos, util en evaluacion de pipelines de vision.
- Investigacion academica en vision aerea: al ser pesos sin fuga de validacion, sirven como referencia reproducible en articulos que comparen tecnicas de inferencia por trozos.
- Prototipado rapido de sistemas de conteo de multitudes o vehiculos: la API de EASI permite obtener cajas y nombres de clase en pocas lineas, adecuado para pruebas de concepto antes de entrenar un modelo propio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre VisDrone2019-DET:

| Checkpoint / configuracion | Conjunto | AP | AP50 | FPS (T4) |
|---|---|---|---|---|
| `yolo11s-visdrone-tiles.pt` (EASI por defecto, FP16) | val | 0,334 | no disponible | 35,4 |
| `yolo11s-visdrone-tiles.pt` (zoom=1280 + full=1280 + multi_label) | val | 0,378 | no disponible | no disponible |
| `yolo11s-visdrone-tiles.pt` (EASI por defecto) | test-dev | 0,262 | 0,438 | no disponible |
| `yolo11s-visdrone-tiles320.pt` (EASI por defecto) | val | 0,366 | no disponible | no disponible |
| `yolo11s-visdrone-tiles320.pt` (full=1280 + multi_label) | val | 0,380 | no disponible | no disponible |
| `yolo11s-visdrone-tiles320.pt` (EASI por defecto) | test-dev | 0,277 | 0,463 | no disponible |
| Ultralytics (tile=640) | val | 0,331 | no disponible | 13,0 |
| supervision | val | 0,316 | no disponible | 12,8 |
| obss/sahi | val | 0,301 | no disponible | 9,8 |
| EASI (zoom=1280 + full=1280) | val | 0,369 | 0,584 | 16,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un YOLO11s en FP16, el modelo cabe holgadamente en GPUs consumer de 4-8 GB, aunque el autor no publica la cifra.
- GPU recomendadas: Tesla T4 (usada en el benchmark publicado), asi como cualquier GPU consumer moderna (RTX 3060, 4060, 4090) por el reducido tamano del modelo.
- Cabe en GPU consumer: si, al tratarse de la variante "small" de YOLO11.
- Opciones de despliegue: EASI (`pip install easi-cv`), libreria Ultralytics (`ultralytics`), y por compatibilidad con el formato .pt tambien exportable a otros formatos de Ultralytics (ONNX, TensorRT, etc.), aunque no se documenta en la model card.
- Latencia y throughput: 35,4 FPS en T4 con EASI por defecto (FP16) y 16,8 FPS con configuracion zoom=1280 + full=1280; 13,0 FPS con Ultralytics tile=640, 12,8 FPS con supervision y 9,8 FPS con SAHI en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP (VisDrone val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EASI VisDrone YOLO11s (este) | no disponible (YOLO11s) | imagenes, teselas 640/320 px | 0,334-0,380 | other (AGPL-3.0 + uso no comercial VisDrone) | Hugging Face |
| Ultralytics YOLO11s (tile=640) | no disponible (YOLO11s) | imagenes, teselas 640 px | 0,331 | AGPL-3.0 | Ultralytics |
| obss/sahi con YOLO11 | depende del detector | imagenes, teselas configurables | 0,301 | MIT (libreria) | GitHub |
| supervision con YOLO11 | depende del detector | imagenes, teselas configurables | 0,316 | MIT (libreria) | GitHub |

La comparacion es directa porque los tres pipelines de inferencia se evaluan sobre los mismos pesos del checkpoint publicado; las diferencias de AP y FPS reflejan la estrategia de slicing, no el detector base.

## Limitaciones y advertencias

- Entrenamiento muy corto (30 epocas): el autor advierte que no son pesos optimizados para maxima precision y recomienda entrenamientos mas largos para despliegue real.
- Licencia restrictiva: los pesos base YOLO11 estan bajo AGPL-3.0, lo que impone obligaciones de copyleft en uso comercial; ademas, VisDrone2019-DET es solo para investigacion no comercial, lo que limita el uso comercial del modelo entrenado.
- Dominio limitado: entrenado exclusivamente en imagenes aereas de dron de VisDrone; el rendimiento en escenas terrestres, interiores u otros dominios no esta garantizado.
- Solo 10 clases: no detecta categorias fuera del conjunto VisDrone (por ejemplo, animales, senales de trafico o personas en contextos no aereos).
- Riesgo de falsos positivos y negativos en objetos muy pequenos o con oclusion, inherente a la deteccion aerea y agravado por el entrenamiento corto.
- Sesgos del dataset: VisDrone esta capturado en entornos urbanos de China, por lo que puede presentar sesgo geografico y de condiciones de iluminacion.
- Sin datos de cuantizacion ni de rendimiento en otras GPUs distintas de la T4; las cifras de FPS no son extrapolables sin medir.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier ficha que lo trate como tal seria incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/RajChaudhary01/easi-visdrone-yolo11
- Repositorio EASI: https://github.com/RajChaudhary01/EASI
- Script de entrenamiento: https://github.com/RajChaudhary01/EASI/blob/main/benchmarks/train_visdrone.py
- Notebook de benchmark en Kaggle: https://www.kaggle.com/code/rajchaudhary01/easi-4-3x-fps-yolo11-v8-0-07-ap-vs-sahi
- Dataset VisDrone: http://aiskyeye.com
- Licencia Ultralytics YOLO11: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
