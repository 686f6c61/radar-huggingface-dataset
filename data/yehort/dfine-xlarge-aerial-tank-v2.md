# yehort/dfine-xlarge-aerial-tank-v2

## Resumen

D-FINE-xlarge Aerial Tank & Armored Vehicle Detector (v2) es un modelo de deteccion de objetos de la familia DETR, concretamente una instancia de la arquitectura D-FINE en su variante xlarge, ajustada por el autor yehort para detectar dos clases sobre imagenes aereas de dron: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado). El modelo parte de los pesos preentrenados `ustc-community/dfine-xlarge-coco` y reemplaza la cabeza de clasificacion para dos clases, entrenando sobre un dataset propio en formato COCO de 2.623 imagenes.

El problema que aborda es la deteccion especifica de vehiculos militares en imagery aerea de UAV, un dominio donde los detectores genericos COCO rinden por debajo de lo deseable por la diferencia de escala, angulo de vision y oclusion. El autor publica ademas una tabla comparativa completa frente a alternativas YOLO y RT-DETR sobre un conjunto de validacion fijo de 505 imagenes, lo que permite contextualizar su rendimiento.

Con 62,46 millones de parametros, es el miembro mas grande de la familia D-FINE evaluada en este benchmark. Su relevancia es acotada: se trata de un modelo de nicho, con licencia all-rights-reserved, cero descargas y sin soporte multilingue declarado, orientado a un caso de uso muy concreto de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (familia DETR, transformer con backbone xlarge) |
| Parametros totales | 62,46 M (62.694.494 segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | no disponibles (no aplica, modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

D-FINE es un detector de la familia DETR que emplea un backbone transformer y una cabeza de deteccion con refinamiento iterativo de cajas. En esta instancia se parte de los pesos `ustc-community/dfine-xlarge-coco` (el backbone xlarge mas grande de la familia) y se reinicializa la cabeza para dos clases. El ajuste fino se realizo con el `Trainer` de Hugging Face `transformers` durante 25 epocas, con `batch=4`, `lr=1.5e-5`, scheduler coseno, AdamW, `max_grad_norm=0.1` y precision fp32, sobre `dataset_v2_coco` (2.623 imagenes de entrenamiento) en una NVIDIA A100-SXM4-80GB.

El autor documenta dos incidencias de entrenamiento: un primer intento con `fp16=True` y `lr=5e-5` que divergio a NaN en el paso 241, y una interrupcion por reinicio de infraestructura en la epoca 9 que se reanudo desde checkpoint. El reintento con fp32, learning rate mas bajo y clipping estricto de gradiente elimino la divergencia. No se documentan tecnicas adicionales como decodificacion especulativa ni atencion lineal; el interes tecnico esta en el escalado del backbone D-FINE al tamano xlarge sobre un dataset pequeno y especifico.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con dos clases: `tank` y `armored_vehicle`.
- Localizacion de cajas delimitadoras (bounding boxes) con etiqueta de clase y puntuacion de confianza.
- Buen comportamiento en falsos positivos sobre negativos duros: 0 falsos positivos sobre 137 imagenes aereas de VisDrone a `conf=0.25`.
- Alta sensibilidad (recall) sobre objetivos concretos: recall@0.5 de 0,9455 para tanques en imagery UAV y 1,0000 para BMP-1.
- Exportacion a ONNX ademas de safetensors, lo que facilita el despliegue en runtimes no Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar fotogramas de un UAV y localizar carros de combate y vehiculos blindados, aprovechando su recall@0.5 de 0,9455 en tanques sobre imagery aerea.
- Analisis post-mision de imagenes capturadas: dado su mAP@50 de 0,9277, es adecuado para etiquetar automaticamente grandes volumenes de imagenes aereas y reducir el trabajo manual de analistas.
- Filtrado de falsos positivos en pipelines de reconocimiento: con 0 falsos positivos sobre 137 negativos duros de VisDrone a `conf=0.25`, sirve como segunda etapa de verificacion para descartar detecciones espurias.
- Monitorizacion de infraestructuras en zonas de conflicto: deteccion de concentraciones de vehiculos blindados en imagenes satelitales o de dron para alerta temprana, siempre dentro del marco legal aplicable.
- Investigacion en deteccion de objetivos militares: como baseline D-FINE xlarge en el benchmark publico del autor, util para comparar arquitecturas sobre el mismo conjunto de validacion de 505 imagenes.
- Despliegue en servidores con GPU para procesamiento por lotes: con 120,18 ms/imagen en A100 a batch=1, encaja en escenarios de analisis offline mas que en tiempo real embarcado.
- Generacion de datasets etiquetados: uso del modelo para preetiquetar imagenes aereas y acelerar la anotacion humana en proyectos de vision.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion fijo de 505 imagenes aereas del autor:

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,7374 |
| mAP@50 | 0,9277 |
| Tank AP@50 | 0,9164 |
| Armored Vehicle AP@50 | 0,9389 |
| UAV Tank Recall@0.5 | 0,9455 |
| BMP-1 Recall@0.5 | 1,0000 |
| Hard-Negative FP (conf=0.25) | 0/137 |
| Latencia A100 (batch=1) | 120,18 ms/imagen |

Comparativa dentro de la familia publicada por el autor (mismo benchmark):

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-xlarge-v2 (este) | 62,46 | 0,7374 | 0,9277 | 120,18 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 46,61 |
| dfine-medium-v2 | 19,44 | 0,7146 | 0,9170 | 42,24 |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | 39,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 62,46 M de parametros en fp32 el peso ronda los 250 MB, por lo que la VRAM necesaria es modesta (tipicamente por debajo de 2 GB incluyendo activaciones a resolucion 640).
- GPU recomendadas: A100-SXM4-80GB es la plataforma de referencia del autor; cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar inferencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se han publicado mediciones especificas en estas tarjetas.
- Opciones de despliegue: `transformers` (pipeline object-detection), ONNX Runtime para los pesos ONNX, y potencialmente TensorRT o vLLM no aplica (no es un modelo de lenguaje).
- Latencia y throughput: 120,18 ms/imagen en A100 a batch=1 segun el autor; no se han publicado cifras para otras GPU ni para ejecucion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50-95 | mAP@50 | Licencia | Notas |
|---|---:|---:|---:|---|---|
| dfine-xlarge-v2 (este) | 62,46 M | 0,7374 | 0,9277 | all-rights-reserved | Mayor backbone D-FINE; 120,18 ms/img en A100 |
| rfdetr-large-v2 | 33,62 M | 0,7868 | 0,9493 | no disponible | Mejor mAP del benchmark; 16,43 ms/img en A100 |
| rtdetrv2-r50-v2 | 42,73 M | 0,7370 | 0,9359 | no disponible | Rendimiento casi identico con menos parametros y menor latencia |
| dfine-medium-v2 | 19,44 M | 0,7146 | 0,9170 | no disponible | Un tercio de parametros, mAP solo 0,02 inferior |

El dato mas relevante de la comparativa es que el escalado a xlarge apenas mejora a `dfine-medium-v2` (0,7374 frente a 0,7146 de mAP@50-95) mientras triplica el numero de parametros y la latencia, y queda por debajo de `rfdetr-large-v2` tanto en precision como en velocidad.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial ni redistribucion sin autorizacion expresa del autor; contactar con `yehor.tereshchenko@outlook.com`.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`); no es un detector generico.
- Dataset de entrenamiento pequeno (2.623 imagenes) y de procedencia no detallada, lo que limita la generalizacion a otras condiciones de iluminacion, sensores o geografias.
- Riesgo de alucinacion en el sentido de falsos positivos sobre objetos con silueta similar (vehiculos civiles grandes, maquinaria); el autor reporta 0 falsos positivos sobre 137 negativos duros, pero es una muestra acotada.
- Latencia alta para tiempo real embarcado: 120,18 ms/imagen en A100 implica unos 8 FPS a batch=1, insuficiente para video en dron en tiempo real sin optimizacion adicional.
- Sin informacion sobre sesgos demograficos o geograficos; al ser un modelo de deteccion visual, el sesgo relevante es el de composicion del dataset (tipos de vehiculo, paises, condiciones de captura).
- Uso dual: la deteccion de vehiculos militares tiene aplicaciones sensibles; el usuario debe verificar el cumplimiento de la normativa aplicable en su jurisdiccion.
- No se han publicado evaluaciones independientes; todos los benchmarks proceden del propio autor.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/dfine-xlarge-aerial-tank-v2
- Pesos base: https://huggingface.co/ustc-community/dfine-xlarge-coco
- Contacto del autor: yehor.tereshchenko@outlook.com
