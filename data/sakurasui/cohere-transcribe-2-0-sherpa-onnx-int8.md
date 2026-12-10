# sakurasui/cohere-transcribe-2.0-sherpa-onnx-int8

## Resumen

Este repositorio contiene una conversión a formato sherpa-onnx con cuantización int8 del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs. El paquete lo publica el usuario sakurasui y su objetivo es permitir la inferencia en CPU del modelo dentro del ecosistema sherpa-onnx, en concreto mediante el reconocedor offline `cohere_transcribe`. Está pensado para aplicaciones de subtitulado en directo, y el autor lo emplea en la app Stream Translator para subtítulos en japonés.

El modelo base es un sistema ASR de aproximadamente 2B parámetros, según se deduce del nombre del paquete y de la comparación que hace el autor con "the original 2B on GPU". La conversión no modifica los pesos: parte de los grafos ONNX int8 publicados por LucaR84 y los reempaqueta con un script de exportación de Sporer, reutilizando el mismo vocabulario de 16384 tokens. La arquitectura concreta del modelo base (tipo de encoder/decoder, número de capas, contexto de audio) no se detalla en la información disponible.

La relevancia de esta ficha es práctica: demuestra que un modelo ASR de 2B puede ejecutarse en CPU con cuantización int8 a latencias de decodificación de ~143 ms por segmento, con una degradación de precisión de aproximadamente un punto porcentual de CER frente a la inferencia en GPU con transformers. Es una opción interesante para despliegues sin GPU en subtitulado casi en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0; empaquetado como encoder/decoder ONNX para sherpa-onnx) |
| Parametros totales | ~2B (según el autor, "the original 2B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (segmentos de audio evaluados de hasta 6 s y 15 s) |
| Tipos de cuantizacion | int8 (grafos encoder y decoder int8) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) + tokens.txt |
| Libreria de inferencia | sherpa-onnx >= 2.0.0 |
| Vocabulario | 16384 tokens |
| Tamano del repo | 2.2 GB |
| Hardware objetivo | CPU (num_threads configurable) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Cohere Transcribe 2.0: no se especifican el tipo de encoder (convolucional, transformer o híbrido), el número de capas, la dimensión oculta ni el mecanismo de atención. Lo que sí se documenta es el proceso de empaquetado: se parte de los grafos ONNX int8 de `LucaR84/cohere-transcribe-2.0-onnx`, se aplica el script `export_sherpa.py` con disposición "stacked" y 8 capas, y se genera un paquete compatible con el reconocedor offline `cohere_transcribe` de sherpa-onnx. El vocabulario de 16384 tokens se toma de `Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8`.

No se aportan datos sobre el corpus de entrenamiento del modelo original (número de tokens de audio, composición del dataset, idiomas de entrenamiento más allá de ja/en, ni si hubo ajuste fino con RLHF o técnicas similares). La cuantización int8 se aplica sobre los grafos ya exportados, sin recalibración documentada de los pesos más allá del proceso estándar de cuantización de LucaR84. La innovación técnica destacable de este paquete es la integración con sherpa-onnx >= 2.0.0, versión que corrige un problema de versiones anteriores que descartaban caracteres de byte-fallback del japonés.

## Capacidades

- Reconocimiento automático del habla (ASR) offline sobre audio, con salida de transcripción en texto.
- Soporte principal de japonés, con capacidad declarada también para inglés.
- Manejo de caracteres japoneses mediante byte-fallback en el vocabulario (requiere sherpa-onnx >= 2.0.0).
- Procesamiento por segmentos de audio de duración corta a media (evaluado en segmentos de hasta 6 s y 15 s, tras segmentación VAD).
- Detección de silencio/ruido: en las pruebas del autor, el modelo no generó salida en 24 clips de ruido puro.
- Inferencia en CPU con hilos configurables (`num_threads`), orientada a despliegue sin GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio multimodal ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo de streams en japonés: el modelo está diseñado para este escenario y el autor lo usa en Stream Translator; con 143 ms de latencia mediana por segmento en CPU, permite generar subtítulos casi en tiempo real sobre segmentos VAD de hasta 6 s.
- Transcripción por lotes en servidores sin GPU: al ejecutarse en CPU con int8, se puede desplegar en instancias estándar de cloud o en equipos de escritorio, procesando archivos de audio segmentados previamente con VAD.
- Generación de subtítulos para vídeo bajo demanda: la ventana de 15 s evaluada (CER 15,1%) lo hace adecuado para transcribir clips completos con buena precisión y luego alinear los subtítulos por marcas temporales.
- Indexación y búsqueda de contenido audiovisual japonés: transcribir archivos de audio para alimentar un índice de texto y permitir búsqueda semántica o por palabras clave en archivos de vídeo.
- Aplicaciones de accesibilidad: subtitulado en vivo de reuniones o eventos en japonés en entornos donde no hay GPU disponible, con despliegue local en el propio equipo.
- Preprocesado para pipelines de NLP: convertir audio en texto como paso previo a resumen, traducción o análisis de sentimiento, aprovechando que el modelo descarta ruido sin generar alucinaciones de texto en clips sin voz.
- Prototipado y pruebas en local: al ser un paquete ONNX de 2,2 GB con licencia Apache 2.0, se puede integrar rápidamente en prototipos con sherpa-onnx sin depender de infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 421 segmentos VAD (máximo 6 s) extraídos de cuatro vídeos de highlights de streams en japonés, con CER calculado contra referencias ciegas:

