# VictorZA/bachescan-modelos

## Resumen

BacheScan es un conjunto de pesos entrenados para la segmentación y detección de baches en imágenes de vialidad a nivel de calle, desarrollado por VictorZA como parte del prototipo BacheScan. El repositorio agrupa varios modelos complementarios: variantes de segmentación de instancias YOLO11 (n, s y l), un Mask R-CNN R50-FPN de torchvision, un detector YOLO11m de alta resolución (1 024 px) y un SAM 2.1 con el decodificador de máscaras ajustado, además de exportaciones ONNX para ejecución en navegador mediante WebGPU.

El objetivo es doble: localizar baches en fotografías de calle y estimar su contorno y posición para, posteriormente, derivar su tamaño. La propuesta combina una primera etapa de detección (YOLO11m a 1 024 px) con una segunda etapa de refinamiento de contorno basada en SAM 2.1, un esquema de dos etapas que busca mejorar la máscara sin disparar el coste computacional.

El proyecto se orienta a investigación y docencia, no sustituye una inspección vial. Los pesos se distribuyen bajo AGPL-3.0 por herencia de Ultralytics y el repositorio ocupa 1,1 GB. La documentación es notablemente transparente sobre las métricas: reconoce que no se ha medido en Lima ni con Google Street View, que es el uso previsto del prototipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-seg (n/s/l), YOLO11m deteccion, Mask R-CNN R50-FPN, SAM 2.1 hiera-base+ con decodificador ajustado |
| Parametros totales | no disponible (el autor indica tamanos de archivo, no recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 y FP16 en las exportaciones ONNX; pesos nativos en PyTorch (.pt) |
| Idiomas soportados | es (metadato del repositorio; el modelo no procesa texto) |
| Licencia | AGPL-3.0 (pesos YOLO); SAM 2.1 Apache-2.0; Mask R-CNN BSD-3-Clause |
| Formato de pesos | PyTorch (.pt), ONNX, formato transformers para SAM 2.1, safetensors |

## Arquitectura y entrenamiento

El repositorio contiene seis familias de pesos. Los modelos de segmentacion YOLO11-seg (n, s y l) y el Mask R-CNN R50-FPN se entrenaron sobre el conjunto publico `manot/pothole-segmentation`, re-partido por fotografia de origen para eliminar la fuga de datos de la particion original, resultando en 616 imagenes de entrenamiento, 102 de validacion y 101 de prueba. El detector YOLO11m a 1 024 px se entreno con las 616 imagenes anteriores (cajas derivadas de los poligonos) mas vistas a nivel de calle de SVRDD y RDD2022 (clase D40 de Japon, India, Republica Checa, Noruega, EE. UU. y China en moto), con imagenes sin bache como negativos, totalizando 8 362 imagenes de entrenamiento. RDD2022 se partio por pais en bloques de 50 fotos consecutivas para evitar casi-duplicados entre particiones.

El modelo de dos etapas combina el detector YOLO11m con SAM 2.1: el codificador de imagen de SAM 2.1 se mantiene congelado y solo se ajustan el codificador de indicaciones y el decodificador de mascaras con las 616 imagenes de entrenamiento, usando como indicacion la caja de cada bache con ruido de ±10 %. Las exportaciones ONNX para navegador incluyen el detector sin NMS (salida `[1, 5, 21504]`) y SAM 2.1 en FP16 y FP32, para cubrir dispositivos con y sin soporte de `shader-f16`.

## Capacidades

- Segmentacion de instancias de baches en imagenes de vialidad a nivel de calle.
- Deteccion de baches con cajas delimitadoras (YOLO11m a 1 024 px).
- Refinamiento de contorno mediante SAM 2.1 guiado por caja.
- Estimacion implicita de tamano y posicion a partir de la mascara (segun el prototipo).
- Ejecucion en navegador mediante ONNX + WebGPU, con variante FP16 y FP32.
- Soporte de ensamble entre Mask R-CNN y YOLO11 en el prototipo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo puramente visual.

## Casos de uso

- Inventario de baches en imagenes de calle: usar YOLO11m a 1 024 px para detectar y luego SAM 2.1 para obtener la mascara precisa del contorno, permitiendo medir area y posicion relativa en la imagen.
- Despliegue en navegador para inspeccion ciudadana: las exportaciones ONNX con WebGPU permiten ejecutar el pipeline en el cliente sin servidor, util para aplicaciones de reporte de baches desde el movil.
- Prototipado rapido en servidor: YOLO11n-seg (6 MB) como modelo por defecto para iterar con baja latencia (49 ms/imagen en RTX 3060) antes de pasar a variantes mayores.
- Investigacion academica en segmentacion de daño vial: el repositorio documenta particiones, fuentes de datos y metricas, lo que facilita reproducir y comparar experimentos.
- Ensamble de modelos para robustez: combinar Mask R-CNN (168 MB) y YOLO11 en el prototipo para contrastar predicciones y reducir falsos positivos.
- Docencia en vision por computador: el conjunto de pesos y la documentacion de entrenamiento permiten ilustrar pipelines de deteccion, segmentacion y exportacion ONNX.
- Analisis de mantenimiento vial a partir de fotografias geoetiquetadas: el modelo puede procesar lotes de imagenes para priorizar zonas con mayor densidad de baches.

## Benchmarks y rendimiento

Prueba de calle (868 vistas de SVRDD y RDD2022, 795 baches; metricas de caja con IoU ≥ 0,5):

| Detector | P | R | F1 | AP50 | AP50:95 |
|---|---|---|---|---|---|
| YOLO11n-seg | 0,091 | 0,059 | 0,072 | 0,012 | 0,004 |
| YOLO11m 1 024 px (conf. 0,20, NMS 0,40) | 0,715 | 0,551 | 0,622 | 0,583 | 0,272 |

Particion de prueba propia (101 fotos, 274 baches; metricas de mascara con IoU ≥ 0,5; RTX 3060):

| Modelo | Conf. | P | R | F1 | AP50:95 | ms/imagen |
|---|---|---|---|---|---|---|
| YOLO11n-seg | 0,35 | 0,561 | 0,438 | 0,492 | 0,170 | 49 |
| Mask R-CNN R50-FPN | 0,80 | 0,638 | 0,438 | 0,519 | 0,237 | 57 |
| YOLO11m (1 024 px) + SAM 2.1 | 0,20 | 0,550 | 0,522 | 0,536 | 0,201 | 111 |
| YOLO11m + SAM 2.1 en navegador (ONNX, WebGPU, FP16) | 0,20 | 0,557 | 0,536 | 0,546 | 0,200 | ~590 |

El autor indica que ninguna diferencia de F1 en la particion propia es significativa (bootstrap pareado, IC 95 %).

## Requisitos de hardware

- VRAM estimada: el modelo mas pequeno (YOLO11n-seg, 6 MB) cabe en cualquier GPU consumer; YOLO11m + SAM 2.1 requiere espacio para ambos modelos y se ha medido en una RTX 3060.
- GPU recomendadas: RTX 3060 o superior para el pipeline de dos etapas; A100/H100 no son necesarias para este tamano de modelo.
- Cabe en GPU consumer: si, todas las variantes (la mayor, SAM 2.1 con decodificador ajustado, ocupa 280 MB en disco).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime con WebGPU para navegador, formato `transformers` para SAM 2.1.
- Latencia medida: 49 ms/imagen (YOLO11n-seg), 57 ms (Mask R-CNN), 111 ms (YOLO11m + SAM 2.1) en RTX 3060; ~590 ms/imagen en navegador con WebGPU FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BacheScan (YOLO11m + SAM 2.1) | no disponible | no aplica | F1 0,536 en particion propia | AGPL-3.0 | Hugging Face |
| YOLO11-seg (Ultralytics) | no disponible | no aplica | dependiente del entrenamiento | AGPL-3.0 | Ultralytics |
| SAM 2.1 (Meta) | no disponible | no aplica | segmentacion general | Apache-2.0 | Hugging Face |
| Mask R-CNN R50-FPN (torchvision) | no disponible | no aplica | F1 0,519 en particion propia | BSD-3-Clause | torchvision |

Los modelos comparables son los componentes base (YOLO11, SAM 2.1, Mask R-CNN) mas que alternativas especificas de segmentacion de baches, para las que no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que no se ha medido en Lima ni con Google Street View, que es el uso previsto del prototipo.
- La prueba de calle comparte ciudades y camaras con los datos de entrenamiento, por lo que las metricas pueden no generalizar.
- YOLO11n-seg muestra un rendimiento muy bajo en la prueba de calle (F1 0,072), lo que desaconseja su uso fuera de la particion propia.
- Riesgo de alucinacion y falsos positivos en imagenes con condiciones de iluminacion, clima o camaras distintas a las de entrenamiento.
- Licencia AGPL-3.0 para los pesos YOLO: restringe el uso comercial sin liberar el codigo derivado; revisar implicaciones antes de produccion.
- Las imagenes de SVRDD proceden de Baidu Maps y estan sujetas tambien a sus terminos de uso.
- Uso orientado a investigacion y docencia; no sustituye una inspeccion vial.
- No se redistribuyen las imagenes de entrenamiento, solo los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VictorZA/bachescan-modelos
- Dataset de segmentacion: https://huggingface.co/datasets/manot/pothole-segmentation
- Ultralytics: https://github.com/ultralytics/ultralytics
- SAM 2.1: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- SVRDD (Ren et al., Scientific Data 11, 407, 2024): no disponible enlace directo en la informacion proporcionada
- RDD2022 (Arya et al., Geoscience Data Journal, 2024): no disponible enlace directo en la informacion proporcionada
