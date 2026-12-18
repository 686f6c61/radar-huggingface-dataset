# subi2288/basketball-dfine-s-1280x736-onnx

## Resumen

`basketball-dfine-s-1280x736-onnx` es un modelo de deteccion de objetos basado en D-FINE-Small, afinado por el usuario `subi2288` para escenas de baloncesto indoor y exportado a ONNX con pesos en FP16. Detecta tres clases: balon (`ball`), aro (`rim`) y persona (`person`), con salida de hasta 300 detecciones por fotograma en formato `cx, cy, w, h` normalizado.

Su principal aportacion tecnica es el mantenimiento de la relacion de aspecto 16:9 nativa (`1280 × 736`) en lugar del reescalado cuadrado habitual (`960 × 960`). Con un recuento de pixeles casi identico (`0.94M` frente a `0.92M`), la resolucion horizontal del balon aumenta un `33%`, lo que se traduce en una F1 de `0.849` a umbral `0.45` y `0.829` a umbral `0.55` sobre un conjunto de test interno de 115 fotogramas de 6 gimnasios no vistos en entrenamiento.

El artefacto pesa `20.05 MiB` y se ejecuta tanto en CPU como en GPU mediante ONNX Runtime, con una latencia de aproximadamente `44.6 ms/fotograma` en una RTX 2060. Esta pensado para analitica deportiva en video, donde la precision en la localizacion del balon y la baja tasa de falsos positivos son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-Small (detector basado en transformer, derivado de DETR con redistribucion de refinamiento) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 en almacenamiento de pesos; E/S en FP32; funciones Sin/Cos normalizadas en `float32` para compatibilidad con CPU |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dfine-s-ball-1280x736-fp16.onnx`, `20.05 MiB`) |

## Arquitectura y entrenamiento

El modelo parte de `ustc-community/dfine-small-coco`, un detector D-FINE de la familia DETR. D-FINE sustituye la regresion clasica de cajas por una redistribucion de refinamiento iterativo de las predicciones, lo que reduce el coste computacional frente a detectores DETR clasicos y mejora la localizacion de objetos pequenos. La entrada es una imagen RGB `NCHW` en `float32` normalizada a `[0, 1]` con resolucion fija `1280 × 736`. Las salidas son `logits` de forma `(1, 300, 3)` para las clases `0: ball`, `1: rim`, `2: person`, y `pred_boxes` de forma `(1, 300, 4)` con coordenadas `cx, cy, w, h` normalizadas.

El afinado se realizo sobre imagenes de baloncesto indoor, incluyendo datos CC-BY 4.0 del conjunto `kenantabak/evren-basketball-court-5class-detection-tr`. La evaluacion se llevo a cabo sobre un conjunto interno de 115 fotogramas 1080p verificados manualmente, procedentes de 6 gimnasios no vistos durante el entrenamiento, con 121 balones anotados como verdad fundamental. No se especifica el numero de tokens, iteraciones ni si hubo etapas de RLHF o DPO (no aplica en un detector). Tampoco se detalla la composicion exacta del dataset de entrenamiento ni el numero de imagenes utilizadas.

## Capacidades

- Deteccion de objetos en tres clases: balon de baloncesto, aro y persona.
- Localizacion con coordenadas normalizadas `cx, cy, w, h` y hasta 300 detecciones por fotograma.
- Salida de logits por clase, convertibles a probabilidades mediante sigmoide.
- Inferencia en CPU y GPU via ONNX Runtime (`CUDAExecutionProvider` y `CPUExecutionProvider`).
- Resolucion de entrada 16:9 (`1280 × 736`), optimizada para camaras de gimnasio en 1080p y 720p.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Analitica de partidos en directo: el modelo detecta balon, aro y jugadores en cada fotograma, permitiendo calcular posesion, trayectorias de tiro y eventos de canasta a partir de las coordenadas normalizadas. La precision del `94.9%` a umbral `0.45` reduce el ruido en el conteo de posesiones.
- Seguimiento de balon en video con oclusiones: combinado con un tracker parabolico de doble umbral (`0.55` para nacimiento de pista, `0.28` para bloqueo con puerta), el modelo mantiene el seguimiento a traves de oclusiones breves por cuerpos, segun recomienda el autor.
- Estadisticas automaticas de tiro: usando la clase `rim` y la trayectoria del balon, se pueden contabilizar intentos y aciertos por jugador en sesiones de entrenamiento.
- Analisis tactico y ocupacion de pista: la deteccion de personas permite generar mapas de calor de posicionamiento y calcular distancias entre jugadores y al balon.
- Arbitraje asistido y revision de jugadas: la deteccion fiable de balon y aro sirve como entrada para modulos de deteccion de violaciones (por ejemplo, balon fuera de limites o interferencia en el aro).
- Procesado por lotes de grabaciones archivadas: al ejecutarse en CPU con ONNX Runtime, se puede integrar en pipelines de analisis offline sin requerir GPU dedicada.
- Sistemas de entrenamiento con feedback en tiempo real: la latencia de `44.6 ms/fotograma` en RTX 2060 permite procesar video a mas de 20 fps, suficiente para overlays en directo o para analisis post-entrenamiento casi inmediato.

## Benchmarks y rendimiento

Evaluacion sobre conjunto interno de 115 fotogramas 1080p de 6 gimnasios no vistos, con 121 balones anotados:

| Punto de operacion | Precision | Recall | F1 | Falsos positivos | Error de centro |
|---|---|---|---|---|---|
| `conf >= 0.45` (equilibrado recomendado) | 94.9% | 76.9% | 0.849 | 5 | 1.76 px |
| `conf >= 0.55` (alta precision) | 97.8% | 71.9% | 0.829 | 2 | 1.51 px |

Latencia medida: aproximadamente `44.6 ms/fotograma` en NVIDIA RTX 2060 (6 GB) con `CUDAExecutionProvider`.

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros detectores (COCO mAP, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ONNX ocupa `20.05 MiB` y la activacion a `1280 × 736` en FP32 es moderada, por lo que cabe en GPUs consumer de gama media.
- GPU recomendadas: el autor reporta `44.6 ms/fotograma` en RTX 2060 (6 GB). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, al menos en RTX 2060 (6 GB) y superiores.
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` o `CPUExecutionProvider`; el modelo incluye un script `infer_onnx.py` para CLI sobre video (`--source match.mp4 --conf 0.50 --show-rim`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: `44.6 ms/fotograma` en RTX 2060, equivalente a aproximadamente 22 fps en GPU. No hay datos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basketball-dfine-s-1280x736-onnx | no disponible | 1280 × 736 (16:9) | ball, rim, person | Apache-2.0 | ONNX en HF (`subi2288`) |
| D-FINE-Small COCO (`ustc-community/dfine-small-coco`) | no disponible | 640 × 640 | 80 clases COCO | Apache-2.0 | HF / GitHub D-FINE |
| Detector generico COCO (p. ej. YOLO) | no disponible | variable | 80 clases COCO | variable | amplia disponibilidad |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada. El modelo se distingue de los detectores COCO genericos por su especializacion en baloncesto indoor y por mantener la relacion 16:9, lo que aumenta un `33%` la resolucion horizontal del balon respecto a una entrada cuadrada de similar numero de pixeles.

## Limitaciones y advertencias

- Entrenado especificamente para angulos de camara de gimnasio indoor de medio a gran plano (`1080p`/`720p`); el rendimiento fuera de ese dominio (exteriores, primeros planos, otras resoluciones) no esta garantizado.
- El recall a umbral `0.45` es del `76.9%`, lo que implica que aproximadamente una cuarta parte de los balones no se detectan; para aplicaciones que requieran recall alto puede ser necesario combinarlo con un tracker o bajar el umbral.
- El error de centro de `1.76 px` (o `1.51 px` a `0.55`) esta medido sobre el conjunto de test interno; no se han publicado resultados en conjuntos publicos externos.
- La model card no reporta sesgos conocidos, pero al ser un detector especializado puede degradarse ante condiciones de iluminacion, camaras o vestimenta distintas a las del entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos en escenas con objetos redondos o estructuras similares a un aro.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; los datos de entrenamiento incluyen imagenes CC-BY 4.0 (`kenantabak/evren-basketball-court-5class-detection-tr`), por lo que conviene revisar la atribucion correspondiente si se redistribuye el modelo.
- El README menciona archivos `dfine-s-ball-960-fp16.onnx` en los ejemplos de codigo, mientras que el artefacto descrito es `dfine-s-ball-1280x736-fp16.onnx`; conviene verificar el nombre real del archivo antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subi2288/basketball-dfine-s-1280x736-onnx
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Modelo base D-FINE-Small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset de atribucion: https://huggingface.co/datasets/kenantabak/evren-basketball-court-5class-detection-tr
