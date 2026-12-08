# towfique-elahe/beyond-words-whisper-medium-did

## Resumen

Beyond Words Whisper-medium DID es un clasificador de dialectos del bengalí construido a partir del encoder de `openai/whisper-medium`. El modelo descarta el decoder de Whisper y añade una cabeza lineal de clasificación sobre el promedio temporal de las representaciones del encoder, dando lugar a un `WhisperForAudioClassification` de 306,2 millones de parámetros. Lo desarrolla towfique-elahe en el marco de su tesis de grado en la East Delta University (2026) y clasifica clips de 5 segundos en nueve clases dialectales: Barishal, Chattogram, Dhaka, Khulna, Mymensingh, Noakhali, Rajshahi, Standard y Sylhet.

El problema que aborda es la identificación automática de la diversidad acentual del bengalí, una tarea con escasez de recursos y de gran interés para la transcripción ASR, la moderación de contenido y el análisis sociolingüístico. La relevancia técnica está en su protocolo de evaluación: el checkpoint se evalúa en un split estricto sin hablantes compartidos entre entrenamiento y test, con un macro-F1 de 0,919, frente al 0,984 del split convencional, lo que da una estimación más realista de la generalización a hablantes nuevos.

El modelo es pequeño (1,2 GB en el repositorio), se ejecuta en una sola GPU de consumo y se distribuye con licencia Apache 2.0, lo que facilita su integración en pipelines de audio. Su limitación principal es la ventana fija de 5 segundos: la tabla posicional está recortada a 250 filas, por lo que audios más largos deben puntuarse por ventanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-only (`WhisperForAudioClassification`) con mean-pooling y cabeza lineal |
| Parametros totales | 306.201.097 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 5 segundos de audio (500 frames de log-mel; `max_source_positions = 250`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | bengalí (bn), con nueve clases dialectales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Tarea (pipeline) | audio-classification |
| Entrada | log-mel de 80 bandas, 16 kHz, padding a 80.000 muestras |
| Salida | 9 logits (una clase por dialecto) |

## Arquitectura y entrenamiento

La arquitectura parte de `openai/whisper-medium`, un transformer encoder-decoder de tipo Whisper. En este checkpoint se elimina el decoder y se conserva únicamente el encoder; sobre la salida del encoder se aplica un promedio temporal (mean-pool) y una proyección lineal hacia nueve clases. La tabla posicional del encoder se recorta a 250 filas, lo que fija la entrada en 5 segundos exactos de audio a 16 kHz (500 frames de log-mel de 80 bandas). El modelo acepta únicamente esa longitud; para audio más largo hay que segmentar en ventanas de 5 segundos.

El entrenamiento usa 9.303 clips (13,1 horas) de televisión, cine y discurso en línea de Bangladés, procedentes de los corpus de Badhon et al. (2020) y Alam et al. (2023). El split se construyó con clustering de pseudo-hablantes mediante ECAPA-TDNN para evitar fuga de hablante entre particiones: 6.931 clips de entrenamiento, 1.045 de validación y 1.327 de test. La receta emplea entropía cruzada con pesos por clase, learning rate de 2e-5 para el encoder y 1e-4 para la cabeza, batch efectivo de 16, precisión fp16, 12 épocas sobre una Kaggle T4 y selección del mejor checkpoint por macro-F1 de validación (época 5). No se documenta RLHF, DPO ni aumentación de datos.

## Capacidades

- Clasificación de dialectos del bengalí en nueve clases a partir de clips de 5 segundos.
- Salida de probabilidades por clase (softmax sobre 9 logits), apta para umbrales y análisis de confianza.
- Discriminación entre registros y regiones: la clase Standard (etiquetada como `Formal` en el `id2label`) convive con ocho clases regionales.
- Entrada mono a 16 kHz con preprocesado estándar de Whisper (`WhisperFeatureExtractor`).
- No genera texto: no es un modelo ASR ni de traducción, pese a derivar de Whisper.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta visión, audio en streaming ni otras modalidades.
- Capacidad multilingüe limitada al bengalí; no se documenta soporte para otros idiomas.

## Casos de uso

- Enrutamiento de ASR por dialecto: puntuar los primeros 5 segundos de cada llamada con este clasificador y seleccionar el modelo acústico o el léxico de corrección adecuado para el dialecto detectado, mejorando la tasa de error de palabra en transcripciones de habla regional.
- Análisis sociolingüístico y estudios de dialectología: procesar corpus de entrevistas en ventanas de 5 segundos para cuantificar la distribución dialectal por hablante, región o programa, con la ventaja de que el split estricto ofrece estimaciones de generalización más fiables.
- Moderación y clasificación de contenido audiovisual: etiquetar automáticamente material de televisión, cine o plataformas para indexación por variante lingüística y para políticas de contenido regional.
- Investigación en identificación de hablante y acento: usar las representaciones del encoder como features para tareas posteriores de verificación de hablante o de detección de acento, dado que el modelo está entrenado sobre habla espontánea de medios.
- Filtrado de datasets para entrenamiento ASR: clasificar grandes volúmenes de audio no etiquetado y equilibrar la proporción de dialectos antes de entrenar modelos de reconocimiento de voz en bengalí.
- Demostración educativa y prototipado: el modelo cabe en una GPU de consumo y se carga con `transformers` en pocas líneas, lo que lo hace adecuado para talleres, pruebas de concepto y validación de pipelines de audio antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Split | Macro-F1 | IC 95 % por grupo de hablante |
|---|---|---|
| Estricto (sin hablantes de entrenamiento en test) — este checkpoint | 0,919 | 0,808–0,931 |
| A nivel de clip (convencional) — checkpoint separado | 0,984 | 0,975–0,991 |

F1 por clase en el split estricto: Barishal 0,88; Chattogram 0,85; Dhaka 0,97; Khulna 0,97; Mymensingh 0,91; Noakhali 0,90; Rajshahi 0,95; Standard 0,91; Sylhet 0,94.

No se han publicado comparaciones con otros modelos de identificación de dialectos bengalíes en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,2–1,5 GB en fp16 (306 M de parámetros); en fp32, aproximadamente 2,5 GB incluyendo activaciones para un batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una T4, RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y equivalentes; también en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: `transformers` con `WhisperForAudioClassification` (vía documentada), exportación a ONNX o TorchScript para servir con FastAPI o Triton. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una Kaggle T4 con batch 8 × 2, lo que sugiere que la inferencia en GPU es rápida, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro-F1 | Licencia |
|---|---|---|---|---|---|
| beyond-words-whisper-medium-did | 306,2 M | 5 s de audio | Clasificación de 9 dialectos bengalíes | 0,919 (estricto) | Apache 2.0 |
| openai/whisper-medium | 769 M | 30 s de audio | ASR multilingüe | no aplica | Apache 2.0 |
| Clasificadores de dialectos bengalíes basados en wav2vec2/XLS-R | no disponible | no disponible | Identificación de dialecto | no disponible | no disponible |

La comparación directa con alternativas específicas de identificación de dialectos bengalíes no está disponible en la información proporcionada. Frente a `openai/whisper-medium`, este checkpoint es más pequeño (aproximadamente el 40 % de los parámetros) y está especializado en una tarea de clasificación, no de transcripción.

## Limitaciones y advertencias

- Entrenado exclusivamente con audio de medios de comunicación y en línea; el habla telefónica, con ruido o de baja calidad puede degradar el rendimiento.
- Los hablantes de regiones fuera de las nueve clases se asignan a la clase conocida más cercana, sin opción de rechazo ni clase "desconocida".
- La clase Standard refleja en parte el registro formal y no solo la región, por lo que las fronteras entre clases son difusas.
- Entrenamiento con una sola semilla; no se documenta variabilidad entre ejecuciones.
- Ventana fija de 5 segundos: audios más largos requieren segmentación manual y agregación de predicciones, lo que puede introducir errores en los bordes.
- Riesgo de sesgo hacia los dialectos y programas mejor representados en el corpus (Dhaka y Khulna obtienen F1 de 0,97 frente a Chattogram con 0,85).
- No es un modelo generativo: no produce transcripciones ni texto, por lo que no puede usarse como ASR.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper-medium también es Apache 2.0; conviene conservar los avisos de atribución correspondientes.
- El intervalo de confianza del 95 % del macro-F1 estricto (0,808–0,931) es amplio, lo que refleja la variabilidad por grupo de hablante; en producción conviene validar con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/towfique-elahe/beyond-words-whisper-medium-did
- Repositorio de código: https://github.com/towfique-elahe/beyond-words
- Demo en vivo: https://beyondwords.towfiqueelahe.com
- Modelo base: https://huggingface.co/openai/whisper-medium
