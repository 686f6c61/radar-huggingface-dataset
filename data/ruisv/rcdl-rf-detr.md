# ruisv/rcdl-rf-detr

## Resumen

RCDL RF-DETR es un paquete de modelos precompilados de deteccion de objetos e segmentacion de instancias derivados de RF-DETR Nano y RF-DETR-Seg Nano de Roboflow, empaquetados en formato `.rnpu` para la NPU del SoC Rockchip RK3588 y RK3588S. El autor es ruisv, que distribuye estos pesos a traves de la libreria RCDL, un framework C++17/Python que controla la NPU, la RGA y la VPU de estas placas como un pipeline de copia cero. A diferencia del flujo habitual, no requiere exportacion a ONNX ni conversion con rknn-toolkit2: los ficheros `.rnpu` los genera directamente el compilador de la NPU de RCDL y se ejecutan con su propio runtime, que habla con el driver `rknpu` del kernel.

El modelo resuelve la deteccion y segmentacion sobre hardware de borde de bajo consumo (placas con RK3588S o RK3588), con un backbone DINOv2 y arquitectura DETR, entrenado sobre COCO con 80 clases. Incluye dos variantes: un detector de 384x384 con 300 consultas y un segmentador de 312x312 con 100 consultas y mascaras de 78x78, ambos en fp16 y con normalizacion ImageNet integrada en el binario. La relevancia practica esta en que permite ejecutar RF-DETR sin NMS a ~130 ms por inferencia en un solo nucleo NPU, con F1 de 0,983 frente al modelo float ONNX en deteccion y 0,988 en segmentacion.

Todos los pesos tienen licencia Apache-2.0, incluido el backbone DINOv2, lo que permite redistribucion y uso comercial sin restricciones adicionales relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (RF-DETR Nano / RF-DETR-Seg Nano) con backbone DINOv2, sin NMS, con capa de atencion deformable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 384x384 (detector) y 312x312 (segmentador) |
| Tipos de cuantizacion | fp16 (unico formato publicado, compilado a `.rnpu`) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | Apache-2.0 (codigo y pesos, incluido el backbone DINOv2) |
| Formato de pesos | `.rnpu` (Npu compiler de RCDL; no se distribuye `.rknn`, ONNX ni safetensors) |

Ficheros publicados:

| Fichero | Tarea | Entrada | Consultas | Tamano |
|---|---|---|---|---|
| `rfdetr_nano_384_fp16.rnpu` | Deteccion, 80 clases COCO | 384x384 RGB, estirada | 300 | 186,3 MB |
| `rfdetr_seg_nano_312_fp16.rnpu` | Segmentacion de instancias, 80 clases COCO | 312x312 RGB, estirada | 100 (mascara 78x78 por consulta) | 81,3 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es RF-DETR en su variante Nano: un modelo tipo DETR con backbone DINOv2, entrenado por Roboflow sobre COCO. El modelo produce por consulta una caja (cx, cy, w, h normalizados en 0..1) y un logit por categoria COCO; cada par (consulta, clase) cuya sigmoide supera el umbral se considera deteccion, sin supresion por NMS. La variante Seg Nano anade, para cada consulta, una mascara de 78x78 logits que se reescala bilinealmente a la imagen y se recorta a la caja asociada.

El entrenamiento del modelo original no se detalla en la model card, salvo que procede de los modelos upstream de Roboflow entrenados con el paquete `rfdetr` (exportados con `opset_version=17`). La compilacion a NPU la realiza el compilador de RCDL directamente a `.rnpu`, con normalizacion ImageNet mean/std embebida y entrada uint8 RGB. En la ejecucion, la atencion deformable del decodificador (GridSample) y los reshapes entre atencion por ventana y global se ejecutan en CPU, mientras que el resto del grafo corre en la NPU.

## Capacidades

