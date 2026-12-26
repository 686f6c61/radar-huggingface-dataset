# Suarify/kuih-tts-yeeling-rojak-2mb-v0.1

## Resumen

kuih-tts-yeeling-rojak-2mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, que genera una voz femenina malaya a 24 kHz. Su principal particularidad es la capacidad de manejar code-switching ("rojak") entre singlish, bahasa malasio, mandarín e inglés dentro de una misma frase, un caso de uso frecuente en Malasia y Singapur que los sistemas TTS convencionales suelen gestionar mal.

El modelo es una versión comprimida del modelo base kuih-tts-9m-yeeling-0.3: reduce el tamaño del ONNX de 9,27 MB a 1,99 MB (78,4 % menos) manteniendo la misma arquitectura de decoder y las reglas locales de pronunciación. La compresión combina empaquetado mixto de baja precisión y una red compacta de predicción de timing, pitch y energía. El nombre "2mb" hace referencia al presupuesto de almacenamiento del grafo de voz ONNX, no al total de recursos de ejecución.

Es relevante ahora porque demuestra que un TTS multilingüe con code-switching puede reducirse a menos de 2 MB sin degradación drástica medible en duración y pitch en las validaciones publicadas, lo que lo hace atractivo para despliegue en dispositivos con restricciones severas de almacenamiento y cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX con bloques de decoder y red de predicción de timing, pitch y energía) |
| Parametros totales | no disponible (tamaño ONNX: 1.998.285 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (TTS; secuencia de texto de entrada `int64 [1,T]`) |
| Tipos de cuantizacion | empaquetado mixto de baja precisión (no se detallan los tipos exactos) |
| Idiomas soportados | inglés (en), bahasa malasio (ms), mandarín (zh); code-switching singlish y rojak |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 de Wiktionary y léxicos hokkien, CC BY 4.0 de fuentes cantonés) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un TTS en ONNX derivado del modelo kuih-tts-9m-yeeling-0.3. Mantiene los bloques de decoder originales y las reglas locales de pronunciación, pero sustituye parte del almacenamiento por un empaquetado mixto de baja precisión y una red de predicción de timing, pitch y energía compacta. La proyección acústica se recalibró frente al modelo de 9 MB. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens ni si se usó RLHF o DPO.

La validación publicada compara el modelo de 2 MB con el de 9 MB sobre 60 enunciados held-out: diferencia media absoluta de duración del 1,66 %, peor diferencia del 7,09 %, 0/60 enunciados recortados, MAE de pitch sonoro de 6,76 Hz, MAE de energía de 0,435 y pérdida de comparación del predictor de 0,28894 (promediada sobre 4.012 tokens y cuatro posiciones). La métrica compuesta suma 1,7 × error cuadrático de log-duración escalado por 0,57, 1,15 × error smooth L1 de pitch sonoro escalado por 23 Hz, error cuadrático de energía escalado por 4 y 1,4 × entropía cruzada binaria de sonoridad. El propio autor advierte que esta pérdida mide la concordancia entre grafos y no la naturalidad percibida.

## Capacidades

- Síntesis de voz femenina malaya a 24 kHz en formato WAV de salida (`float32 [1,N]`).
- Soporte multilingüe: inglés, bahasa malasio y mandarín, con salida en un mismo modelo.
- Code-switching intra-frase: singlish, bahasa malasio y mandarín mezclados en una misma oración ("rojak").
- Control de prosodia en inferencia: parámetros `speed`, `pitch` y `range` (float32 `[1]`). El pitch por defecto es +1 semitono, igual que en el modelo de 9 MB; se sugieren `pitch 0` para lectura más grave, `range 0.8` para lectura más calmada y `speed 1.1` para lectura más rápida.
- Tokenizador compatible con el del modelo de 9 MB y pase local de pronunciación.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada; es un modelo TTS puro.

## Casos de uso

- Anuncios y avisos en malay y singlish para apps móviles de Malasia y Singapur: el modelo genera voz femenina a 24 kHz con código-switching natural entre inglés, malasio y mandarín, lo que evita tener que grabar o mantener tres voces separadas.
- Asistentes de voz embebidos en dispositivos con poca memoria: el grafo de voz ocupa menos de 2 MB en ONNX, por lo que cabe en firmware de wearables, altavoces inteligentes baratos o terminales de punto de venta con almacenamiento limitado.
- Atención al cliente por voz en banca o comercio electrónico regional: maneja frases mixtas del tipo "我帮你check一下, kalau boleh, I call you back later lah" que son habituales en la conversación real de la región.
- Lectura de notificaciones y mensajes en apps de mensajería: el control de `speed`, `pitch` y `range` permite ajustar el estilo de lectura (calmado, rápido, grave) según el contexto de la notificación.
- Locuciones para contenidos de marketing o vídeo corto en plataformas regionales: el soporte de code-switching permite generar promociones que mezclan malasio, inglés y mandarín sin edición por segmentos.
- Prototipado de sistemas TTS en notebooks o entornos sin GPU: el modelo es lo bastante pequeño para ejecutarse en CPU y compararse rápidamente frente al modelo de 9 MB antes de decidir el despliegue.
- Pruebas de accesibilidad y lectura de textos en instituciones bilingües (malasio/inglés o mandarín/inglés) donde el presupuesto de almacenamiento del componente de voz es crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que es un modelo TTS. El autor publica una comprobación de reconocimiento de voz (faster-whisper small, int8, beam 5, CPU, 16 kHz) sobre una frase corta por categoría:

| Muestra | Metrica | kuih-tts-9m-yeeling-0.3 | kuih-tts-yeeling-rojak-2mb-v0.1 |
|---|---|---|---|
| Singlish | WER | 2/6 (33,3 %) | 2/6 (33,3 %) |
| BM | WER | 2/8 (25,0 %) | 0/8 (0,0 %) |
| Mandarin | CER | 1/15 (6,7 %) | 0/15 (0,0 %) |
| Rojak | MER | 6/14 (42,9 %) | 6/14 (42,9 %) |

El autor advierte que se trata solo de comprobaciones puntuales: ambas recogniciones fallaron en "meh" y "lah", Whisper transcribió palabras malayas como caracteres chinos en el clip mixto, y estas puntuaciones dependen del comportamiento del ASR y no establecen mayor inteligibilidad ni tonos correctos del mandarín.

## Requisitos de hardware

- Inferencia en CPU viable: el grafo ONNX de voz ocupa 1.998.285 bytes; el presupuesto de 2 MB cubre solo ese grafo, pero Python, los recursos de procesamiento de texto y la memoria del runtime son adicionales y no se cuantifican.
- VRAM estimada: no disponible (no se documenta; al ser un grafo de menos de 2 MB el consumo de VRAM sería mínimo, pero no hay cifra oficial).
- GPU recomendadas: no disponibles; el autor documenta ejecución en CPU con Python y el modelo spaCy `en_core_web_sm`.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnx`), con ejemplo de ejecución en `synth.py` y dependencias en `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un TTS ONNX.
- Latencia y throughput: no disponibles.
- Requisito de entorno: `python -m pip install -r requirements.txt` y `python -m spacy download en_core_web_sm`.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-rojak-2mb-v0.1 | ONNX de 1.998.285 bytes | no disponible | en, ms, zh; singlish, rojak | Apache-2.0 (con upstreams CC BY-SA 4.0 y CC BY 4.0) | Hugging Face, público sin token |
| kuih-tts-9m-yeeling-0.3 | ONNX de 9.270.946 bytes | no disponible | en, ms, zh; singlish, rojak | no documentada en esta ficha | modelo de referencia del mismo autor |
| Otros TTS multilingües de la región | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada; la única comparación publicada es contra el modelo de 9 MB del propio autor.

## Limitaciones y advertencias

- La pérdida de comparación (0,28894) mide concordancia entre el grafo de 2 MB y el de 9 MB; el autor indica explícitamente que no mide naturalidad percibida.
- El autor recomienda escuchar las muestras (`LengLui_Singlish_AB.wav`, `LengLui_BM_AB.wav`, `LengLui_Mandarin_AB.wav`, `LengLui_Rojak_AB.wav`) prestando atención a finales de interrogación, textura consonántica y tonos del mandarín antes de desplegar.
- Las métricas ASR publicadas son comprobaciones puntuales con una sola frase por categoría; el MER del rojak es del 42,9 % en ambos modelos y las recogniciones fallan en partículas como "meh" y "lah".
- Licencia Apache-2.0 con excepciones upstream: algunos recursos derivados de Wiktionary y léxicos hokkien (CC BY-SA 4.0) y fuentes cantonés (CC BY 4.0) mantienen sus condiciones; hay que consultar `LICENSE` y `NOTICE` en el repositorio GitHub.
- El presupuesto de 2 MB no incluye Python, spaCy, recursos de procesamiento de texto ni memoria del runtime.
- No hay datos publicados sobre sesgos, alucinación o cobertura fuera de los idiomas y variedades documentados (en, ms, zh; singlish y rojak).
- El modelo está orientado a una única voz (femenina malaya, "Yeeling"); no se documenta variabilidad de hablante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1
- Muestras de audio:
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_BM_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Mandarin_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Rojak_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Singlish_AB.wav
- Mediciones de validación: `validation.json` (referenciado en la model card)
- Transcripciones ASR: `asr.json` (referenciado en la model card)
- Repositorio GitHub: https://github.com/suarify/kuih-tts (`LICENSE` y `NOTICE`)
