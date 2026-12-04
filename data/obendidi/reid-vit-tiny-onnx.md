# obendidi/reid-vit-tiny-ONNX

## Resumen

Reid-vit-tiny-ONNX es un modelo compacto de re-identificacion de personas (person Re-ID) desarrollado por el usuario obendidi, orientado a su integracion en pipelines de seguimiento multiobjeto (MOT) dentro del ecosistema Trackflow. Convierte un recorte de persona en un embedding de 512 dimensiones normalizado en L2, que despues se usa para asociar detecciones del mismo individuo entre frames y entre salidas de camara. Su interes principal es que ofrece una alternativa comercialmente segura a los checkpoints academicos clasicos (como osnet entrenado en MSMT17), ya que se ha entrenado exclusivamente con datos CC BY y de dominio publico, bajo licencia Apache-2.0.

El modelo es un estudiante ViT-Tiny (5,7 M de parametros) destilado de un profesor DINOv2-Base afinado sobre el mismo corpus. Trabaja con entradas estaticas de 256x128 pixeles y se distribuye en formato ONNX (FP16 y FP32) con exportacion pensada para compilar limpiamente en CoreML de Apple Silicon. Segun la model card, supera al osnet de 2019 en las 81 videos oficiales de validacion de MOT (DanceTrack, SportsMOT, MOT17 y MOT20) y lo hace con una latencia de inferencia un 38 % menor en CoreML.

Es relevante ahora porque cubre un hueco practico: muchos equipos que construyen sistemas de videovigilancia, analitica deportiva o seguimiento en escenas no convencionales necesitan Re-ID con licencia permisiva y no pueden usar pesos derivados de MSMT17 o Market-1501 por sus restricciones academicas. Este checkpoint resuelve ese problema sin renunciar a una precision competitiva en dominios dificiles como danza o deporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Tiny patch16 224) con cabeza CLS + GAP + 4 stripes verticales |
| Parametros totales | 5,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 256x128) |
| Tipos de cuantizacion | FP16 (model_fp16.onnx) y FP32 (model.onnx); export CoreML MLProgram |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime), exportable a CoreML |
| Dimension del embedding | 512 (normalizado L2) |
| Resolucion de entrada | 256x128 RGB, normalizacion ImageNet |
| Tamano del checkpoint | 11,36 MB (FP16) / 22,53 MB (FP32) |
| Batch estatico | 8 |

## Arquitectura y entrenamiento

El modelo es un ViT-Tiny (`vit_tiny_patch16_224.augreg_in21k_ft_in1k`, Apache-2.0) utilizado como backbone, al que se anade una cabeza de proyeccion que combina el token CLS, un global average pooling (GAP) y cuatro stripes verticales de particion del cuerpo, produciendo un vector de 512 dimensiones normalizado en L2. La destilacion se realiza desde un profesor `facebook/dinov2-with-registers-base` (Apache-2.0) afinado sobre el mismo corpus comercial, con embeddings precalculados y promediados con flip sobre los 182.696 recortes de persona del dataset.

El corpus de entrenamiento es 100 % comercialmente seguro: MEVID Train (Kitware/IARPA, CC BY-4.0, 574 conjuntos de ropa en 146 actores), un subconjunto de SA-V (Meta/Voxel51, CC BY-4.0, 683 videos con 1.560 tracklets y negativos duros en el mismo frame), Open Images V7 (CC BY 2.0 imagenes / CC BY 4.0 anotaciones) y COCO 2017 filtrado estrictamente a imagenes con licencia en {4, 7, 8} (CC BY 2.0 y dominio publico), sumando 10.056 escenas multipersona y 3.000 mascarillas RGBA para aumentacion Copy-Paste de oclusion. No se usaron MSMT17, Market-1501, DukeMTMC, CUHK03, CrowdHuman, Objects365, MOTSynth, MOT17, MOT20, DanceTrack ni SportsMOT. La exportacion ONNX se hace con `fused_attn=False` y batch estatico B=8 para que CoreML MLProgram compile 462 de 465 nodos en 3 particiones, manteniendo en FP32 las operaciones ReduceMean, Pow, Sqrt, LpNormalization y Div durante la conversion a FP16.

## Capacidades

