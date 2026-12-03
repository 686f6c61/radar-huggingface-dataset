# shefowl/gigaam-multilingual-v2-pl-GGUF

## Resumen

GigaAM Multilingual v2 Polish GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) `shefowl/gigaam-multilingual-v2-pl`, un ajuste fino sobre el modelo polaco de GigaAM Multilingual v2 desarrollado originalmente por ai-sage. El modelo resuelve la transcripción de audio en polaco, tanto en modo offline (contexto completo) como en streaming con ventanas de 160, 320 y 640 ms, y está empaquetado específicamente para audio.cpp, una implementación en C++ sobre ggml que elimina la dependencia de Python y PyTorch en inferencia.

Con 778.636.199 parámetros totales (unos 776M), se trata de un modelo compacto orientado a despliegue en CPU y entornos con recursos limitados. La arquitectura es de tipo RNNT (Recurrent Neural Network Transducer), con dos cabezas de salida: una `e2e` que produce texto con puntuación y mayúsculas, y otra `raw` que genera texto en minúsculas sin puntuación. El contexto de audio se gestiona mediante ventanas de streaming configurables, no mediante una ventana de tokens de texto al uso.

Su relevancia actual radica en que ofrece una alternativa de inferencia nativa en C++ con pesos cuantizados (F16 y Q8_0) que mantienen una precisión prácticamente idéntica a la versión en PyTorch, con factores de tiempo real muy bajos en CPU de consumo. Está publicado bajo licencia MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer), familia `gigaam_asr` en audio.cpp |
| Parametros totales | 778.636.199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de streaming de 160 / 320 / 640 ms; modo offline de contexto completo |
| Tipos de cuantizacion | F16 (1,57 GB) y Q8_0 (855 MB); en Q8_0 solo se cuantizan las matrices del encoder, el frontend, las convoluciones depthwise y ambas cabezas quedan sin cuantizar |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT |
| Formato de pesos | GGUF (para audio.cpp); modelo base en formato PyTorch |
| Tamano del repo | 2,4 GB |
| Cabezas de salida | `e2e` (puntuación y mayúsculas) y `raw` (minúsculas) |
| Muestreo de audio | PCM 16 kHz s16le |

## Arquitectura y entrenamiento

El modelo es un RNNT (transducer) de aproximadamente 776M de parámetros, ajustado fino para polaco a partir de GigaAM Multilingual v2 de ai-sage. La arquitectura transducer combina un encoder acústico con un predictor y una red de unión, lo que permite decodificación streaming con baja latencia sin necesidad de mecanismos de atención sobre contexto ilimitado. El frontend de audio y las capas de normalización se mantienen en F32 en el fichero F16, y en Q8_0 se dejan sin cuantizar el frontend, las convoluciones depthwise y ambas cabezas para preservar la precisión.

Los detalles completos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo base `shefowl/gigaam-multilingual-v2-pl` para esos datos. La innovación técnica destacable es el empaquetado para audio.cpp sobre ggml, que permite inferencia C++ pura con soporte de streaming en tres granularidades (160, 320 y 640 ms) y dos cabezas de salida seleccionables. Los ficheros GGUF se generaron con `tools/gguf/gigaam_asr_convert.py` del commit `c73a92c` de audio.cpp.

## Capacidades

- Reconocimiento automático del habla en polaco, en modo offline (contexto completo) y en modo streaming.
- Streaming con ventanas de futuro contexto de 160, 320 y 640 ms, configurable mediante `gigaam_asr.future_context_ms`.
- Dos cabezas de salida: `e2e` con puntuación y mayúsculas, y `raw` en minúsculas sin puntuación.
- Entrada de audio desde fichero WAV o desde stdin como PCM crudo a 16 kHz s16le para captura en vivo.
- Ejecución nativa en C++ sobre ggml, sin Python ni PyTorch en inferencia.
- Soporte de backend CPU con paralelización por hilos (probado con 1 y 4 hilos).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y entrevistas en polaco: el modo offline con contexto completo permite procesar grabaciones largas y generar actas con puntuación y mayúsculas usando la cabeza `e2e`.
- Subtitulado en directo de emisiones o videollamadas: el modo streaming con ventana de 160 ms reduce la latencia y encaja en pipelines de subtitulado casi en tiempo real.
- Atención al cliente telefónica: el modelo está evaluado sobre diálogos telefónicos (LUNA) y puede transcribir llamadas grabadas para análisis de calidad o generación de resúmenes posteriores.
- Indexación y búsqueda de archivos de audio: transcripción masiva por lotes en CPU de bajo coste para alimentar motores de búsqueda sobre entrevistas, pódcast o archivos sonoros.
- Integración en aplicaciones de escritorio o embebidas: al no requerir Python ni PyTorch, el binario de audio.cpp puede distribuirse junto a una aplicación C++ nativa con el fichero Q8_0 de 855 MB.
- Procesamiento en servidores sin GPU: con un factor de tiempo real de 0,07 a 4 hilos en un Ryzen 7 7700X, un único núcleo de CPU puede transcribir audio en tiempo real y liberar GPU para otras tareas.
- Análisis de conversaciones y entrevistas para investigación cualitativa: las evaluaciones sobre SpokesBiz y SpokesMix cubren conversaciones e entrevistas, lo que respalda su uso en corpus de ciencias sociales en polaco.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %) en streaming de 640 ms, idioma `pl`, primeras 200 locuciones de cada conjunto (150 en FLEURS). El texto se normaliza a minúsculas y sin puntuación antes de puntuar.

