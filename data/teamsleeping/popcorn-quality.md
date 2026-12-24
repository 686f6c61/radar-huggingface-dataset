# teamsleeping/PopCorn-Quality

## Resumen

PopCorn-Quality es un modelo ligero de evaluacion de calidad tecnica de imagen sin referencia (no-reference IQA), desarrollado por teamsleeping dentro del proyecto Sleeping AI. Se basa en MobileNetV3-Small con inicializacion ImageNet y una cabeza de cinco salidas que estima la calidad inversa de BRISQUE junto con cuatro salidas auxiliares de alteraciones sinteticas (desenfoque, ruido, compresion JPEG y exposicion). Con 929.893 parametros, esta disenado para ejecutarse en CPU y procesar parches RGB de 224 x 224 a resolucion nativa.

El modelo se presenta explicitamente como una linea base experimental: sus puntuaciones no son valoraciones esteticas humanas, sino una aproximacion al acuerdo con BRISQUE, un algoritmo clasico de evaluacion de calidad sin referencia. Es relevante para pipelines de curacion de datos y filtrado de imagenes o fotogramas de video donde se necesita una senal rapida y barata de calidad tecnica sin disponer de una imagen de referencia limpia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (inicializacion ImageNet, clasificador sustituido por cabeza de 5 salidas) |
| Parametros totales | 929.893 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | popcorn-source-and-upstream-terms (codigo propio MIT; activos upstream y derechos del contenido fuente sujetos a sus terminos) |
| Formato de pesos | ONNX (`model.onnx`) y PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo parte de MobileNetV3-Small preentrenada en ImageNet y sustituye por completo su clasificador original por una cabeza de cinco logits: el primero predice la calidad inversa de BRISQUE y los cuatro restantes son salidas auxiliares para alteraciones sinteticas de desenfoque, ruido, compresion JPEG y exposicion. La entrada son parches RGB de 224 x 224 en formato float32 NCHW, normalizados con media `[0.485, 0.456, 0.406]` y desviacion estandar `[0.229, 0.224, 0.225]` tras dividir por 255. La puntuacion de calidad se obtiene como `100 × sigmoid(logits[0])`, donde valores mas altos indican mayor acuerdo con el BRISQUE inverso recortado.

El entrenamiento se realizo en un Apple M4 con 384 imagenes y 64 videos de las colecciones enlazadas (teamsleeping/Threads-200K y teamsleeping/Yappy-100K). Se extrajeron dos fotogramas por video y se aplicaron alteraciones controladas, generando 3.072 parches. Los archivos fuente, sus fotogramas y todas las variantes se mantuvieron en un mismo split: 365 fuentes de entrenamiento, 39 de validacion y 44 de test. Se entrenaron cuatro epocas usando pseudoetiquetas BRISQUE y etiquetas de alteracion sintetica, sin valoraciones humanas de calidad. La exportacion ONNX para CPU coincide con PyTorch con una diferencia absoluta maxima de logits inferior a 0,000008.

## Capacidades

- Estimacion de calidad tecnica sin referencia de imagenes y fotogramas de video muestreados.
- Prediccion de calidad inversa de BRISQUE en escala 0-100 mediante sigmoide.
- Salidas auxiliares para alteraciones sinteticas: desenfoque, ruido, compresion JPEG y exposicion (no calibradas como probabilidades reales de defecto).
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Procesamiento de parches a resolucion nativa de 224 x 224, lo que permite evaluar imagenes grandes muestreando varios parches.
- Evaluacion de fotogramas de video individuales (solo calidad espacial; no evalua movimiento, parpadeo ni congelacion).
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision generativa, tool calling, agentes ni multilingues.

## Casos de uso

- Curacion de datasets de imagenes: filtrar automaticamente imagenes con baja calidad tecnica (desenfoque, ruido, compresion excesiva) antes de incorporarlas a un dataset de entrenamiento, usando la puntuacion de calidad como umbral.
- Control de calidad en pipelines de captura: integrar el modelo en un flujo de subida de imagenes para marcar contenido potencialmente defectuoso y priorizar revision humana, con coste minimo al ejecutarse en CPU.
- Muestreo de calidad en videos: extraer fotogramas periodicamente y puntuar su calidad espacial para detectar segmentos con degradacion, manteniendo la etiqueta de calidad espacial y no de calidad de movimiento.
- Pre-filtrado en sistemas de recomendacion o busqueda visual: descartar imagenes de baja calidad tecnica antes de indexarlas o mostrarlas, reduciendo ruido en el catalogo.
- Monitorizacion de pipelines de transcodificacion: comparar la puntuacion de calidad de imagenes antes y despues de un proceso de compresion para detectar perdidas excesivas.
- Investigacion en IQA: servir como linea base ligera y reproducible para comparar metodos de evaluacion de calidad sin referencia, con metricas de acuerdo con BRISQUE publicadas.
- Deteccion de alteraciones sinteticas como senal auxiliar: las cuatro salidas auxiliares pueden usarse como indicadores orientativos de desenfoque, ruido, compresion o exposicion, siempre con validacion adicional antes de decisiones consecuentes.

