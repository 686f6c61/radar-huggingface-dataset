# SonNX24042005/fringerprint-pad

## Resumen

El repositorio `SonNX24042005/fringerprint-pad` publica tres modelos de deteccion de ataques de presentacion (PAD, *presentation attack detection*) sobre huellas dactilares, empaquetados en formato TorchScript FP32 y cargables directamente con `torch.jit.load` sin necesidad de codigo de definicion de arquitectura. El autor es SonNX24042005 y el repositorio tiene un tamano de 0,1 GB, con 0 descargas y 0 likes en el momento de la consulta. La tarea es una clasificacion binaria de imagen: `0 = live` (huella genuina) y `1 = spoof` (huella falsificada).

El paquete incluye dos variantes de DenseNet-121 (una RGB de 3 canales y otra en escala de grises de 1 canal) y un estudiante MobileNetV3-Large destilado por conocimiento desde el DenseNet-121 en escala de grises, con un esquema de cinco vistas (`adaptive_multipatch`) y Mixup. Ademas se aportan scripts de preprocesado (`preprocess_gray.py`) e inferencia (`infer_pt.py`), un `manifest.json` con la especificacion de tensores y un fichero `SHA256SUMS` para verificar integridad.

La relevancia actual reside en la optimizacion de latencia para despliegue en el borde: el autor propone dos configuraciones en cascada (una hibrida MobileNetV3 + DenseNet-121 y otra solo con MobileNetV3) que reducen el coste computacional manteniendo la precision, con mediciones reales sobre Jetson 4 y comparativas frente a la version original de cinco recortes. Es un caso practico de destilacion de conocimiento aplicada a anti-spoofing biometrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: DenseNet-121 (profesor y variantes RGB/gris) y MobileNetV3-Large (estudiante destilado) |
| Parametros totales | no disponible (el repositorio indica tamanos de fichero: 27,78 MB, 27,76 MB y 16,64 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | TorchScript FP32; el autor reporta conversion a TensorRT FP16 y ONNX Runtime CPU para benchmarks de velocidad |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | TorchScript `.pt` (FP32), cargable con `torch.jit.load`; tambien TensorRT FP16 y ONNX Runtime |
| Entrada | `[B, 3, 224, 224]` RGB (DenseNet-121 RGB) y `[B, 1, 224, 224]` gris `[0, 1]` (DenseNet-121 gris y MobileNetV3) |
| Salida | 2 clases: `0 = live`, `1 = spoof` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo principal es un DenseNet-121 afinado con la estrategia L2-SP (`s1_l2sp_replay`) sobre entradas RGB de 224x224, del que se deriva una version en escala de grises de un solo canal (`B1_gray01_pil`) con normalizacion dentro del grafo. El estudiante es un `mobilenetv3_large_100` entrenado por destilacion de conocimiento desde los logits suaves de cinco vistas del DenseNet-121 en gris, sobre el conjunto `clean_train`, con pesos de equilibrio por `(year, sensor, label)`. La seleccion de checkpoint se hace maximizando `macro_acc * 0.5 + macro_auc` sobre el conjunto de calibracion `cal_all` (5.352 imagenes separadas del test).

Los hiperparametros del estudiante son: 40 epocas, `batch_size = 128`, AdamW con `lr = 4e-4` y `weight_decay = 5e-4`, cosine annealing, temperatura `T = 4.0`, `alpha_kd = 0.92`, `beta_margin = 0.10`, `CE label_smoothing = 0.02` y Mixup con `Beta(0.25, 0.25)`, con distribucion uniforme de las cinco vistas `[0, 1, 2, 3, 4]` y `best_epoch = 38`. La innovacion destacable es el sistema de cinco vistas `adaptive_multipatch`: `v0 (fg_square)` recorta el bounding box Otsu y lo redimensiona a 224x224; `v1 (c_224)` recorta 224x224 alrededor del centroide Otsu; `v2 (c_288)` recorta 287 px (224 x 1,28) alrededor del centroide; `v3 (c_192)` y `v4 (c_tight)` anaden dos vistas de detalle. Las imagenes con relacion de aspecto `max(H, W) / min(H, W) > 2,0` usan cinco ventanas deslizantes a lo largo del eje principal.

El preprocesado rapido `fast_cv2` decodifica en gris con OpenCV, submuestrea el lado largo a 256 px para estimar el bounding box Otsu y mapea las coordenadas de vuelta a la imagen original antes del resize bilineal con PIL; existe un modo `exact_pil` para replicar exactamente el pipeline de entrenamiento. Las dos configuraciones propuestas son: (1) hibrida `hybrid_mnv3_5v_mix_to_teacher5_t15`, que ejecuta el MobileNetV3 en la vista `v2` y solo invoca el DenseNet-121 gris con las cinco vistas cuando `0,15 < p1 < 0,85`; y (2) `track2_cascade_mnv3_5v_mix_v2_to_v012_t15`, que usa solo el MobileNetV3, ejecuta `v2` y, en la misma banda de incertidumbre, anade `(v0, v1)` reutilizando el bounding box y promedia los logits de las tres vistas.

## Capacidades

- Clasificacion binaria de imagenes de huella dactilar en `live` frente a `spoof` (deteccion de ataques de presentacion).
- Procesamiento de imagenes en RGB (DenseNet-121 RGB) y en escala de grises de un canal (DenseNet-121 gris y MobileNetV3).
- Extraccion de caracteristicas sobre recortes multiples mediante el esquema de cinco vistas `adaptive_multipatch`.
- Inferencia sin codigo de definicion de arquitectura gracias al formato TorchScript (`torch.jit.load`).
- Ejecucion en cascada con salida temprana para reducir el coste medio por imagen.
- Conversion a TensorRT FP16 y ONNX Runtime CPU para despliegue acelerado.
- Verificacion de integridad de pesos mediante `SHA256SUMS`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Autenticacion biometrica en dispositivos de acceso: el modelo clasifica en tiempo real si la huella presentada al sensor es genuina o una falsificacion (goma, gelatina, impresion), integrándose en el pipeline del lector antes de la verificacion de identidad.
- Control de fronteras y verificacion documental: la variante en escala de grises procesa capturas de sensores opticos y capacitivos de distintos anos y fabricantes, lo que permite desplegarla sobre lectores heterogeneos sin recalibrar el preprocesado.
- Despliegue en el borde sobre hardware embebido: la configuracion `track2_cascade` con MobileNetV3 reduce el coste por imagen y esta medida sobre Jetson 4 con TensorRT FP16, lo que la hace adecuada para terminales con recursos limitados.
- Filtrado previo en sistemas de verificacion masiva: la salida temprana de la cascada (el autor reporta una tasa de activacion de la segunda capa de entre el 5,66 % y el 10,88 % segun el conjunto) permite descartar rapidamente la mayoria de las imagenes y reservar el modelo pesado para los casos ambiguos.
- Auditoria de calidad de sensores: comparando las tasas de deteccion sobre `LivDet 09-13`, `LivDet 15` y `LayerStack V10` se puede evaluar la robustez de un sensor concreto frente a distintos materiales de ataque.
- Investigacion en anti-spoofing biometrico: los pesos TorchScript y el manifiesto con la especificacion de tensores sirven como linea base reproducible para experimentos de destilacion y cascadas.
- Integracion en pipelines de control de acceso fisico: el modelo se puede invocar desde un servicio Python que cargue el `.pt` con `torch.jit.load` y exponga la probabilidad de `spoof` a un motor de decisiones.

## Benchmarks y rendimiento

Resultados de precision reportados por el autor sobre 42.808 imagenes de test y 5.352 de calibracion:

| Modelo / configuracion | Preprocesado | `cal_all` (5.352) | LivDet 09-13 (29.892, ACER) | LivDet 15 (10.443, ACER) | LayerStack V10 (2.473, Gel / WG) |
|---|---|---|---|---|---|
| Original 5-crop (DenseNet-121 `s1_l2sp_replay` / `B1_gray01`) | `exact_pil` | 98,90 % | 97,01 % (3,00 %) | 99,08 % (0,96 %) | 98,18 % (96,0 % / 94,8 %) |
| Propuesta 1: hibrida (`kd_mnv3_5v_mix` -> `B1_gray01` 5-crop, `[0,15, 0,85]`) | `fast_cv2` | 98,93 % | 97,35 % (2,66 %) | 98,68 % (1,41 %) | 98,58 % (97,6 % / 96,0 %) |
| Propuesta 2: cascada Track 2 (`kd_mnv3_5v_mix` `v2` -> `v012`, `[0,15, 0,85]`) | `fast_cv2` | 99,16 % | 97,47 % (2,54 %) | 97,86 % (2,30 %) | 97,94 % (98,8 % / 94,8 %) |

Con `--preprocess exact_pil`, la propuesta 2 alcanza `cal_all = 99,20 %`, `LivDet 09-13 = 97,53 %`, `LivDet 15 = 97,88 %`, `LayerStack V10 = 98,10 %` y `204/210 = 97,14 %` sobre Jetson. La tasa de activacion de la segunda capa de la propuesta 1 es del 5,66 % en `cal_all`, 9,21 % en `LivDet 09-13`, 6,88 % en `LivDet 15` y 10,88 % en `LayerStack V10`.

En velocidad sobre Jetson 4 (n = 210 imagenes de `LayerStack V10`, TensorRT FP16 y ONNX Runtime CPU), el autor reporta para la version original 5-crop un tiempo de preprocesado medio de 31,68 ms, 133,78 ms de GPU y 169,56 ms extremo a extremo (mediana 169,96 ms, p95 173,13 ms), con 5,90 imagenes/s. La informacion proporcionada se interrumpe en la columna de aceleracion frente al original, por lo que no se dispone del resto de cifras de esa tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de fichero, el DenseNet-121 ronda los 27,8 MB en FP32 y el MobileNetV3 unos 16,6 MB, por lo que la inferencia en FP32 cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: el autor mide sobre Jetson 4 con TensorRT FP16; por tamano, cualquier RTX 3060/4060 o superior puede ejecutar los modelos, y A100/H100 no son necesarias para este tipo de CNN.
- Cabe en GPU consumer: si, tanto el MobileNetV3 como el DenseNet-121 en FP32 y en FP16.
- Opciones de despliegue: `torch.jit.load` en PyTorch, TensorRT FP16, ONNX Runtime CPU; el autor no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: en Jetson 4 con TensorRT FP16, la version original 5-crop tarda 169,56 ms extremo a extremo y procesa 5,90 imagenes/s; las cifras de las dos configuraciones propuestas no estan completas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-121 original 5-crop (incluido en este repo) | no disponible (27,78 MB en FP32) | Imagen 224x224, 5 vistas | 99,08 % en LivDet 15; 98,90 % en `cal_all` | no disponible | Incluido en el repositorio |
| Propuesta 1 hibrida (este repo) | no disponible | Imagen 224x224, cascada MobileNetV3 + DenseNet-121 | 98,68 % en LivDet 15; 97,35 % en LivDet 09-13 | no disponible | Incluido en el repositorio |
| Propuesta 2 cascada Track 2 (este repo) | no disponible | Imagen 224x224, solo MobileNetV3 | 97,86 % en LivDet 15; 97,47 % en LivDet 09-13 | no disponible | Incluido en el repositorio |

No se dispone de datos de otros modelos de PAD de huella dactilar en la informacion proporcionada para establecer una comparativa externa; se indica "no disponible".

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de desplegarlo en produccion.
- El modelo esta entrenado para huellas dactilares y no es transferible a otras modalidades biometricas (cara, iris, palma) sin reentrenamiento.
- La precision depende del preprocesado: el modo `fast_cv2` no replica exactamente el pipeline de entrenamiento y el autor recomienda `exact_pil` para maxima fidelidad; las diferencias entre ambos modos se reflejan en los benchmarks.
- El rendimiento varia de forma notable entre conjuntos: la propuesta 2 baja del 99,16 % en `cal_all` al 97,86 % en LivDet 15 y al 97,94 % en LayerStack V10, lo que sugiere sensibilidad al dominio del sensor.
- La banda de incertidumbre `[0,15, 0,85]` deja casos ambiguos que activan la segunda capa; en LayerStack V10 la activacion llega al 10,88 %, lo que incrementa la latencia media en ese dominio.
- Riesgo de falsos negativos ante materiales o tecnicas de ataque no representados en el entrenamiento (generalizacion limitada a los datasets LivDet y LayerStack).
- No hay informacion sobre sesgos demograficos, de tono de piel o de calidad de imagen; conviene validar sobre la poblacion y los sensores objetivo antes de un despliegue real.
- El repositorio tiene 0 descargas y 0 likes, y el autor no aporta una model card en un idioma distinto del vietnamita, lo que limita la revision independiente.
- No se han publicado resultados de benchmarks de terceros que validen de forma independiente las cifras del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SonNX24042005/fringerprint-pad
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
