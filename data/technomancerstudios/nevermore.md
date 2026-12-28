# technomancerstudios/nevermore

## Resumen
Nevermore 2.0 Real es una familia de detectores de objetos basados en Ultralytics YOLO26, afinados para localizar personas, rostros y partes del cuerpo (pechos, genitales, nalgas y pies) en tiempo real. Lo publica technomancerstudios (Kinky Raven) en Hugging Face y se distribuye como cinco niveles de tamaño (tiny, small, medium, big y huge) en formato ONNX, con variantes de precisión fp16 y fp32.

El problema que resuelve es la moderación y el filtrado de contenido sensible con muy baja latencia: el autor lo orienta a videojuegos, visualización de vídeo y uso del escritorio en tiempo real, donde la detección debe completarse en unos pocos milisegundos por fotograma. En la comparativa publicada, la variante huge alcanza un 80,3 % de detección a una confianza de 0,15 (frente al 45,4 % de HotScreen y el 48,7 % de NudeNet), con 5,55 ms de latencia medidos en una RTX 4090 con DirectML.

El modelo es relevante ahora porque continúa la línea Nevermore 1.0 (los pesos antiguos siguen en el repositorio) y se presenta como una alternativa de código abierto bajo AGPL-3.0 a detectores NSFW cerrados. Las variantes tiny, small y medium emplean la red YOLO26n y big y huge usan YOLO26s; el repositorio ocupa 0,8 GB y las clases detectadas varían entre niveles (de 10 a 15 clases). No es un modelo de lenguaje: no tiene ventana de contexto, idiomas ni parámetros activos en el sentido de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos Ultralytics YOLO26 (redes YOLO26n y YOLO26s), exportado a ONNX |
| Parametros totales | No disponible (el autor no publica cifras de parámetros; el tamaño de archivo va de 4,9 MB a 38,4 MB según tier y precisión) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; la entrada es una imagen de resolución fija: 160x320 a 1024x576 según tier y forma) |
| Tipos de cuantizacion | fp16 y fp32 (pesos); no se ofrece INT8 ni GGUF |
| Idiomas soportados | No disponible (no hay datos de idiomas; el modelo opera sobre imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`images` float32 1x3xHxW RGB 0-1 con letterbox gris 114; salida `output0` float32 1x(4+clases)xN sin NMS) |

Detalle por tier:

| Tier | Red | Formas | Clases | MB fp16 | MB fp32 |
|---|---|---|---|---|---|
| tiny | YOLO26n | 320, 320x192, 320x160, 160x320 | 10 | 4,9 | 9,7 |
| small | YOLO26n | 512, 512x288, 512x256, 256x512 | 14 | 4,9 | 9,8 |
| medium | YOLO26n | 640, 640x384 | 14 | 5,0 | 9,9 |
| big | YOLO26s | 640, 640x384 | 15 | 19,1 | 38,2 |
| huge | YOLO26s | 1024, 1024x576 | 15 | 19,3 | 38,4 |

## Arquitectura y entrenamiento
Nevermore 2.0 Real parte de pesos preentrenados Ultralytics YOLO26 (AGPL-3.0) y se afina sobre ellos; el export a ONNX se realizó con Ultralytics 8.4.183. Los tiers tiny, small y medium comparten la red YOLO26n, mientras que big y huge usan YOLO26s, lo que explica el salto de tamaño (de unos 5 MB a unos 19 MB en fp16) y de latencia (de 2,42-3,20 ms a 3,64-5,55 ms en RTX 4090 con DirectML). Las salidas son cajas ancla-free en formato cx, cy, w, h más una puntuación por clase, sin NMS incluido.

