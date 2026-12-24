# Tesseract3D/AI-Music-and-Vocal-Detection

## Resumen

AI Music & Vocal Detection es un modelo de clasificacion de audio desarrollado por Sabian Hibbs (publicado en el Hub bajo el usuario Tesseract3D). Su objetivo es estimar, a partir de una grabacion, cual de cuatro origenes posibles encaja mejor con el audio —grabacion humana, Suno, Udio o Riff— y devolver ademas puntuaciones de voz vocal asociadas a cada etiqueta. Se enmarca en el ambito de la audio-forensics, una linea de trabajo orientada a detectar musica generada por IA y a identificar que generador la ha producido.

El modelo se presenta como una red neuronal convolucional de aproximadamente 34,8 millones de parametros, basada en un backbone ResNet-RS-50 de la libreria timm, con una cabeza clasificadora de dos capas ocultas (512 y 256 unidades) que emite ocho logits. El pipeline es de `audio-classification` y la inferencia se realiza localmente en ventanas de seis segundos, lo que permite generar una linea temporal de detecciones con marcas de inicio y fin, en lugar de una unica etiqueta para toda la pista.

Su relevancia practica radica en que propone un enfoque granular y auditable: los timestamps actuan como pistas de escucha para revisar pasajes concretos de una grabacion, y el autor insiste explicitamente en que las puntuaciones son estimaciones y no pruebas de origen. La licencia no esta publicada en la informacion disponible, lo que supone una limitacion relevante para su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: backbone timm ResNet-RS-50 con global average pooling y clasificador MLP (512 y 256 unidades, 8 logits) |
| Parametros totales | 34.881.832 (metadatos del Hub); la model card indica 34.826.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio de 6 segundos con stride de 6 segundos |
| Tipos de cuantizacion | no disponible; el repo distribuye pesos en safetensors sin variantes cuantizadas publicadas |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional pura: un ResNet-RS-50 preentrenado de timm actua como extractor de caracteristicas, seguido de global average pooling y una cabeza clasificadora con dos capas ocultas de 512 y 256 unidades y ocho salidas, correspondientes a las etiquetas `real`, `suno`, `udio`, `riff` para musica y sus cuatro equivalentes `realVox`, `sunoVox`, `udioVox` y `riffVox` para voz.

El preprocesado, implementado en el runner incluido (`inference.py`), convierte el audio a mono, lo remuestrea a 32 kHz y extrae espectrogramas de potencia Mel con 512 bins HTK entre 20 Hz y 12 kHz, FFT de 1024 puntos, hop de 375 muestras y sin centrado. El resultado se pasa a decibelios con un rango de 80 dB, se estandariza por ventana, se rellena a 512 x 512 y se replica en tres canales para alimentar al backbone. El autor indica que el modelo se entrenara sobre 16 millones de ficheros de audio, con mas de 1.000 horas por cada una de las ocho clases; no se especifica si se empleo RLHF, DPO ni ninguna tecnica de alineacion adicional, ni hay informacion sobre la composicion exacta del dataset o el procedimiento de entrenamiento.

## Capacidades

- Clasificacion de audio en cuatro origenes: grabacion humana (`real`), Suno (`suno`), Udio (`udio`) y Riff (`riff`).
- Puntuacion vocal complementaria en cuatro etiquetas paralelas (`realVox`, `sunoVox`, `udioVox`, `riffVox`), en un softmax independiente sobre la misma ventana de audio.
- Localizacion temporal: el runner agrupa ventanas de seis segundos y devuelve `segments` y `segmentsVox` con `start`, `end`, `class` y `confidence`, lo que permite revisar pasajes concretos.
- Procesamiento por lotes de directorios completos mediante la opcion `--BulkDir`, con salida agregada en `results/Master_Output.json`.
- Inferencia local en CPU o GPU (seleccion automatica de CUDA compatible, o forzado con `--device`).
- API de Python mediante la clase `Runner`, reutilizable para procesar varias pistas.
- No es un modelo generativo: no produce texto, codigo, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje de catalogos musicales: procesar en lote un directorio de pistas con `--BulkDir` para obtener una primera senal de que pistas contienen musica generada por Suno, Udio o Riff, priorizando las que requieren escucha humana.
- Revision de derecho de autor y gestion de derechos: usar las puntuaciones y los timestamps como indicios para localizar pasajes sospechosos dentro de una pista larga (por ejemplo, una seccion instrumental que cambia de etiqueta a mitad de grabacion) antes de una escucha manual.
- Analisis de subidas en plataformas de musica: clasificar contenido nuevo antes de su publicacion o distribucion, dejando constancia en logs de la puntuacion por etiqueta y de las ventanas con mayor confianza.
- Investigacion en audio-forensics: disponer de una linea base reproducible sobre la que comparar otros detectores o estudiar la fiabilidad de las puntuaciones frente a generadores no vistos.
- Moderacion de contenido y transparencia editorial: marcar internamente piezas etiquetadas como generadas por IA para aplicar politicas de etiquetado o de rango editorial, sin que la propia puntuacion se use como veredicto definitivo.
- Evaluacion experimental de generadores de IA: analizar lotes de salidas de Suno, Udio y Riff para medir la tasa de deteccion y observar donde el modelo confunde el origen, dado que siempre debe elegir entre cuatro clases.
- Auditoria de archivos de audio en archivos historicos: procesar colecciones con formato WAV o FLAC y generar un informe JSON con la etiqueta dominante estimada por fichero y las ventanas relevantes.

