# OmarAlsaabi/pure-eye-quality

## Resumen

Pure Eye Quality es un paquete de dos modelos ONNX para deteccion de personas y clasificacion de genero percibido en imagenes y video, publicado por OmarAlsaabi bajo licencia Apache-2.0. El pipeline combina un detector D-FINE-S (42 MB, entrada de 800 px) con un clasificador TinyCLIP ViT-39M/16 (155 MB en FP32) afinado para etiquetar cada persona detectada como "man" o "woman". El total declarado es de 48,9 millones de parametros y el repositorio ocupa 0,5 GB.

La variante "Quality" es la mas precisa de las tres versiones publicadas (junto a Live y Lite) y esta pensada para video pre-grabado, con tracking y suavizado temporal implementados en el repositorio de GitHub del autor. En imagenes fijas alcanza un AP50 de 82,6 para "man" y 80,0 para "woman" sobre 2.610 imagenes de test de Open Images V7; en video baja a 72,7 / 66,3 con el video completo y a 70,1 / 64,5 usando solo fotogramas pasados (modo live).

Es relevante ahora porque ejemplifica un caso de uso de IA multimodal de bajo coste (inferencia en navegador via ONNX Runtime Web y WebGPU) en una tarea sensible: la categorizacion biometrica por atributos sensibles, que la EU AI Act clasifica como de alto riesgo. El propio autor advierte que el modelo solo debe usarse para filtrado de contenido y preferencias de visualizacion en el dispositivo del usuario, no para vigilancia ni control de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector D-FINE-S (transformer de deteccion) + clasificador TinyCLIP ViT-39M/16 con cabeza nueva |
| Parametros totales | 48,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16 (WebGPU), INT8 (CPU) |
| Idiomas soportados | no disponible (sin salida de texto; etiquetas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (inferencia) y PyTorch `.pt` (clasificador) |

## Arquitectura y entrenamiento

El detector es D-FINE-S con los pesos originales de los autores de D-FINE, preentrenados en Objects365 y posteriormente en COCO, convertidos a ONNX sin reentrenamiento. Recibe imagenes RGB float32 en rango 0-1 redimensionadas a 800x800 junto con `orig_target_sizes` (int64) y devuelve `labels` (0 = persona), `boxes` (x1, y1, x2, y2 en pixeles) y `scores`. El clasificador es TinyCLIP ViT-39M/16 con una cabeza nueva; se afinaron los ultimos 4 bloques sobre 284.161 recortes de personas de Open Images V7 con etiquetas humanas. La entrada del clasificador son los recortes de cada caja con un 10% de padding, letterboxed sobre gris (114) a 224x224 y normalizados con estadisticas de ImageNet; la salida es P(woman). La puntuacion final de cada etiqueta es el producto del score de persona por la probabilidad de la etiqueta, con umbrales sugeridos en `config.json`.

No se especifica el numero de tokens ni la composicion completa del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica a un modelo de vision de este tipo). La innovacion practica es el empaquetado ONNX con variantes FP16 e INT8 para despliegue en navegador con WebGPU, mas un pipeline de tracking y suavizado temporal en el repositorio de GitHub para video. La cuantizacion INT8 introduce desviaciones: en una comprobacion pequena, P(woman) se movio hasta 0,24 respecto a FP32.

## Capacidades

- Deteccion de personas en imagenes fijas y fotogramas de video (clase unica: persona).
- Clasificacion binaria de genero percibido ("man" / "woman") por persona detectada, basada en apariencia, no en identidad de genero.
- Inferencia en navegador mediante ONNX Runtime Web con WebGPU (FP16) o CPU (INT8).
- Tracking y suavizado temporal de etiquetas en video, implementado en el repositorio de GitHub del autor.
- Procesamiento de multiples personas por fotograma (evaluado con 1, 5 y 10 personas en escena).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Filtrado de contenido en el dispositivo del usuario: el pipeline detecta personas y etiqueta genero percibido para aplicar preferencias de visualizacion locales, sin enviar video a un servidor, gracias a la inferencia ONNX en WebGPU.
- Analisis de video pre-grabado: con el tracking y suavizado del repositorio, se procesan videos completos obteniendo AP50 de 72,7 / 66,3, adecuado para catalogar material archivado.
- Demos interactivas en navegador: el modelo corre en ONNX Runtime Web con WebGPU a 9,0 fps con 1 persona y 3,4 fps con 10 personas (Apple M4, FP32), suficiente para prototipos y demos en vivo.
- Investigacion sobre sesgos en vision por computador: el autor documenta que la precision es menor en mujeres en video y no se midio por tono de piel, edad o cultura, lo que lo convierte en un caso de estudio reproducible.
- Procesamiento por lotes en CPU: la variante INT8 (39 MB) permite ejecutar el clasificador en servidores sin GPU, aceptando la perdida de exactitud documentada (hasta 0,24 en P(woman)).
- Educacion y divulgacion sobre IA responsable: el modelo y su model card ilustran los riesgos de la categorizacion biometrica y los requisitos de la EU AI Act para atributos sensibles.

