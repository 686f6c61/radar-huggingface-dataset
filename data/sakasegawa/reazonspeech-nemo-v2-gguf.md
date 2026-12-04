# sakasegawa/reazonspeech-nemo-v2-GGUF

## Resumen

reazonspeech-nemo-v2-GGUF es una conversión al formato GGUF del reconocedor de voz japonés reazon-research/reazonspeech-nemo-v2, publicada por el usuario sakasegawa para su uso exclusivo con el motor speech.cpp. El modelo original, desarrollado por Reazon Research, es un FastConformer de 619 millones de parámetros especializado en transcripción de japonés con puntuación, y esta versión lo empaqueta en un único archivo con todos los componentes necesarios (frontend, encoder, red de predicción, joint y vocabulario).

La relevancia de esta ficha radica en que permite ejecutar un ASR japonés de calidad en hardware modesto mediante cuantización, con tamaños que van desde 0,36 GB (Q4_K) hasta 1,24 GB (F16), y con una ventana de atención local que permite procesar grabaciones de varios minutos sin fragmentar. La licencia Apache 2.0 facilita su integración en productos comerciales.

Es importante subrayar que estos archivos solo funcionan en speech.cpp 0.7.0 o superior (y las cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K a partir de 0.8.0), y que no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF genérico, ya que el layout es propio de speech.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con atención local (encoder) + red de predicción LSTM + joint (RNN-T) |
| Parametros totales | 619.190.169 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (admite grabaciones de varios minutos de forma íntegra) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer que reduce el coste computacional mediante subsampling de la secuencia de entrada, combinado con atención local para manejar secuencias largas. Sobre el encoder se sitúa una red de predicción de tipo LSTM y una capa joint que conforman un sistema RNN-T (transducer) para reconocimiento de voz. La conversión GGUF incluye el frontend de extracción de características, el encoder, la red de predicción, el joint y el vocabulario en un solo archivo; las matrices de las capas lineales, la LSTM y el embedding de tokens se almacenan en el tipo de cuantización elegido (F16, Q8_0, Q6_K, Q5_K o Q4_K). En los archivos Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y del joint se guardan en Q8_0 porque sus filas de 640 valores no forman bloques completos de 256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta conversión no detalla el proceso de entrenamiento del modelo original; solo indica que se trata de un reconocedor de japonés con atención local y que escribe japonés con puntuación. La decodificación por defecto es beam search de NeMo, con opción de decodificación greedy.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés con salida de texto puntuado.
- Procesamiento de grabaciones completas de varios minutos sin necesidad de segmentación manual previa.
- Decodificación con beam search (por defecto) o greedy (bajo petición).
- Integración con VAD (Silero VAD) para segmentar reuniones y audios largos.
- Servidor HTTP integrado mediante `speech serve` para despliegue como servicio.
- Soporte de marcas de tiempo de tokens y segmentos idénticas a las de NeMo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo puramente ASR).
- Capacidad multilingüe limitada al japonés; el campo `language` de la petición solo se valida contra `ja`.

## Casos de uso

- Transcripción de reuniones corporativas: con `--vad silero-vad` el modelo segmenta y transcribe reuniones completas de decenas de minutos, generando actas con puntuación y marcas de tiempo por segmento.
- Subtitulado automático de vídeo japonés: la salida con timestamps de tokens y segmentos permite alinear subtítulos en herramientas de postproducción sin post-procesado adicional.
- Atención al cliente telefónica: el modelo transcribe llamadas grabadas en japonés para su análisis posterior, con un tamaño Q4_K de 0,36 GB que cabe en servidores modestos y permite procesar lotes grandes.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio de archivos históricos o podcasts japoneses para indexación y búsqueda full-text.
- Asistentes de voz embebidos: la cuantización Q4_K (0,36 GB) y Q5_K (0,43 GB) permiten desplegar ASR japonés en dispositivos con recursos limitados mediante speech.cpp.
- Investigación lingüística y creación de corpus: generación de transcripciones con puntuación para estudios de habla japonesa, con la ventaja de que el CER se mantiene estable entre cuantizaciones (12,75 %–12,84 % en beam search).
- Accesibilidad: generación de subtítulos en tiempo casi real para contenido en japonés en entornos con GPU consumer, gracias a la baja huella de memoria (0,56–0,79 GB en Q5_K/Q8_0).

