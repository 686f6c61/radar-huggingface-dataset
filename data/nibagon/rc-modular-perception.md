# nibagon/rc-modular-perception

## Resumen

rc-modular-perception es un repositorio de pesos publicado por el usuario nibagon en Hugging Face, asociado a la política "Reality Check" del repositorio de GitHub nibagon/starter, concretamente en la rama `modular-perception-policy`. No se trata de un modelo de lenguaje, sino de un paquete de componentes de percepción visual para robótica de manipulación: un detector de poses YOLO11s-pose, una calibración de cámara de muñeca y un modelo de segmentación semántica de piezas basado en ConvNeXt-Tiny con arquitectura U-Net.

El paquete resuelve el problema de dotar a un agente robótico de percepción modular: localizar piezas de un catálogo (13 componentes más un elemento fijo) mediante detección de keypoints, y segmentar piezas concretas (tornillo, tuerca, arandela) comparando la imagen en vivo con una imagen objetivo. Ambos modelos se entrenaron sobre renders del simulador, no sobre imágenes reales, lo que condiciona su generalización al mundo físico.

Es relevante para desarrolladores de robótica que quieran reproducir o extender la política Reality Check, ya que los pesos se montan en `/weights` durante la ejecución evaluada. El tamaño del repositorio es de 0,2 GB y la licencia AGPL-3.0 impone obligaciones copyleft fuertes para uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (deteccion de keypoints) + ConvNeXt-Tiny U-Net (segmentacion semantica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; se distribuye `best.pt` (PyTorch) y `L1_cnx_ck4.onnx` (ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`), mas un JSON de calibracion de camara |

## Arquitectura y entrenamiento

El componente de deteccion es un YOLO11s-pose, variante pequena de la familia YOLO11 de Ultralytics especializada en estimacion de pose, configurado para 14 clases: un elemento fijo (fixture) y 13 piezas de catalogo. Se entreno durante 80 epocas sobre renders del simulador. El componente de segmentacion es una U-Net con backbone ConvNeXt-Tiny que recibe la imagen en vivo y su diferencia respecto a la imagen objetivo, con resolucion de entrada de 640x384, y produce tres clases de pieza mas fondo (bolt, nut, washer, background). Se entreno en 2 horas sobre una GPU H100 usando etiquetas de segmentacion generadas por el motor del simulador. Existe un clasificador de pixeles de reserva que se activa con la variable de entorno `RC_SEG=0`.

No se documentan en la informacion disponible detalles sobre aumentos de datos, funcion de perdida, optimizador ni estrategias de regularizacion. Tampoco se indica si hubo ajuste fino sobre pesos preentrenados de Ultralytics o entrenamiento desde cero, aunque el uso de la libreria `ultralytics` y el nombre `best.pt` sugieren el flujo estandar de entrenamiento de dicha libreria.

## Capacidades

- Deteccion y estimacion de pose de 14 clases de piezas (fixture mas 13 componentes de catalogo) sobre imagenes de camara.
- Segmentacion semantica de piezas en cuatro clases (fondo, tornillo, tuerca, arandela) a partir de la imagen en vivo y su diferencia con una imagen objetivo.
- Calibracion de camara de munecaEmbebida mediante `goal_camera.json`, que fija la pose de la camara para las vistas objetivo.
- Integracion en pipelines de robotica mediante montaje de pesos en `/weights`.
- Ejecucion en ONNX Runtime para el modulo de segmentacion, lo que permite despliegue sin PyTorch.
- Modo de reserva mediante clasificador de pixeles si se desactiva la segmentacion aprendida (`RC_SEG=0`).
- No dispone de generacion de texto, razonamiento simbolico, tool calling ni capacidades multilingues; es un modulo puramente perceptivo.

## Casos de uso

- Manipulacion robotica de piezas de catalogo: el detector YOLO11s-pose localiza y estima la pose de cada pieza para que el planificador de agarre calcule puntos de aproximacion. Es adecuado porque las 14 clases cubren exactamente el catalogo del entorno simulado.
- Verificacion de montaje (reality check): la U-Net compara la imagen en vivo con la imagen objetivo y segmenta tornillos, tuercas y arandelas para confirmar que el ensamblaje coincide con el estado deseado.
- Benchmarking de politicas de robotica: sirve como modulo de percepcion de referencia al reproducir la rama `modular-perception-policy` del repositorio starter.
- Investigacion en sim2real: permite estudiar la brecha entre renders del simulador e imagenes reales, ya que los pesos se entrenaron exclusivamente con renders.
- Prototipado rapido en laboratorio: el modulo ONNX puede ejecutarse en CPU o GPU consumer sin necesidad de infraestructura de entrenamiento.
- Docencia y formacion en robotica: el paquete separa claramente deteccion, calibracion y segmentacion, lo que facilita explicar cada etapa de un pipeline perceptivo.
- Automatizacion de control de calidad en lineas de ensamblaje simuladas: la segmentacion por diferencia de imagen detecta piezas ausentes o mal colocadas respecto a un estado de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el tamano de los modelos (YOLO11s-pose y ConvNeXt-Tiny U-Net), es previsible que quepan en GPUs consumer con 4-8 GB, pero no se confirma en la model card.
- GPU recomendadas: no disponible. El entrenamiento de la U-Net se realizo en una H100 durante 2 horas; la inferencia no requiere esa clase de GPU.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido de ambos modelos y el formato ONNX del segmentador, aunque no se aportan cifras.
- Opciones de despliegue: Ultralytics (PyTorch) para el detector, ONNX Runtime para el segmentador; el repositorio starter monta los pesos en `/weights`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-modular-perception | Deteccion de pose + segmentacion de piezas | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLO11s-pose (Ultralytics) | Deteccion de pose generica | no disponible | no aplica | AGPL-3.0 | Ultralytics / Hugging Face |
| Segment Anything (SAM) | Segmentacion generica promptable | no disponible | no aplica | Apache-2.0 (SAM) | Meta / Hugging Face |
| Mask R-CNN (Detectron2) | Deteccion y segmentacion de instancias | no disponible | no aplica | Apache-2.0 | GitHub |

La comparativa es orientativa: rc-modular-perception es un paquete especializado en un catalogo concreto de piezas y calibrado para una camara de muneca, por lo que no es directamente intercambiable con modelos genericos de segmentacion o pose. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre renders del simulador; el rendimiento en imagenes reales puede degradarse por la brecha sim2real (iluminacion, texturas, ruido de sensor).
- El detector esta limitado a 14 clases concretas (fixture mas 13 piezas); no generaliza a objetos fuera de ese catalogo.
- La segmentacion depende de la imagen objetivo y de la calibracion `goal_camera.json`; cambios en la pose de la camara invalidan el modulo.
- No se documentan sesgos, pero al ser un modelo de vision entrenado en simulacion, puede fallar ante oclusiones, reflejos o piezas deformadas no representadas en los renders.
- Riesgo de falsos positivos o negativos en la deteccion de pose si las piezas aparecen en orientaciones no vistas durante el entrenamiento.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir liberar el codigo fuente derivado. Revisar antes de uso comercial.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje.
- El repositorio tiene muy pocas descargas (64) y ningun like, lo que sugiere poca validacion externa; conviene evaluar antes de produccion.
- No se aportan metricas de precision, recall ni mAP; la idoneidad para produccion no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/nibagon/rc-modular-perception
- Repositorio starter (rama `modular-perception-policy`): https://github.com/nibagon/starter
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
