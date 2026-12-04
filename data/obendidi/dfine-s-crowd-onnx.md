# obendidi/dfine-s-crowd-ONNX

## Resumen

D-FINE-S Crowd es un detector de personas de clase única optimizado para escenas de multitud densa, desarrollado por el usuario obendidi como parte del ecosistema Trackflow. Se distribuye exclusivamente en formato ONNX y deriva de la arquitectura D-FINE-S (Apache-2.0), un detector transformer con decodificacion basada en DETR refinada. Con 10,2 millones de parametros y una entrada fija de 640×960 pixeles, el modelo esta pensado para integrarse en pipelines de seguimiento multiobjeto (MOT) en produccion.

La relevancia de este modelo radica en dos factores: su rendimiento en el benchmark MOT20 (42,3 HOTA frente a 34,9 de su hermano `dfine-s-person`) y su estrategia de entrenamiento con datos exclusivamente comerciales (Open Images V6 y COCO), evitando datasets con restricciones como CrowdHuman, MOT17 o MOT20. Esto lo hace apto para despliegues comerciales sin riesgo legal por la procedencia de los datos de entrenamiento.

El modelo se ofrece en tres variantes de precision (FP32, FP16 e INT8) con un tamano de repositorio de 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados, incluyendo GPUs de consumo y aceleracion via CoreML en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-S (detector transformer basado en DETR con refinamiento) |
| Parametros totales | 10,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640×960) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion dinamica de pesos MatMul/Gemm) |
| Idiomas soportados | no aplica (deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 16, simplificado con onnxslim) |

## Arquitectura y entrenamiento

D-FINE-S es un detector transformer que sigue la estela de DETR, con un mecanismo de refinamiento iterativo de las predicciones. El modelo exportado acepta una entrada estatica `[1, 3, 640, 960]` en RGB escalado a `[0, 1]` sin normalizacion mean/std, y produce dos salidas: `logits` de forma `[1, 300, 1]` (logit crudo para la clase "person", requiere sigmoid) y `pred_boxes` de forma `[1, 300, 4]` con coordenadas normalizadas `[cx, cy, w, h]` en `[0, 1]`. La forma estatica es precisamente lo que permite a CoreML ejecutar el grafo en GPU.

El entrenamiento se realizo sobre 46.117 imagenes, todas de procedencia comercialmente limpia: 8.000 escenas densas de personas de Open Images V6, 5.000 multitudes sinteticas generadas a partir de mascaras de personas de Open Images, 4.500 imagenes de personas de COCO 2017 y 800 negativos de COCO. Ademas, se anadieron 27.817 imagenes de Open Images V6 cuyas multitudes solo estan anotadas como caja de grupo (`IsGroupOf`); dentro de cada caja de grupo, las personas individuales fueron etiquetadas por el propio `dfine-s-person` (frame completo mas 3×3 tiles solapados, confianza ≥ 0,50; 517.486 cajas). El entrenamiento uso entrada nativa 640×960 con zoom-out aleatorio (escala 1,0–3,5) y recortes por IoU, en dos fases: dos epocas con 12.000 imagenes de grupo y dos epocas con todas ellas, cada una con warm-start desde el modelo anterior. No se usaron CrowdHuman, Objects365, WiderPerson, CityPersons, EuroCity Persons, BDD100K, MOTSynth, MOT17, MOT20, DanceTrack ni SportsMOT.

## Capacidades

- Deteccion de personas de clase unica en escenas de multitud densa, con hasta 300 detecciones por imagen.
- Salida de cajas delimitadoras normalizadas y logits de confianza para la clase "person".
- Integracion nativa con el tracker Trackflow (OC-SORT y BoT-SORT) para seguimiento multiobjeto.
- Ejecucion en CPU, GPU via CoreML (Apple Silicon) y otros proveedores de ONNX Runtime.
- Tres variantes de precision (FP32, FP16, INT8) con paridad documentada frente a FP32 en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas (es un modelo puramente visual).
- No soporta vision general mas alla de deteccion de personas (no hay segmentacion, clasificacion de acciones ni captioning).

## Casos de uso

