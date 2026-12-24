# sanjithkarthik/aavin-detr-nano-544

## Resumen
Aavin RF-DETR Nano 544 (`sanjithkarthik/aavin-detr-nano-544`) es un modelo de deteccion de objetos orientado a la inspeccion automatizada de lineas transportadoras en plantas lacteas. Lo desarrolla el usuario `sanjithkarthik` dentro del sistema Aavin Aalumaai y esta pensado para ser desplegado en camaras CCTV de 5 MP que graban bolsas de leche envasada y cajas de plastico sobre cintas transportadoras.

El modelo sigue la arquitectura RF-DETR Nano (backbone DINOv2 con atencion deformable y decodificador DETR) con una resolucion de entrada fija de 544x544 pixeles. Distingue siete clases: cinco variantes de bolsa de leche (Blue 200 ml, Blue 500 ml, Gold 500 ml, Red 500 ml y Red 1000 ml) y dos tipos de caja exterior (`Blue_Crater` y `Orange_Crater`), lo que permite verificar la capacidad estandar de 12 litros por caja.

Su relevancia practica esta en que se distribuye como paquete ONNX autocontenido (Opset 17) que funciona en CPU, GPU y DirectML sin depender de PyTorch ni CUDA en tiempo de ejecucion, con una latencia declarada de 20,57 ms (~48,6 FPS) sobre DirectML. El repositorio, de 0,4 GB, no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano: backbone DINOv2 + atencion deformable + decodificador DETR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 544x544 pixeles) |
| Tipos de cuantizacion | no disponible (el ONNX se distribuye en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (licencia personalizada; uso previsto bajo el Department of Dairy Development, Government of Tamil Nadu) |
| Formato de pesos | ONNX (`model/rfdetr-nano-544.onnx`, Opset 17) y checkpoints PyTorch (`checkpoint_best_total.pth`, `checkpoint_best_ema.pth`) |

Detalles adicionales de la interfaz del modelo:

| Aspecto | Valor |
|---|---|
| Tensor de entrada | `input.1`, `[1, 3, 544, 544]`, float32, NCHW, RGB escalado `[0.0, 1.0]`, normalizacion ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`) |
| Tensor de salida `dets` | `[1, 300, 4]`, cajas normalizadas `[cx, cy, w, h]` en `[0.0, 1.0]` |
| Tensor de salida `labels` | `[1, 300, 8]`, logits brutos para las clases 0-6 y ranura de fondo 7 |
| Clases | 7 (`Blue_Crater`, `Orange_Crater`, `Purple_Packet`, `Purple_Packet_200`, `Red_Packet`, `Red_Packet_500`, `Yellow_Packet`) |
| Hardware de entrenamiento | NVIDIA GeForce RTX 5060 Ti (16 GB VRAM) |
| Tamano del repositorio | 0,4 GB |
| Fecha de entrenamiento | 2026-12-17 |

## Arquitectura y entrenamiento
El modelo combina un backbone de vision DINOv2 con atencion deformable y un decodificador propio de la familia DETR, en la variante compacta RF-DETR Nano. La entrada se fija a 544x544 pixeles RGB con normalizacion ImageNet y la salida emite hasta 300 detecciones por imagen, con cajas en coordenadas normalizadas y una matriz de 8 logits por deteccion (7 clases mas ranura de fondo).

El entrenamiento se realizo el 17 de diciembre de 2026 sobre el dataset `sanjithkarthik/aavin-detr-nano-544-dataset`, compuesto por 1.141 imagenes de CCTV de 5 MP anotadas en 7 clases. El autor no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables a un detector). El repositorio conserva dos checkpoints PyTorch: `checkpoint_best_total.pth` (seleccionado por perdida total y mAP) y `checkpoint_best_ema.pth` (pesos con media movil exponencial). La exportacion a ONNX con Opset 17 es el artefacto principal de despliegue, y la salida se define sobre un tensor con nombre y unas dimensiones fijas.

Una peculiaridad relevante es la regla de negocio codificada en `metadata/class_labels.yaml`: cada variante de bolsa tiene asociada una capacidad de caja de 12 litros (24 bolsas de 500 ml, 60 bolsas de 200 ml o 12 bolsas de 1 litro), y cada caja exterior cuenta como una unidad contenedora.

## Capacidades
- Deteccion de objetos en imagenes fijas de 544x544, hasta 300 cajas por imagen.
- Clasificacion de cinco variantes de bolsa de leche: Blue 200 ml (MRP 10 INR), Blue 500 ml (22 INR), Gold 500 ml (28 INR), Red 500 ml (34 INR) y Red 1000 ml (68 INR).
- Deteccion de cajas de plastico exteriores en dos variantes: `Blue_Crater` y `Orange_Crater`.
- Verificacion implicita de la capacidad de caja de 12 L a traves del recuento por clase.
- Inferencia autonoma en ONNX Runtime sobre CPU, GPU o DirectML, sin necesidad de PyTorch ni CUDA.
- Script de inferencia autocontenido (`minimal_inference_example/run_inference_standalone.py`) con una imagen de ejemplo.
- No soporta tool calling, agentes, generacion de texto, vision generativa, audio ni capacidades multilingues: es un detector de objetos puro.

## Casos de uso
- Recuento automatico de bolsas en cinta transportadora: el modelo detecta cada bolsa por variante sobre fotogramas de camara CCTV de 5 MP y permite contar unidades por turno con las etiquetas de salida `labels` y `dets`.
- Verificacion de llenado de cajas de 12 litros: aplicando la regla de capacidad del YAML (24 bolsas de 500 ml, 60 de 200 ml, 12 de 1 L), el detector comprueba si cada caja `Blue_Crater` u `Orange_Crater` cumple la carga esperada antes de sellarse.
- Control de mezcla de referencias en la misma linea: la discriminacion entre variantes Blue, Gold y Red permite detectar bolsas de un SKU empacadas en una caja destinada a otro, algo critico en plantas que comparten cinta.
- Inspeccion en planta con hardware sin GPU dedicada: al ejecutarse con ONNX Runtime sobre CPU o DirectML, encaja en mini-PC industriales junto a la camara sin necesidad de instalar CUDA.
- Monitorizacion en tiempo real a ~48 FPS: la latencia declarada de 20,57 ms en DirectML permite procesar flujos de CCTV a velocidad de fotograma en instalaciones de envasado.
- Deteccion de caja vacia o ausente en la linea: el autor reporta 0 falsos positivos sobre cajas vacias en el conjunto de test, lo que hace viable alertar de fotogramas sin producto.
- Trazabilidad y auditoria de expediciones: registrando las detecciones por fotograma con marca temporal se puede reconstruir la composicion de cada palet o envio.
- Base para clasificacion de calidad en camaras de 5 MP: al estar entrenado sobre ese tipo de imagen, es directamente reutilizable en instalaciones con el mismo tipo de camara sin recalibrar la escala de entrada.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test no visto "Aavin 5MP CCTV Dairy Conveyor Test Split" (158 imagenes, verificacion automatica desactivada, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,8926 (89,26 %) |
| mAP@50:95 | 0,6534 (65,34 %) |
| mAP@75 | 0,6937 (69,37 %) |
| mAR@500 | 0,7532 (75,32 %) |
| Precision | 0,8637 (86,37 %) |
| Recall | 0,8662 (86,62 %) |
| F1 | 0,8631 (86,31 %) |
| Crate Exact Frame Rate | 0,9732 (97,32 %) |
| Falsos positivos en cajas vacias | 0 |
| Latencia de inferencia (ONNX DirectML) | 20,57 ms (~48,6 FPS) |

El autor no publica comparaciones con otros modelos en los datos disponibles.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria del ONNX en float32 es del orden de cientos de megabytes, aunque el autor no da una cifra de VRAM.
- GPU recomendadas: no disponibles. El autor solo indica que el entrenamiento se hizo en una NVIDIA GeForce RTX 5060 Ti de 16 GB.
- GPU de consumo: el ONNX esta disenado para ejecutarse en CPU, GPU o DirectML, pero no se publican pruebas en tarjetas concretas de consumo.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o DirectML) es la via principal; el repositorio incluye un script de inferencia autocontenido. Tambien se ofrecen checkpoints PyTorch (`checkpoint_best_total.pth`, `checkpoint_best_ema.pth`) para reentrenamiento o inferencia con el stack de RF-DETR. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: 20,57 ms por imagen (~48,6 FPS) sobre ONNX DirectML segun el autor; el rendimiento en CPU no se detalla.
- Dependencias minimas del script de ejemplo: `onnxruntime`, `numpy` y `pillow`.

## Comparativa con modelos similares
No se han publicado comparaciones con modelos similares en la informacion disponible. Los datos del autor no incluyen resultados de RF-DETR Nano base, DETR, YOLO u otros detectores sobre el mismo conjunto de test, y no hay metricas de modelos de la misma categoria con las que contrastar las cifras declaradas.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aavin RF-DETR Nano 544 (este modelo) | no disponible | Fija 544x544 | mAP@50 0,8926 / mAP@50:95 0,6534 (test propio de 158 imagenes) | other | Hugging Face, ONNX + checkpoints PyTorch |
| RF-DETR Nano base | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detector generico DETR/DINOv2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detector generico YOLO | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Dominio muy cerrado: las 7 clases y el umbral de confianza estan calibrados para cinta transportadora lactea con camaras de 5 MP; el uso en otros escenarios exigira reentrenamiento o evaluacion previa.
- Metricas no verificadas: todos los resultados tienen `verified: false` en el model-index y proceden de un test split pequeno (158 imagenes), por lo que la varianza estadistica es alta.
- Entrada fija: solo admite imagenes de 544x544 con normalizacion ImageNet y rango `[0.0, 1.0]`; cualquier preprocesado distinto degrada los resultados.
- Especificacion de salida asumida: `dets` devuelve 300 cajas normalizadas y `labels` 8 logits con ranura de fondo en el indice 7; el consumidor debe aplicar el posprocesado (filtro por umbral y decodificacion de cajas) que no se incluye como parte del contrato del modelo.
- Licencia restrictiva: la licencia es "other" y el uso previsto es la implantacion en plantas de Aavin bajo el Department of Dairy Development, Government of Tamil Nadu; antes de un uso comercial fuera de ese marco hay que revisar los terminos exactos, que no se detallan en el repositorio.
- Riesgo de alucinacion en deteccion: se reportan 0 falsos positivos en cajas vacias en el conjunto de test, pero no hay datos sobre falsos positivos o negativos en otras condiciones de iluminacion, suciedad de lente, oclusion o superposicion de bolsas.
- Sesgos no documentados: el autor no describe la composicion demografica o de condiciones ambientales del dataset, por lo que se desconoce la robustez ante cambios de planta, camara o iluminacion.
- Adopcion incipiente: el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, sin evidencia externa de uso en produccion.
- Sin informacion sobre idioma, texto ni capacidades conversacionales: el modelo no procesa texto ni lenguaje.

## Enlaces
- Repositorio del modelo: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544
- Dataset de entrenamiento: https://huggingface.co/datasets/sanjithkarthik/aavin-detr-nano-544-dataset
- Archivo ONNX principal: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/model/rfdetr-nano-544.onnx
- Checkpoint de mejor perdida/mAP: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/model/checkpoint_best_total.pth
- Checkpoint EMA: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/model/checkpoint_best_ema.pth
- Metadatos del modelo: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/metadata/model_metadata.json
- Etiquetas de clases: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/metadata/class_labels.yaml
- Script de inferencia autonoma: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544/blob/main/minimal_inference_example/run_inference_standalone.py
- Paper, blog o demo adicionales: no disponibles
