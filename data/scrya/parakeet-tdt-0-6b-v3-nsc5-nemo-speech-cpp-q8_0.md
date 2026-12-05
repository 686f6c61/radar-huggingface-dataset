# Scrya/parakeet-tdt-0.6b-v3-nsc5-nemo-speech-cpp-q8_0

## Resumen

Este repositorio contiene una cuantización GGUF q8_0 del modelo de reconocimiento automático del habla (ASR) Parakeet-TDT-0.6B-v3, afinado por Scrya sobre inglés de Singapur conversacional. El modelo original lo desarrolla NVIDIA y emplea una arquitectura transducer TDT (Token-and-Duration Transducer) con unos 637 millones de parámetros. La versión aquí publicada está adaptada para ejecutarse con NeMo-Speech.cpp 0.3.0, el runtime en C++ de NVIDIA para modelos de voz de NeMo, y está pensada específicamente para audio de salas de reuniones.

El ajuste fino se realizó sobre 1.386 horas de inglés de Singapur conversacional procedentes de cinco partes del National Speech Corpus (NSC) de IMDA, con datos y configuraciones orientados a reuniones. El resultado es un modelo especializado en Singlish que conserva la arquitectura y el comportamiento del Parakeet-TDT original, pero mejora la transcripción en ese dominio concreto. La cuantización q8_0 reduce el peso a 0,71 GB, lo que facilita su despliegue en entornos con recursos limitados sin una pérdida apreciable de precisión.

