# VictorZA/bachescan-modelos

## Resumen

BacheScan es un conjunto de pesos entrenados para la detección y segmentación de baches en vistas a nivel de calle, desarrollado por un equipo de la Facultad de Ingeniería de Sistemas e Informática de la Universidad Nacional Mayor de San Marcos (Lima, Perú). No se trata de un modelo de lenguaje, sino de un paquete de modelos de visión por computador que combina YOLO11 (detección y segmentación de instancias), SAM 2.1 (refinado de contornos) y Mask R-CNN (alternativa de segmentación), junto con exportaciones ONNX para ejecución en navegador mediante WebGPU.

El prototipo resuelve un problema concreto: identificar baches en imágenes de Street View y estimar su tamaño y posición mediante geometría monocular de plano de suelo. La arquitectura por defecto es de dos etapas: un detector YOLO11m a 1 024 px localiza cajas candidatas y un decodificador de SAM 2.1, con el codificador de imagen congelado y el codificador de indicaciones y el decodificador de máscaras ajustados, refina el contorno.

El repositorio (1,1 GB) incluye variantes de distinto coste computacional, desde YOLO11n-seg de 6 MB hasta el pipeline completo YOLO11m + SAM 2.1, además de pesos ONNX en FP16 y FP32 para su uso en el navegador. Es relevante para quienes necesitan un punto de partida reproducible en mantenimiento vial automatizado, con métricas publicadas y particiones de datos corregidas para eliminar fugas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: YOLO11m (detección) + SAM 2.1 hiera-base+ (segmentación); variantes de una etapa con YOLO11n/s/l-seg y Mask R-CNN R50-FPN |
| Parametros totales | No disponible (pesos por componente: YOLO11n-seg 6 MB, YOLO11s-seg 20 MB, YOLO11l-seg 53 MB, YOLO11m det 39 MB, Mask R-CNN 168 MB, SAM 2.1 ajustado 280 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen a 1 024 px en el detector |
| Tipos de cuantizacion | FP32 y FP16 en las exportaciones ONNX de SAM 2.1; pesos PyTorch nativos en el resto |
| Idiomas soportados | No aplica (visión); la model card declara `es` |
| Licencia | AGPL-3.0 (pesos YOLO); SAM 2.1 Apache-2.0; Mask R-CNN BSD-3-Clause |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx`), formato `transformers` para SAM 2.1 |

## Arquitectura y entrenamiento

El pipeline principal encadena un detector YOLO11m a resolución 1 024 px con un SAM 2.1 hiera-base+ en el que solo se ajustan el codificador de indicaciones y el decodificador de máscaras; el codificador de imagen permanece congelado. Las indicaciones para SAM son las cajas detectadas, con un ruido de ±10 % durante el entrenamiento para robustecer el ajuste. Se ofrecen además variantes de una sola etapa (YOLO11n/s/l-seg y Mask R-CNN R50-FPN) y un ensamble YOLO11m + Mask R-CNN.

Los datos de segmentación provienen del conjunto público `manot/pothole-segmentation`, repartido de nuevo por fotografía de origen para eliminar la fuga de datos de la partición original (616 / 102 / 101 imágenes de entrenamiento, validación y prueba). El detector YOLO11m se entrenó con esas 616 imágenes (cajas derivadas de los polígonos) más vistas de calle de SVRDD y RDD2022 (clase D40 de Japón, India, República Checa, Noruega, EE. UU. y China en moto), con imágenes sin bache como negativos, hasta un total de 8 362 imágenes de entrenamiento. RDD2022 se particionó por país en bloques de 50 fotos consecutivas para evitar casi duplicados entre particiones. No se documenta uso de RLHF ni de datos sintéticos.

## Capacidades

- Detección de baches en imágenes a nivel de calle mediante cajas delimitadoras (YOLO11m, confianza 0,20, NMS 0,40).
- Segmentación de instancias de baches con contornos refinados por SAM 2.1.
- Segmentación de una sola etapa con YOLO11n/s/l-seg y Mask R-CNN R50-FPN.
- Estimación de tamaño y posición de baches mediante geometría monocular de plano de suelo (según la descripción del prototipo).
- Ejecución en navegador con WebGPU mediante exportaciones ONNX (FP16 y FP32) del detector y de SAM 2.1.
- Integración con Google Maps y Street View en el prototipo BacheScan.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Inventario automatizado de baches en vías urbanas: procesar lotes de fotografías a nivel de calle con YOLO11m + SAM 2.1 para generar un registro georreferenciado de desperfectos y priorizar reparaciones.
- Inspección sobre Street View: el prototipo está diseñado para segmentar baches en vistas de Google Street View y estimar su tamaño, lo que permite auditorías remotas de tramos sin desplazar personal.
- Mantenimiento preventivo municipal: usar las máscaras y las cajas para clasificar la severidad de cada bache y planificar el calendario de asfaltado.
- Despliegue en el navegador sin servidor: las exportaciones ONNX con WebGPU permiten que un inspector revise imágenes en campo desde un portátil sin GPU dedicada, a costa de unos 590 ms por imagen.
- Generación de datasets anotados: las máscaras de SAM 2.1 ajustado pueden servir como preanotación para revisión humana en nuevas ciudades, reduciendo el coste de etiquetado.
- Investigación y docencia en visión por computador: el repositorio incluye particiones corregidas y métricas reproducibles, útil para comparar pipelines de dos etapas frente a alternativas de una etapa.
- Integración en pipelines de mantenimiento con GPU de servidor: YOLO11n-seg a 49 ms/imagen en RTX 3060 permite procesar flujos de vídeo o grandes lotes de fotografías en entornos con recursos limitados.

## Benchmarks y rendimiento

Prueba de calle (868 vistas de SVRDD y RDD2022, 795 baches; métricas de caja con IoU ≥ 0,5):

| Detector | P | R | F1 | AP50 | AP50:95 |
|---|---|---|---|---|---|
| YOLO11n-seg | 0,091 | 0,059 | 0,072 | 0,012 | 0,004 |
| YOLO11m 1 024 px (conf. 0,20, NMS 0,40) | 0,715 | 0,551 | 0,622 | 0,583 | 0,272 |

Partición de prueba propia (101 fotos, 274 baches; métricas de máscara con IoU ≥ 0,5; RTX 3060):

| Modelo | Conf. | P | R | F1 | AP50:95 | ms/imagen |
|---|---|---|---|---|---|---|
| YOLO11n-seg | 0,35 | 0,561 | 0,438 | 0,492 | 0,170 | 49 |
| Mask R-CNN R50-FPN | 0,80 | 0,638 | 0,438 | 0,519 | 0,237 | 57 |
| YOLO11m (1 024 px) + SAM 2.1 | 0,20 | 0,550 | 0,522 | 0,536 | 0,201 | 111 |
| YOLO11m + SAM 2.1 en navegador (ONNX, WebGPU, FP16) | 0,20 | 0,557 | 0,536 | 0,546 | 0,200 | ~590 |
| YOLO11m + Mask R-CNN | 0,20 | 0,481 | 0,456 | 0,468 | 0,112 | 195 |
| YOLO11m + YOLO11n-seg | 0,20 | 0,362 | 0,343 | 0,352 | 0,068 | 480 |

Según el autor, entre los cuatro primeros modelos ninguna diferencia de F1 es significativa (bootstrap pareado, IC 95 %); sustituir SAM por modelos de una etapa empeora el contorno de forma significativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos van de 6 MB (YOLO11n-seg) a 280 MB (SAM 2.1 ajustado) y 311 MB (SAM 2.1 ONNX FP32), por lo que el pipeline completo cabe holgadamente en GPUs de consumo.
- GPU de referencia usada por los autores: RTX 3060 (49 a 111 ms/imagen según el pipeline).
- Cabe en GPU de consumo: sí, cualquier GPU con al menos unos pocos GB de VRAM; el pipeline completo se midió en una RTX 3060.
- Despliegue: Ultralytics (PyTorch), ONNX Runtime con WebGPU para navegador, y el formato `transformers` para SAM 2.1. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia: 49 ms/imagen (YOLO11n-seg), 57 ms (Mask R-CNN), 111 ms (YOLO11m + SAM 2.1) en RTX 3060; ~590 ms/imagen en navegador con WebGPU FP16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | F1 (prueba propia) | Licencia |
|---|---|---|---|---|---|
| BacheScan YOLO11m + SAM 2.1 | Dos etapas | YOLO11m 39 MB + SAM 2.1 280 MB | No aplica | 0,536 | AGPL-3.0 |
| BacheScan Mask R-CNN R50-FPN | Una etapa | 168 MB | No aplica | 0,519 | BSD-3-Clause |
| BacheScan YOLO11n-seg | Una etapa | 6 MB | No aplica | 0,492 | AGPL-3.0 |
| SAM 2.1 original (facebook/sam2.1-hiera-base-plus) | Segmentación genérica | No disponible | No aplica | No evaluado en esta tarea | Apache-2.0 |

La comparativa se limita a las variantes incluidas en el propio repositorio, ya que no se proporcionan datos de modelos externos especializados en baches.

## Limitaciones y advertencias

- La prueba de calle comparte ciudades y cámaras con los datos de entrenamiento; no se ha medido en Lima ni con Google Street View, que es el uso previsto del prototipo.
- El detector YOLO11n-seg obtiene un F1 de 0,072 en la prueba de calle, muy inferior al de YOLO11m (0,622): no es adecuado como detector principal en escenarios de calle.
- Riesgo de falsos positivos y negativos en condiciones de iluminación, mojado o ángulos no representados en el entrenamiento; no se documentan análisis de sesgo.
- La estimación de tamaño depende de geometría monocular de plano de suelo, con la incertidumbre que ello implica; no sustituye una inspección vial.
- Licencia AGPL-3.0 en los pesos YOLO: el uso comercial en servicios de red exige cumplir con las obligaciones de copyleft de Ultralytics.
- Los datos de SVRDD proceden de Baidu Maps y están sujetos además a sus términos de uso; las imágenes no se redistribuyen en el repositorio.
- Uso orientado a investigación y docencia según el autor.
- El repositorio tiene 273 descargas y 0 likes en el momento de la consulta, lo que refleja una validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VictorZA/bachescan-modelos
- Código del prototipo: https://github.com/Victor-Zavala1/bachescan
- Demo en navegador (WebGPU): https://huggingface.co/spaces/VictorZA/bachescan
- Dataset de segmentación: https://huggingface.co/datasets/manot/pothole-segmentation
- SAM 2.1 base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Ultralytics: https://github.com/ultralytics/ultralytics