- **Analisis de aforo en espacios publicos**: el modelo detecta personas individuales dentro de aglomeraciones gracias a su entrenamiento especifico con cajas de grupo de Open Images, permitiendo estimar densidad y ocupacion en estaciones, eventos o recintos cerrados.
- **Seguimiento multiobjeto en videovigilancia**: combinado con Trackflow (OC-SORT o BoT-SORT), permite mantener identidades de personas a lo largo de secuencias de video, con 42,3 HOTA en MOT20, lo que lo hace adecuado para conteo de flujos y analisis de trayectorias.
- **Control de accesos y seguridad en multitudes**: al detectar personas en escenas densas con un umbral de 0,50, puede alimentar sistemas de alerta temprana cuando la densidad supera umbrales configurables.
- **Analisis de eventos y recintos deportivos (con cautela)**: aunque su punto debil es el metraje deportivo (detecta espectadores no etiquetados en SportsMOT), puede usarse en tomas de publico o gradas donde la deteccion de espectadores sea deseable.
- **Procesamiento en dispositivos Apple**: la variante FP16 con CoreML alcanza 54,3 FPS en un M4 Pro (18,4 ms por frame), lo que permite despliegue en tiempo real en portatiles y equipos de sobremesa Apple sin GPU dedicada.
- **Pipelines de analitica de video en produccion**: la exportacion ONNX con forma estatica y las variantes INT8 (27,2 MB) facilitan el despliegue en servidores con CPU o GPUs modestas, reduciendo el coste de inferencia frente a FP32.
- **Entrenamiento de modelos derivados con datos limpios**: al ser Apache-2.0 y usar solo datos comercialmente usables, puede servir como etiquetador o modelo base en proyectos comerciales que requieran trazabilidad legal de los datos.

## Benchmarks y rendimiento

Resultados de tracking con Trackflow `scripts/eval_benchmarks.py`, HOTA / DetA. Ningun frame de MOT17, MOT20, DanceTrack o SportsMOT se uso en entrenamiento.

| Detector | Tracker, umbral | MOT17-val | MOT20-val | DanceTrack-dev | SportsMOT-dev | Mean HOTA |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `dfine-s-person` | ocsort, 0.50 | 50,47 / 45,09 | 34,86 / 32,32 | 47,65 / 59,77 | 42,52 / 32,02 | 43,87 |
| este modelo | ocsort, 0.50 | 50,54 / 45,65 | **42,26 / 44,06** | 48,64 / 60,16 | 31,95 / 18,90 | 43,35 |
| este modelo | ocsort, 0.60 | 49,81 / 45,27 | 40,93 / 42,14 | **50,13 / 60,09** | 35,81 / 22,70 | **44,17** |
| este modelo | botsort, 0.50 | 50,09 / 45,74 | **42,59 / 45,01** | 47,56 / 60,80 | 31,09 / 17,57 | 42,83 |
| este modelo | botsort, 0.60 | 49,76 / 45,87 | 41,80 / 43,20 | 47,75 / 61,26 | 34,67 / 21,50 | 43,49 |

Rendimiento y paridad en Apple M4 Pro (20 frames 1080p de MOT17-val y MOT20-val, batch 1, comparado con FP32 en CPU):

| Archivo | Dispositivo | Velocidad | Detecciones coincidentes con FP32 CPU | IoU medio | Max Δconf |
| :--- | :--- | ---: | :---: | :---: | :---: |
| `onnx/model.onnx` | CPU | 15,7 FPS (63,5 ms) | referencia (924) | — | — |
| `onnx/model.onnx` | CoreML | 43,1 FPS (23,2 ms) | 924/924 | 1,0000 | 0,0000 |
| `onnx/model_fp16.onnx` | CoreML | 54,3 FPS (18,4 ms) | 99,5% | 0,9888 | 0,086 |
| `onnx/model_int8.onnx` | CPU | 16,9 FPS (59,2 ms) | 95,1% | 0,9631 | 0,295 |

Cambio de HOTA frente a FP32 (botsort / ocsort, umbral 0,50): FP16 — MOT17 −0,39 / −0,12, MOT20 +0,15 / −0,01, DanceTrack −0,70 / −0,97, SportsMOT +0,15 / +0,26. INT8 — MOT17 −0,37 / −0,38, MOT20 −0,75 / −0,68, DanceTrack −0,59 / −2,09, SportsMOT +1,13 / +0,93.

## Requisitos de hardware