- Extraccion de embeddings de persona de 512 dimensiones normalizados en L2 a partir de recortes RGB de 256x128.
- Re-identificacion de individuos entre frames, camaras y salidas de tracker.
- Integracion con trackers MOT: nltrack, botsort y boosttrack.
- Soporte de fusion de tracks entre salidas (`--reid-merge` en Trackflow).
- Ejecucion en CPU, CUDA (T4) y CoreML (Apple Silicon) mediante onnxruntime.
- Inferencia por lotes con batch estatico de 8 (padding con ceros para lotes menores).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un extractor de caracteristicas visuales.

## Casos de uso

- Seguimiento multiobjeto en produccion: se usa como modulo Re-ID dentro de nltrack, botsort o boosttrack para mantener la identidad de cada persona entre frames; su latencia de 18,93 ms/frame en CoreML M4 Pro y 7,75 ms en T4 lo hace viable en tiempo real.
- Fusion de tracks fragmentados: con la opcion `--reid-merge` de Trackflow, el modelo permite unir trayectorias partidas por oclusiones o salidas de plano; la model card reporta una mejora de Rank-1 de 69,63 % a 76,11 % sobre 1.126 tracks fragmentados.
- Analitica deportiva: al estar entrenado con datos de SportsMOT y SA-V, funciona bien en escenas de deporte donde osnet clasico rinde peor (HOTA 53,76 frente a 52,54 con rtdetr-v2-r18).
- Analitica de danza y escenas no convencionales: los datos de DanceTrack aportan robustez en movimientos rapidos y cuerpos no erguidos, con HOTA 47,82 frente a 47,46 de osnet.
- Videovigilancia con requisitos de licencia laxa: equipos que no pueden usar pesos derivados de MSMT17 o Market-1501 encuentran aqui un checkpoint Apache-2.0 entrenado solo con datos CC BY y dominio publico.
- Despliegue en dispositivos Apple: el export CoreML MLProgram con 462/465 nodos compilados permite ejecutar Re-ID en Macs con chip M-series sin GPU dedicada, con paridad numerica cos_min = 0,999999 respecto a FP32.
- Aforo y conteo de personas en retail: combinado con un detector como rtdetr-v2-r18 o dfine-s-person, permite contar individuos unicos en una tienda o mall y evitar dobles conteos por reapariciones.

## Benchmarks y rendimiento

Resultados de tracking con `nltrack` + `--postprocess` sobre las 81 videos oficiales de validacion (DanceTrack-val 25, SportsMOT-val 45, MOT17-val 7, MOT20-val 4). Metrica HOTA / AssA.

Con detector `rtdetr-v2-r18`:

| Modelo Re-ID | DanceTrack-val | SportsMOT-val | MOT17-val | MOT20-val | ms/f (M4 Pro CoreML) |
|---|---|---|---|---|---|
| osnet (MSMT17, NC) | 47,46 / 36,31 | 52,54 / 56,92 | 50,76 / 62,61 | 27,86 / 38,70 | 30,41 |
| reid-vit-tiny ONNX | 47,82 / 37,18 | 53,76 / 59,51 | 50,64 / 62,38 | 27,75 / 38,68 | 18,93 |

Con detector `dfine-s-person`:

| Modelo Re-ID | DanceTrack-val | SportsMOT-val | MOT17-val | MOT20-val | ms/f (M4 Pro CoreML) |
|---|---|---|---|---|---|
| osnet (MSMT17, NC) | 50,21 / 38,12 | 38,62 / 62,39 | 53,00 / 62,33 | 40,66 / 43,98 | 44,68 |
| reid-vit-tiny ONNX | 51,65 / 40,20 | 39,56 / 65,24 | 53,21 / 62,87 | 40,82 / 44,30 | 28,97 |

Prueba de fusion `--reid-merge` sobre 1.126 tracks fragmentados: Rank-1 69,63 % -> 76,11 %; Best F1 45,04 % -> 59,03 %; SportsMOT Merge F1@0,80 23,74 % -> 47,95 % con 97,6 % de precision.

Rendimiento de inferencia (batch B=8, entrada [8, 3, 256, 128]):

