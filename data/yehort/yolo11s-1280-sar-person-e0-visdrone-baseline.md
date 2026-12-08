# yehort/yolo11s-1280-sar-person-e0-visdrone-baseline

## Resumen

`yolo11s-1280-sar-person-e0-visdrone-baseline` es un detector de objetos de una sola clase (persona) desarrollado por el usuario yehort, pensado para busqueda y rescate (SAR) con drones en entornos terrestres y maritimos. Se trata de un ajuste fino del modelo YOLO11s de Ultralytics entrenado a una resolucion de entrada de 1280x1280, lo que permite detectar personas de pequeno tamano en imagenes aereas de alta altitud. Forma parte de una serie de experimentos autonomos del autor; este es el modelo base (epoca 0, "e0") de la serie, entrenado exclusivamente con datos reales.

El modelo resuelve el problema de la deteccion de personas en tomas aereas de dron, donde los objetivos ocupan pocos pixeles (escalas de 10-70 px en el dataset de entrenamiento). La eleccion de YOLO11s, un detector de una etapa con arquitectura CNN, prioriza la velocidad de inferencia (4,14 ms/imagen en A100) frente a la precision bruta, algo coherente con un escenario de despliegue en tiempo real sobre UAV.

Es relevante ahora porque sirve como linea base reproducible y publica para una tarea de alto impacto social (SAR), con metricas honestas sobre conjuntos de test reales y una separacion por video en el conjunto maritimo para evitar fugas de frames entre train y test. No obstante, su licencia es de solo investigacion, heredada de los datos de entrenamiento (VisDrone), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de una etapa, CNN, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador) |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 estandar de Ultralytics; ONNX exportado) |
| Idiomas soportados | no aplica |
| Licencia | research-only-inherited (other): uso academico/no comercial, heredada de VisDrone |
| Formato de pesos | `best.pt` (Ultralytics), `best.onnx` (opset 17, 1280x1280 estatico, salida raw head, requiere NMS) |

## Arquitectura y entrenamiento

El modelo es un YOLO11s (variante "small") de Ultralytics, un detector de objetos de una sola etapa basado en CNN con cuello de cuello (neck) y cabeza de deteccion multi-escala. Se entrena a resolucion de 1280x1280, lo que incrementa la sensibilidad a objetos pequenos en imagenes aereas respecto a las resoluciones habituales de 640. La salida ONNX es una cabeza raw que requiere aplicar NMS externamente.

El entrenamiento parte de los pesos preentrenados `yolo11s.pt` y se ejecuta durante 80 epocas con batch 16, semilla 0, optimizador automatico y el resto de hiperparametros por defecto de Ultralytics. Los datos de entrenamiento son exclusivamente reales: VisDrone2019-DET train (6.471 imagenes, clases pedestrian y people fusionadas en "person", aproximadamente 106.000 cajas). No se emplea dato maritimo ni sintetico en esta linea base; la proporcion sintetica es 0,000 sobre un tope de 0,10. El pipeline sintetico del autor (fondos cenitales de sd-turbo, recortes de personas con mascaras SAM2.1, escalas 10-70 px, rotacion, sombra, brillo, desenfoque, ruido y JPEG) esta descrito pero no se aplica en este modelo. Los datasets se mantienen privados.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales y oblicuas, en una unica clase ("person").
- Deteccion de objetivos de pequeno tamano gracias a la resolucion de entrada de 1280x1280.
- Inferencia rapida (4,14 ms/imagen en A100 incluyendo pre y postproceso) apta para flujos en tiempo real.
- Exportacion a ONNX (opset 17, entrada estatica 1280x1280) para despliegue en runtimes no Ultralytics.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un detector puro).
- No dispone de capacidades multilingues, de vision generativa, audio ni modo de razonamiento.
- Sin clases adicionales: no detecta vehiculos, embarcaciones ni otros objetos aunque aparezcan en las escenas.

## Casos de uso