## Benchmarks y rendimiento

| Evaluacion en hold-out | Parches | BRISQUE MAE (menor es mejor) | Spearman (mayor es mejor) |
|---|---:|---:|---:|
| Parches originales y alterados | 318 | 9,206 | 0,734 |
| Solo parches de fuentes sin alterar | 53 | 10,661 | 0,525 |

La linea base constante de la media de entrenamiento tiene un MAE de 15,165. Estas metricas miden el acuerdo con BRISQUE, no la preferencia humana. Las metricas completas y los hashes estan en `evaluation.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime (929.893 parametros, huella de memoria muy reducida).
- GPU recomendadas: no disponibles; no se documenta uso de GPU. Cualquier GPU compatible con PyTorch u ONNX Runtime podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU consumer: si, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (`model.onnx`, proveedor `CPUExecutionProvider`) y PyTorch (`model.pt`). El repositorio incluye `runtime.py` para puntuacion multi-parche con ONNX y BRISQUE, con dependencias en `requirements.txt`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PopCorn-Quality | 929.893 | IQA sin referencia (MobileNetV3-Small) | Parches 224 x 224 RGB | popcorn-source-and-upstream-terms (codigo MIT) | Hugging Face (teamsleeping/PopCorn-Quality) |
| BRISQUE (OpenCV) | no aplica (algoritmo clasico) | IQA sin referencia | Imagen completa | Licencia de OpenCV contrib | OpenCV contrib |
| Alternativas de IQA neuronal (p. ej. modelos tipo NIMA, MUSIQ, MANIQA) | no disponible en la informacion | IQA sin referencia | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con modelos de IQA neuronales en la informacion proporcionada. La referencia directa del autor es BRISQUE de OpenCV, frente al cual PopCorn-Quality se evalua por acuerdo (MAE y Spearman).

## Limitaciones y advertencias

- Es una linea base experimental: las puntuaciones no son valoraciones esteticas humanas y no deben interpretarse como preferencia de usuario.
- BRISQUE y este modelo pueden juzgar mal contenido estilizado como anime, capturas de pantalla, grano o desenfoque deliberados.
- Las cuatro salidas auxiliares no estan calibradas como probabilidades reales de defecto.
- El entrenamiento con parches centrados no valida composicion, parpadeo, congelacion ni stutter en video; los fotogramas muestreados solo miden calidad espacial.
- Pueden existir fuentes casi duplicadas entre splits.
- Se requiere evaluacion humana y especifica de dominio antes de usar el modelo para filtrado con consecuencias; los elementos sin puntuar deben permanecer sin puntuar.
- El entrenamiento uso solo 384 imagenes y 64 videos (3.072 parches) y pseudoetiquetas BRISQUE, sin valoraciones humanas.
- Restricciones de licencia: el codigo propio es MIT, pero los activos upstream y los derechos del contenido fuente quedan sujetos a sus terminos (popcorn-source-and-upstream-terms); revisar `LICENSE` antes de uso comercial.
- No hay informacion sobre sesgos especificos mas alla de los derivados del sesgo de BRISQUE y del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las puntuaciones pueden ser erroneas en dominios no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/teamsleeping/PopCorn-Quality
- Proyecto PopCorn: https://pop-corn.sleeping-ai.com/
- Sleeping AI: https://www.sleeping-ai.com/
- Codigo: https://github.com/sleepingcat4/popcorn
- Dataset Threads-200K: https://huggingface.co/datasets/teamsleeping/Threads-200K
- Dataset Yappy-100K: https://huggingface.co/datasets/teamsleeping/Yappy-100K
- OpenCV BRISQUE (referencia): https://github.com/opencv/opencv_contrib/tree/2f5266f0489c8d32f23ce6d564a67ea7b2278a35/modules/quality/samples
- TorchVision: https://github.com/pytorch/vision