## Benchmarks y rendimiento

La model card reporta el CER medido con speech-bench el 2026-12-02 sobre asr-ja-bench v1.1, que agrupa 18.318 enunciados (23,4 horas) de cinco conjuntos de test públicos japoneses (JSUT, JVNV, TEDxJP-10K, FLEURS y SpeechBSD), con decodificación beam search y puntuación mediante jacer 1.2.0. La memoria es el pico de `speech` para una petición en un Apple M5 con Metal.

| Tipo | Tamano | Memoria | CER | CER (otras grafías aceptadas) |
|---|---|---|---|---|
| F16 | 1,24 GB | 1,38 GB | 12,81 % | 8,62 % |
| Q8_0 | 0,66 GB | 0,79 GB | 12,76 % | 8,58 % |
| Q6_K | 0,51 GB | 0,64 GB | 12,75 % | 8,55 % |
| Q5_K | 0,43 GB | 0,56 GB | 12,84 % | no disponible |
| Q4_K | 0,36 GB | no disponible | no disponible | no disponible |

Con decodificación greedy, el archivo Q8_0 obtiene un CER del 13,24 % (9,27 % con otras grafías aceptadas). La model card también verifica que todas las etapas coinciden con los tensores de NeMo en 8 enunciados ja_jp de FLEURS y 2 entradas unidas de 65 s y 311 s, tanto en CPU (F32 y F16) como en Metal, con beam search y greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,38 GB (F16), 0,79 GB (Q8_0), 0,64 GB (Q6_K), 0,56 GB (Q5_K); Q4_K no reportado pero inferior a Q5_K.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; los benchmarks se midieron en una NVIDIA L40S con Vulkan y en un Apple M5 con Metal.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en iGPU Apple Silicon.
- Opciones de despliegue: exclusivamente speech.cpp 0.7.0 o superior (Q8_0, Q6_K, Q5_K y Q4_K requieren 0.8.0 o superior); no compatible con llama.cpp, LM Studio, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles de forma explícita; la model card solo reporta el pico de memoria y el CER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reazonspeech-nemo-v2-GGUF (esta ficha) | 619 M | grabaciones de varios minutos | 12,75–12,84 % (beam) | Apache 2.0 | Hugging Face, solo speech.cpp |
| reazon-research/reazonspeech-nemo-v2 (original) | 619 M | no disponible | no disponible en la información | Apache 2.0 | Hugging Face, formato NeMo |
| Whisper large-v3 | 1.550 M | 30 s por ventana | no disponible en la información | MIT | Hugging Face, múltiples runtimes |
| Whisper small | 244 M | 30 s por ventana | no disponible en la información | MIT | Hugging Face, múltiples runtimes |

No se dispone de datos de CER comparables para los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de precisión no puede establecerse. La ventaja principal de esta conversión es su tamaño reducido (0,36–1,24 GB) y su licencia permisiva, frente a las limitaciones de compatibilidad con el ecosistema GGUF estándar.

## Limitaciones y advertencias

- Solo reconoce japonés (`ja`); no admite otros idiomas y el campo `language` de la petición solo se valida contra japonés.
- Los archivos solo funcionan en speech.cpp 0.7.0 o superior, y las cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K requieren 0.8.0 o superior; no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas GGUF.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible en segmentos con ruido, silencios o habla solapada.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre corpus japoneses, puede presentar sesgos dialectales o de registro.
- El CER reportado (12,75–12,84 % en beam search) se midió sobre cinco conjuntos públicos; el rendimiento en dominios específicos (jerga técnica, acentos regionales) puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base original debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- El archivo JSON asociado es solo informativo (salida de `speech info --json`) y no es necesario para la inferencia.
- No se dispone de datos sobre latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/reazonspeech-nemo-v2-GGUF
- Modelo base: https://huggingface.co/reazon-research/reazonspeech-nemo-v2
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación FastConformer: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset de benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
