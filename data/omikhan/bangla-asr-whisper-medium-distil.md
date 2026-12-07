# OmiKhan/bangla-asr-whisper-medium-distil

## Resumen

Bangla ASR Whisper-medium distil es un modelo de reconocimiento automático del habla (ASR) para bengalí, desarrollado por OmiKhan como una versión destilada de su propio `bangla-asr-whisper-medium`. Se construye sobre la arquitectura Whisper de OpenAI, conservando el codificador completo (12 capas) del modelo profesor y reduciendo el decodificador de 24 a solo 4 capas (las 0, 8, 15 y 23). El resultado es un modelo de 428 millones de parámetros frente a los 764 millones del original, con un peso en disco de 1,71 GB.

El problema que resuelve es la latencia en inferencia: el decodificador autoregresivo es el cuello de botella en Whisper, de modo que recortarlo reduce el tiempo de decodificación de 14,9 s a 3,2 s por minuto de audio en una RTX 3060, es decir, una aceleración de 4,6×. El coste en precisión es contenido: entre +0,60 y +2,27 puntos de WER según el conjunto de evaluación, con un incremento de +1,10 puntos en el conjunto de referencia DL Sprint 4.0 (12,27 % frente a 11,17 %).

Es relevante ahora porque demuestra que la destilación por poda de capas del decodificador, combinada con destilación de conocimiento (siguiendo la receta de distil-whisper), permite obtener ASR de calidad casi equivalente al modelo completo con una fracción del coste computacional, lo que facilita el despliegue en GPUs de consumo y en escenarios de subtitulado en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), codificador de 12 capas completo y decodificador reducido a 4 capas |
| Parametros totales | 427.965.440 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (estándar Whisper); entrenado y evaluado en clips de 1 a 25 s |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existe versión CTranslate2 del modelo hermano) |
| Idiomas soportados | bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Whisper-medium y aplica una destilación de conocimiento con poda estructural del decodificador. El profesor es `OmiKhan/bangla-asr-whisper-medium`, congelado durante todo el proceso. El estudiante se inicializa copiando el profesor y conservando únicamente las capas del decodificador 0, 8, 15 y 23 (equiespaciadas entre la primera y la última), eliminando las otras 20. El codificador permanece intacto y congelado, de modo que solo se entrena el decodificador reducido y ambos modelos comparten una única pasada de codificador por lote.

La función de pérdida combina entropía cruzada sobre el token correcto de la transcripción humana (peso 1,0) y divergencia KL contra la distribución completa de probabilidades del profesor suavizada con temperatura 2 (peso 0,8 × 2² = 3,2), siguiendo los valores por defecto de distil-whisper (Gandhi et al., 2023). Los datos de entrenamiento son los mismos ~300 horas del entrenamiento principal del modelo completo: DL Sprint 4.0 (~60 h), Common Voice 27.0 bengalí (~34 h), Kathbath bengalí (~34 h), Shrutilipi bengalí (~28 h) y OpenSLR 53 (~144 h), con eliminación de solapamientos entre OpenSLR 53 y los conjuntos de test. El entrenamiento consta de 4 épocas (12.080 actualizaciones), 32 clips por actualización (8 × 4 de acumulación de gradiente), tasa de aprendizaje 1e-4 con 50 pasos de calentamiento, weight decay 0,01 y recorte de gradiente en 1.

## Capacidades

- Transcripción de voz a texto en bengalí (tarea `transcribe`) con audio remuestreado a 16 kHz.
- Traducción de voz al inglés mediante la tarea `translate` heredada de Whisper (no evaluada en la model card).
- Decodificación greedy (num_beams=1) y hasta 440 tokens nuevos por segmento, configuración usada en todas las métricas publicadas.
- Procesamiento por lotes de varios clips simultáneos, que acelera aún más la inferencia.
- Integración directa con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en vivo: con 3,2 s por minuto de audio en una RTX 3060, el modelo es adecuado para generar subtítulos casi en tiempo real en emisiones de televisión o streaming en bengalí, cortando el audio por pausas con VAD (por ejemplo Silero VAD) antes de pasarlo al modelo.
- Transcripción de archivo de medios: para programas de drama, narración y noticias (el perfil del conjunto DL Sprint 4.0), con un WER de 12,27 %, suficiente para generar transcripciones revisables por humanos con bajo esfuerzo de corrección.
- Generación de corpus para NLP en bengalí: transcripción masiva de grabaciones de lectura (Common Voice, FLEURS) para construir datasets de texto etiquetado, donde el WER de 12-17 % es aceptable tras normalización.
- Servicio de accesibilidad: conversión de audio a texto en aplicaciones para personas con discapacidad auditiva, desplegado en GPUs de consumo gracias a los 1,29 GB adicionales de memoria que requiere la inferencia en float16.
- Investigación en destilación ASR: el modelo sirve como referencia reproducible para estudiar el compromiso entre poda del decodificador y degradación de WER, con intervalos de confianza publicados por conjunto de test.
- Preprocesado de pipelines de voz: transcripción de llamadas o reuniones en bengalí como paso previo a resumen o búsqueda semántica, segmentando previamente el audio en clips de 1 a 25 s.
- Despliegue en producción con CTranslate2: aunque este repo está en formato transformers, la familia incluye variantes CT2 (la versión live alcanza 1,7 s por minuto de audio), útiles para servicios de baja latencia.

