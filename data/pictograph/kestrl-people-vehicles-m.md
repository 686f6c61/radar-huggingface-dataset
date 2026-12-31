# pictograph/kestrl-people-vehicles-m

## Resumen

KESTRL-People-Vehicles-M es un modelo de segmentacion de instancias publicado por pictograph (Pictograph Research) en Hugging Face. Detecta y delimita con poligonos siete clases relacionadas con escenas de trafico: bicicleta, autobus, coche, motocicleta, persona, semaforo y camion. Se distribuye como pesos ONNX en precision FP32, con un `config.json` asociado, y se ejecuta mediante el SDK de Pictograph o directamente con ONNX Runtime.

El modelo se apoya en la arquitectura KESTRL Seg Medium y procesa imagenes a 640x640. Su entrenamiento parte de un conjunto de 9.093 imagenes, con 8.830 fotos bajo licencia CC BY 2.0 y 263 sin restricciones de copyright conocidas segun los registros de COCO. El resultado declarado es de 49,1 % mAP y 78,6 % mAP@50 sobre el conjunto de evaluacion del autor.

Su interes practico radica en el despliegue: al estar en ONNX y ocupar alrededor de 0,1 GB el repositorio, es un candidato razonable para inferencia en CPU o en dispositivos con recursos limitados, y Pictograph ofrece tambien API hospedada y endpoints siempre activos para quien prefiera no gestionar la infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KESTRL Seg Medium (no se detalla la familia interna en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 640x640 |
| Tipos de cuantizacion | FP32 (unico formato publicado) |
| Idiomas soportados | no aplica (modelo de vision); no disponible |
| Licencia | custom-license (licencia personalizada de Pictograph; datos COCO con licencias CC BY 2.0 y sin restricciones conocidas) |
| Formato de pesos | ONNX (`kestrl-people-vehicles-m.onnx`) + `config.json` |
| Tarea | Segmentacion de instancias (image-segmentation) |
| Clases | 7: bicycle, bus, car, motorcycle, person, traffic light, truck |
| Tamano del repositorio | 0,1 GB |
| Version | 1.0.0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura KESTRL Seg Medium, orientada a segmentacion de instancias y con salida en poligonos: la libreria de inferencia devuelve instancias con su contorno poligonal, caja delimitadora y nivel de confianza. La entrada se fija en 640x640 y la precision publicada es FP32. No se proporcionan detalles sobre el backbone, el cuello de agregacion de caracteristicas ni la cabeza de prediccion de mascaras.

Los datos de entrenamiento constan de 9.093 imagenes, de las cuales 8.830 corresponden a fotos con licencia CC BY 2.0 y 263 sin restricciones de copyright conocidas, segun los registros de COCO; los contornos derivan de anotaciones CC BY 4.0 del COCO Consortium. La configuracion declarada es de 1 epoca, batch size 8 y tasa de aprendizaje 1e-07. No se informa del numero de tokens ni de la composicion detallada del dataset, y no se menciona el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias.

## Capacidades

- Segmentacion de instancias de siete clases de escenas de trafico: bicycle, bus, car, motorcycle, person, traffic light y truck.
- Salida con poligonos por instancia, caja delimitadora, nombre de clase y puntuacion de confianza.
- Inferencia local sobre pesos ONNX con ONNX Runtime o mediante el SDK de Pictograph, que aplica el preprocesado y postprocesado exactos del modelo.
- Inferencia hospedada en navegador, API alojada y despliegue como endpoint siempre activo a traves de la plataforma Pictograph.
- No se declaran capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- No se declaran capacidades multilingues relevantes, al tratarse de un modelo de vision sin salida textual mas alla de nombres de clase y confianzas.

## Casos de uso

- Analisis de trafico urbano: el modelo segmenta peatones, coches, autobuses, camiones, motocicletas y bicicletas en imagenes de camara fija a 640x640, lo que permite contar instancias por clase y estimar ocupacion de carriles.
- Seguridad vial y deteccion de semaforos: la clase traffic light facilita localizar senales en cuadros de video, util para analizar cumplimiento en intersecciones o para sistemas de asistencia de bajo coste.
- Monitorizacion de carriles bici y zona peatonal: las clases bicycle, motorcycle y person permiten cuantificar flujos por franja horaria sin necesidad de infraestructura de GPU dedicada.
- Auditoria de aparcamientos o carga y descarga: la segmentacion de camiones y coches con poligonos permite estimar superficies ocupadas y no solo cajas delimitadoras.
- Preprocesado para pipelines de analitica de video: los pesos ONNX pueden ejecutarse en CPU mediante ONNX Runtime y alimentar un sistema de conteo o alertas sin depender de un servicio externo.
- Prototipado y demos en navegador: la plataforma Pictograph permite abrir el modelo, probarlo con imagenes propias y obtener resultados sin escribir codigo, util para validar la utilidad antes de integrar el SDK.
- Despliegue como endpoint gestionado: para equipos que no quieren mantener servidores de inferencia, Pictograph ofrece un endpoint siempre activo con la misma configuracion del modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---:|
| mAP | 0,4914 (49,1 %) |
| mAP@50 | 0,7861 (78,6 %) |

Conjunto de evaluacion: "Evaluation set" del autor. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB en FP32; en la practica la huella en memoria es pequena, aunque no hay mediciones publicadas.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de tamano reducido, cualquier GPU con soporte CUDA o DirectML resulta sobrada.
- Cabe en GPU de consumo: si; no se detalla el listado concreto de tarjetas probadas.
- Opciones de despliegue: ONNX Runtime (CPU o acelerado), SDK de Pictograph, API hospedada y endpoint gestionado en Pictograph.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos en la informacion disponible para comparar con modelos de segmentacion de instancias comparables (por ejemplo, variantes de YOLO-seg o Mask R-CNN). Se indica no disponible.

## Limitaciones y advertencias

- El entrenamiento declarado es de 1 epoca con tasa de aprendizaje 1e-07: conviene validar el rendimiento real sobre datos propios antes de usarlo en produccion.
- Las metricas (mAP 49,1 %, mAP@50 78,6 %) son declaradas por el autor y figuran como no verificadas.
- Solo cubre siete clases de COCO orientadas a trafico; cualquier otro objeto no sera reconocido.
- La licencia es una licencia personalizada de Pictograph, no una licencia abierta estandar: deben revisarse las condiciones de uso comercial y redistribucion.
- Las imagenes de origen mantienen las licencias de Flickr segun el registro de COCO (CC BY 2.0 y sin restricciones conocidas); los contornos son CC BY 4.0 del COCO Consortium y su uso exige citar a Lin et al. (ECCV 2014).
- No se dispone de informacion sobre sesgos del modelo, robustez ante condiciones de iluminacion adversas o errores de calibracion.
- No se publican curvas de precision-recall, desglose por clase ni analisis de falsos positivos, lo que dificulta evaluar el riesgo de alucinacion en detecciones espurias.
- La decodificacion de salidas ONNX sin el SDK es responsabilidad del usuario y depende de la arquitectura; el SDK aplica el preprocesado y postprocesado exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pictograph/kestrl-people-vehicles-m
- Ficha del modelo en Pictograph: https://pictograph.io/models/pictograph-research/kestrl-people-vehicles-m
- Organizacion Pictograph Research: https://pictograph.io/org/pictograph-research
- Documentacion del SDK: https://pictograph.io/docs
- Guia de inferencia local: https://pictograph.io/docs/local-inference
- Referencia dataset: Lin et al., Microsoft COCO: Common Objects in Context (ECCV 2014)
- Licencia de imagenes CC BY 2.0: https://creativecommons.org/licenses/by/2.0/
