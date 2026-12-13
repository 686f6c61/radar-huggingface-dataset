# zaltahir/kaptchaocr-small-det

## Resumen

KaptchaOCR `ft-small-det` es un modelo de deteccion de glifos disenado especificamente para resolver CAPTCHAs de tipo click, en los que los caracteres aparecen dispersos por la imagen y el usuario debe pulsarlos en un orden concreto. Lo desarrolla el autor zaltahir dentro del proyecto KaptchaOCR y su funcion es localizar una caja delimitadora alrededor de cada caracter individual, para que un modelo lector posterior pueda interpretarlos y ordenar los clics. No es un detector de objetos generico: no reconoce coches, semaforos ni similares.

Tecnicamente es un modelo ONNX de 9,5 MB derivado del detector small de PP-OCRv6 (PaddleOCR), con arquitectura DB (differentiable binarization), que produce un mapa de probabilidad por pixel de "esto es texto" y lo convierte en cajas mediante umbralizado y agrupacion de regiones. Se entrena sobre 20.000 imagenes sinteticas de 320x160 con caracteres ingleses y chinos en disposicion dispersa.

Su relevancia practica esta en el equilibrio entre precision y coste: alcanza un F1@0.5 del 95,8% con 270 ms por imagen, practicamente la misma precision que la variante medium de 59 MB pero unas cinco veces mas rapida, lo que lo convierte en la opcion por defecto del pipeline KaptchaOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DB (differentiable binarization) sobre detector PP-OCRv6 small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX de 9,5 MB) |
| Idiomas soportados | caracteres ingleses y chinos (entrenamiento sintetico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`small_det.onnx`) |
| Entrada | imagen RGB, redimensionada a cuadrado con padding |
| Salida | mapa de probabilidad por pixel y cajas delimitadoras por caracter |
| Tamano del repo | 0,0 GB (modelo de 9,5 MB) |
| Libreria | onnxruntime |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DB (differentiable binarization), habitual en deteccion de texto: la red produce un mapa de probabilidad por pixel que indica la presencia de texto, y un postprocesado con umbrales convierte cada region conexa en una caja. Los parametros de inferencia publicados por el autor son `thresh` 0.2, `box_thresh` 0.4, `unclip_ratio` 1.4, `max_candidates` 3000, `nms_thr` 0.3 y `score_thr` 0.1, aplicados sobre la salida del modelo.

El entrenamiento se realizo mediante fine-tuning del detector small de PP-OCRv6 sobre el dataset `zaltahir/kaptchaocr-det`, compuesto por 20.000 imagenes sinteticas de 320x160 con caracteres ingleses y chinos en disposicion dispersa. La validacion se hizo sobre dos conjuntos (`val` y `val2`) de 200 imagenes cada uno. No se documenta el numero de tokens ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Deteccion de glifos individuales: localiza una caja por caracter en imagenes con texto disperso.
- Soporte de alfabeto latino y chino, segun los datos de entrenamiento.
- Generacion de cajas con distintos umbrales de solapamiento (IoU), permitiendo ajustar precision frente a recall.
- Integracion con el pipeline KaptchaOCR para resolver CAPTCHAs de click junto a un modelo lector.
- Ejecucion via onnxruntime, sin dependencias de GPU propietarias.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de vision.

## Casos de uso

- Resolucion automatizada de CAPTCHAs de click: el modelo localiza cada caracter disperso y el lector posterior lo interpreta, permitiendo ordenar los clics correctamente.
- Preprocesado en pipelines de OCR con texto no alineado: util cuando el texto aparece disperso y los detectores de linea convencionales fallan.
- Automatizacion de pruebas de accesibilidad: verificar que los CAPTCHAs generados contienen el numero esperado de caracteres y en posiciones validas.
- Generacion de datos de entrenamiento: usar las cajas detectadas para etiquetar automaticamente nuevas imagenes sinteticas.
- Despliegue en entornos con recursos limitados: su tamano de 9,5 MB y su latencia de 270 ms permiten ejecutarlo en CPU o en dispositivos edge.
- Monitorizacion de calidad de generadores de CAPTCHA: comparar las cajas detectadas con las posiciones reales para medir la dificultad del reto.
- Filtrado previo en sistemas anti-bot: identificar imagenes que contienen texto disperso antes de aplicar tecnicas mas costosas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 400 imagenes sinteticas recien generadas con 1.800 caracteres (ingles y chino, disposicion dispersa):

