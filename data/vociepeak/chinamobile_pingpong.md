# Vociepeak/ChinaMobile_pingpong

## Resumen

ChinaMobile_pingpong es un paquete de pesos ONNX desarrollado por el usuario Vociepeak para dos tareas de vision por computador dentro del contexto de una competicion (aparentemente China Mobile): deteccion de punto de impacto de pelota de tenis de mesa desde multiples vistas y seguimiento de jugadores de baloncesto. No es un modelo de lenguaje ni un modelo fundacional, sino una coleccion de detectores y clasificadores especializados (deteccion de pelota, localizacion de mesa, deteccion de jugadores, clasificacion de escenas y re-identificacion de identidad) empaquetados para su despliegue con ONNX Runtime y TensorRT.

El repositorio contiene seis pesos ONNX que suman aproximadamente 0,3 GB, con tamanos individuales entre 3,56 MiB y 21,32 MiB. La arquitectura subyacente combina detectores tipo YOLO (para pelota, mesa y jugadores) con un codificador de apariencia ResNet18 en FP16 para re-identificacion, y esta disenado para ejecutarse en configuracion de doble GPU (dos RTX 4090) con procesamiento paralelo de imagen original y volteada, o de deteccion y apariencia.

El interes practico del repositorio es limitado fuera de su competicion: no es cargable con `transformers.from_pretrained`, requiere fusionar los directorios `participant` en el proyecto oficial de la competicion y depende de un contrato de entorno muy especifico (torch 2.1.2+cu118, onnxruntime-gpu 1.18.1, TensorRT 8.6.1). La documentacion esta integramente en chino y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de detectores convolucionales (estilo YOLO) para pelota, mesa y jugadores; clasificador de escena; codificador de apariencia ResNet18 (FP16) para re-identificacion |
| Parametros totales | no disponible (solo se publican tamanos de fichero ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 en convoluciones del codificador de apariencia (reid_half.onnx); pesos ONNX en precision original para el resto |
| Idiomas soportados | zh (documentacion y etiquetas); el modelo no procesa texto |
| Licencia | no disponible |
| Formato de pesos | ONNX (ball.onnx 5,07 MiB; table.onnx 9,30 MiB; clf.onnx 5,81 MiB; player.onnx 9,51 MiB; reid.onnx 3,56 MiB; reid_half.onnx 21,32 MiB); checkpoints .pt de entrenamiento |

## Arquitectura y entrenamiento

El sistema se compone de modulos independientes de vision. Para tenis de mesa incluye un detector de pelota basado en mapas de calor sobre tres fotogramas y un detector de localizacion de mesa, ambos derivados de pesos oficiales de la competicion con ajuste fino. Para baloncesto incluye un clasificador binario de escena de partido, un detector de jugadores y un codificador de identidad: el formal es un ResNet18 en alta resolucion con convoluciones FP16 y normalizacion FP32 (`reid_half.onnx`), mientras que `reid.onnx` (MobileNet historico) queda como respaldo y no es sustituible por estructura.

El entrenamiento supervisado usa el conjunto de entrenamiento oficial de la competicion, con inicializacion a partir de pesos preentrenados genericos COCO/ImageNet. La validacion se aisla por video de origen o por partido para evitar fuga de datos. En la fase final se aplico un ajuste fino restringido sobre los ultimos 57.346 parametros del modelo de escena (ronda 11), con tasa de aprendizaje 5e-6, 20 actualizaciones adicionales hasta un total de 60, y un cambio relativo L2 maximo del 0,5% respecto al ancla inicial; los pesos principales y las estadisticas de BatchNorm no se modificaron. El umbral de escena (0,0009228561772033554) se recalibro sobre el conjunto de validacion oficial con criterio de 99% de recall de partido y debe usarse conjuntamente con los nuevos pesos.

## Capacidades

- Deteccion de punto de impacto de pelota de tenis de mesa en vistas de 0 grados, 45 grados y 90 grados.
- Deteccion de pelota mediante mapas de calor sobre tres fotogramas con alineacion de numeros de fotograma.
- Localizacion de mesa de tenis de mesa en imagen.
- Deteccion de jugadores de baloncesto en video de partido.
- Clasificacion de escena para discriminar si un clip corresponde a un partido.
- Re-identificacion de jugadores mediante codificador de apariencia ResNet18.
- Ejecucion paralela en doble GPU (imagen original y volteada, o deteccion y apariencia en pipeline).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Analisis automatico de partidos de tenis de mesa: el detector de pelota y el de mesa permiten estimar el punto de impacto sobre la superficie de juego en retransmisiones con camaras en varios angulos, usando los tres modelos de vista entrenados.
- Arbitraje asistido o revision de jugadas: la deteccion de impacto con F1 de 0,9451 en el conjunto publico permite generar candidatos de punto para revision humana en entornos de competicion.
- Analitica deportiva de baloncesto: el detector de jugadores junto con el codificador de apariencia permite trazar trayectorias e identidades a lo largo de un partido para estadisticas de posesion y movimiento.
- Segmentacion de contenido de video: el clasificador de escena filtra clips que no corresponden a partido antes de ejecutar el pipeline costoso de deteccion y re-identificacion.
- Investigacion en vision deportiva: los pesos y el codigo de parcheo permiten reproducir una linea base de deteccion y seguimiento en dominios de deporte de raqueta y baloncesto.
- Integracion en pipelines de produccion con TensorRT: los modelos ONNX pueden compilarse a motores TensorRT 8.6.1 en la instancia objetivo para inferencia de baja latencia en directo (66,6 FPS reportados en doble RTX 4090).
- Docencia y experimentacion con deteccion multi-vista: sirve como ejemplo de empaquetado de detectores ONNX con preprocesado, umbrales y postprocesado versionados junto a los pesos.

## Benchmarks y rendimiento

| Tarea / metrica | Resultado | Contexto |
|---|---|---|
| Tenis de mesa, F1 global (V4) | 0,9451 (86 aciertos / 4 falsos positivos / 6 falsos negativos) | Conjunto de validacion publico oficial |
| Tenis de mesa, F1 vista 0 grados | 0,9524 | Conjunto publico |
| Tenis de mesa, F1 vista 45 grados | 0,9211 | Conjunto publico |
| Tenis de mesa, F1 vista 90 grados | 0,9688 | Conjunto publico |
| Tenis de mesa, FPS | 66,6 FPS (medicion mas lenta de dos ejecuciones; la otra 69,8 FPS) | Doble RTX 4090, predicciones identicas byte a byte |
| Tenis de mesa, mejora vs. linea base inicial | +5,50 puntos de F1 (desde 0,8901) | Conjunto publico |
| Tenis de mesa, precision estimada | 66,380 / 75; 59,4 FPS; puntuacion total 91,380 | Estimacion local sobre conjunto publico |
| Baloncesto, precision estricta | 65,189 / 75; 69,7 / 55,5 FPS (se reporta el valor mas lento); puntuacion total 90,189 | Estimacion local sobre conjunto publico |
| Baloncesto, ronda 11 | +0,048 puntos totales; 10 falsos positivos menos | Ajuste fino restringido; el autor advierte que no implica mejora de generalizacion |

El autor indica explicitamente que estos resultados son reejecuciones locales sobre el conjunto publico y no representan la puntuacion en el conjunto de test oculto.

## Requisitos de hardware

- Dos GPU disponibles obligatorias: el pipeline actual ejecuta en paralelo imagen original y volteada, o deteccion y apariencia, por lo que no funciona con una sola GPU sin modificacion del codigo.
- GPUs de referencia: doble RTX 4090 (24 GB cada una), con 66,6 FPS reportados en tenis de mesa y 55,5 FPS en baloncesto.
- VRAM estimada: no disponible de forma explicita; los pesos individuales son pequenos (3,56 a 21,32 MiB), por lo que el consumo dominante sera el de activaciones y buffers de TensorRT, no los pesos.
- Cabe en GPU de consumo: si, los pesos son de pocos MiB, pero el requisito de doble GPU limita el despliegue a equipos con dos tarjetas.
- Opciones de despliegue: ONNX Runtime GPU 1.18.1 y TensorRT 8.6.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a vision).
- Entorno: torch 2.1.2+cu118, numpy 1.26.4, onnxruntime-gpu 1.18.1, TensorRT 8.6.1.
- Latencia y throughput: 66,6 FPS en tenis de mesa y 55,5 FPS en baloncesto sobre doble RTX 4090, segun la medicion conservadora del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChinaMobile_pingpong (este) | Detectores ONNX especializados + ReID | no disponible | no aplica | F1 0,9451 en tenis de mesa (conjunto publico) | no disponible | Hugging Face, repo de 0,3 GB |
| YOLOv8 / YOLOv11 (Ultralytics) | Detector generico | 3,2 M a 68 M segun variante | no aplica | mAP COCO publicado por el autor | AGPL-3.0 / Enterprise | Hugging Face, GitHub, pip |
| RT-DETR | Detector transformer en tiempo real | 20 M a 76 M | no aplica | mAP COCO publicado por el autor | Apache 2.0 | Hugging Face, GitHub |
| BoT-SORT / ByteTrack | Seguimiento multi-objeto | no aplica (algoritmico) | no aplica | metricas MOT publicadas | MIT | GitHub |

