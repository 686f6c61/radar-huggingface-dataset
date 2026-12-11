# yehort/yolo11s-1280-sar-person-e0-visdrone-baseline

## Resumen

El modelo `yolo11s-1280-sar-person-e0-visdrone-baseline` es un detector de objetos de una sola clase (persona) desarrollado por el usuario yehort, pensado especificamente para busqueda y rescate (SAR) con drones, tanto en entornos terrestres como maritimos. Se basa en la arquitectura YOLO11 en su variante "s" (small) de Ultralytics, entrenado a una resolucion de entrada de 1280x1280 pixeles, lo que resulta adecuado para detectar personas de pequeno tamano en imagenes aereas tomadas desde UAV.

El modelo forma parte de una serie de experimentos autonomos del autor (los modelos `yehort/*-sar-person-*`) y en esta iteracion concreta (e0) actua como baseline: se entrena exclusivamente con datos reales de VisDrone2019-DET, sin datos sinteticos ni datos maritimos, con el objetivo de establecer un punto de referencia frente a futuras variantes que incorporaran mezcla sintetica y datos adicionales.

Su relevancia radica en el nicho concreto al que apunta: la deteccion de personas desde dron en contextos de rescate, un problema donde los detectores genericos suelen fallar por el tamano reducido de los objetivos y la variabilidad de perspectiva cenital. La licencia es de solo investigacion, heredada de los terminos de VisDrone (academico/no comercial), lo que restringe su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, detector de una etapa tipo CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada estatica 1280x1280) |
| Tipos de cuantizacion | no disponible (pesos en FP32; ONNX exportado en opset 17) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | research-only-inherited (solo investigacion, heredada de VisDrone) |
| Formato de pesos | PyTorch (`best.pt`, Ultralytics) y ONNX (`best.onnx`, estatico 1280x1280, salida de cabeza cruda, requiere NMS) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante small, un detector de objetos de una etapa basado en redes convolucionales con cuello de botella tipo CSP y cabezas de deteccion multi-escala. La entrada se fija a 1280x1280 pixeles para preservar la resolucion de los objetivos pequenos tipicos de la imagery aerea. Los pesos base son `yolo11s.pt` de Ultralytics.

El entrenamiento se realizo durante 80 epocas, con batch de 16, imagen 1280, semilla 0 y optimizador automatico, manteniendo el resto de hiperparametros por defecto de Ultralytics. Los datos de entrenamiento son exclusivamente reales: VisDrone2019-DET train (6.471 imagenes), mapeando las clases pedestrian y people a una unica clase person. No se emplearon datos maritimos ni sinteticos (proporcion sintetica 0.000, con un tope configurado de 0.10). La model card describe el pipeline de generacion sintetica previsto (fondos cenitales de sd-turbo combinados con recortes de personas reales mediante mascaras SAM2.1), pero en esta variante baseline no se activo.

## Capacidades

- Deteccion de personas en imagenes aereas cenitales y oblicuas tomadas desde dron, en un unico paso de inferencia.
- Deteccion de personas de pequeno tamano (escala de 10 a 70 px en el pipeline sintetico descrito) gracias a la resolucion de entrada de 1280.
- Aplicable a escenarios terrestres y, con reservas, maritimos (aunque el baseline no incluye datos maritimos en entrenamiento).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No dispone de tool calling, razonamiento multi-paso, capacidades linguisticas ni modo thinking; es un detector puro de vision.

## Casos de uso

- Busqueda de personas desaparecidas en entornos de montana o bosque: el modelo procesa fotogramas aereos de vuelos de reconocimiento y marca candidatos para revision humana, adecuado por su entrenamiento en VisDrone y su validacion en el conjunto WiSARD de vuelo en vis visible.
- Vigilancia de playas y rescate maritimo: aunque el baseline no incluye datos maritimos, puede emplearse como punto de partida experimental en deteccion de nadadores, con la advertencia de que su rendimiento en `sds_test` es bajo (mAP50 de 0,250).
- Investigacion academica en deteccion aerea: sirve como baseline reproducible para comparar variantes con datos sinteticos o maritimos, gracias a los scripts incluidos (`train.py`, `evaluate.py`, etc.).
- Analisis post-vuelo de misiones SAR: procesamiento por lotes de imagenes capturadas por UAV para generar listas de candidatos que los equipos de rescate revisan manualmente.
- Evaluacion de pipelines de deteccion en tiempo casi real: con 12,14 ms/imagen en A100 (incluyendo pre y postprocesado) a 1280, es viable para procesamiento en streaming de video aereo.
- Desarrollo de sistemas de alerta temprana en operaciones de proteccion civil: integrado en un flujo con humano en el bucle para priorizar zonas de busqueda.