| Conjunto de prueba | PyTorch (fp16) | F16 GGUF | Q8_0 GGUF |
|---|---|---|---|
| FLEURS pl (lectura) | 6,50 | 6,61 | 6,57 |
| Diálogos telefónicos (LUNA) | 19,58 | 19,67 | 19,21 |
| Conversaciones (PELCRA SpokesBiz) | 17,80 | 17,46 | 17,46 |
| Entrevistas (PELCRA SpokesMix) | 11,20 | 11,25 | 11,20 |

Velocidad en streaming de 640 ms sobre 195 s de audio en un Ryzen 7 7700X, incluyendo la carga del modelo: Q8_0 alcanza un factor de tiempo real de 0,26 con 1 hilo y 0,07 con 4 hilos; F16 alcanza 0,29 y 0,08 respectivamente. La model card señala que Q8_0 es claramente mejor que la exportación int8 ONNX del repositorio principal (LUNA 21,8 en aquella), por lo que es la opción recomendada para CPU.

## Requisitos de hardware

- VRAM estimada: no aplica en el backend CPU; en GPU la memoria necesaria sería aproximadamente la del fichero más overhead del runtime (1,57 GB para F16 y 855 MB para Q8_0).
- GPU recomendadas: no se documentan pruebas en GPU; el modelo está orientado a CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos cabría en cualquier GPU con al menos 2 GB libres, aunque no se han publicado pruebas al respecto.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli`), backend CPU con `--threads`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,07 a 4 hilos y 0,26 a 1 hilo con Q8_0 en Ryzen 7 7700X, incluyendo carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Streaming | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 Polish GGUF (este) | 778,6M | pl | 160/320/640 ms | MIT | GGUF (audio.cpp) |
| shefowl/gigaam-multilingual-v2-pl (base) | no disponible | pl | no disponible | MIT | PyTorch |
| ai-sage/GigaAM-Multilingual-v2 | no disponible | multilingüe | no disponible | MIT | PyTorch |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que no es posible comparar rendimiento entre ellas. La comparativa se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- El modelo solo está ajustado y evaluado para polaco; no se ha probado el parámetro `--language auto` con este ajuste fino, por lo que debe pasarse `--language pl` explícitamente.
- El WER en dominios conversacionales y telefónicos es notablemente superior al de lectura: 19,21 en LUNA y 17,46 en SpokesBiz frente a 6,57 en FLEURS, lo que refleja la dificultad del habla espontánea y telefónica.
- No se documentan sesgos específicos del modelo ni evaluaciones de robustez ante acentos, ruido o solapamiento de hablantes.
- Riesgo de alucinación en ASR: no se han publicado métricas de inserción o sustitución en silencios o audio no vocal.
- Las capacidades se limitan a transcripción; no hay soporte de traducción, diarización ni etiquetado de hablantes documentado.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar las condiciones de los corpus de evaluación y del modelo original de ai-sage antes de redistribuir derivados.
- El despliegue está atado a audio.cpp; no hay ficheros GGUF compatibles con llama.cpp ni con runtimes ASR genéricos.
- La cuantización Q8_0 deja sin cuantizar el frontend, las convoluciones depthwise y las cabezas, lo que limita el ahorro de memoria respecto a F16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/gigaam-multilingual-v2-pl-GGUF
- Modelo base del ajuste fino: https://huggingface.co/shefowl/gigaam-multilingual-v2-pl
- Modelo original de ai-sage: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio de audio.cpp: https://github.com/0xShug0/audio.cpp