- Deteccion de objetos en 80 clases COCO sobre imagenes RGB.
- Segmentacion de instancias con mascaras de 78x78 logits reescaladas a la imagen (variante Seg Nano).
- Decodificacion sin NMS: cada par (consulta, clase) con sigmoide por encima de `conf_thresh` se emite como deteccion.
- Salida en pixeles de la imagen fuente: cajas y mascaras devueltas por RCDL en coordenadas originales.
- Integral con pipeline de video: `det.process_frame(frame)` acepta frames decodificados por la VPU.
- Ejecucion en uno o en los tres nucleos NPU mediante `core=rcdl.NpuCore.ALL`.
- Mapeo opcional de identidades de categoria COCO a indices contiguos (`coco_category_ids=False` desactiva el mapeo).

## Casos de uso

- Vigilancia y conteo en tiempo real en placas RK3588S: el detector procesa 384x384 a ~132 ms por imagen en un nucleo NPU, lo suficiente para ~7 fps en un nucleo y tres veces mas con los tres nucleos habilitados.
- Deteccion de personas y vehiculos en videos de trafico: `det.process_frame(frame)` consume frames ya decodificados por la VPU, lo que evita copias extra y permite integrar el detector en pipelines de analitica vial en borde.
- Segmentacion de instancias para automatizacion industrial: el segmentador a 312x312 tarda ~214 ms por imagen y devuelve mascaras colocadas dentro de la caja, util para medir areas o contar unidades en linea de produccion.
- Robots moviles y drones con RK3588: al ser un modelo apache-2.0 redistribuible, se puede embeber en firmwares comerciales sin restricciones de licencia, con latencia predecible y sin dependencia de rknn-toolkit2.
- Sistemas de aforo y control de acceso: la combinacion de deteccion (1 autobus y 4 personas en `bus.jpg`) y segmentacion de personas permite contar transeuntes por instancia con mascaras precisas.
- Prototipado rapido en borde: cargar directamente los `.rnpu` con `rcdl.Engine` evita el flujo ONNX + conversion, reduciendo el tiempo de despliegue a la instalacion del paquete conda y la descarga de los dos ficheros.
- Analitica de imagen en kioscos y camaras IP: el modelo acepta imagenes RGB sin letterbox, por lo que se puede alimentar directamente con frames de camaras y devolver cajas en coordenadas fuente sin postprocesado adicional.

## Benchmarks y rendimiento

Latencia medida en RK3588S y RK3588 (un nucleo NPU, governor `performance`, proceso fijado a nucleos A76, mediana de 9 ejecuciones tras 1 segundo de warm-up):

| Modelo | Infer RK3588S | Tarea completa RK3588S | Infer RK3588 | Tarea completa RK3588 | Resultado en `bus.jpg` |
|---|---|---|---|---|---|
| RF-DETR Nano | 131,41 ms | 132,7 ms | 130,35 ms | 131,6 ms | 1 autobus, 4 personas |
| RF-DETR-Seg Nano | 211,42 ms | 214,4 ms | 210,16 ms | 213,0 ms | 5 instancias: 1 autobus, 4 personas |

Latencia en un RK3588 con los tres nucleos NPU y governors por defecto: 101 ms para RF-DETR Nano y 159 ms para RF-DETR-Seg Nano (frente a 130 y 209 ms en un solo nucleo).

Fidelidad frente a los modelos float ONNX sobre 20 imagenes COCO (entrada estirada, detecciones a score 0,5, emparejamiento por clase e IoU 0,5, umbral de confianza 0,5):

| Build | F1 frente a float | Diferencia mediana de score | Mascaras |
|---|---|---|---|
| RF-DETR Nano | 0,983 | 0,0014 | no aplica |
| RF-DETR-Seg Nano | 0,988 | no disponible | IoU medio de 0,994 frente a float |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K, etc.), dado que el modelo no es de lenguaje.

## Requisitos de hardware

