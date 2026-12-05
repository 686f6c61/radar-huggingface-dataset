# wq2012/univ_full_resnet34_arcface

## Resumen

`univ_full_resnet34_arcface` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el usuario `wq2012` como parte de la biblioteca `FlaxSpeaker`. Se trata de una reimplementación desde cero en JAX/Flax de los algoritmos descritos en los papers GE2E, Dr-Vectors, ATP y PFAS, sin usar código ni datos propietarios de Google. El modelo no es un producto oficial de Google.

El modelo emplea un backbone ResNet de configuración "large" con pooling temporal de estadísticas (`stats`), entrenado con la función de pérdida ArcFace y verificado mediante similitud coseno. Produce embeddings de 256 dimensiones a partir de audio a 16 kHz y cuenta con 24,55 millones de parámetros de inferencia (encoder más cabeza de scoring), lo que lo sitúa en un rango muy manejable para despliegue.

Su relevancia radica en que es un checkpoint "universal" entrenado sobre múltiples corpus abiertos (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h), con 12.193 hablantes y 464.557 enunciados limpios, y con exportaciones TFLite FP32/INT8 para despliegue en dispositivos. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (backbone "large") con pooling temporal de estadísticas (`stats`) |
| Parametros totales | 24.589.488 (safetensors); 24.551.472 de inferencia (encoder + cabeza de scoring, excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio completa hasta 3000 frames (30 s) en inferencia JAX enmascarada; exportación TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 (safetensors, msgpack) e INT8 (exportación TFLite) |
| Idiomas soportados | No disponible (modelo de hablante, independiente del idioma en la práctica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Flax msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`) |

## Arquitectura y entrenamiento

El modelo usa un backbone ResNet de tipo "large" con pooling temporal basado en estadísticas, seguido de una cabeza de embedding de 256 dimensiones. La función de pérdida de entrenamiento es ArcFace, y la verificación en inferencia se realiza por similitud coseno. El frontend de audio es propio de la biblioteca (`flaxspeaker.AudioFrontend`): Mel logarítmico natural de 80 dimensiones a 16 kHz, VAD a nivel de frame basado en energía y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó sobre un pool universal multi-corpus: VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes y 464.557 enunciados limpios, ampliados mediante perturbación de velocidad en tres vías y aumentación con MUSAN/RIR. Se ejecutaron 81.000 pasos de gradiente con batch de 512 (unas 85,97 épocas), warmup de 2.500 pasos y semilla 42, sin solapamiento de hablantes con los conjuntos de evaluación. El checkpoint se entrenó con recortes de longitud variable `U(140, 200)` frames y máscara de validez exacta; la model card documenta una verificación de reproducibilidad del loss en el paso 0 (12,4063 archivado frente a 12,4057 con recortes variables y 12,7355 con recortes fijos de 200 frames).

## Capacidades

- Extracción de embeddings de hablante de 256 dimensiones a partir de audio.
- Verificación de hablante (1:1) mediante puntuación de similitud coseno.
- Identificación de hablante (1:N) mediante comparación de embeddings.
- Evaluación con 1 y 3 enunciados por hablante (1-utt y 3-utt).
- Métricas de evaluación soportadas: EER, minDCF y ROC-AUC.
- Funcionamiento multilingüe y multi-dominio por el entrenamiento combinado en VoxCeleb (inglés), CN-Celeb (chino) y LibriSpeech (inglés).
- Exportación TFLite FP32 e INT8 para despliegue en dispositivos con ventana fija de 1,8 s.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo discriminativo de embeddings.

## Casos de uso

- Verificación biométrica de acceso: el modelo permite comparar un audio de enrolamiento con uno de prueba y obtener una puntuación coseno, adecuado para autenticación por voz en aplicaciones con umbrales calibrados sobre EER.
- Identificación de hablante en grabaciones: extraer embeddings de cada segmento y compararlos contra una galería de referencia, útil en análisis forense o diarización asistida.
- Diarización y segmentación de reuniones: generar embeddings por segmento y agrupar por similitud para atribuir intervenciones a hablantes.
- Detección de locutor en centros de llamadas: comparar la voz del cliente con voces registradas para prevención de fraude o personalización.
- Despliegue en dispositivos embebidos: las exportaciones TFLite INT8 con ventana de 180 frames permiten ejecutar la extracción de embeddings en móviles o hardware de bajo consumo.
- Filtrado y control de calidad de datasets de audio: calcular similitud entre enunciados para detectar duplicados o inconsistencias de hablante.
- Investigación en biometría de voz: modelo de referencia reproducible en JAX/Flax con métricas publicadas y CIs bootstrap para comparaciones controladas.

## Benchmarks y rendimiento

Datos disponibles en la model card (EER de 1 enunciado, inferencia JAX completa enmascarada salvo donde se indica):

| Escenario | EER 1-utt | Notas |
|---|---|---|
| VoxCeleb1-O (secuencia completa, JAX enmascarado) | 1,81 % | Inferencia hasta 3000 frames (30 s) |
| VoxCeleb1-O (TFLite FP32, recorte central 180 frames) | 4,26 % | 37.611 trials oficiales |
| VoxCeleb1-O (TFLite INT8, recorte central 180 frames) | 4,29 % | Fidelidad coseno media FP32 vs INT8: 0,999603 |
| Desviación estándar entre semillas (EER 1-utt agrupado) | 0,08-0,41 % absoluto | Semillas 0-2, presupuesto `S_safe` convergido |
| Intervalo bootstrap 95 % (8.000 trials) | ~0,8 % de semi-anchura | Sobre EER agrupado |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de texto, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,55 M de parámetros, los pesos en FP32 ocupan aproximadamente 98 MB (24,55 M × 4 bytes) y en INT8 unos 25 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; A100, H100, RTX 4090 o GPUs integradas funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: biblioteca `flaxspeaker` (JAX/Flax) para inferencia nativa; TFLite (FP32/INT8) para dispositivos y edge; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles de forma explícita; la exportación TFLite está pensada para ventanas de 1,8 s y despliegue de baja latencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_resnet34_arcface` | 24,55 M (inferencia) | Hasta 30 s (JAX); 1,8 s (TFLite) | ResNet + ArcFace + coseno, JAX/Flax | Apache 2.0 | Hugging Face, PyPI `flaxspeaker` |
| ECAPA-TDNN (variantes tipo SpeechBrain) | ~20 M típicamente | Segmentos de varios segundos | TDNN con atención | Varía por checkpoint | Disponible en la comunidad |
| WavLM / XLS-R (fine-tuned para speaker) | 90 M - 300 M+ | Variable | Transformers auto-supervisados | Varía | Hugging Face |

No se dispone en la información proporcionada de comparaciones numéricas directas de EER entre este modelo y las alternativas citadas; los datos de la tabla de benchmarks corresponden únicamente a este checkpoint.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación independiente basada en papers publicados.
- El modelo está entrenado para reconocimiento de hablante, no para transcripción ni comprensión del contenido del audio.
- La exportación TFLite usa ventana fija de 180 frames con recorte central, lo que degrada el EER (4,26 % frente a 1,81 % con secuencia completa); no debe usarse como sustituto de la inferencia JAX cuando se requiera máxima precisión.
- El frontend de audio es específico de `flaxspeaker` (Mel de 80 dimensiones, VAD por energía, CMVN) y no es compatible con `AutoFeatureExtractor` de Hugging Face; requiere `flaxspeaker >= 0.8.0`.
- Riesgo de sesgo por la composición del corpus de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech), que puede no representar acentos, edades, géneros o condiciones acústicas diversas.
- Riesgo de degradación en audio con ruido, reverberación o canales distintos a los de entrenamiento, pese a la aumentación con MUSAN/RIR.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el cumplimiento normativo en biometría (RGPD, consentimiento, retención de datos).
- Las métricas publicadas incluyen intervalos bootstrap de ~0,8 % de semi-anchura; diferencias menores entre modelos pueden no ser significativas.
- No se documentan idiomas soportados de forma explícita; el rendimiento en idiomas no representados en el corpus de entrenamiento es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_resnet34_arcface
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