- **VRAM estimada**: el modelo es muy ligero (10,2 M de parametros); FP32 ocupa 43,2 MB, FP16 21,8 MB e INT8 27,2 MB. La VRAM necesaria para inferencia es marginal (por debajo de 1 GB incluyendo buffers de activaciones para 640×960).
- **GPU recomendadas**: cualquier GPU moderna es suficiente; en Apple Silicon se recomienda CoreML (M4 Pro alcanza 54,3 FPS con FP16). En NVIDIA, una RTX 4090 o A100 no suponen cuello de botella; el modelo puede ejecutarse en GPUs de gama baja.
- **Cabe en GPU de consumo**: si, en cualquier GPU consumer con soporte ONNX Runtime (GTX 1060 en adelante, RTX serie 20/30/40, Apple M1/M2/M3/M4).
- **Opciones de despliegue**: ONNX Runtime (CPU, CUDA, CoreML, TensorRT), integracion via Trackflow (`pip install trackflow-python`), y cualquier runtime compatible con ONNX opset 16.
- **Latencia y throughput**: en M4 Pro, 15,7 FPS en CPU (63,5 ms) con FP32, 43,1 FPS en CoreML (23,2 ms) con FP32, 54,3 FPS en CoreML (18,4 ms) con FP16, y 16,9 FPS en CPU (59,2 ms) con INT8. En GPU NVIDIA no se han publicado cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | MOT20 HOTA (ocsort, 0.50) | Licencia | Formato | Enfoque |
| :--- | ---: | :--- | :---: | :--- | :--- | :--- |
| **dfine-s-crowd-ONNX** (este) | 10,2 M | 640×960 fija | 42,26 | Apache-2.0 | ONNX | Multitud densa, datos comerciales |
| `dfine-s-person-ONNX` | no disponible (misma base D-FINE-S) | 640×960 fija | 34,86 | Apache-2.0 | ONNX | Personas general, mejor en deportes |
| D-FINE-S original (COCO) | 10,2 M | variable | no disponible | Apache-2.0 | PyTorch | Deteccion generica COCO (80 clases) |

El modelo se posiciona como alternativa especializada frente a `dfine-s-person` (misma arquitectura, mejor en escenas generales y deportivas) y frente al D-FINE-S original de COCO (multiclase, sin optimizacion para multitudes). No se dispone de datos comparativos con otros detectores especificos de multitudes en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgo hacia multitudes**: en retransmisiones deportivas detecta espectadores que SportsMOT no etiqueta, lo que provoca una caida de aproximadamente 10 HOTA en ese benchmark. Para metraje deportivo, mixto o general se recomienda `dfine-s-person`.
- **Clase unica**: solo detecta "person"; no reconoce otras clases de objetos, no segmenta y no clasifica acciones.
- **Riesgo de alucinacion**: como todo detector, puede producir falsos positivos en escenas con patrones que se asemejen a personas (maniquies, reflejos, siluetas), especialmente con umbrales bajos.
- **Entrada fija**: la forma estatica `[1, 3, 640, 960]` impide procesar resoluciones o relaciones de aspecto distintas sin reexportar el modelo.
- **Dependencia del etiquetador**: 27.817 imagenes fueron anotadas por `dfine-s-person`, por lo que los errores de ese modelo pueden propagarse a las etiquetas de entrenamiento.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no representados en el entrenamiento (interiores, vision nocturna, camaras no convencionales).
- **Sin datos de benchmarks en GPU NVIDIA**: las cifras de latencia y throughput solo estan publicadas para Apple M4 Pro; el rendimiento en CUDA/TensorRT no esta documentado.
- **Fecha de creacion futura**: el repositorio figura creado el 2026-11-30, lo que puede indicar un error en los metadatos de Hugging Face; conviene verificar la vigencia del modelo antes de adoptarlo en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/obendidi/dfine-s-crowd-ONNX)
- [Modelo hermano dfine-s-person-ONNX](https://huggingface.co/obendidi/dfine-s-person-ONNX)
- [Repositorio Trackflow](https://github.com/obendidi/trackflow)
- [D-FINE (arquitectura base, Apache-2.0)](https://github.com/Peterande/D-FINE)
- [Open Images V6](https://storage.googleapis.com/openimages/web/index.html)
- [COCO 2017](https://cocodataset.org/)
