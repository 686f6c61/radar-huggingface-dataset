# obendidi/dfine-m-amodal-crowd-ONNX

## Resumen

D-FINE-M Amodal Crowd es un detector de objetos de una sola clase (`person`) especializado en multitudes densas, desarrollado por el usuario obendidi y distribuido en formato ONNX bajo licencia Apache-2.0. Se basa en la arquitectura D-FINE-M (19,2 millones de parametros) y su innovacion principal es la deteccion **amodal**: en lugar de dibujar cajas recortadas sobre la cabeza y los hombros visibles de una persona ocluida, predice la caja de cuerpo completo (de la cabeza a los pies) incluso cuando la persona esta parcialmente tapada por otra situada delante.

El modelo se entrena estrictamente sobre COCO 2017 y Open Images V5/V6, sin utilizar CrowdHuman, Objects365 ni fotogramas de MOT17, MOT20, DanceTrack o SportsMOT. Segun la model card, alcanza un Mean-4 HOTA de 54,76 (`auto`) / 55,22 (`on`) sobre los 81 videos de validacion oficiales de MOT cuando se combina con el stack `nltrack --reid vit-tiny --postprocess` de Trackflow, lo que supone una mejora de +10,06 / +10,52 sobre la linea base de Trackflow v0.7.0.

La relevancia actual reside en que ofrece una alternativa comercialmente segura (Apache-2.0) para seguimiento de personas en multitudes, con velocidades de 29,6 FPS en FP32 y 36,2 FPS en FP16 sobre CoreML en un Apple M4 Pro, lo que lo hace viable en hardware de consumo y en despliegues de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-M (transformer detector, base COCO-only `dfine_m_coco.pth` de Peterande/D-FINE v1.0) |
| Parametros totales | 19,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640x960) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; INT8 descartado por el autor (sin ganancia de velocidad en CPU y peor paridad de cajas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, 80,8 MB; `onnx/model_fp16.onnx` FP16, 40,6 MB) |

## Arquitectura y entrenamiento

El modelo es un detector D-FINE-M de una sola clase, derivado de los pesos COCO-only `dfine_m_coco.pth` de Peterande/D-FINE v1.0 (Apache-2.0, sin Objects365). La entrada es `pixel_values` de tipo `float32` con forma `[1, 3, 640, 960]` en RGB escalado a `[0, 1]` sin normalizacion ImageNet. Las salidas son `logits` (`float32` `[1, 300, 1]`, logit crudo para la clase `person`) y `pred_boxes` (`float32` `[1, 300, 4]`).

El entrenamiento se realizo sobre 44.983 imagenes con 1.829.499 cajas positivas y 10.693 regiones de ignorar, compuestas por: COCO 2017 (6.000 escenas positivas con 10.008 cajas ocluidas por abajo extendidas mediante ratios antropometricos de keypoints, mas 1.000 negativos duros); Open Images V5/V6 (8.000 escenas densas limpias con 37.497 cajas ocluidas extendidas con `Human head` y cotas de perspectiva, mas 10.000 escenas de multitud `IsGroupOf=1` etiquetadas por `dfine-s-crowd`); y multitudes amodales sinteticas derivadas estrictamente de COCO y Open Images (10.000 escenas de oclusion real al 25%-85% y 10.000 escenas CrowdPaste v2 con 35-220 personas por escena). La validacion usa 3.382 imagenes (2.691 de COCO `val2017` y 691 de Open Images `validation`). Se excluyeron explicitamente CrowdHuman, Objects365, WiderPerson, CityPersons, BDD100K, KINS, MOTSynth, MOT17, MOT20, DanceTrack y SportsMOT.

La innovacion tecnica principal es la finalizacion amodal de cajas mediante cotas de perspectiva y ratios antropometricos, junto con el uso de regiones de ignorar (`-1`) para las anotaciones `iscrowd=1`. El checkpoint `ep1` se selecciono frente a `ep3` sobre el conjunto completo de 81 videos (54,18 frente a 54,04).

## Capacidades