La comparacion directa no es posible porque este repositorio no publica parametros ni resultados en benchmarks estandar (COCO, MOT). Su valor esta en el ajuste especifico al dominio deportivo y en el empaquetado con preprocesado y umbrales versionados, no en prestaciones generales.

## Limitaciones y advertencias

- No es un modelo cargable con `transformers.from_pretrained`; requiere fusionar los directorios `participant` en el proyecto oficial de la competicion y usar la entrada `participant.solution:Solution`.
- No es una imagen Docker completa de la competicion; falta el codigo `core`, `run.py`, `validate.py` y los anclajes de integridad oficiales.
- Solo descargar los pesos no reproduce los resultados: el preprocesado, la alineacion de fotogramas del mapa de calor, los umbrales y el postprocesado final estan guardados junto a los pesos y son imprescindibles.
- Requiere dos GPU; el pipeline no esta disenado para ejecucion en una sola tarjeta.
- Licencia no declarada: no hay autorizacion de uso comercial explicita. El autor indica que los derechos de los modelos y datos originales siguen las condiciones de sus respectivas fuentes.
- Documentacion integramente en chino, lo que limita su adopcion fuera de ese idioma.
- Resultados medidos sobre conjunto publico local; el autor advierte que no representan el test oculto y que la mejora de la ronda 11 (+0,048 puntos) no permite afirmar mejora de generalizacion.
- El umbral de escena de baloncesto esta calibrado para los nuevos pesos; usar pesos antiguos con el umbral nuevo o viceversa degrada el rendimiento.
- `reid.onnx` es un respaldo con estructura distinta a `reid_half.onnx`; no son intercambiables.
- Riesgo de sobreajuste al dominio: los modelos estan ajustados a las condiciones de camara, iluminacion y pista del conjunto de la competicion.
- No se publican datos de sesgo, calibracion ni evaluacion fuera de dominio.
- No se suben videos oficiales, recortes de entrenamiento, ground truth, credenciales ni cache de motores CUDA; el autor pide no redistribuirlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vociepeak/ChinaMobile_pingpong
- Codigo y registro de depuracion: https://github.com/voicepeak/ChinaMobile_pingpong
- Informe tecnico (docx): validation/乒乓球落点检测与篮球球员跟踪技术报告.docx
- Detalle de la fase final: validation/final_stage/README.md
- Resultado final consolidado: validation/FINAL_RESULT.md
- Manifiesto de hashes y tamanos: manifest.json
- Lista de entrega: validation/CURRENT_DELIVERY.json
- Auditoria de entrenamiento ronda 11: validation/round11_training_report.json
- Paquete de parcheo preliminar (doble GPU): releases/视觉方案覆盖双卡_20261011.zip
- Paquete de parcheo final V4: releases/final_stage/乒乓球决赛候选V4-覆盖包.zip
- Codigo fuente de experimentos pendientes: releases/final_stage/乒乓球决赛待续实验源码.zip
