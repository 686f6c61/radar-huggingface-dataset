# songhieng/anpr-sea-dfine-n-corners

## Resumen

D-FINE-N + 4 plate corners es un modelo de deteccion de matricula y keypoints desarrollado por el usuario de Hugging Face songhieng. Se trata de una variante del detector D-FINE en su tamano "n" (nano) adaptada para localizar matriculas de vehiculos y predecir las cuatro esquinas de cada placa (TL, TR, BR, BL), lo que permite posteriormente aplicar correccion de perspectiva para tareas de reconocimiento automatico de matriculas (ANPR). El modelo se distribuye en formato ONNX con licencia Apache 2.0 y un tamano de repositorio de aproximadamente 0,1 GB.

El modelo se entrena sobre un subconjunto de 10.432 imagenes del dataset songhieng/anpr-sea-license-plates, que combina imagenes de Camboya, Tailandia y Vietnam con CCPD, Open Images y ejemplos negativos. Parte de pesos preentrenados en COCO y realiza 8 epocas de entrenamiento (aproximadamente 1,5 a 2 horas). La supervision de esquinas cubre 2.224 placas con esquinas humanas o poligonos del dataset.

Es relevante porque aborda un caso practico poco cubierto: la deteccion de matriculas del sudeste asiatico con estimacion de orientacion, un paso previo imprescindible para el reconocimiento OCR en condiciones de camara reales. El autor lo declara explicitamente como prueba de concepto, no listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer-based con distribucion fina, variante nano) con cabeza de keypoints |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; exportacion ONNX opset 17 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 (con caveats sobre licencias de los datos de entrenamiento) |
| Formato de pesos | ONNX (opset 17) y PyTorch (`final_ema.pth`, `last.pth`) |

## Arquitectura y entrenamiento

El modelo se basa en D-FINE, un detector de objetos de la familia de los detectores transformer con refinamiento iterativo de cajas (distribucion fina), en su variante "n" (nano). Sobre el backbone y la cabeza de deteccion se anade una cabeza de keypoints (`DFINEKpt` con `with_kpts=True`) que predice cuatro puntos por instancia, correspondientes a las esquinas de la matricula en orden TL, TR, BR, BL. La salida ONNX tiene entrada `images` de forma [1, 3, 640, 640] en RGB con valores 0-1 y tres salidas: `logits` [1, 300, 1], `boxes` [1, 300, 4] en cxcywh normalizado y `kpts` [1, 300, 4, 2] en xy normalizado.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante 8 epocas (aproximadamente 1,5 a 2 horas) sobre 10.432 imagenes del dataset songhieng/anpr-sea-license-plates, que incluye imagenes de Camboya, Tailandia y Vietnam, ademas de CCPD, Open Images y ejemplos negativos. La supervision de esquinas se realiza sobre 2.224 placas con esquinas anotadas por humanos o poligonos del dataset, sin etiquetas generadas por SAM. El autor no reporta uso de RLHF ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de matriculas de vehiculos en imagenes RGB a 640x640.
- Prediccion de las cuatro esquinas de cada matricula (TL, TR, BR, BL) en coordenadas normalizadas, util para rectificacion de perspectiva.
- Deteccion de multiples placas en una misma imagen (recall 0,854 en imagenes con varias placas).
- Deteccion en vehiculos de distinto tipo: coche, motocicleta y tuk-tuk.
- Deteccion bajo condiciones degradadas simuladas: noche, CCTV oscuro, desenfoque, lluvia, niebla, reflejos, baja resolucion, JPEG agresivo y rotacion.
- Exportacion a ONNX opset 17 verificada frente a PyTorch (diferencia absoluta maxima <= 1,5e-4).
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento, al ser un modelo puramente de vision.

## Casos de uso