| Modelo | CER 6 s | CER 15 s | Latencia mediana |
|---|---:|---:|---:|
| Este modelo (CPU int8, 4 hilos) | 17,2% | 15,1% | 143 ms |
| Modelo original 2B en GPU (transformers) | 16,2% | 14,0% | 203 ms |

Observaciones: la cuantización int8 y la ejecución en CPU suponen una degradación de aproximadamente 1 punto porcentual de CER respecto a la inferencia en GPU con transformers, pero la latencia mediana es inferior (143 ms frente a 203 ms) en el entorno medido. El modelo no produjo salida en 24 clips de ruido puro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni conjuntos ASR como LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para el paquete int8 orientado a CPU; el modelo está pensado para ejecutarse en RAM del sistema. El tamaño del repo es de 2,2 GB, por lo que se recomienda al menos 4 GB de RAM libre para cargar encoder y decoder.
- GPU: no es necesaria; el paquete está empaquetado para el reconocedor CPU de sherpa-onnx. Para la versión original en GPU se requiere una GPU compatible con transformers (el autor midió con GPU sin especificar modelo).
- GPU de consumo: el paquete int8 no requiere GPU; puede ejecutarse en cualquier CPU moderna. La variante original de 2B en GPU probablemente requiere al menos 8-16 GB de VRAM en función de la precisión, aunque este dato no está disponible.
- Despliegue: sherpa-onnx >= 2.0.0 mediante `sherpa_onnx.OfflineRecognizer.from_cohere_transcribe` con `encoder.onnx`, `decoder.onnx` y `tokens.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables directamente a este ASR).
- Latencia y throughput: latencia mediana de 143 ms por segmento de hasta 6 s con 4 hilos en CPU (medición del autor). El throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (sherpa-onnx int8) | ~2B | ja, en | ONNX int8 | Apache 2.0 | CPU, 143 ms mediana, CER 17,2% (6 s) |
| CohereLabs/cohere-transcribe-2.0 (original) | ~2B | no disponible | no disponible | Apache 2.0 | GPU con transformers, CER 16,2% (6 s), 203 ms |
| LucaR84/cohere-transcribe-2.0-onnx | ~2B | no disponible | ONNX int8 | Apache 2.0 | Grafos base usados para este paquete |
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8 | no disponible ("nano") | no disponible | ONNX int8 | Apache 2.0 | Variante nano; fuente del vocabulario de 16384 tokens |

No se dispone de datos de benchmarks de modelos ASR alternativos (Whisper, Parakeet, etc.) en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo está evaluado únicamente en japonés; el soporte de inglés está declarado en las etiquetas pero no se aportan métricas de calidad para ese idioma.
- La evaluación se realizó sobre un conjunto propio de 421 segmentos de cuatro vídeos de streams, no sobre benchmarks públicos, por lo que la generalización a otros dominios (llamadas, reuniones, audio médico, acentos) no está validada.
- El CER de referencia (17,2% en segmentos de 6 s) es relativamente alto; para producción con requisitos estrictos de precisión conviene evaluar sobre el dominio objetivo.
- Requiere sherpa-onnx >= 2.0.0; versiones anteriores descartan caracteres de byte-fallback del japonés y producen transcripciones incorrectas.
- El modelo no genera salida en clips de ruido puro según las pruebas del autor, pero no se documenta el comportamiento ante ruido de fondo con voz solapada, música o habla superpuesta.
- No se documentan sesgos conocidos del modelo base ni su comportamiento con variedades dialectales del japonés.
- Licencia Apache 2.0 permite uso comercial, pero el paquete no está afiliado ni respaldado por Cohere; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- No se documenta el proceso de cuantización int8 en detalle (calibración, pérdida de precisión por capa), lo que limita la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakurasui/cohere-transcribe-2.0-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Grafos ONNX int8 de origen: https://huggingface.co/LucaR84/cohere-transcribe-2.0-onnx
- Fuente del vocabulario y script de exportación: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int8