| Fichero | Tamano | M4 Pro CPU | M4 Pro CoreML | CoreML vs CPU (cos_min) | T4 CUDA |
|---|---|---|---|---|---|
| model_fp16.onnx | 11,36 MB | 48,41 ms | 8,35 ms | 0,999999 (max_diff 0,00026) | 7,75 ms |
| model.onnx (FP32) | 22,53 MB | 20,95 ms | 9,40 ms | 1,000000 (max_diff 0,00000) | 10,34 ms |

Paridad FP32 vs FP16 a B=8: cos_min = 0,999999, max_abs_diff = 0,000284.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el checkpoint FP16 ocupa 11,36 MB y el FP32 22,53 MB, por lo que el cuello de botella es el batch y los buffers intermedios, no los pesos.
- GPU recomendadas: NVIDIA T4 (7,75 ms por batch de 8 en FP16), A100 y H100 sobredimensionadas para este modelo; el objetivo realista es Apple Silicon (M4 Pro CoreML, 8,35 ms) o GPU de gama media.
- Cabe en cualquier GPU consumer: RTX 4090, RTX 3060, GTX 1650 o incluso iGPU, dado el reducido tamano.
- Despliegue: onnxruntime (CPU, CUDA, CoreML), export CoreML MLProgram, integracion nativa con Trackflow (`pip install trackflow-python`). No se mencionan vLLM, llama.cpp ni TGI porque no aplican a un modelo de vision.
- Latencia: 7,75-10,34 ms por batch de 8 en T4 CUDA; 8,35-9,40 ms por batch de 8 en CoreML M4 Pro; 20,95-48,41 ms por batch de 8 en CPU M4 Pro. Throughput aproximado de 774-1.032 embeddings/s en T4 y de 851-958 embeddings/s en CoreML M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento Re-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reid-vit-tiny-ONNX (este) | 5,7 M | 256x128 | HOTA 47,82-53,76 segun dataset | Apache-2.0 | ONNX, CoreML |
| osnet_ain_x1_0 (MSMT17) | no disponible en la informacion | no disponible | HOTA 47,46-52,54 segun dataset | NC (dataset academico) | PyTorch |
| DINOv2-Base (profesor) | no disponible en la informacion | 224x224 | 86,71 % Rank-1 MEVID val (tras fine-tuning) | Apache-2.0 | PyTorch, ONNX |

La comparativa directa solo es posible con osnet, ya que es el unico modelo alternativo con resultados publicados en la model card. Frente a el, este modelo gana en la mayoria de combinaciones detector/Re-ID y es entre un 35 % y un 60 % mas rapido en CoreML, ademas de tener licencia Apache-2.0 limpia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos comerciales (MEVID, SA-V, Open Images, COCO filtrado); puede tener menor cobertura de dominios de vigilancia clasica que checkpoints academicos entrenados en MSMT17 o Market-1501.
- No se han publicado metricas de sesgo por genero, etnia, edad o complexion; al ser un modelo de identificacion de personas, existe riesgo de disparidad de rendimiento entre demografias.
- Riesgo de falsos positivos en la fusion de tracks (`--reid-merge`): la model card reporta 97,6 % de precision en SportsMOT, lo que implica aproximadamente un 2,4 % de fusiones erroneas.
- La entrada es fija (256x128, batch 8); no admite lotes dinamicos sin reexportacion, lo que obliga a padding con ceros para lotes menores.
- No procesa lenguaje ni audio; cualquier uso fuera de extraccion de caracteristicas visuales de personas queda fuera de su alcance.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB; conviene verificar la integridad de los ficheros antes de desplegarlo en produccion.
- La fecha de creacion (2026-12-02) es posterior a la fecha habitual de publicacion de modelos; verificar que el repositorio es el oficial y no una copia.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre el rendimiento en dominios no representados en el corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/obendidi/reid-vit-tiny-ONNX
- Repositorio Trackflow: https://github.com/obendidi/trackflow
- Profesor DINOv2: https://huggingface.co/facebook/dinov2-with-registers-base
- Backbone ViT-Tiny: https://huggingface.co/timm/vit_tiny_patch16_224.augreg_in21k_ft_in1k
- Dataset MEVID: https://mevid.github.io/
- Dataset SA-V: https://ai.meta.com/datasets/segment-anything-video/
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- COCO 2017: https://cocodataset.org/