- Reconocimiento automatico de matriculas en el sudeste asiatico: el modelo actua como primera etapa del pipeline ANPR, localizando la placa y sus cuatro esquinas para aplicar una transformacion de perspectiva antes de pasar la region rectificada a un OCR. Su AP50 de 0,953 en Camboya, 0,968 en Tailandia y 0,985 en Vietnam lo hace adecuado para este rol en esas regiones.
- Control de accesos en parkings y urbanizaciones: integrado en una camara fija, el modelo detecta la placa y su orientacion; con la rectificacion se puede leer la matricula para abrir la barrera o registrar la entrada. El recall de 0,988 en condiciones limpias y 0,972 en noche simulada respalda este uso.
- Analisis de trafico y aforo vehicular: en imagenes con varias placas el modelo mantiene un recall de 0,854, lo que permite contar vehiculos y clasificar matriculas en fotogramas de camaras de trafico.
- Auditoria de imagenes historicas o bases de datos: al aceptar imagenes de baja resolucion (recall 0,951) y JPEG muy comprimido (0,947), sirve para procesar lotes de imagenes archivadas y extraer regiones de matricula.
- Deteccion en motocicletas y tuk-tuks: con recall de 0,911 en motos y 1,0 en tuk-tuks (muestra pequena de 4 placas), cubre un nicho frecuente en el sudeste asiatico que muchos detectores genericos no manejan bien.
- Prototipado rapido de sistemas de vision: al estar exportado a ONNX y pesar aproximadamente 0,1 GB, se puede desplegar en un prototipo local con ONNX Runtime para validar la viabilidad de un producto ANPR antes de invertir en un modelo en produccion.
- Filtrado previo en pipelines de OCR: el modelo puede descartar imagenes sin matricula o con placas demasiado pequenas antes de invocar un OCR mas costoso, aunque con la advertencia de una tasa de falsos positivos del 24,1% en imagenes sin placa a umbral 0,5 (13,6% a umbral 0,7).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| AP / AP50 en test | 0,677 / 0,926 |
| AR@100 | 0,798 |
| AP50 Camboya / Tailandia / Vietnam | 0,953 / 0,968 / 0,985 |
| AP50 internacional | 0,741 |
| Tasa de falsos positivos en imagenes negativas | 0,241 |
| Error mediano / p95 de esquinas | 3,2% / 8,4% |
| Placas dentro del 5% de error | 78,3% |
| Epocas | 8 |

Prueba de estres en Camboya (620 imagenes, 647 placas, confianza >= 0,5, degradaciones simuladas):

| Condicion | Recall D-FINE-N | Deriva de esquinas (mediana / <=5%) |
|---|---|---|
| Limpia | 0,988 | no aplica |
| Noche | 0,972 | 0,025 / 0,89 |
| Noche CCTV | 0,875 | 0,044 / 0,591 |
| Desenfoque de movimiento | 0,773 | 0,075 / 0,282 |
| Desenfoque (defocus) | 0,58 | 0,063 / 0,329 |
| Baja resolucion | 0,951 | 0,033 / 0,79 |
| Lejania (35% tamano) | 0,929 | 0,074 / 0,264 |
| JPEG q8 | 0,947 | 0,029 / 0,83 |
| Lluvia | 0,927 | 0,036 / 0,684 |
| Niebla | 0,988 | 0,013 / 0,97 |
| Reflejos | 0,889 | 0,027 / 0,772 |
| Inclinacion de camara | 0,978 | 0,04 / 0,651 |
| Rotacion 10-20 grados | 0,963 | 0,074 / 0,201 |
| Oclusion 35% | 0,853 | 0,342 / 0,002 |

Comparativa con D-FINE-S y YOLO26n-pose en las mismas condiciones (recall, confianza >= 0,5):

