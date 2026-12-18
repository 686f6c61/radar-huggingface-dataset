# sanjithkarthik/aavin-detr-nano-544

## Resumen

Aavin RF-DETR Nano 544 (`sanjithkarthik/aavin-detr-nano-544`) es un modelo de deteccion de objetos en imagenes desarrollado por el autor sanjithkarthik para la inspeccion automatizada de cintas transportadoras en plantas lacteas. Se trata de un RF-DETR de escala Nano con entrada de 544x544 pixeles, entrenado sobre metraje CCTV de 5 MP y orientado a la verificacion de packs de leche y cajas de 12 litros de la marca Aavin, dentro del sistema Aavin Aalumaai del Departamento de Desarrollo Lacteo del Gobierno de Tamil Nadu.

El modelo resuelve un problema de vision industrial muy concreto: identificar cinco variantes comerciales de leche envasada (Blue 200 ml, Blue 500 ml, Gold 500 ml, Red 500 ml y Red 1000 ml) y dos tipos de caja exterior (azul y naranja), permitiendo comprobar la capacidad estandar de 12 litros por caja en tiempo real. Su relevancia practica radica en que se distribuye como ONNX Opset 17 autonomo, sin dependencias de PyTorch ni CUDA en inferencia, lo que facilita su despliegue en equipos industriales modestos.