## Benchmarks y rendimiento

WER (%) con decodificación greedy y un único normalizador de texto para todos los sistemas, evaluado en A100. La columna de cambio es este modelo menos el modelo completo, con intervalo de confianza del 95 % por bootstrap emparejado.

| Conjunto de test | Modelo completo | Este modelo | Cambio [IC 95 %] |
|---|---:|---:|---:|
| DL Sprint 4.0 eval (medios: drama, narración, noticias; 4.234 clips, 16,85 h) | 11,17 | 12,27 | +1,10 [+0,81, +1,41] |
| FLEURS test (frases leídas de Wikipedia, 920 clips) | 15,60 | 16,67 | +1,07 [+0,45, +1,72] |
| Common Voice test (frases leídas, voluntarios) | 10,14 | 12,41 | +2,27 [+2,09, +2,45] |
| Kathbath validation (frases leídas) | 10,28 | 10,88 | +0,60 [+0,19, +1,00] |

Como referencia, el Whisper-medium original de tugstugi sin entrenamiento adicional obtiene 22,70 / 21,54 / 14,80 / 14,81 en los mismos cuatro conjuntos; este modelo lo supera en todos ellos.

Rendimiento de velocidad en RTX 3060 (12 GB), un clip a la vez, 200 clips de DL Sprint eval (48,8 min de audio), tras 5 clips de calentamiento, float16:

| Modelo | Tiempo ÷ audio | 1 min de audio | Memoria GPU adicional |
|---|---:|---:|---:|
| Modelo completo | 0,248 | 14,9 s | +2.159 MB |
| Este modelo | 0,054 | 3,2 s | +1.291 MB |

La variabilidad entre ejecuciones se estima en ±0,004 en la métrica tiempo ÷ audio.

## Requisitos de hardware

- VRAM para inferencia en float16: aproximadamente 1,29 GB adicionales sobre el consumo base del proceso en una RTX 3060; el peso en disco es de 1,71 GB.
- Cabe holgadamente en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores. También es viable en GPUs con 6-8 GB si se ejecuta en float16 o con cuantización (no documentada oficialmente).
- GPU recomendadas para producción: A100 (usada en la evaluación de precisión), H100, L4 o A10 para servicios con concurrencia; RTX 4090 para desarrollo y prototipado.
- Despliegue: pipeline de transformers (documentado), servidores compatibles con endpoints de Hugging Face; la familia incluye variantes en CTranslate2 para mayor throughput.
- Latencia: 3,2 s por minuto de audio en RTX 3060 con decodificación greedy y un clip a la vez; el procesamiento por lotes reduce el tiempo por clip.
- CPU: no se documenta rendimiento en CPU; por el tamaño (428 M parámetros) es probable que sea viable con llama.cpp-like o CTranslate2, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | WER DL Sprint eval | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (distil, 4 capas dec.) | 428 M | 30 s por segmento | 12,27 | Apache 2.0 | Hugging Face (transformers) |
| bangla-asr-whisper-medium (completo) | 764 M | 30 s por segmento | 11,17 | Apache 2.0 | Hugging Face |
| bangla-asr-whisper-medium-ct2 | 764 M | 30 s por segmento | 11,33 | Apache 2.0 | Hugging Face (CTranslate2) |
| bangla-asr-whisper-medium-live-ct2 | 428 M (4 capas dec.) | 30 s por segmento | 13,02 | Apache 2.0 | Hugging Face (CTranslate2) |
| Whisper-medium de tugstugi (sin ajuste) | 764 M | 30 s por segmento | 22,70 | MIT (Whisper original) | Hugging Face |

El modelo se sitúa en el punto intermedio de la familia: pierde 1,10 puntos de WER frente al completo pero gana 4,6× en velocidad y reduce el tamaño un 44 %. Frente a la variante live-ct2 (2 épocas), gana 0,75 puntos de WER a costa de ser algo más lento (3,2 s frente a 1,7 s por minuto de audio).

## Limitaciones y advertencias

- Solo soporta bengalí; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- El WER se degrada más en habla leída de voluntarios (Common Voice, +2,27 puntos) que en medios profesionales (DL Sprint, +1,10), lo que sugiere menor robustez ante acentos, ruido y micrófonos diversos.
- Entrenado y evaluado en clips de 1 a 25 s; para grabaciones largas es necesario segmentar previamente por pausas (VAD), ya que no se documenta el comportamiento en audio continuo.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio, ruido o habla no inteligible; no se han publicado análisis específicos para este modelo.
- El análisis de tipos de error (mayoría de fallos por palabras casi correctas y palabras omitidas) se realizó solo sobre la versión de 2 épocas, no sobre la de 4 épocas publicada.
- No se documentan sesgos demográficos, de género o dialectales; al entrenar con Common Voice y Kathbath, puede heredar los sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datos de entrenamiento subyacentes (Common Voice, OpenSLR 53, Shrutilipi) para usos concretos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-distil
- Modelo profesor (completo): https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Versión CTranslate2 del modelo completo: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-ct2
- Versión live en CTranslate2 (2 épocas): https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-live-ct2
- Paper de distil-whisper (Gandhi et al., 2023), referenciado en la model card: no disponible como enlace directo en la información proporcionada
- Repositorio del proyecto con el normalizador `bangla_asr.common.text.normalize_bangla_text`: no disponible como enlace directo en la información proporcionada
