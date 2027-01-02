# Saystroke/fun-asr-mlt-nano-2512-gguf

## Resumen

Fun-ASR Nano Multilingual es un modelo de reconocimiento automático del habla (ASR) de aproximadamente 830 millones de parámetros, desarrollado originalmente por FunAudioLLM y redistribuido como cuantización GGUF Q8_0 por el proyecto Saystroke, para su uso con el motor de inferencia transcribe.cpp. Su función es transcribir audio a texto en 31 códigos de idioma distintos, que cubren tanto lenguas con gran volumen de datos de entrenamiento (chino, inglés, cantonés, japonés, coreano) como un conjunto muy amplio de idiomas europeos, asiáticos y de Oriente Medio (árabe, hindi, indonesio, tailandés, vietnamita, entre otros).

El modelo resuelve el problema de la transcripción local y sin conexión en un tamaño manejable: el repositorio ocupa 0,9 GB y el archivo GGUF Q8_0 pesa 891,3 MB, lo que permite ejecutarlo en ordenadores de consumo sin depender de API externas ni de infraestructura en la nube. Es relevante en el contexto actual de aplicaciones de voz privadas (transcripción de reuniones, notas de voz, accesibilidad) donde la latencia, el coste por minuto y la confidencialidad del audio son críticos.

La distribución está pensada para la aplicación Saystroke, que integra el modelo en un flujo de "transcripción tras la grabación": el usuario descarga el GGUF, selecciona el modelo y obtiene la transcripción tras detener la grabación. La cuantización procede de la conversión de Handy de FunAudioLLM/Fun-ASR-MLT-Nano-2512 y se redistribuye sin cambios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 829.791.840 (≈830 M) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo ASR basado en audio, no en texto) |
| Tipos de cuantización | GGUF Q8_0 (única cuantización publicada en este repositorio) |
| Idiomas soportados | 31: zh, en, yue, ja, ko, vi, id, th, ms, tl, ar, hi, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, pl, pt, ro, sk, sl, sv |
| Licencia | model-specific (licencia propia del modelo; enlace en el repositorio) |
| Formato de pesos | GGUF (`Fun-ASR-MLT-Nano-2512-Q8_0.gguf`, 891,3 MB) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento ni proceso de alineación en la información disponible. El repositorio indica que el modelo deriva de FunAudioLLM/Fun-ASR-MLT-Nano-2512 y que se ha cuantizado a GGUF Q8_0 por Handy; esta es una redistribución sin cambios del artefacto, sin ajuste fino ni modificaciones posteriores. El runtime objetivo declarado es transcribe.cpp, no llama.cpp.

Los metadatos del Hub indican un modelo base con aproximadamente 830 millones de parámetros de pesos completos, coherente con una arquitectura de codificador de audio acoplado a un decodificador de secuencia para transcripción. No se especifican número de tokens de entrenamiento, composición del dataset, técnicas de RLHF o DPO, ni innovaciones técnicas particulares.

## Capacidades

- Reconocimiento automático del habla (ASR) en 31 códigos de idioma, incluyendo chino mandarín (zh), inglés (en), cantonés (yue), japonés (ja), coreano (ko), vietnamita (vi), indonesio (id), tailandés (th), malayo (ms), tagalo (tl), árabe (ar), hindi (hi), búlgaro (bg), croata (hr), checo (cs), danés (da), neerlandés (nl), estonio (et), finés (fi), griego (el), húngaro (hu), irlandés (ga), letón (lv), lituano (lt), maltés (mt), polaco (pl), portugués (pt), rumano (ro), eslovaco (sk), esloveno (sl) y sueco (sv).
- Transcripción de audio grabado tras detener la captura (post-recording transcription), que es el flujo principal declarado en la aplicación Saystroke.
- Inferencia local en el equipo del usuario, sin dependencia de servicios en la nube.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo, detección de idioma explícita, ni tool calling. Tampoco se reporta modo de razonamiento ni modalidad de salida distinta a texto.
- El tag "conversational" aparece en los metadatos del Hub, aunque la model card no detalla comportamiento conversacional más allá de la transcripción.

## Casos de uso