El repositorio ocupa 0,4 GB e incluye el ONNX, dos checkpoints de PyTorch (`checkpoint_best_total.pth` y `checkpoint_best_ema.pth`), metadatos de clases y un script de inferencia autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (backbone DINOv2 + atencion deformable + decodificador DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 544x544) |
| Tipos de cuantizacion | no disponible (se distribuye en float32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other (uso institucional para plantas lacteas Aavin; condiciones no detalladas) |
| Formato de pesos | ONNX (Opset 17) y PyTorch `.pth` |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tensor de entrada | `input.1`, forma `[1, 3, 544, 544]`, float32, NCHW, RGB escalado `[0.0, 1.0]`, normalizado ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`) |
| Tensores de salida | `dets` `[1, 300, 4]` en `[cx, cy, w, h]` normalizado; `labels` `[1, 300, 8]` logits crudos (clases 0-6, ranura 7 de fondo) |
| Numero de clases | 7 (+ fondo) |
| Hardware de entrenamiento | NVIDIA GeForce RTX 5060 Ti (16 GB VRAM) |
| Fecha de entrenamiento | 2026-12-17 |
| Libreria declarada | onnxruntime |

## Arquitectura y entrenamiento

El modelo sigue la familia RF-DETR (Real-Time DETR), que combina un backbone preentrenado DINOv2 con atencion deformable y un decodificador estilo DETR. La entrada se fija en 544x544 pixeles, lo que equilibra resolucion espacial y coste computacional en la escala Nano. La salida produce hasta 300 detecciones candidatas con cajas normalizadas y logits por clase, lo que permite filtrar por umbral de confianza en postprocesado.

El entrenamiento se realizo el 17 de diciembre de 2026 sobre una RTX 5060 Ti de 16 GB, con datos derivados de grabaciones CCTV de 5 MP en cintas transportadoras lacteas. La model card no detalla el numero de imagenes de entrenamiento, la composicion exacta del dataset, el regimen de aumentos ni si se aplicaron tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un detector). Se conservan dos checkpoints: el de mejor perdida total/mAP y el de pesos EMA. El conjunto de evaluacion es un split de test no visto de 158 imagenes.

## Capacidades

- Deteccion de objetos en imagenes con 7 clases especificas: `Blue_Crater`, `Orange_Crater`, `Purple_Packet`, `Purple_Packet_200`, `Red_Packet`, `Red_Packet_500` y `Yellow_Packet`.
- Identificacion de variantes comerciales de leche Aavin con su volumen y precio asociados (Blue 200 ml a 10 INR, Blue 500 ml a 22 INR, Gold 500 ml a 28 INR, Red 500 ml a 34 INR, Red 1000 ml a 68 INR).
- Verificacion de capacidad de caja de 12 litros: 24 packs de 500 ml, 60 packs de 200 ml o 12 packs de 1000 ml por contenedor.
- Inferencia sobre imagenes de CCTV de 5 MP redimensionadas a 544x544.
- Ejecucion en CPU, GPU o DirectML mediante ONNX Runtime, sin necesidad de PyTorch ni CUDA en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Inspeccion en linea de cintas transportadoras lacteas: el modelo procesa fotogramas CCTV a 544x544 y detecta cada pack y caja, permitiendo contar unidades por caja y validar la capacidad de 12 litros en tiempo real.
- Control de calidad por variante comercial: al distinguir las cinco referencias Aavin por color y tamano, se puede verificar que cada caja contiene la variante correcta y detectar mezclas o errores de envasado.
- Auditoria de inventario en planta: el recuento por clase y por caja alimenta sistemas de trazabilidad y conciliacion de stock con los datos de produccion.
- Deteccion de cajas vacias o mal formadas: la model card reporta 0 falsos positivos en cajas vacias y una tasa de acierto exacto de caja del 97,32 %, lo que lo hace apto para alertas de linea.
- Despliegue en equipos industriales sin GPU dedicada: al ejecutarse como ONNX con CPUExecutionProvider o DirectML, puede integrarse en PCs de planta o dispositivos embebidos con Windows.
- Monitorizacion de multiples lineas desde un unico servidor: con ~48,6 FPS en DirectML, un solo equipo puede atender varias camaras si se reparte la carga por turnos de fotogramas.
- Generacion de datasets etiquetados: los checkpoints PyTorch permiten reentrenar o ajustar el modelo a nuevas variantes o formatos de caja usando el ONNX como base de preetiquetado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test no visto "Aavin 5MP CCTV Dairy Conveyor Test Split" (158 imagenes). Todos los valores figuran como no verificados (`verified: false`) en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 | 0,8926 |
| mAP@50:95 | 0,6534 |
| mAP@75 | 0,6937 |
| mAR@500 | 0,7532 |
| Precision | 0,8637 |
| Recall | 0,8662 |
| F1 | 0,8631 |
| Tasa de acierto exacto de caja | 0,9732 |
| Falsos positivos en cajas vacias | 0 |
| Latencia de inferencia (ONNX DirectML) | 20,57 ms (~48,6 FPS) |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros detectores en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo se distribuye en float32 y el repositorio completo ocupa 0,4 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el autor entreno en una RTX 5060 Ti de 16 GB y reporta latencia de 20,57 ms con DirectML.
- Cabe en GPU de consumo: si, al ser un RF-DETR Nano con entrada 544x544 y pesos en float32 de baja huella; cualquier GPU con soporte DirectML o CUDA deberia poder ejecutarlo.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider, CUDAExecutionProvider o DirectMLExecutionProvider; los checkpoints `.pth` permiten reentrenamiento con PyTorch.
- Latencia y throughput estimados: ~20,57 ms por imagen (~48,6 FPS) en DirectML segun el autor; no se reportan cifras para CPU ni para CUDA.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores (por ejemplo, variantes de RF-DETR de mayor escala, YOLO o DETR clasico). La model card solo documenta el rendimiento del propio modelo en su dataset especifico, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aavin RF-DETR Nano 544 | no disponible | 544x544 | other | Hugging Face (ONNX + PyTorch) |
| RF-DETR Nano generico | no disponible | 544x544 | no disponible | no disponible en esta ficha |
| Alternativas YOLO/DETR | no disponible | no disponible | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Modelo altamente especializado: solo reconoce 7 clases concretas de packs y cajas Aavin; no es un detector generico y fallara en objetos fuera de su dominio.
- Entrenado con metraje CCTV de 5 MP de una planta concreta; el rendimiento puede degradarse con cambios de iluminacion, angulo de camara, distancia o condiciones de la cinta distintas a las de entrenamiento.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (`verified: false`); el split de test es pequeno (158 imagenes).
- La licencia es "other" y la model card indica que el modelo se desarrollo para plantas lacteas Aavin bajo autoridad del Departamento de Desarrollo Lacteo del Gobierno de Tamil Nadu; no se detallan condiciones de uso comercial fuera de ese contexto, por lo que debe consultarse antes de cualquier despliegue externo.
- Riesgo de alucinacion en el sentido de falsos positivos o clasificaciones erroneas cuando la imagen esta desenfocada, ocluida o con packs parcialmente visibles; el autor reporta 0 falsos positivos en cajas vacias, pero no se documentan otras condiciones adversas.
- No es un modelo de lenguaje ni multimodal: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- La entrada esta fijada a 544x544 con normalizacion ImageNet; usar otra resolucion o preprocesado distinto al especificado invalida los resultados.
- El umbral de confianza y el postprocesado de las 300 detecciones candidatas no se documentan en detalle; es responsabilidad del integrador fijar umbrales adecuados para su linea de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanjithkarthik/aavin-detr-nano-544
- Modelo ONNX en el repositorio: `model/rfdetr-nano-544.onnx`
- Checkpoints PyTorch: `model/checkpoint_best_total.pth` y `model/checkpoint_best_ema.pth`
- Metadatos: `metadata/model_metadata.json`, `metadata/class_labels.yaml`
- Ejemplo de inferencia: `minimal_inference_example/run_inference_standalone.py`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
