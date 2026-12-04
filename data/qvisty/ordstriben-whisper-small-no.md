# Qvisty/ordstriben-whisper-small-no

## Resumen

Ordstriben-whisper-small-no es una conversión a formato ONNX con cuantización int8 del modelo NbAiLab/nb-whisper-small, desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket) a partir de openai/whisper-small. La conversión la firma el usuario Qvisty y su objetivo es permitir la inferencia totalmente offline de reconocimiento automático de voz (ASR) en noruego bokmål dentro de una aplicación móvil de dictado llamada Ordstriben. Los pesos no se han reentrenado: solo se ha cambiado el formato y la precisión numérica.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper con 12 capas en el encoder y 12 en el decoder, 80 bins mel y una ventana de audio de hasta 30 segundos por inferencia. El paquete publicado ocupa unos 375 MB en total (encoder int8 de 112 MB, decoder int8 de 262 MB y vocabulario de 817 KB), lo que lo hace viable en dispositivos con recursos limitados mediante la librería sherpa-onnx.

Su relevancia práctica radica en que ofrece un WER del 8,3 % en el test split FLEURS `nb_no` (357 grabaciones, 75 minutos, 7618 palabras) con un tamaño inferior a 400 MB y ejecución a aproximadamente 0,3 veces el tiempo real en una CPU de 4 núcleos, un rendimiento muy superior al Whisper small genérico (25,5 % de WER) para el mismo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 12 capas encoder + 12 capas decoder, 80 bins mel |
| Parametros totales | no disponible (heredados de openai/whisper-small, ~244 M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 segundos por inferencia |
| Tipos de cuantizacion | int8 dinamica (solo se publican los ficheros int8) |
| Idiomas soportados | noruego (no, nb); en la practica solo bokmål |
| Licencia | Apache 2.0 (pesos); modelo base OpenAI Whisper bajo MIT |
| Formato de pesos | ONNX (encoder y decoder separados) + fichero de tokens de sherpa-onnx |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small: un transformer encoder-decoder con 12 capas en cada bloque, atención multi-cabeza estándar y entrada de espectrograma mel de 80 bins. El modelo base NbAiLab/nb-whisper-small se entrenó a partir de openai/whisper-small sobre datos en noruego, e incluye en su entrenamiento corpus como NST, discursos del Parlamento noruego (NPSC), subtítulos de NRK y audiolibros de la Biblioteca Nacional (`NbAiLab/ncc_speech`). No se dispone de detalles adicionales sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron fases de RLHF o DPO.

La conversión realizada en este repositorio consistió en renombrar los pesos de Hugging Face al layout de OpenAI Whisper, cargarlos con `openai-whisper` 20250625 con carga estricta (sin tensores faltantes ni inesperados) y exportarlos con el script `scripts/whisper/export-onnx.py` de sherpa-onnx v1.13.8 usando el exportador TorchScript legacy (`dynamo=False`) y la cuantización int8 dinámica propia del script. Las versiones empleadas fueron torch 2.15.0 (CPU), onnx 1.23.2, onnxruntime 1.32.0 y Python 3.13. No hubo reentrenamiento ni ajuste fino adicional.

## Capacidades

- Reconocimiento automático de voz (transcripción) en noruego bokmål, con salida de frases limpias y puntuación.
- Funcionamiento totalmente offline, sin dependencia de red, adecuado para aplicaciones móviles y entornos aislados.
- Procesamiento de audio en ventanas de hasta 30 segundos por inferencia.
- Inferencia en CPU mediante sherpa-onnx, sin necesidad de GPU.
- Integración sencilla vía API Python de sherpa-onnx (`OfflineRecognizer.from_whisper`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.
- Multilingüismo limitado: en la práctica solo bokmål; nynorsk y otros idiomas no han sido verificados.

## Casos de uso

- Aplicaciones de dictado móvil offline: el paquete de 375 MB y la ejecución en CPU permiten integrar transcripción en tiempo real o diferida en un teléfono sin conexión, como hace la app Ordstriben.
- Subtitulado de vídeo y audio en noruego: el modelo genera frases limpias y puntuadas, adecuadas para subtítulos automáticos; la model card sugiere marcar los subtítulos como "Undertekster generert av NB-Whisper".
- Transcripción de reuniones y entrevistas: con ventanas de 30 segundos y un WER del 8,3 % en FLEURS, es apto para actas y notas en entornos de oficina o investigación de campo sin red.
- Digitalización de archivos orales: bibliotecas y archivos pueden procesar grabaciones históricas o audiolibros en bokmål en servidores CPU sin GPU dedicada.
- Asistentes de voz embebidos: integración en dispositivos de borde (Raspberry Pi, mini-PC) mediante sherpa-onnx para comandos y dictado en noruego.
- Pipeline de accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos noruegos, ejecutándose localmente por privacidad.
- Prototipado rápido de ASR en noruego: al ser un artefacto ONNX int8 de menos de 400 MB, permite desplegar un servicio de transcripción en contenedores ligeros sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados medidos con sherpa-onnx 2.0.3 (Python), decodificación greedy, sobre las 357 grabaciones (75 minutos, 7618 palabras) del test split FLEURS `nb_no`, en minúsculas y sin puntuación antes de puntuar. Velocidad medida con 4 hilos en una CPU cloud de 4 núcleos; clips de 12,6 segundos de media.

| Modelo (int8, sherpa-onnx) | Tamano | WER | CER | Segundos por clip |
|---|---:|---:|---:|---:|
| Whisper small genérico (`csukuangfj/sherpa-onnx-whisper-small`) | 375 MB | 25,5 % | 7,7 % | 3,9 |
| NB-Whisper small (este repositorio) | 375 MB | 8,3 % | 3,2 % | 3,9 |
| NB-Whisper large distil turbo beta (misma conversión) | 983 MB | 8,2 % | 2,8 % | 2,2 |
| NB-Whisper medium (misma conversión) | 946 MB | 7,0 % | 2,8 % | 15,7 |

El modelo corre a aproximadamente 0,3 veces el tiempo real en esa CPU de 4 núcleos. La velocidad y el consumo de memoria en teléfono no se han medido. El autor advierte que la normalización de texto es simple, no maneja numerales, y que FLEURS no forma parte de los datos de entrenamiento según la model card de origen, por lo que las cifras deben tomarse como indicativas.

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete int8 ocupa unos 375 MB en disco y una huella de memoria en RAM del orden de varios cientos de MB (no medida oficialmente).
- GPU recomendadas: no aplica para el caso de uso previsto; puede ejecutarse en cualquier CPU x86 o ARM con onnxruntime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) si se desea acelerar, pero no es el escenario objetivo.
- Despliegue: sherpa-onnx (Python y bindings nativos), onnxruntime; no se distribuyen pesos en formato GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia: aproximadamente 0,3 veces el tiempo real en CPU de 4 núcleos con 4 hilos (clips de 12,6 s procesados en unos 3,9 s).
- Throughput: no disponible para GPU; el rendimiento en móvil no ha sido medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS nb_no | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NB-Whisper small int8 (este repo) | ~244 M (whisper-small) | audio 30 s | 8,3 % | Apache 2.0 | ONNX int8, 375 MB |
| Whisper small genérico int8 | ~244 M | audio 30 s | 25,5 % | MIT (OpenAI) | ONNX int8, 375 MB |
| NB-Whisper medium int8 | ~769 M (whisper-medium) | audio 30 s | 7,0 % | Apache 2.0 | ONNX int8, 946 MB |
| NB-Whisper large distil turbo beta int8 | no disponible | audio 30 s | 8,2 % | Apache 2.0 | ONNX int8, 983 MB |

La comparativa se limita a las variantes de NB-Whisper y al Whisper small genérico, que son los datos publicados en la model card. No se dispone de comparación con otros sistemas ASR noruegos (por ejemplo, modelos de wav2vec 2.0 o Vosk) en la información proporcionada.

## Limitaciones y advertencias

- Solo noruego bokmål en la práctica; nynorsk y otros idiomas no han sido verificados.
- El audio se procesa en ventanas de hasta 30 segundos; grabaciones más largas requieren segmentación.
- El silencio, el ruido y los nombres poco frecuentes pueden producir texto incorrecto; la model card de origen advierte que los modelos pequeños pueden alucinar u omitir partes de la transcripción.
- La cuantización int8 puede reducir ligeramente la precisión respecto a los pesos originales.
- NB-Whisper está entrenado para escribir frases limpias y no texto verbatim, lo que puede elevar el WER en evaluaciones estrictas.
- La normalización de texto empleada en los benchmarks es simple y no maneja numerales; las cifras son indicativas.
- La licencia Apache 2.0 cubre los pesos, pero no describe los términos de los datos de entrenamiento (NST, NPSC, subtítulos de NRK, audiolibros de la Biblioteca Nacional). Para uso comercial o redistribución conviene revisar esos términos.
- La Biblioteca Nacional de Noruega no publica fichero NOTICE para este modelo; la model card de origen solicita marcar los subtítulos generados, por ejemplo "Undertekster generert av NB-Whisper".
- No es un modelo de propósito general: no sirve para generación de texto, código, matemáticas ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qvisty/ordstriben-whisper-small-no
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-small
- Modelo original de OpenAI Whisper small: https://huggingface.co/openai/whisper-small
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Scripts de conversión: https://github.com/qvisty/Ordstriben/tree/main/tools/whisper-no
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