- Plataforma obligatoria: Rockchip RK3588 o RK3588S. Los `.rnpu` no son portables a otras NPU ni a GPU.
- VRAM/RAM: no disponible de forma explicita. Los ficheros ocupan 186,3 MB (detector) y 81,3 MB (segmentador) en disco, ambos en fp16.
- GPU recomendadas: no aplica; el modelo no se ejecuta en GPU. Requiere NPU Rockchip del SoC.
- Cabida en GPU de consumo: no aplica.
- Opciones de despliegue: runtime de RCDL 0.3.1 o superior, instalable desde conda (`-c https://mirrors.ruis.ai/conda -c conda-forge rcdl`) en linux-aarch64. No es compatible con vLLM, llama.cpp, Ollama, TGI ni con rknn-toolkit2/librknnrt.
- Latencia y throughput estimados: ~130 ms por imagen en un nucleo NPU para el detector, ~210 ms para el segmentador, ~101 y ~159 ms respectivamente usando los tres nucleos. El requisito de medir bajo governor `performance` es explicito, ya que `schedutil` degrada los resultados al reducir la frecuencia de CPU durante las esperas de NPU.

## Comparativa con modelos similares

| Modelo | Entorno de ejecucion | Entrada | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCDL RF-DETR Nano (este) | NPU RK3588/3588S via RCDL | 384x384 (det), 312x312 (seg) | ~130 ms (1 nucleo), ~101 ms (3 nucleos) | Apache-2.0 | Hugging Face, descarga directa |
| RF-DETR Nano (upstream Roboflow) | GPU / CPU generic (PyTorch, ONNX) | configurable | no disponible | Apache-2.0 | GitHub de Roboflow y Via rfdetr |
| RF-DETR-Seg Nano (upstream Roboflow) | GPU / CPU generic (PyTorch, ONNX) | configurable | no disponible | Apache-2.0 | GitHub de Roboflow |

La comparativa estricta con otros modelos de deteccion para NPU Rockchip (YOLO exportado a `.rknn`, por ejemplo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en RK3588 y RK3588S con el runtime de RCDL; no hay versiones para GPU, CPU de escritorio ni otras NPU.
- No hay NMS: el umbral `conf_thresh` es el unico filtro, y se aplica por par (consulta, clase), lo que puede producir detecciones redundantes si el umbral es bajo.
- La imagen se estira a cuadrado (384x384 o 312x312), no se hace letterbox; imagenes muy alargadas sufren distorsion geometrica. Hay que pasar el frame tal cual para replicar el entrenamiento.
- Las mascaras de Seg Nano se almacenan solo en la parte positiva dentro de la caja asociada (`mask_x0`, `mask_y0`, `mask_w`, `mask_h`), no como mascara de imagen completa.
- Las clases se devuelven como indices COCO contiguos tras el mapeo de RCDL desde los 91 slots del head (11 sin uso). Desactivar `coco_category_ids` cambia el comportamiento.
- La precision se degrada fuera del governor `performance`: con `schedutil` la CPU baja de frecuencia mientras espera la NPU y los benchmarks alternos NPU/CPU empeoran.
- Al ser un modelo especifico para 80 clases COCO y sin datos de idiomas, no cubre dominios personalizados ni deteccion de categorias fuera del vocabulario COCO.
- No se han publicado datos sobre sesgos, alucinaciones (no aplica al ser vision) ni evaluacion en datasets distintos de COCO.
- Requiere RCDL 0.3.1 o posterior; no es compatible con rknn-toolkit2 ni con ficheros `.rknn`.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-rf-detr
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion de la pila NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- RF-DETR upstream (Roboflow): https://github.com/roboflow/rf-detr
- Fichero de pesos detector: https://huggingface.co/ruisv/rcdl-rf-detr/resolve/main/rfdetr_nano_384_fp16.rnpu
- Fichero de pesos segmentador: https://huggingface.co/ruisv/rcdl-rf-detr/resolve/main/rfdetr_seg_nano_312_fp16.rnpu