## Benchmarks y rendimiento

Resultados en datos reales reservados (imgsz=1280, conf=0.001, IoU=0.6):

| Conjunto de test | mAP50 | mAP50-95 | Precision | Recall | F1 | ms/imagen (A100) |
|---|---|---|---|---|---|---|
| visdrone_test | 0.497 | 0.208 | 0.683 | 0.466 | 0.554 | 12.14 |
| sds_test | 0.250 | 0.093 | 0.402 | 0.308 | 0.349 | 10.09 |
| wisard_test | 0.559 | 0.163 | 0.688 | 0.517 | 0.590 | 9.92 |

Notas: `wisard_test` corresponde a un vuelo en vis visible de WiSARD (Broyles, Hayner, Leung, IROS 2022), 264 imagenes y 1.022 personas, nunca usado en entrenamiento. `visdrone_test` es el test-dev de VisDrone2019-DET (1.610 imagenes). `sds_test` es SeaDronesSee v2 con 6 videos completos reservados y un 15% de imagenes fijas, con re-division por video para evitar fuga de fotogramas; los numeros no son comparables con el leaderboard oficial de SDS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un YOLO11s a 1280x1280 requiere tipicamente varios GB, pero el autor no publica la cifra.
- GPU recomendadas: el autor reporta latencias en A100 (9,92 a 12,14 ms/imagen incluyendo pre y postprocesado). No se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la resolucion de 1280 y el modelo small sugieren que podria ejecutarse en GPU consumer modernas, pero no hay datos publicados.
- Opciones de despliegue: Ultralytics (pesos `.pt`) y ONNX Runtime (`.onnx`, opset 17, entrada estatica 1280x1280, salida de cabeza cruda que requiere NMS externo).
- Latencia y throughput: 12,14 ms/imagen en `visdrone_test`, 10,09 ms en `sds_test` y 9,92 ms en `wisard_test`, medidos en A100.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, el propio autor indica que esta variante e0 es el baseline de la serie `yehort/*-sar-person-*`, frente a la cual las demas ejecuciones incorporan datos sinteticos o maritimos, pero no se aportan cifras de esas variantes.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo11s-1280-sar-person-e0-visdrone-baseline | no disponible | 1280x1280 | research-only-inherited | Hugging Face |
| Otras variantes `yehort/*-sar-person-*` | no disponible | no disponible | no disponible | Hugging Face (serie del autor) |

## Limitaciones y advertencias

- Licencia de solo investigacion heredada de VisDrone: no apta para uso comercial sin autorizacion adicional.
- No validado para uso operativo en seguridad humana: una deteccion perdida puede costar una vida; el autor exige mantener siempre un humano en el bucle.
- Entrenado exclusivamente con VisDrone2019-DET: sin datos maritimos ni sinteticos, lo que explica el bajo rendimiento en `sds_test` (mAP50 de 0,250).
- Riesgo de falsos negativos y positivos en condiciones de iluminacion, oclusion o fondos no representados en el conjunto de entrenamiento.
- Los numeros de `sds_test` no son comparables con el leaderboard oficial de SeaDronesSee por la re-division por video.
- No dispone de capacidades linguisticas, de razonamiento ni de tool calling; cualquier uso conversacional o agentico queda fuera de su alcance.
- Los conjuntos de datos de entrenamiento se mantienen privados, lo que limita la reproducibilidad completa del pipeline.
- El ONNX exportado tiene entrada estatica 1280x1280 y salida de cabeza cruda, por lo que requiere un paso de NMS externo en el pipeline de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11s-1280-sar-person-e0-visdrone-baseline
- Repositorio de Ultralytics (framework base): https://github.com/ultralytics/ultralytics
- VisDrone2019-DET (dataset de entrenamiento y test): https://github.com/VisDrone/VisDrone-Dataset
- SeaDronesSee (dataset maritimo de referencia): https://github.com/ikb-a/SeaDronesSee
- WiSARD (Broyles, Hayner, Leung, IROS 2022): https://github.com/cbroyles/WiSARD
- No se han encontrado papers, blogs ni demos adicionales especificos del modelo en la busqueda web.