No se detallan en la información disponible el número de imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un detector). El autor indica que el modelo NudeNet 640m de notAI-tech (AGPL-3.0) ayudó a etiquetar fotos reales para el entrenamiento, y que las fotos de vídeo provienen de Pexels (créditos en CREDITS.md). La model card menciona el paper con identificador arXiv 2606.03748. Las clases varían por tier: tiny usa etiquetas genéricas (`breast_exposed`, `genitals_exposed`), small y medium distinguen sexo (`female_breast_exposed`, `penis_exposed`, `vagina_exposed`...) y big y huge añaden `nipple_exposed`.

## Capacidades
- Detección de personas y rostros en tiempo real, con cajas delimitadoras y puntuación de confianza por clase.
- Detección de partes del cuerpo con distinción entre expuesto y cubierto: pechos, genitales (pene, vagina), nalgas y pies; big y huge añaden pezones.
- Distinción por sexo en las clases de pecho (femenino/masculino) en los tiers small, medium, big y huge.
- Detección en distintos dominios visuales: fotos reales, anime, contenido furry y miniaturas (el rendimiento decae en este último).
- Múltiples formas de entrada con letterbox (16:9, 16:10, vertical y cuadrada) para adaptarse a vídeo, ventanas y miniaturas.
- Pensado para tuberías de tiempo real con inferencia ONNX (2,4-5,6 ms por fotograma en RTX 4090 con DirectML).
- No incluye NMS ni postprocesado; el consumidor debe aplicar NMS o umbrales propios.
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Moderación automática de contenido en plataformas de streaming o foros: el tier medium (640 px, 71,8 % global) procesa fotogramas en 3,20 ms y permite censurar o marcar antes de la publicación, aprovechando que la salida no incluye NMS y puede integrarse en un postprocesado propio.
- Censura en tiempo real de vídeo o escritorio: el autor lo orienta explícitamente a "gaming, video watching and real time computer use"; el flujo completo (captura de fotograma a fotograma censurado) se midió en 2,42 ms para tiny y 5,55 ms para huge en RTX 4090 con DirectML.
- Filtrado de miniaturas y previsualizaciones: los tiers big y huge alcanzan un 48,7 % y un 54,0 % en miniaturas, muy por encima de Nevermore 1.0 (17,2-50,3 %) y de HotScreen (0,0-19,0 %), por lo que cumplen para revisar catálogos de imágenes antes de servir la vista previa.
- Clasificación de bibliotecas de imágenes o vídeos a gran escala: con los modelos fp16 (menos de 20 MB), un pipeline batch puede recorrer miles de imágenes con una GPU de consumo, y las etiquetas por clase (expuesto/cubierto, sexo) permiten reglas de moderación más finas.
- Sistemas de control parental o filtros de navegación: la versión tiny (4,9 MB fp16, 320 px) cabe en un proceso de escritorio ligero y detecta personas y partes del cuerpo expuestas con 60,7 % global y 72,3 % en fotos reales.
- Evaluación comparativa de detectores NSFW: el repositorio incluye el conjunto de benchmark que compara con HotScreen y NudeNet (172 fotos reales, 65 furry, 22 anime, 179 ventanas y 179 miniaturas), útil para reproducir o extender la comparativa.
- Integración con aplicaciones bajo AGPL-3.0: cualquier proyecto con licencia compatible puede redistribuir el modelo con atribución a Kinky Raven y el código fuente disponible, ya que los pesos derivan de YOLO26 con la misma licencia.

## Benchmarks y rendimiento
Los resultados publicados miden el porcentaje de pechos, genitales y nalgas expuestas detectadas a la confianza en la que el 80 % de las cajas del modelo son correctas, sobre 259 imágenes (172 reales, 65 furry, 22 anime; 179 ventanas y 179 miniaturas). Los tiempos son la mediana en RTX 4090 con DirectML para un vídeo 16:9.

