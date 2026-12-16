# songhieng/anpr-sea-yolo26n-pose-corners

## Resumen

`anpr-sea-yolo26n-pose-corners` es un modelo de deteccion de matrículas (ANPR) con estimacion de los cuatro vertices de la placa, desarrollado por el usuario `songhieng` sobre la arquitectura YOLO26n-pose de Ultralytics. Resuelve una tarea concreta: localizar la matrícula y devolver sus esquinas (TL, TR, BR, BL) con `kpt_shape [4,3]`, lo que permite rectificacion de perspectiva previa a la lectura OCR. Esta entrenado sobre un subconjunto de 10.432 imagenes del dataset `songhieng/anpr-sea-license-plates` (Camboya, Tailandia, Vietnam, mas CCPD, Open Images y negativos) partiendo de pesos preentrenados en COCO.

El modelo es un proof of concept de investigacion, no un sistema listo para produccion. Entrenado en 11 epocas con un presupuesto de tiempo de 1,5-2 horas, alcanza un AP de 0,646 y un AP50 de 0,920 en test, con un error mediano de esquina del 2,3 % del tamano de la placa. Su interes ahora es como referencia reproducible de un benchmark abierto: incluye una evaluacion de estres con degradaciones simuladas y una comparativa frente a D-FINE-S y D-FINE-N que muestra que, en placas camboyanas, su rendimiento cae por debajo de los detectores D-FINE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-pose (Ultralytics), deteccion de objetos con cabeza de keypoints (4 puntos de esquina) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

YOLO26n-pose es una variante de la familia YOLO26 de Ultralytics que anade a la deteccion de cajas una cabeza de regresion de keypoints. En este caso la salida son cuatro esquinas por placa en orden TL, TR, BR, BL, con `kpt_shape [4,3]` (x, y, visibilidad). El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante 11 epocas con un presupuesto de tiempo de aproximadamente 1,5-2 horas.

Los datos proceden de un subconjunto de 10.432 imagenes de `songhieng/anpr-sea-license-plates`, que agrega imagenes de Camboya, Tailandia y Vietnam junto con CCPD, Open Images y negativos sin placa. La supervision de esquinas cubre 2.224 placas con esquinas anotadas por humanos o derivadas de poligonos del dataset; no se emplearon etiquetas generadas con SAM. Las metricas de esquina se calculan solo contra verdad de referencia humana o poligonal, con el error definido como el peor de los cuatro vertices relativo al tamano de la placa. La latencia se omite porque se midio en un host cargado y no se considera fiable.

## Capacidades

- Deteccion de matrículas en imagenes con salida de caja delimitadora y cuatro keypoints de esquina.
- Estimacion de geometria de la placa (esquinas TL, TR, BR, BL) para rectificacion de perspectiva.
- Deteccion multilingue/multirregion: el dataset cubre Camboya, Tailandia, Vietnam e imagenes internacionales (CCPD, Open Images).
- Manejo de imagenes sin placa: el modelo esta entrenado con negativos y reporta una tasa de falsos positivos del 9,2 % (umbral 0,5) y del 6,1 % (umbral 0,7).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio.
- No dispone de modo de pensamiento ni de vision general mas alla de la deteccion de placas.

## Casos de uso

- Control de acceso en parkings: el modelo localiza la placa y devuelve sus esquinas, lo que permite rectificar la perspectiva antes de pasar la imagen a un OCR y comparar la matrícula con una lista blanca. Es adecuado por su salida de keypoints, aunque su recall en condiciones dificiles limita el uso a entornos controlados.
- Analisis de trafico en carretera: deteccion de placas en imagenes de camaras fijas con vehiculos a distancia moderada; el modelo mantiene un recall de 0,858 con placas al 35 % de tamano y 0,901 con baja resolucion.
- Prototipado de pipelines ANPR en el sudeste asiatico: sirve como linea base rapida para equipos que quieran validar un flujo deteccion + rectificacion + OCR sobre placas de Camboya, Tailandia y Vietnam antes de invertir en un modelo de produccion.
- Filtrado de imagenes sin placa: con umbral 0,7 la tasa de falsos positivos es del 6,1 %, por lo que puede usarse como pre-filtro para descartar imagenes sin matrícula en grandes volumenes.
- Investigacion y benchmarking: el modelo incluye un informe de estres con degradaciones simuladas (noche, lluvia, desenfoque, JPEG, rotacion) y una comparativa con D-FINE-S y D-FINE-N, lo que lo convierte en una referencia reproducible para comparar detectores de placas.
- Evaluacion de robustez ante condiciones adversas: util para medir la caida de recall bajo motion blur (0,329), defocus (0,114) o lluvia (0,539) y decidir si conviene un detector alternativo en escenarios de camara CCTV nocturna.

## Benchmarks y rendimiento

Metricas de test reportadas por el autor:

| Metrica | Valor |
|---|---|
| AP / AP50 | 0,646 / 0,920 |
| AR@100 | 0,718 |
| AP50 Camboya / Tailandia / Vietnam | 0,952 / 0,974 / 0,980 |
| AP50 internacional | 0,722 |
| Tasa de FP en imagenes negativas | 0,092 |
| Error mediano / p95 de esquina | 2,3 % / 6,6 % |
| Placas con error <= 5 % | 89,8 % |
| Epocas | 11 (con presupuesto de tiempo) |