- Grabación de reuniones y transcripción posterior: el usuario graba una reunión en un portátil y, al detener la grabación, Saystroke lanza la transcripción con el GGUF Q8_0 local. Adecuado por los 891,3 MB en disco y la ausencia de subida de audio a terceros.
- Notas de voz en aplicaciones de productividad: transcripción de mensajes cortos de voz para convertirlos en texto indexable, aprovechando la multitarea de 31 idiomas sin cambios de modelo.
- Atención y archivo de audio multilingüe: organizaciones que reciben audios en varios de los 31 idiomas soportados pueden transcribir con un único despliegue en lugar de mantener múltiples modelos por idioma.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos o transcripciones de conversaciones y contenidos orales en tiempo diferido, ejecutándose íntegramente en el dispositivo.
- Investigación en procesamiento de voz: línea base local para comparar resultados de ASR en varios idiomas sin cuotas de API, usando el archivo GGUF como referencia reproducible por su hash SHA-256 documentado.
- Integración en pipelines de aplicaciones de escritorio: Saystroke lo integra mediante transcribe.cpp; es reutilizable por aplicaciones que necesiten transcripción embebida sin servidor, con un footprint de memoria razonable (0,9 GB en disco más buffers del motor y del audio).
- Herramientas de análisis de contenido en idiomas con pocos recursos: para el conjunto de idiomas europeos presentes (ga, mt, et, lv, lt, sk, sl, hr) permite transcripción local sin depender de servicios comerciales que suelen tener menor cobertura en estas lenguas.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones upstream referidas por el repositorio para esta cuantización:

| Evaluación | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,74 % |

No se han publicado otros resultados de benchmarks en la información disponible. El autor advierte explícitamente que Saystroke no ha reproducido de forma independiente estas puntuaciones y que las comparaciones deben hacerse sobre el mismo idioma y conjunto de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo GGUF Q8_0 pesa 891,3 MB, por lo que la memoria necesaria para los pesos es algo inferior a 1 GB, a lo que hay que sumar la memoria del motor transcribe.cpp y los buffers de audio (el autor recuerda que se necesita memoria adicional para el motor y los buffers).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño (≈830 M de parámetros, Q8_0), es plausible su ejecución en GPU de gama alta de consumo, aunque el repositorio no confirma modelos concretos.
- Cabe en GPU de consumo: no disponible de forma confirmada. El modelo está orientado a inferencia local y su tamaño en disco de 891,3 MB sugiere que puede ejecutarse en equipos de consumo, pero no se especifican requisitos mínimos.
- Opciones de despliegue: transcribe.cpp (runtime declarado, usado por Saystroke); no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni WhisperX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos comparativos frente a otros modelos ASR en la información disponible, por lo que no es posible construir una comparativa rigurosa.

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR Nano Multilingual (GGUF Q8_0) | ≈830 M | 31 | GGUF | model-specific | Hugging Face, Saystroke (transcribe.cpp) |
| FunAudioLLM/Fun-ASR-MLT-Nano-2512 (original) | ≈830 M | 31 | no disponible | no disponible | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el conjunto de idiomas es amplio pero el WER solo se aporta para LibriSpeech test-clean (inglés), sin métricas por idioma.
- Riesgo de alucinación: no cuantificado; en modelos ASR esto se manifiesta como transcripciones inventadas con audio de baja calidad o silencio.
- Limitaciones de contexto o idioma: 31 códigos de idioma, pero sin métricas de calidad específicas para los idiomas de menor presencia (ga, mt, et, lv, lt, sk, sl, hr, tl). La cuantización Q8_0 puede introducir degradación frente a los pesos originales; no se publica comparativa entre cuantizaciones.
- Restricciones de licencia: el modelo usa una licencia "model-specific" propia, distinta de la licencia MIT de la aplicación Saystroke. Es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Reproducción de resultados: el autor advierte que no ha verificado de forma independiente las métricas upstream y que esta redistribución no introduce cambios respecto a la conversión de Handy.
- Verificación de integridad: el archivo GGUF tiene hash SHA-256 documentado (`d12476d8d9f2baa0ebf738fa955fa05ed33a654f1567289033a810c45d9d9002`); conviene comprobarlo tras la descarga.
- Uso en compilación: la transcripción es posterior a la grabación ("transcription after recording"), no en tiempo real; no debe asumirse streaming ni subtitulado en directo.
- Runtime: depende de transcribe.cpp; no se ha validado con llama.cpp, vLLM ni Ollama.
- Fecha y popularidad: el repositorio figura con 0 descargas y 0 likes, y fecha de creación 2027-01-01; su nivel de uso en producción es por tanto no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/fun-asr-mlt-nano-2512-gguf
- Archivo GGUF Q8_0: https://huggingface.co/Saystroke/fun-asr-mlt-nano-2512-gguf/resolve/main/Fun-ASR-MLT-Nano-2512-Q8_0.gguf?download=true
- Licencia del modelo: https://huggingface.co/Saystroke/fun-asr-mlt-nano-2512-gguf/blob/main/LICENSE
- Créditos / NOTICE: https://huggingface.co/Saystroke/fun-asr-mlt-nano-2512-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/Fun-ASR-MLT-Nano-2512-gguf/blob/0b8f9c7bc545a219658aeb1dd4eeaa55d1cf89f3/README.md
- Autor Saystroke: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