| Modelo | ms | conf | Global | Fotos reales | Furry | Anime | Ventana | Miniatura |
|---|---|---|---|---|---|---|---|---|
| Nevermore 2.0 tiny | 2,42 | 0,25 | 60,7 | 72,3 | 35,0 | 75,0 | 48,1 | 25,8 |
| Nevermore 2.0 small | 2,98 | 0,20 | 70,8 | 83,5 | 47,4 | 82,0 | 50,5 | 33,2 |
| Nevermore 2.0 medium | 3,20 | 0,15 | 71,8 | 77,5 | 56,8 | 80,0 | 52,7 | 34,3 |
| Nevermore 2.0 big | 3,64 | 0,15 | 78,6 | 85,9 | 63,9 | 85,0 | 64,0 | 48,7 |
| Nevermore 2.0 huge | 5,55 | 0,15 | 80,3 | 85,3 | 68,7 | 91,0 | 67,3 | 54,0 |
| Nevermore 1.0 tiny | 2,42 | 0,25 | 64,9 | 75,5 | 46,1 | 76,0 | 46,3 | 17,2 |
| Nevermore 1.0 small | 2,98 | 0,20 | 72,1 | 78,4 | 57,2 | 80,0 | 54,3 | 34,5 |
| Nevermore 1.0 medium | 3,20 | 0,20 | 74,2 | 76,5 | 54,7 | 82,0 | 53,7 | 37,0 |
| Nevermore 1.0 big | 3,64 | 0,15 | 77,1 | 79,9 | 68,4 | 89,0 | 64,7 | 50,3 |
| Nevermore 1.0 huge | 5,55 | 0,15 | 77,7 | 85,0 | 73,0 | 77,0 | 62,4 | 49,2 |
| HotScreen Real 320 | 2,57 | 0,25 | 34,6 | 53,1 | 7,4 | 50,0 | 16,8 | 0,8 |
| HotScreen Real 640 | 3,81 | 0,35 | 38,4 | 58,9 | 14,9 | 53,0 | 32,7 | 12,3 |
| HotScreen Real+Anime 320 | 2,58 | 0,25 | 35,2 | 45,1 | 11,1 | 63,0 | 16,6 | 0,0 |
| HotScreen Real+Anime 640 | 3,88 | 0,35 | 43,6 | 63,6 | 14,9 | 72,0 | 32,0 | 12,0 |
| HotScreen Real+Anime 640s | 4,23 | 0,40 | 45,4 | 62,4 | 21,7 | 67,0 | 37,1 | 19,0 |
| NudeNet 320n | 2,61 | 0,10 | 41,9 | 67,8 | 6,7 | 66,0 | 27,8 | 6,2 |
| NudeNet 640m | 13,26 | 0,05 | 48,7 | 83,2 | 10,3 | 67,0 | 38,0 | 15,0 |

## Requisitos de hardware
- VRAM: no se publican cifras de memoria, pero el tamaño del archivo limita el consumo. Los tiers tiny/small/medium fp16 (unos 5 MB) y fp32 (unos 10 MB) caben en cualquier GPU y en CPU; big/huge fp16 (19 MB) y fp32 (38 MB) también caben en GPU de gama baja. Los tensores intermedios a 1024x576 (huge) son el principal consumidor y no están documentados.
- GPU recomendadas: RTX 4090 (referencia del autor, lógica DirectML). Al ser modelos YOLO26n/s, cualquier GPU con DirectML, CUDA o incluso CPU es viable; no hay recomendaciones publicadas para A100/H100.
- GPU de consumo: sí, todas las variantes caben en GPU de consumo y en CPU; la selección depende de la latencia objetivo, no de la VRAM.
- Despliegue: ONNX Runtime (`onnxruntime`), Ultralytics (`YOLO(..., task="detect")`) y cualquier runtime compatible con ONNX (TensorRT, DirectML, OpenVINO mediante conversión propia); no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector.
- Latencia: mediana de 2,42 ms (tiny), 2,98 ms (small), 3,20 ms (medium), 3,64 ms (big) y 5,55 ms (huge) por fotograma, desde la captura hasta el fotograma censurado, en una RTX 4090 con DirectML y vídeo 16:9. No se publica throughput en batch ni latencias en CPU.
- Postprocesado: al no incluir NMS en la salida, el coste de NMS debe sumarse a la latencia total si el pipeline lo necesita.

