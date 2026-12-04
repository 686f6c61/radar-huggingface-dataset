# ruisv/rcdl-rf-detr

## Resumen

RF-DETR Nano para RK3588 es un par de modelos de deteccion de objetos e segmentacion de instancias compilados especificamente para la NPU de los SoC Rockchip RK3588 y RK3588S. No se distribuyen como pesos en formato generico ni como ONNX, sino como ficheros `.rnpu` en fp16 generados por el compilador de NPU de RCDL, una biblioteca C++17/Python que controla directamente la NPU, la RGA y la VPU de estas placas como un pipeline de copia cero, sin pasar por librknnrt ni por rknn-toolkit2. El autor del empaquetado es ruisv, mientras que los modelos originales proceden de Roboflow (RF-DETR Nano y RF-DETR-Seg Nano), arquitecturas DETR con backbone DINOv2 entrenadas sobre COCO.

El interes practico esta en que elimina toda la cadena de exportacion y conversion que normalmente exige desplegar un detector en la NPU de un RK3588: los ficheros se cargan directamente y se ejecutan con el runtime propio de RCDL. Ademas, el modelo no usa NMS: cada par (query, clase) cuya sigmoida supera el umbral se emite como deteccion, lo que simplifica el postprocesado y hace el comportamiento determinista.

Ambos builds son redistribuibles, incluido uso comercial, porque tanto el codigo como los pesos de RF-DETR Nano y su backbone DINOv2 son Apache-2.0. Las latencias medidas son de 131 ms (deteccion) y 211 ms (segmentacion) por inferencia en un solo nucleo NPU del RK3588S, con precision muy cercana a los modelos float originales (F1 de 0.983 y 0.988 frente a ONNX float).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con backbone DINOv2 (RF-DETR Nano y RF-DETR-Seg Nano de Roboflow); compilado a NPU Rockchip |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 (builds `.rnpu` compilados por el compilador de NPU de RCDL) |
| Idiomas soportados | no aplica (vision; clases COCO en ingles) |
| Licencia | Apache-2.0 (codigo y pesos, incluido el backbone DINOv2) |
| Formato de pesos | `.rnpu` (formato propietario de RCDL para NPU Rockchip); no hay `.rknn` ni ONNX en el repo |
| Entrada de deteccion | `rfdetr_nano_384_fp16.rnpu`: 384x384 RGB uint8, estirado (no letterbox), 80 clases COCO, 300 queries, 186.3 MB |
| Entrada de segmentacion | `rfdetr_seg_nano_312_fp16.rnpu`: 312x312 RGB uint8, estirado, 80 clases COCO, 100 queries con mascara 78x78, 81.3 MB |
| Normalizacion | media y desviacion tipica de ImageNet incluidas dentro del build |
| Postprocesado | sin NMS; umbral `conf_thresh` (0.5 por defecto) por par (query, clase) |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU), Linux aarch64 |
| Runtime | RCDL 0.3.1 o superior (runtime NPU propio, driver rknpu 0.9.8) |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

Los modelos subyacentes son RF-DETR Nano y RF-DETR-Seg Nano de Roboflow: detectores basados en la familia DETR con backbone DINOv2, entrenados sobre el conjunto COCO. El detector emite 300 queries, cada una con una caja (cx, cy, w, h en rango 0..1) y un logit por categoria COCO; la cabeza puntua los 91 slots de categoria de COCO, de los cuales 11 no se usan, y el runtime los remapea a los 80 indices contiguos habituales. El segmentador emite 100 queries, cada una con su caja y una mascara de 78x78 logits que se redimensiona bilinealmente a la imagen y se recorta a la caja de la query.

El empaquetado para RK3588 lo realiza el compilador de NPU de RCDL a partir de los modelos exportados con el paquete `rfdetr` (`RFDETRNano().export(opset_version=17)` y `RFDETRSegNano()`), generando artefactos fp16 que el runtime ejecuta segmentando el grafo entre la NPU y operadores de CPU. La parte de CPU dentro de la ejecucion corresponde al muestreo de atencion deformable del decodificador (GridSample) y a los reshapes entre atencion ventaneada y global. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en deteccion).

## Capacidades