| Metrica | Valor |
|---|---:|
| Recall@0.5 | 97,7% |
| Precision@0.5 | 93,9% |
| F1@0.5 | 95,8% |
| F1@0.75 | 50,5% |
| Mean IoU | 0,750 |
| Latencia media | 270 ms |

Comparativa con alternativas segun el autor:

| Modelo | Tamano | F1@0.5 | F1@0.75 | Tiempo por imagen |
|---|---:|---:|---:|---:|
| `ft-small-det` (este modelo) | 9,5 MB | 95,8% | 50,5% | 270 ms |
| `ft-medium-det` | 59 MB | 95,7% | 63,1% | 1.315 ms |
| Detectores PP-OCRv6 estandar | no disponible | 12-32% | no disponible | no disponible |
| ddddocr | no disponible | 57,5% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo de 9,5 MB puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: onnxruntime (libreria nativa), servidor KaptchaOCR (`kaptchaocr --det --det-path small_det.onnx`) y el manifest `model/models.json`.
- Latencia: 270 ms por imagen segun el autor (entorno no especificado).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | F1@0.5 | F1@0.75 | Latencia | Licencia |
|---|---:|---:|---:|---:|---|
| `ft-small-det` | 9,5 MB | 95,8% | 50,5% | 270 ms | Apache-2.0 |
| `ft-medium-det` | 59 MB | 95,7% | 63,1% | 1.315 ms | Apache-2.0 (presumible) |
| PP-OCRv6 small (base) | no disponible | 12-32% | no disponible | no disponible | Apache-2.0 |
| ddddocr | no disponible | 57,5% | no disponible | no disponible | no disponible |

La variante medium ofrece cajas mas ajustadas (F1@0.75 de 63,1% frente a 50,5%) a costa de unas cinco veces mas latencia y seis veces mas tamano. Los detectores PP-OCRv6 sin fine-tuning fallan en este escenario porque agrupan lineas completas en una sola caja.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con imagenes sinteticas del mismo generador que los datos de entrenamiento; se espera un rendimiento inferior en CAPTCHAs reales.
- No es un detector de objetos generico: no reconoce clases como coches o semaforos.
- En el pipeline completo, aproximadamente el 88% de los caracteres latinos y el 78% de los chinos se leen correctamente despues de la deteccion, sin prompt; proporcionar los caracteres del prompt mejora la tasa.
- F1@0.75 limitado (50,5%), por lo que las cajas no son especialmente ajustadas; puede afectar a tareas que requieran localizacion precisa.
- Sesgos conocidos: no documentados mas alla de la limitacion a alfabetos latino y chino.
- Riesgo de alucinacion: no aplica al ser un detector, pero puede generar falsos positivos en regiones con textura similar a texto.
- Licencia Apache-2.0, permisiva para uso comercial; el modelo base PP-OCRv6 tambien es Apache-2.0.
- Para produccion, conviene validar sobre una muestra representativa de CAPTCHAs reales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/kaptchaocr-small-det
- Modelo medium: https://huggingface.co/zaltahir/kaptchaocr-medium-det
- Dataset de entrenamiento: https://huggingface.co/datasets/zaltahir/kaptchaocr-det
- Repositorio GitHub del proyecto: https://github.com/ozalt/kaptchaocr
- Coleccion de modelos y datasets: https://huggingface.co/collections/zaltahir/kaptchaocr
- Benchmark completo: https://github.com/ozalt/kaptchaocr/blob/main/benchmarks/README.md
- PaddleOCR (modelo base): https://github.com/PaddlePaddle/PaddleOCR