Comparativa en imagenes camboyanas retenidas (620 imagenes, 647 placas) bajo degradaciones simuladas, recall con confianza >= 0,5:

| Condicion | D-FINE-S | D-FINE-N | YOLO26n-pose |
|---|---|---|---|
| Limpia | 0,994 | 0,988 | 0,960 |
| Noche | 0,985 | 0,972 | 0,929 |
| Noche CCTV | 0,895 | 0,875 | 0,643 |
| Motion blur | 0,872 | 0,773 | 0,329 |
| Defocus blur | 0,539 | 0,580 | 0,114 |
| Lluvia | 0,957 | 0,927 | 0,539 |
| Niebla | 0,995 | 0,988 | 0,940 |
| Glare | 0,910 | 0,889 | 0,700 |
| Baja resolucion | 0,963 | 0,951 | 0,901 |
| JPEG fuerte | 0,955 | 0,947 | 0,906 |
| Lejania (35 % tamano) | 0,951 | 0,929 | 0,858 |
| Inclinacion de camara | 0,986 | 0,978 | 0,954 |
| Rotacion 10-20 grados | 0,952 | 0,963 | 0,917 |
| Placa parcialmente bloqueada (35 %) | 0,839 | 0,853 | 0,844 |
| Placas de moto (limpias) | 0,956 | 0,911 | 0,778 |
| Placas de coche (limpias) | 0,972 | 0,944 | 0,833 |
| Placas pequenas < 40 px (limpias) | 0,880 | 0,760 | 0,600 |
| Imagenes con varias placas (limpias) | 0,927 | 0,854 | 0,634 |
| Imagenes sin placa con falsa alarma | 15,6 % | 24,1 % | 9,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un modelo de la familia YOLO26n (variante nano), el consumo esperado es bajo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. El autor no publica requisitos ni GPU empleadas.
- Encaje en GPU de consumo: no disponible de forma explicita; el modelo nano es de tamano reducido, pero no se confirma.
- Opciones de despliegue: inferencia mediante la libreria `ultralytics` cargando `best.pt` con `YOLO("best.pt")`. No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor indica explicitamente que la latencia se omitio porque se midio en un host cargado y no es fiable.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (Camboya, limpia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26n-pose (este) | Detector + 4 keypoints | no disponible | no aplica | recall 0,960; AP50 0,920 | AGPL-3.0 | Hugging Face |
| D-FINE-S | Detector de objetos | no disponible | no aplica | recall 0,994; FP 15,6 % | no disponible | citado en el informe del autor |
| D-FINE-N | Detector de objetos | no disponible | no aplica | recall 0,988; FP 24,1 % | no disponible | citado en el informe del autor |

D-FINE-S es el mas robusto en el conjunto de pruebas camboyano y el recomendado por el propio autor para Camboya. YOLO26n-pose solo supera a D-FINE-S y D-FINE-N en la tasa de falsos positivos sobre imagenes sin placa (9,5 % frente a 15,6 % y 24,1 %) y en rotacion no es el mejor. No se dispone de datos de parametros ni de licencia de los modelos D-FINE en la informacion proporcionada.

## Limitaciones y advertencias

- Proof of concept, no listo para produccion: el propio autor lo declara explicitamente.
- Las esquinas no transfieren bien a placas camboyanas: incluso en imagenes limpias aparecen a menudo sesgadas o recortan parte de la placa; la ventaja observada en placas chinas (CCPD) no se mantiene en Camboya.
- Degradacion severa bajo motion blur (recall 0,329), defocus (0,114) y lluvia (0,539).
- No hay verdad de referencia manual de esquinas para placas camboyanas; la precision de esquina en ese pais solo se ha comprobado visualmente.
- Las condiciones del test de estres son degradaciones simuladas, no grabaciones reales de noche o lluvia.
- Bajo recall en imagenes con varias placas (0,634), placas pequenas < 40 px (0,600) y placas de moto (0,778).
- Sesgos conocidos: no disponibles; el dataset combina paises y fuentes con distribuciones distintas, lo que puede introducir sesgo por region.
- Riesgo de alucinacion: no aplica a un detector, pero si hay riesgo de falsos positivos (9,2 % en imagenes sin placa a umbral 0,5).
- Restricciones de licencia: AGPL-3.0 para el modelo; ademas, los datos de entrenamiento incluyen fuentes con licencias propias (CCPD es solo para investigacion), por lo que debe revisarse la ficha del dataset antes de cualquier uso comercial.
- La metrica de pose integrada de Ultralytics usa sigmas OKS de persona COCO y no es significativa para placas; hay que usar las metricas de esquina del informe.
- No hay datos de latencia fiables ni de requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songhieng/anpr-sea-yolo26n-pose-corners
- Dataset de entrenamiento: https://huggingface.co/datasets/songhieng/anpr-sea-license-plates
- Informe de evaluacion: `reports/eval_yolo26n_pose.md` (referenciado en la model card, sin URL directa)
- Test de estres Camboya: `reports/stress_test_cambodia.json` (referenciado en la model card, sin URL directa)
- Comparativa completa: `reports/stress_test_cambodia.md` (referenciado en la model card, sin URL directa)
- Ultralytics (framework): no se proporciona URL en la informacion disponible
