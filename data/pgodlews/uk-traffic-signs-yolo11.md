# pgodlews/uk-traffic-signs-yolo11

## Resumen

`uk-traffic-signs-yolo11` es un conjunto de pesos basados en YOLO11 (Ultralytics) para la deteccion y clasificacion de senales de trafico del Reino Unido en video de salpicadero (dashcam frontal). Lo publica el usuario `pgodlews` en Hugging Face y resuelve un problema muy concreto: localizar senales viales por forma y color y, despues, nombrarlas entre 54 clases del reglamento britanico TSRGD (Traffic Signs Regulations and General Directions), que cubre limites de velocidad, ceda el paso, prohibido el paso, limites de peso, triangulos de advertencia, flechas azules y similares.

El sistema es una cadena de dos etapas: un detector YOLO11 (variantes n, s, m y l) que agrupa las senales en 8 categorias morfologicas y un clasificador YOLO11n-cls sobre recortes de 96x96 que asigna la clase TSRGD final. Los pesos son deliberadamente ligeros (entre 1,6 M y 25,3 M de parametros) para ejecutarse mas rapido que la camara en una Jetson Orin. Todo el entrenamiento se hizo con grabaciones de un unico vehiculo (camara frontal Tesla HW3, 1280x960 a 36 fps) circulando por carreteras britanicas.

La relevancia actual es practica: es un ejemplo de modelo de vision pequeno, exportable a ONNX y TensorRT, orientado a despliegue en el borde (edge) para asistencia a la conduccion o para anonimizado y catalogado de grabaciones. No es un modelo de lenguaje ni un modelo fundacional: es un detector/ clasificador de dominio muy especifico, con licencia AGPL-3.0 y sin datos de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics): detector convolucional de una etapa + clasificador YOLO11n-cls |
| Parametros totales | 2,6 M (n) / 9,4 M (s) / 20,1 M (m) / 25,3 M (l) en detectores; 1,6 M en clasificador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | exportacion ONNX (opset 17, entrada fija, batch 1); no se documentan cuantizaciones INT8/FP16 explicitas, aunque la model card menciona construccion de motores TensorRT |
| Idiomas soportados | no disponible (modelo de vision; las senales son del Reino Unido) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics) y `.onnx` (detectores 960x1280, clasificador 96) |

## Arquitectura y entrenamiento

El detector sigue la arquitectura YOLO11 de Ultralytics, una red convolucional de una etapa con cuello de agregacion multi-escala y cabecera de deteccion sin anclas. Se ofrecen cuatro escalas (n, s, m, l) con 2,6 M, 9,4 M, 20,1 M y 25,3 M de parametros respectivamente. La salida del detector no es la clase TSRGD final, sino una de 8 agrupaciones morfologicas (por ejemplo `speed_limit`, `national_speed_limit` o `red_circle_other`). El clasificador es un YOLO11n-cls de 1,6 M de parametros que opera sobre recortes de 96x96 y devuelve una de 54 clases TSRGD, con una clase `other` para casos ambiguos, no reconocidos o recortes ilegibles.

El entrenamiento se realizo exclusivamente con metraje de un coche en carreteras del Reino Unido (camara frontal Tesla HW3, 1280x960 a 36 fps). La model card indica que los datos de entrenamiento y el codigo de construccion del dataset no estan publicados. Se mencionan varias versiones del conjunto de entrenamiento: `v2` (solo luz diurna), `v3` (con menos fotogramas nocturnos y casi sin fotogramas vacios) y `v4` (con mas fotogramas nocturnos y fotogramas vacios, la version por defecto). No se detalla el numero de tokens ni de imagenes de entrenamiento, ni si hubo tecnicas de aumento de datos, destilacion o ajuste fino con RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de senales de trafico del Reino Unido en imagenes y video de dashcam frontal, agrupadas en 8 categorias morfologicas.
- Clasificacion de senales en 54 clases TSRGD mediante un clasificador independiente sobre recortes de la cara de la senal.
- Capacidad de responder `other` ante senales fuera de las 54 clases, objetos que no son senales o recortes demasiado pequenos o borrosos.
- Funcionamiento en video: la model card recomienda rastrear cada senal y combinar las respuestas del clasificador a lo largo de los fotogramas.
- Deteccion de paneles direccionales (`direction_info`) para poder difuminar nombres de lugares antes de publicar metraje.
- Exportacion a ONNX (opset 17, entrada fija, batch 1) para construir motores TensorRT y desplegar en Jetson.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Asistencia a la conduccion en el borde: el detector y el clasificador pueden ejecutarse en una Jetson Orin a mas velocidad que la camara, avisando de limites de velocidad, ceda el paso o prohibiciones en tiempo real.
- Anonimizado de grabaciones de dashcam: el detector localiza paneles direccionales (`direction_info`) para difuminar nombres de lugares antes de publicar el video.
- Catalogado y busqueda de archivos de video: procesar grabaciones y etiquetar cada senal detectada permite indexar el metraje por tipo de senal y localizacion aproximada.
- Analisis de infraestructura vial: agregar las detecciones sobre muchas horas de grabacion para inventariar senales y detectar tramos con senalizacion ausente o degradada.
- Validacion de sistemas ADAS: usar el modelo como referencia para comprobar si un sistema de reconocimiento de senales de un vehiculo detecta correctamente las senales de una ruta concreta.
- Prototipado rapido en investigacion: los pesos ligeros y las exportaciones ONNX permiten integrar el modelo en pipelines de vision con OpenCV y Ultralytics sin infraestructura pesada.
- Formacion y demos: el repositorio incluye una galeria de 50 de las 54 clases recortadas del metraje, util para demostraciones y material docente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). El conjunto de test es de etiquetado automatico y no esta publicado.