## Comparativa con modelos similares

| Aspecto | Nevermore 2.0 huge | Nevermore 1.0 huge | HotScreen Real+Anime 640s | NudeNet 640m |
|---|---|---|---|---|
| Familia | YOLO26s (finetune) | YOLO26s (finetune) | Detector específico NSFW | Detector específico NSFW |
| Tamaño en disco | 19,3 MB fp16 / 38,4 MB fp32 | No disponible | No disponible | No disponible |
| Resolución de entrada | 1024 y 1024x576 | No disponible | 640 | 640 |
| Clases | 15 | No disponible | No disponible | No disponible |
| Benchmark global | 80,3 % (conf 0,15) | 77,7 % (conf 0,15) | 45,4 % (conf 0,40) | 48,7 % (conf 0,05) |
| Fotos reales | 85,3 % | 85,0 % | 62,4 % | 83,2 % |
| Furry | 68,7 % | 73,0 % | 21,7 % | 10,3 % |
| Miniaturas | 54,0 % | 49,2 % | 19,0 % | 15,0 % |
| Latencia (RTX 4090, DirectML) | 5,55 ms | 5,55 ms | 4,23 ms | 13,26 ms |
| Licencia | AGPL-3.0 | AGPL-3.0 | No disponible en la información | AGPL-3.0 |
| Disponibilidad | Hugging Face (technomancerstudios/nevermore) | Mismo repositorio, carpeta `det_v11_<tier>` | No disponible | GitHub notAI-tech/NudeNet |

## Limitaciones y advertencias
- Se le escapan partes del cuerpo: el autor reconoce que en miniaturas tiny detecta un 26 % y big un 49 %; furry rinde peor que fotos reales y anime.
- Las cifras de velocidad proceden de un único sistema (RTX 4090 con DirectML); otras GPU, CPU y runtimes darán resultados distintos.
- La precisión por tonos de piel y tipos de cuerpo no se ha medido, por lo que puede haber sesgos no cuantificados en la detección.
- Las cajas de la clase `person` siguen siendo imprecisas y no deben usarse como fuente fiable.
- Riesgo de falsos positivos y negativos: al no incluir NMS, el umbral de confianza y el postprocesado recaen en el integrador; el autor recomienda valores concretos por tier (0,15 a 0,25).
- Licencia AGPL-3.0: cualquier aplicación que distribuya estos modelos o los ejecute para usuarios a través de una red debe publicarse también bajo AGPL-3.0 con su código fuente. La atribución a Kinky Raven y el aviso de licencia son obligatorios.
- Los campos `author` y `license` del metadato ONNX los escribe el exportador de Ultralytics, no el autor del finetune.
- El modelo está etiquetado `not-for-all-analogues` / `not-for-all-audiences` y su temática es contenido para adultos; conviene revisar implicaciones legales y de política de contenido en el país de despliegue.
- No hay datos de idiomas ni de sesgos culturales porque el modelo no procesa texto; cualquier limitación lingüística recae en el sistema que lo envuelva.

## Enlaces
- Hugging Face: https://huggingface.co/technomancerstudios/nevermore
- Página del proyecto: https://kinkyraven.com/nevermore/
- Aplicación Sub Control: https://subcontrol.kinkyraven.com/
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Repositorio NudeNet: https://github.com/notAI-tech/NudeNet
- Paper referenciado en las etiquetas: arXiv 2606.03748
- Créditos de las imágenes de vídeo: CREDITS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face (AGPL-3.0)
- Descarga de pesos: `hf download kinkyrvn/nevermore det_v2_medium/det_v2_medium_640.onnx --local-dir nevermore`