- Deteccion de personas en multitudes densas con cajas amodales de cuerpo completo (cabeza a pies), incluso con oclusion parcial.
- Deteccion de una unica clase (`person`), con logit crudo por caja.
- Salida de hasta 300 detecciones por imagen con coordenadas de caja.
- Integracion con el stack de seguimiento Trackflow (`nltrack --reid vit-tiny --postprocess`) para tracking multi-objeto.
- Soporte de puerta estatica de espectadores (`--static-crowd-gate auto` / `on`) para retransmisiones deportivas.
- Ejecucion en CPU y CoreML (1180/1192 nodos en FP32, 1190/1203 en FP16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Seguimiento de personas en multitudes: combinado con Trackflow, el modelo permite tracking multi-objeto en videos de MOT17, MOT20, DanceTrack y SportsMOT con HOTA medio de 54,76-55,22, adecuado para analitica de aforo y flujos peatonales.
- Retransmisiones deportivas: con `--static-crowd-gate auto` o `on` se descartan los espectadores sentados en las gradas sin afectar al footage de calle o multitud, util para generar estadisticas de jugadores y cuerpo tecnico.
- Videovigilancia y seguridad: la deteccion amodal mantiene la caja completa de personas ocluidas en aglomeraciones, lo que mejora el conteo y la reidentificacion en estaciones, estadios y eventos masivos.
- Analitica de retail y espacios publicos: estimacion de ocupacion y trayectorias en pasillos concurridos donde las oclusiones parciales son frecuentes, con inferencia a 29,6 FPS en CoreML.
- Despliegue en borde: el modelo FP16 de 40,6 MB y 36,2 FPS en CoreML en un Apple M4 Pro permite ejecutarlo en portatiles y dispositivos con GPU integrada sin infraestructura dedicada.
- Investigacion en vision artificial: base reproducible (Apache-2.0, sin datasets de tracking en entrenamiento) para estudiar generalizacion de detectores amodales a dominios no vistos.
- Pipelines de video en tiempo casi real: con 9,1 FPS en CPU de 4 hilos y 29,6 FPS en CoreML, encaja en procesamiento por lotes de grabaciones o en analisis en directo con hardware de consumo.

## Benchmarks y rendimiento

Tracking sobre los 81 videos de validacion oficiales (Trackflow `nltrack --reid vit-tiny --postprocess`, umbral 0,55, Apple M4 Pro CoreML):

| Stack | MOT17-val (7) | MOT20-val (4) | DanceTrack-val (25 / 19 HO) | SportsMOT-val (45 / 39 HO) | Mean-4 (81v) | Held-Out Mean-4 |
|---|---|---|---|---|---|---|
| `rtdetr-v2-r18` + `vit-tiny` (`t=0.45`, baseline) | 50,6 | 27,8 | 47,8 | 53,8 | 45,0 | no disponible |
| `dfine-m-amodal` + `vit-tiny` (`auto`) | 55,74 | 51,95 | 53,38 / 53,28 | 57,97 / 57,20 | 54,76 | 54,54 (-0,22) |
| `dfine-m-amodal` + `vit-tiny` (`on` en SportsMOT) | 55,74 | 51,95 | 53,38 / 53,28 | 59,82 / 59,20 | 55,22 | 55,04 (-0,18) |
| `dfine-m-amodal` + `osnet` (`auto` / `on` en SM) | 56,16 | 51,30 | 51,80 | 57,46 / 59,35 | 54,18 / 54,65 | no disponible |

Velocidad y paridad numerica en Apple M4 Pro (`OMP_NUM_THREADS=4`, 100 iteraciones, 20 fotogramas de MOT20 y MOT17 con 985 detecciones de referencia a `t=0.55`):

| Fichero | Flag Trackflow | Tamano | Backend | Velocidad (p50) | mIoU@0,55 | max Δprob | Dets@0,55 |
|---|---|---|---|---|---|---|---|
| `onnx/model.onnx` | `--precision fp32` | 80,8 MB | CPU (4t) | 9,1 FPS (108,7 ms) | 1,00000 | 0,00202 | 985 / 985 |
| `onnx/model.onnx` | `--precision fp32` | 80,8 MB | CoreML (1180/1192 nodos) | 29,6 FPS (33,8 ms) | 1,00000 | 0,00048 | 985 / 985 |
| `onnx/model_fp16.onnx` | `--precision fp16` | 40,6 MB | CoreML (1190/1203 nodos) | 36,2 FPS (27,6 ms) | 0,98890 | 0,17696 | 985 / 985 |

## Requisitos de hardware

- VRAM estimada: el modelo FP32 ocupa 80,8 MB y el FP16 40,6 MB en disco; en memoria de inferencia el consumo es del orden de cientos de MB incluyendo buffers de activacion, por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: Apple M4 Pro (CoreML, 29,6-36,2 FPS), CPU de 4 hilos (9,1 FPS); cualquier GPU NVIDIA moderna (RTX 3060 o superior) puede ejecutar la version ONNX via CUDA o TensorRT.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU y en dispositivos Apple con Neural Engine via CoreML.
- Opciones de despliegue: ONNX Runtime (CPU y CoreML), Trackflow (`trackflow run crowd.mp4 --model dfine-m-amodal --tracker nltrack --reid vit-tiny --threshold 0.55 --postprocess --device coreml`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 108,7 ms (9,1 FPS) en CPU de 4 hilos; 33,8 ms (29,6 FPS) en CoreML FP32; 27,6 ms (36,2 FPS) en CoreML FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dfine-m-amodal` (este) | 19,2 M | 640x960 | Mean-4 HOTA 54,76-55,22 | Apache-2.0 | Hugging Face (ONNX) |
| `rtdetr-v2-r18` + `vit-tiny` | no disponible | no disponible | Mean-4 HOTA 45,0 | no disponible | Trackflow baseline |
| `dfine-m-amodal` + `osnet` | 19,2 M + backbone osnet | 640x960 | Mean-4 HOTA 54,18-54,65 | Apache-2.0 | Hugging Face (ONNX) |
| `dfine-s-crowd` | no disponible | no disponible | no disponible | Apache-2.0 | usado como etiquetador en entrenamiento |

## Limitaciones y advertencias

- Modelo de una sola clase (`person`): no detecta otras categorias de objetos.
- Entrenado sin CrowdHuman, Objects365, MOT17, MOT20, DanceTrack ni SportsMOT, lo que puede limitar la generalizacion a dominios muy alejados de COCO y Open Images.
- El umbral recomendado (0,55) y la puerta estatica de espectadores se ajustaron sobre 23 de los 81 videos; en los clips no ajustados el HOTA cae entre 0,37 y 0,43 puntos, segun la model card.
- La paridad FP16 frente a PyTorch FP32 baja a mIoU 0,98890 y max Δprob 0,17696, con lo que en produccion conviene validar la precision de cajas si se usa FP16.
- Riesgo de alucinacion de cajas en multitudes extremas u oclusiones superiores al 85%, fuera del rango de entrenamiento sintetico.
- No dispone de soporte multilingue ni de procesamiento de texto (no es un modelo de lenguaje).
- Licencia Apache-2.0 permite uso comercial, pero las imagenes de COCO (Flickr CC) y Open Images (CC BY 2.0) tienen sus propias condiciones que deben respetarse al redistribuir datos derivados.
- No se han publicado resultados de benchmarks de deteccion pura (mAP, AP50) en la informacion disponible; solo se reportan metricas de tracking.

## Enlaces

- Hugging Face: https://huggingface.co/obendidi/dfine-m-amodal-crowd-ONNX
- Repositorio base D-FINE (Peterande/D-FINE): https://github.com/Peterande/D-FINE
- Pesos base `dfine_m_coco.pth`: https://github.com/Peterande/D-FINE (v1.0, Apache-2.0)
- Trackflow (stack de tracking): https://pypi.org/project/trackflow-python/
- COCO 2017: https://cocodataset.org/
- Open Images V5/V6: https://storage.googleapis.com/openimages/web/index.html