| Condicion (placas) | D-FINE-S | D-FINE-N | YOLO26n-pose |
|---|---|---|---|
| Limpia (647) | 0,994 | 0,988 | 0,96 |
| Noche (647) | 0,985 | 0,972 | 0,929 |
| Noche CCTV (647) | 0,895 | 0,875 | 0,643 |
| Desenfoque movimiento (647) | 0,872 | 0,773 | 0,329 |
| Defocus (647) | 0,539 | 0,58 | 0,114 |
| Lluvia (647) | 0,957 | 0,927 | 0,539 |
| Niebla (647) | 0,995 | 0,988 | 0,94 |
| Reflejos (647) | 0,91 | 0,889 | 0,7 |
| Baja resolucion (647) | 0,963 | 0,951 | 0,901 |
| JPEG agresivo (647) | 0,955 | 0,947 | 0,906 |
| Lejania 35% (647) | 0,951 | 0,929 | 0,858 |
| Inclinacion (647) | 0,986 | 0,978 | 0,954 |
| Rotacion 10-20 grados (647) | 0,952 | 0,963 | 0,917 |
| Oclusion 35% (647) | 0,839 | 0,853 | 0,844 |
| Motos limpia (45) | 0,956 | 0,911 | 0,778 |
| Coches limpia (36) | 0,972 | 0,944 | 0,833 |
| Placas pequenas <40 px (25) | 0,88 | 0,76 | 0,6 |
| Varias placas limpia (41) | 0,927 | 0,854 | 0,634 |
| Falsos positivos en imagenes sin placa | 15,6% | 24,1% | 9,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa aproximadamente 0,1 GB y el modelo es de variante nano, por lo que es previsible que quepa en GPU de gama baja, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El modelo es pequeno (D-FINE-N) y la exportacion ONNX permite ejecucion en CPU con ONNX Runtime, pero no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano nano y la entrada 640x640, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: ONNX Runtime (formato ONNX opset 17), PyTorch con el codigo `src/dfine_kpt.py` del repositorio de entrenamiento y D-FINE en el commit 956d1709. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor indica explicitamente que la latencia se omitio porque se midio en un host cargado y no es fiable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recall limpio Camboya) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE-N + 4 corners (este modelo) | no disponible (variante nano) | no aplica | 0,988 | Apache 2.0 | ONNX y PyTorch |
| D-FINE-S + 4 corners | no disponible (variante small) | no aplica | 0,994 | no disponible | no disponible en la informacion |
| YOLO26n-pose | no disponible | no aplica | 0,96 | no disponible | no disponible en la informacion |

El autor concluye que D-FINE-S es el modelo mas robusto en conjunto y el recomendado para Camboya, mientras que D-FINE-N es la opcion ligera. YOLO26n-pose queda por detras en la mayoria de condiciones, con especial degradacion en desenfoque de movimiento (0,329) y lluvia (0,539), y con esquinas poco fiables en placas camboyanas. En falsos positivos sobre imagenes sin placa, YOLO26n-pose obtiene la mejor cifra (9,5% frente a 24,1% de D-FINE-N).

## Limitaciones y advertencias

- Prueba de concepto declarada por el autor, no lista para produccion.
- Tasa de falsos positivos del 24,1% en imagenes sin placa con umbral 0,5 (13,6% con umbral 0,7), lo que exige umbrales altos o post-procesado en produccion.
- Peor rendimiento en desenfoque (recall 0,58), desenfoque de movimiento (0,773) y oclusion del 35% (0,853).
- Las condiciones de estres son degradaciones simuladas, no grabaciones reales de noche o lluvia.
- No existe ground truth de esquinas anotado a mano para placas camboyanas; la precision de esquinas en esa region se comprobo solo visualmente.
- Deriva de esquinas elevada en placas parcialmente ocluidas (0,342 de mediana), ya que las esquinas se ajustan a la parte visible.
- El entrenamiento incluye fuentes con licencias propias, como CCPD, que es solo para investigacion; el autor recomienda revisar la ficha del dataset antes de cualquier uso comercial, pese a que la licencia del modelo sea Apache 2.0.
- El uso requiere el codigo fuente del repositorio de entrenamiento y la version de D-FINE en el commit 956d1709 para cargar los pesos PyTorch.
- Sin datos de latencia fiables ni requisitos de hardware publicados.
- El modelo no tiene capacidades linguisticas ni de razonamiento; su alcance se limita a deteccion y keypoints de matriculas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songhieng/anpr-sea-dfine-n-corners
- Dataset de entrenamiento: https://huggingface.co/datasets/songhieng/anpr-sea-license-plates
- Informe de evaluacion completo (referenciado en la model card): `reports/eval_dfine_n.md`
- Informe de prueba de estres en Camboya (referenciado): `reports/stress_test_cambodia.md`
- Repositorio de entrenamiento (referenciado como "training repo"): no disponible como URL en la informacion proporcionada
- D-FINE (commit 956d1709, referenciado): no disponible como URL en la informacion proporcionada