- Deteccion de objetos sobre 80 clases COCO con 300 queries y salida de cajas en pixeles de la imagen original.
- Segmentacion de instancias sobre 80 clases COCO con 100 queries y mascara por instancia (78x78 logits recortados a la caja).
- Sin NMS: cada par (query, clase) con sigmoida superior al umbral se emite como deteccion, lo que da un postprocesado simple y reproducible.
- Entrada directa desde imagen numpy o desde frame de video decodificado por la VPU (`det.process_frame(frame)`), dentro del pipeline de copia cero de RCDL.
- Ejecucion en uno o en los tres nucleos NPU del RK3588 (`rcdl.Engine(path, core=rcdl.NpuCore.ALL)`).
- Mapeo automatico de los identificadores de categoria COCO a indices contiguos, con opcion de desactivarlo (`coco_category_ids=False`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Videovigilancia en el borde: procesar el stream decodificado por la VPU con `process_frame` y detectar personas o vehiculos a ~131 ms por inferencia en un solo nucleo, sin enviar video a la nube.
- Conteo y analitica de trafico en camaras IP: la deteccion de las clases COCO (coche, autobus, camion, persona) permite contar objetos por fotograma con latencia predecible en una placa de bajo consumo.
- Segmentacion de instancias para inspeccion industrial: el build Seg Nano devuelve mascaras por instancia (IoU medio de 0.994 frente a float) utiles para medir areas o separar objetos solapados en cadenas de produccion.
- Robotica y drones embebidos: al ejecutarse en la NPU del RK3588 junto con RGA y VPU en un pipeline de copia cero, encaja en sistemas con restricciones estrictas de energia y espacio.
- Puertas de acceso y control de aforo: la deteccion de personas con umbral configurable y sin NMS simplifica la logica de decision en tiempo real sobre hardware de bajo coste.
- Preprocesado en el borde para pipelines mayores: usar las detecciones como regiones de interes antes de un modelo mas pesado o de un clasificador posterior, reduciendo el ancho de banda necesario.
- Prototipado rapido en placas RK3588: al no requerir exportacion ONNX ni conversion con rknn-toolkit2, permite validar un detector DETR en la NPU en minutos con `conda` y dos `curl`.

## Benchmarks y rendimiento

Latencias medidas por el autor en RK3588S y RK3588 (un nucleo NPU, governor `performance`, proceso fijado a nucleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento):

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 | Resultado en `bus.jpg` |
|---|---|---|---|---|---|
| RF-DETR Nano | 131.41 ms | 132.7 ms | 130.35 ms | 131.6 ms | 1 autobus, 4 personas |
| RF-DETR-Seg Nano | 211.42 ms | 214.4 ms | 210.16 ms | 213.0 ms | 5 instancias: 1 autobus, 4 personas |

Con los tres nucleos NPU y governors por defecto, un RK3588 tardo 101 ms (RF-DETR Nano) y 159 ms (RF-DETR-Seg Nano).

Precision frente a los modelos ONNX float sobre 20 imagenes COCO, con detecciones a score 0.5 emparejadas por clase e IoU 0.5:

| Build | F1 frente a float | Diferencia mediana de score | Mascaras |
|---|---|---|---|
| RF-DETR Nano | 0.983 | 0.0014 | — |
| RF-DETR-Seg Nano | 0.988 | — | IoU medio 0.994 frente a float |

Toda deteccion no emparejada queda a menos de 0.03 del umbral. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 o RK3588S con NPU (driver rknpu 0.9.8 en las pruebas), sistema Linux aarch64.
- Memoria: el repositorio ocupa 0.3 GB; los ficheros individuales son de 186.3 MB (deteccion) y 81.3 MB (segmentacion).
- GPU dedicada: no aplica; el modelo esta compilado para la NPU del RK3588 y no se ejecuta en A100, H100 ni RTX 4090 con este runtime.
- Consumer GPU: no soportado en la informacion disponible.
- Despliegue: RCDL 0.3.1 o superior (paquetes conda desde `mirrors.ruis.ai/conda`), runtime NPU propio de RCDL; no se usa vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 131 ms por inferencia de deteccion y 211 ms de segmentacion en un nucleo NPU del RK3588S; 101 ms y 159 ms respectivamente usando los tres nucleos en RK3588.
- Nota de rendimiento: medir bajo el governor `performance`; con el `schedutil` por defecto la CPU baja de frecuencia mientras espera a la NPU y las filas que alternan NPU y CPU se ven penalizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este empaquetado) | no disponible | 384x384, 80 clases COCO | 131 ms/inferencia en RK3588S (1 nucleo); F1 0.983 frente a float | Apache-2.0 | `.rnpu` en Hugging Face, runtime RCDL |
| RF-DETR-Seg Nano (este empaquetado) | no disponible | 312x312, 80 clases COCO, mascaras 78x78 | 211 ms/inferencia en RK3588S (1 nucleo); IoU 0.994 frente a float | Apache-2.0 | `.rnpu` en Hugging Face, runtime RCDL |
| RF-DETR Nano / Seg Nano originales (Roboflow) | no disponible | misma entrada, formato float | referencia float de la comparacion anterior | Apache-2.0 | GitHub de Roboflow y paquete `rfdetr` |
| Detector COCO generico en `.rknn` (rknn-toolkit2) | no disponible | variable | no disponible | depende del modelo | ecosistema Rockchip estandar |

## Limitaciones y advertencias

- Solo ejecuta en NPU Rockchip RK3588/RK3588S con el runtime de RCDL; no hay builds `.rknn` ni ONNX en el repositorio, asi que no es portable a otras plataformas sin recompilar.
- El umbral `conf_thresh` es el unico filtro: al no haber NMS pueden aparecer detecciones duplicadas o solapadas que en otros detectores se suprimirian.
- La imagen se estira al cuadrado de entrada (no letterbox); pasar frames con otra relacion de aspecto tal cual, sin preprocesar, o el modelo vera una geometria distinta a la de entrenamiento.
- Las clases se devuelven como indices COCO contiguos tras remapear los 91 slots originales; si se desactiva el mapeo hay que gestionar los identificadores sin usar.
- Las mascaras se almacenan solo dentro de la caja de cada query (`mask_x0`, `mask_y0`, `mask_w`, `mask_h`); no son mascaras de imagen completa.
- El rendimiento depende del governor de CPU; medir con `schedutil` da cifras pesimistas y no representativas.
- Modelo de vision sin capacidades de lenguaje: no hay soporte multilingue, tool calling ni razonamiento; los sesgos relevantes son los del dataset COCO (clases y distribucion de objetos limitadas a 80 categorias).
- Riesgo de alucinacion en el sentido de detecciones falsas por encima del umbral; conviene calibrar `conf_thresh` por caso de uso.
- Licencia Apache-2.0 en codigo y pesos (incluido DINOv2), lo que permite uso comercial y redistribucion; verificar aun asi las condiciones del runtime RCDL para despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-rf-detr
- Repositorio de RCDL: https://github.com/ruisv/rcdl
- Documentacion del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- RF-DETR original (Roboflow): https://github.com/roboflow/rf-detr
- Paquete `rfdetr` (exportacion): no disponible como enlace directo en la informacion proporcionada
- Espejo conda de RCDL: https://mirrors.ruis.ai/conda