- Busqueda y rescate terrestre: el modelo localiza personas en imagenes de dron sobre zonas de montana o campo abierto; su resolucion de 1280 y su entrenamiento en VisDrone lo hacen adecuado para objetivos de pocos pixeles.
- Busqueda maritima de nadadores: aunque no se entreno con datos maritimos, el autor reporta resultados en SeaDronesSee v2 (mAP50 0,250) que permiten evaluar su transferencia a escenarios de rescate en agua.
- Triaje asistido por operador: se usa como primer filtro que genera candidatos (cajas) que un humano revisa, reduciendo el tiempo de escrutinio de fotogramas 4K.
- Procesamiento por lotes de misiones grabadas: al ser rapido en A100, permite pasar miles de fotogramas de una mision ya realizada para localizar posibles victimas en la fase de analisis.
- Integracion en pipelines ONNX: el `best.onnx` con entrada estatica 1280 permite desplegar el detector en servidores con TensorRT/ONNX Runtime, con NMS aplicado aguas abajo.
- Linea base para investigacion en SAR: sirve como referencia reproducible (scripts `train.py`, `evaluate.py`, `convert_sds.py`) para comparar tecnicas de aumento sintetico o datos maritimos en la serie `yehort/*-sar-person-*`.
- Deteccion en tiempo real a bordo de UAV: la latencia de milisegundos en GPU permite emitir alertas durante el vuelo, siempre con un operador humano en el bucle.

## Benchmarks y rendimiento

El autor publica resultados sobre test real, con imgsz=1280, conf=0,001 e IoU=0,6:

| Conjunto de test | mAP50 | mAP50-95 | Precision | Recall | F1 | ms/imagen (A100, incl. pre/post) |
|---|---|---|---|---|---|---|
| visdrone_test | 0,497 | 0,208 | 0,683 | 0,466 | 0,554 | 4,14 |
| sds_test | 0,250 | 0,093 | 0,402 | 0,308 | 0,349 | 3,71 |

`visdrone_test` corresponde a VisDrone2019-DET test-dev (1.610 imagenes), con pedestrian y people fusionados en person. `sds_test` corresponde a SeaDronesSee v2, con 6 videos completos reservados y el 15% de las imagenes fijas, con swimmer mapeado a person y fotogramas 4K troceados en 2x2. El autor advierte que el espejo publico de HF comparte videos entre train y val, por lo que re-separo por video para evitar fuga de frames; por ello las cifras no son comparables con el leaderboard oficial de SDS. No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un YOLO11s a 1280x1280 en FP16 requiere tipicamente unos pocos GB en GPU, pero el autor no publica la cifra.
- GPU recomendadas: A100 (medicion reportada de 4,14 ms/imagen en visdrone_test).
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de modelo (variante "s") es plausible en RTX 3060/4060 o superiores, pero no hay dato publicado.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime o TensorRT (`.onnx`, opset 17, entrada estatica 1280x1280, requiere NMS externo). No se mencionan vLLM, llama.cpp ni Ollama (no aplican a deteccion).
- Latencia y throughput: 4,14 ms/imagen en visdrone_test y 3,71 ms/imagen en sds_test, medidos en A100 incluyendo pre y postproceso.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia contextual, el modelo se apoya en los pesos base `yolo11s.pt` de Ultralytics, pero no se ofrecen metricas de ese modelo base ni de alternativas como YOLOv8 o detectores especificos de personas aereas, por lo que no es posible establecer una tabla comparativa fiable.

| Modelo | Parametros | Contexto/resolucion | mAP50 (visdrone_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11s-1280-sar-person-e0-visdrone-baseline | no disponible | 1280x1280 | 0,497 | research-only-inherited | HF (yehort) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia de solo investigacion: los pesos heredan los terminos de VisDrone (academico/no comercial); el uso comercial no esta permitido.
- No validado para uso operativo de salvamento: el propio autor advierte que una deteccion perdida puede costar una vida y que debe mantenerse siempre un humano en el bucle.
- Sin datos maritimos en entrenamiento: el rendimiento en `sds_test` (mAP50 0,250) es notablemente inferior al terrestre, lo que refleja un dominio no visto.
- Riesgo de falsos negativos y positivos en escenas con oclusion, vegetacion densa, poca luz o personas de muy pocos pixeles.
- Sesgo de dominio: entrenado solo con VisDrone2019-DET train (entornos urbanos y suburbanos de China), lo que puede limitar la generalizacion a otras geografias, climas y tipos de camara.
- Una sola clase: no distingue personas de otros objetos de interes ni detecta vehiculos o embarcaciones.
- El ONNX exportado es de entrada estatica 1280x1280 y requiere NMS externo; no es un pipeline completo listo para produccion.
- Las metricas de SDS no son comparables con el leaderboard oficial por el re- split por video.
- No hay informacion sobre sesgos demograficos, robustez ante condiciones meteorologicas adversas ni calibracion de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11s-1280-sar-person-e0-visdrone-baseline
- Serie de modelos del autor: https://huggingface.co/yehort (modelos `yehort/*-sar-person-*`)
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- SeaDronesSee v2 (Varga, Kiefer, Messmer, Zell, Univ. Tubingen): https://seadronessee.cs.uni-tuebingen.de/
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales del autor.