La relevancia actual radica en que permite desplegar un ASR de calidad en producción con un único fichero GGUF, mediante CLI o servidor HTTP compatible con la API de OpenAI, con velocidades de 199x a 265x tiempo real en una RTX 5090. Es un modelo de nicho (inglés de Singapur, dominio de reuniones), no un ASR multilingüe general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer transducer TDT (Token-and-Duration Transducer), basada en Parakeet-TDT-0.6B-v3 |
| Parametros totales | 637.329.158 (637 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por frames, sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | q8_0 (GGUF); existe una variante f16 en otro repositorio |
| Idiomas soportados | en (inglés de Singapur / Singlish) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (q8_0); el modelo base también en safetensors y `.nemo` |

## Arquitectura y entrenamiento

El modelo es un transducer TDT, una variante de arquitectura encoder-decoder con un predictor de duración que decide cuántos frames de audio avanzar por cada token emitido. Parte de Parakeet-TDT-0.6B-v3 de NVIDIA y se afina sobre 1.386 horas de inglés de Singapur conversacional extraídas de cinco partes del NSC de IMDA. Los datos y ajustes de entrenamiento se seleccionaron para el dominio de salas de reuniones.

El detalle completo del entrenamiento y los resultados de test están en el repositorio principal del modelo base (`Scrya/parakeet-tdt-0.6b-singlish-v1`). La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La innovación destacable es la propia decodificación TDT y la disponibilidad de un runtime C++ (NeMo-Speech.cpp) que permite ejecutar el modelo con batching en GPU y servirlo por HTTP.

## Capacidades

- Reconocimiento automático del habla (transcripción) de audio en inglés de Singapur.
- Salida con puntuación y mayúsculas, y números escritos con palabras (por ejemplo, "twenty five" en lugar de "25").
- Decodificación verbatim mediante la opción `--verbatim`, que evita que el runtime reescriba los números.
- Procesamiento por lotes de varios audios con `--concurrency 16` para agrupar clips en la GPU.
- Servicio HTTP compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`), con soporte de `verbose_json` para timestamps por palabra.
- Endpoints auxiliares `GET /ready` y `GET /v1/models`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento; no disponibles.

## Casos de uso

- Transcripción de reuniones en Singapur: el modelo se afinó sobre audio de salas de reuniones en inglés de Singapur, por lo que es adecuado para actas y notas automáticas de reuniones con hablantes de Singlish.
- Procesamiento por lotes de archivos de audio: con el CLI `nemo-speech transcribe clips/` y `--concurrency 16` se pueden transcribir carpetas enteras agrupando clips en la GPU, útil para digitalizar archivos de entrevistas o llamadas.
- Servicio de transcripción interno vía HTTP: levantando `nemo-speech serve` con la configuración YAML, se expone un endpoint compatible con OpenAI que se integra con el paquete `openai` de Python y con aplicaciones existentes.
- Generación de subtítulos con timestamps: usando `response_format=verbose_json` se obtienen marcas temporales por palabra, aprovechables para subtitulado de vídeo.
- Transcripción en entornos con GPU de consumo: al ocupar 0,71 GB en q8_0, cabe en GPUs modestas y permite desplegar ASR local sin depender de servicios en la nube.
- Preprocesado para análisis de conversaciones: la salida con puntuación y números en palabras facilita el análisis posterior de texto en pipelines de NLP (resumen, extracción de acciones, búsqueda).
- Transcripción en CPU: la configuración admite `gpu: -1` para ejecutar en CPU, útil para despliegues sin GPU aunque con menor rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el fichero q8_0 con el modelo original en transformers (fp32, decodificación greedy, límite de 3 tokens por frame de audio) sobre una muestra de 1.000 clips aleatorios de cada parte del NSC (5.000 clips, 7,15 horas). La muestra pondera cada parte por igual.

| Modelo | WER normalizado | WER formateado | Diferencia normalizada | Velocidad en RTX 5090 |
|---|---:|---:|---|---:|
| Modelo original (transformers, fp32) | 8,54% | 15,79% | | |
| Este fichero, un clip a la vez | 8,48% | 15,70% | -0,06 [-0,10, -0,02] | 199x tiempo real |
| Este fichero, 16 clips a la vez | 8,49% | 15,71% | -0,05 [-0,09, -0,01] | 265x tiempo real |

Desglose por parte del corpus:

| Parte | Original normalizado | Este fichero normalizado | Original formateado | Este fichero formateado |
|---|---:|---:|---:|---:|
| Part 3 SDM | 9,90% | 9,94% | 16,63% | 16,64% |
| Part 3 Same Room | 10,91% | 10,80% | 16,27% | 16,18% |
| Part 4 | 14,70% | 14,60% | 23,26% | 23,12% |
| Part 5 | 6,40% | 6,32% | 12,98% | 12,83% |
| Part 6.3 | 6,07% | 6,02% | 13,98% | 13,92% |

El fichero q8_0 produce exactamente el mismo texto que el modelo original en 4.686 de los 5.000 clips. Decodificar 16 clips a la vez cambia el texto de 18 clips y no altera el WER. Las velocidades incluyen el arranque del runtime y la carga del modelo. El fichero f16, de aproximadamente el doble de tamaño, escribe texto más cercano al original pero no obtiene mejor puntuación que este q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,71 GB de pesos en q8_0; con overhead del runtime, el consumo es bajo y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 5090 (medida de referencia, 199x-265x tiempo real); cualquier GPU CUDA con al menos ~2 GB de VRAM libre debería poder ejecutarlo, aunque no se publican medidas para otros modelos.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del fichero q8_0.
- Opciones de despliegue: NeMo-Speech.cpp 0.3.0 (CLI `nemo-speech transcribe` y servidor `nemo-speech serve`); también existe f16 en otro repositorio. No se documentan otras opciones como vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput: 199x tiempo real con un clip a la vez y 265x tiempo real con 16 clips en una RTX 5090, incluyendo arranque y carga.
- Ejecución en CPU: posible configurando `gpu: -1`, sin datos de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (muestra NSC) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este modelo (q8_0, NeMo-Speech.cpp) | 637 M | no disponible | 8,48% normalizado | cc-by-4.0 | GGUF en HF |
| Scrya/parakeet-tdt-0.6b-singlish-v1 (original, fp32) | 637 M | no disponible | 8,54% normalizado | cc-by-4.0 | safetensors y `.nemo` en HF |
| Scrya/parakeet-tdt-0.6b-singlish-v2-nemo-speech-cpp-q8_0 | no disponible | no disponible | menor que v1 en todos los test NSC según la model card | cc-by-4.0 | GGUF en HF |
| Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-f16 | 637 M | no disponible | no mejor que este q8_0 | cc-by-4.0 | GGUF f16 en HF |

El autor indica que la versión 2 del modelo comete menos errores en todos los conjuntos de test NSC, por lo que es la alternativa preferible dentro de la misma familia. No se dispone de comparaciones con otros ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo inglés de Singapur (Singlish) y orientado a audio de reuniones; el rendimiento en otros acentos o idiomas no está documentado y probablemente sea peor.
- Riesgo de alucinación y errores de transcripción: el WER formateado ronda el 15,7% en la muestra, con partes del corpus por encima del 23% (Part 4); no debe usarse sin revisión en contextos críticos.
- La versión 2 del modelo comete menos errores en todos los test NSC; para nuevos despliegues conviene evaluar esa versión.
- El servidor HTTP no tiene API key por defecto; hay que definir `NEMO_SPEECH_HTTP_API_KEY` antes de exponerlo en red.
- En `verbose_json`, la confianza por palabra es siempre 1 porque NeMo-Speech.cpp 0.3.0 no calcula confianza para modelos transducer.
- Requiere `--verbatim` para evitar que el runtime reescriba los números; sin esa opción el texto puede diferir del esperado.
- Licencia cc-by-4.0: permite uso comercial con atribución; hay que cumplir las condiciones de atribución.
- No se documentan sesgos específicos ni datos sobre composición demográfica del corpus de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scrya/parakeet-tdt-0.6b-v3-nsc5-nemo-speech-cpp-q8_0
- Modelo base (safetensors y `.nemo`, resultados completos): https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1
- Variante f16 para NeMo-Speech.cpp: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-f16
- Versión 2 con GGUF q8_0: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2-nemo-speech-cpp-q8_0
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