## Benchmarks y rendimiento

| Metrica | Man | Woman |
|---|---|---|
| Video AP50, solo fotogramas pasados (live) | 70,1 | 64,5 |
| Video AP50, video completo | 72,7 | 66,3 |
| Imagenes fijas AP50 | 82,6 | 80,0 |

Video: 18 videos de test de PersonPath22 con tracking y suavizado del repositorio de GitHub. Las etiquetas de genero de esos videos fueron generadas por modelos de IA (Qwen3-VL-2B y MiVOLO v2, con desacuerdos revisados por Claude) y no verificadas por una persona. Imagenes fijas: 2.610 imagenes de test de Open Images V7.

Rendimiento: 9,0 / 5,2 / 3,4 fotogramas por segundo con 1 / 5 / 10 personas en el fotograma (Apple M4, ONNX Runtime Web, WebGPU, FP32, solo modelos, clasificando a cada persona en cada fotograma).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos suman 42 MB (detector) + 155 MB (clasificador FP32), 77 MB en FP16 y 39 MB en INT8, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU para navegador; en servidor, GPU consumer como RTX 4090 o superiores son mas que suficientes dado el tamano.
- Cabe en GPU consumer: si, en practicamente todas; el cuello de botella es el detector a 800x800, no la memoria.
- Opciones de despliegue: ONNX Runtime (Web con WebGPU o CPU), ONNX Runtime nativo; el clasificador tambien se distribuye en PyTorch (`best.pt`).
- Latencia y throughput: 9,0 / 5,2 / 3,4 fps con 1 / 5 / 10 personas (Apple M4, WebGPU, FP32). No hay datos de latencia en GPU dedicada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna del propio autor, existen otras dos variantes del mismo pipeline:

| Modelo | Detector | Uso previsto | Licencia |
|---|---|---|---|
| pure-eye-quality | D-FINE-S (Objects365 + COCO) | Video pre-grabado, maxima precision | Apache-2.0 |
| pure-eye-live | no disponible | Inferencia en vivo | Apache-2.0 |
| pure-eye-lite | Entrenado solo en COCO | Menor precision, menor riesgo de licencia | Apache-2.0 |

## Limitaciones y advertencias

- Solo produce dos etiquetas ("man" / "woman"), por lo que no puede representar a todas las personas, y comete errores.
- La precision baja en personas pequenas, lejanas o parcialmente ocultas; en video es mejor para hombres que para mujeres.
- No se midio la precision por tono de piel, edad o cultura; los ninos reciben las etiquetas de adulto.
- La EU AI Act clasifica la categorizacion biometrica por atributos sensibles como de alto riesgo; el autor recomienda asesoramiento legal antes de distribuir en la UE.
- Uso previsto: filtrado de contenido y preferencias de visualizacion en el dispositivo de la propia persona. No apto para vigilancia, identificacion, control de acceso ni ninguna decision sobre una persona.
- Caveat de licencia del detector: los pesos D-FINE-S se preentrenaron en Objects365, cuyo sitio describe el dataset como disponible solo para fines academicos; si eso importa, usar la variante Lite (detector entrenado solo en COCO).
- La cuantizacion INT8 desplaza P(woman) hasta 0,24 respecto a FP32 en una comprobacion pequena.
- Las etiquetas de genero del conjunto de evaluacion en video fueron generadas por IA y no verificadas por personas, lo que limita la fiabilidad de las metricas de video.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlsaabi/pure-eye-quality
- Variante Live: https://huggingface.co/OmarAlsaabi/pure-eye-live
- Variante Lite: https://huggingface.co/OmarAlsaabi/pure-eye-lite
- Repositorio GitHub (codigo, tracking y demo en navegador): https://github.com/Omaralsaabi/pure_eye
- D-FINE: https://github.com/Peterande/D-FINE
- TinyCLIP: https://github.com/wkcn/TinyCLIP
- Objects365 (terminos del dataset): https://www.objects365.org/download.html