## Benchmarks y rendimiento

La model card menciona que el propietario del modelo reporto un 96 % de exactitud, pero el texto disponible esta truncado y no contiene la matriz de confusion ni el conjunto de evaluacion, por lo que el dato no puede verificarse ni desglosarse por clase.

| Metrica | Valor | Fuente |
|---|---|---|
| Exactitud global | 96 % (reportado por el propietario, texto truncado) | Model card |
| Matriz de confusion | no disponible | Model card incompleta |
| Comparacion con otros modelos | no disponible | - |

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con ~35 millones de parametros, los pesos en safetensors ocupan del orden de 140 MB en float32 y el repo completo 0,1 GB, por lo que la carga del modelo en si es ligera. El factor limitante es la activacion del backbone sobre mapas de 512 x 512 por ventana.
- GPU recomendadas: no disponibles en la informacion. Cualquier GPU CUDA compatible con PyTorch deberia ser suficiente, dado el tamano del modelo.
- GPU consumer: cabe previsiblemente en cualquier GPU consumer actual por tamano de pesos, aunque no hay datos oficiales de consumo de VRAM maxima durante la inferencia.
- Ajuste de memoria: el autor indica reducir `--batch-size` desde su valor por defecto de 8 si la memoria es limitada.
- Opciones de despliegue: el autor distribuye un runner propio de PyTorch (`inference.py`) con soporte de CPU y CUDA. No se documenta integracion con vLLM, llama.cpp, Ollama o TGI (no aplica para un modelo de audio CNN), ni con pipelines estandar de Hugging Face Transformers.
- Entrada y decodificacion: el audio se decodifica con SoundFile; el autor recomienda WAV y FLAC. No se documenta soporte de MP3 u otros formatos comprimidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tesseract3D/AI-Music-and-Vocal-Detection | 34,9 M | Ventanas de 6 s, agregadas en segmentos | 96 % de exactitud reportada (no verificable, texto truncado) | no disponible | Repo Hugging Face, weights safetensors, runner PyTorch incluido |
| Alternativas de deteccion de musica generada por IA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables documentados con datos contrastables, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- El modelo siempre debe elegir entre las cuatro fuentes disponibles, incluso ante generadores desconocidos, pistas editadas, audio mixto (humano y generado) o silencio; una puntuacion alta por si sola no establece quien creo la grabacion ni con que herramienta.
- La matriz de confusion no se ha publicado; las tasas de falsos positivos y falsos negativos por clase son desconocidas.
- Los timestamps son aproximados: el runner agrupa ventanas adyacentes de seis segundos, suaviza cambios breves y descarta segmentos de menos de 13 segundos. Solo deben usarse como pistas de escucha.
- Las puntuaciones vocales incorporan un filtro que conserva unicamente la etiqueta vocal correspondiente a la clase musical dominante y solo si supera 0,80; un cero en la puntuacion vocal puede deberse a este filtro aunque haya voz audible. El runner no aisla stems vocales.
- Los clips cortos pueden devolver puntuaciones por fichero sin lista de segmentos.
- La licencia no esta publicada, por lo que no se conocen las condiciones de uso comercial ni de redistribucion.
- No hay informacion sobre sesgos, idiomas, tipos de musica o calidad de grabacion para los que el modelo pueda degradarse.
- El dato de exactitud del 96 % esta truncado en la model card disponible y no incluye el protocolo de evaluacion; conviene tratarlo con cautela.
- El ejemplo publicado por el autor usa un instrumental sintetizado localmente sin voz y muestra una puntuacion vocal sobre un pasaje instrumental: es una ilustracion del comportamiento, no una validacion del detector.
- Requiere decodificacion con SoundFile y formatos WAV o FLAC; entradas en otros formatos pueden no procesarse.
- La reproduccion del ejemplo requiere instalar builds compatibles de PyTorch, TorchVision y TorchAudio para el dispositivo elegido.
- Creado el 20 de diciembre de 2026 y actualizado el mismo dia, con 82 descargas y 3 likes: el nivel de escrutinio de la comunidad es bajo y la documentacion publicada esta incompleta (README truncado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection
- Repositorio de ejemplo de inferencia incluido en el Hub: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection/blob/main/inference.py
- Configuracion del modelo (orden de etiquetas y ajustes de caracteristicas): https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection/blob/main/config.json
- Ejemplo de salida JSON de la linea temporal: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection/blob/main/examples/timeline-results.json
- Imagen de ejemplo de la linea temporal: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection/blob/main/examples/detection-timeline.png
- Requisitos para ejecutar el runner: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection/blob/main/requirements.txt