| Modelo | Tarea / metrica | Valor |
|---|---|---|
| multi8-v4-s | mAP50 (deteccion) | 0,855 |
| multi8-v4-s | mAP50-95 (deteccion) | 0,662 |
| multi8-v4-s | Precision | 0,834 |
| multi8-v4-s | Recall | 0,835 |
| multi8-v4-m | mAP50 (deteccion) | 0,853 |
| multi8-v4-m | mAP50-95 (deteccion) | 0,681 |
| multi8-v3-n | mAP50 (deteccion) | 0,822 |
| multi8-v3-n | mAP50-95 (deteccion) | 0,634 |
| cls-tsrgd54-v9-reviewed | Top-1 tras agrupar en 23 clases padre (clasificacion) | 0,8891 |

Conjuntos de evaluacion: deteccion sobre 742 fotogramas de dashcam frontal del Reino Unido con 1.406 cajas (`road-sign-multi8-test-v1`); clasificacion sobre 532 recortes de senales y 150 no-senales (`road-sign-tv`). En clasificacion, el 7 % de las respuestas fueron `other`.

## Requisitos de hardware

- VRAM estimada: muy baja. El detector mas pequeno (`multi8-v3-n`, 6 MB) y el clasificador (3 MB) caben en cualquier GPU consumer; el detector grande (`multi8-v4-l`, 25,3 M de parametros) tambien es trivial para una GPU moderna.
- GPU recomendadas: Jetson Orin (objetivo declarado por el autor), Jetson Orin Nano para el modelo `n`, y cualquier GPU consumer (RTX 3060 o superior) para desarrollo y pruebas.
- Cabe en GPU consumer: si, sin problema, incluso en GPUs de gama baja o en CPU para inferencia no critica.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (motores a partir de las exportaciones ONNX incluidas), y en general cualquier runtime que soporte ONNX.
- Latencia y throughput: no se publican cifras concretas; el autor afirma que los modelos son lo bastante pequenos para ejecutarse mas rapido que la camara en una Jetson Orin, pero no da numeros de FPS ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uk-traffic-signs-yolo11 (este) | 2,6 M - 25,3 M (detector) + 1,6 M (clasificador) | Imagen 1280x960, recortes 96x96 | mAP50 hasta 0,855; clasificacion top-1 0,8891 | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11 (base) | 2,6 M - 25,3 M segun escala | Imagen variable | No disponible en esta ficha | AGPL-3.0 | Ultralytics / Hugging Face |
| Detectores genericos de senales de trafico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada; la comparativa se limita al modelo base YOLO11 del que deriva.

## Limitaciones y advertencias

- Entrenado con metraje de un unico vehiculo y una unica camara (Tesla HW3, 1280x960, 36 fps) en carreteras del Reino Unido; la generalizacion a otras camaras, paises o condiciones de iluminacion no esta validada.
- Los conjuntos de test son de etiquetado automatico y no estan publicados; los resultados no estan verificados de forma independiente.
- No se publican los datos de entrenamiento ni el codigo que los construyo, lo que dificulta la reproducibilidad y la auditoria de sesgos.
- La clasificacion se limita a 54 clases TSRGD; senales fuera de ese conjunto se responden como `other`.
- El clasificador puede fallar en senales lejanas o borrosas; la model card recomienda combinar respuestas a lo largo de varios fotogramas en video.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente; conviene revisar las implicaciones antes de integrarlo en un producto.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja visibilidad; las versiones `v2` (solo diurno) son claramente mas debiles de noche.
- Los paneles direccionales contienen nombres de lugares; es necesario difuminarlos si se publica el metraje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
- Repositorio base Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Reglamento TSRGD (Traffic Signs Regulations and General Directions): no disponible en la informacion proporcionada
