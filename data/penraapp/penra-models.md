# PenraApp/penra-models

## Resumen

Penra offline models es una colección de artefactos de inferencia empaquetados por PenraApp para su aplicación de notas Penra en Android. El repositorio no contiene un modelo base propio, sino conversiones y adaptaciones a formatos on-device (LiteRT/TFLite, ONNX y GGUF) de modelos abiertos de terceros, orientadas a reconocimiento de escritura manuscrita, conversión de voz a texto y búsqueda semántica de notas sin servidor. Los artefactos derivados proceden principalmente de Gemma 4 E4B/E2B, EmbeddingGemma 2, Whisper large-v3-turbo, PaddleOCR PP-OCRv6, UVDoc y NVIDIA Nemotron 3.5 ASR Streaming, entre otros.

La colección suma aproximadamente 99,26 millones de parámetros según los metadatos del Hub y ocupa 13,2 GB en el repositorio. La app selecciona un bundle de lectura en función de la memoria del dispositivo, de modo que el paquete incluye variantes con firmas de visión de 1120 y 560 tokens, modelos de idioma de caracteres para 15 idiomas y lectores de líneas con cabezales CTC. Es relevante ahora porque ejemplifica un patrón creciente de despliegue completamente local en móvil, con decodificación especulativa, cuantización int4/int8 y licencias heterogéneas por componente.

La información publicada es una model card descriptiva sin datos de entrenamiento propios ni resultados de benchmarks, por lo que varias especificaciones se recogen como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección heterogénea: bundles LiteRT-LM basados en Gemma 4 E4B/E2B, EmbeddingGemma 2, Whisper large-v3-turbo, Nemotron 3.5 ASR 0.6B, PaddleOCR PP-OCRv6, UVDoc) |
| Parametros totales | 99.260.363 (suma de todos los artefactos según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de audio de 30 s en Whisper; firmas de visión de 1120 o 560 tokens) |
| Tipos de cuantizacion | int4 (codificador Whisper), int8 (lector de líneas, codificador Nemotron), q8_0 (GGUF de diarización), fp16 (variante gpu-p1-fp16safe), mixta (decodificador Whisper) |
| Idiomas soportados | 15 idiomas para Whisper (all 15 languages); modelos de carácter de línea para cs, da, de, en, es, fi, fr, it, nl, no, pl, pt, ro, sv, tr; turco para el STT rápido por CTC |
| Licencia | Mixta por componente: Apache 2.0 (Gemma 4, EmbeddingGemma 2, UVDoc, PaddleOCR), MIT (Whisper), CC BY-SA 4.0 (embeddinggemma2-turkish-stt, listas de palabras FrequencyWords), OpenMDW 1.1 (Nemotron 3.5 ASR y Diarization), Penra propia para modelos de línea, orden y LM de caracteres |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite`, `.onnx`, `.gguf`, `.bin` y `.json` (tokenizador, manifiesto) |

## Arquitectura y entrenamiento

El repositorio concentra conversiones y adaptaciones, no un entrenamiento unificado. Los bundles Penra para lectura de escritura y voz están construidos sobre Gemma 4 E4B (variantes `penra-ocr-1120` y `penra-ocr-560`, con vocabulario recortado y firma de visión de 1120 o 560 tokens) y Gemma 4 E2B para dispositivos con menos memoria. El paquete de 560 tokens incorpora un *drafter* MTP para decodificación especulativa. La búsqueda semántica de notas emplea EmbeddingGemma 2 en formato LiteRT-LM.

El reconocimiento de voz se reparte entre dos flujos: Whisper large-v3-turbo convertido a TFLite (codificador con ventana de 30 s e int4, decodificador con caché KV y precisión mixta) con una LoRA en turco fusionada; y un flujo más rápido para turco a partir de embeddinggemma2-turkish-stt (codificador EmbeddingGemma 2 más lector CTC en int8, con un LM de 3-gramas y lista de unigramas). Para texto en directo se usa el streaming de NVIDIA Nemotron 3.5 ASR 0.6B (paso de codificador int8, red de predicción RNN-T y red conjunta). La diarización prevista se empaqueta en GGUF q8_0. El lector de líneas Penra combina un detector de texto PaddleOCR PP-OCRv6 en ONNX con un lector propio basado en el codificador visual de EmbeddingGemma 2, LoRA y cabezal CTC, más un modelo de orden de líneas entrenado con páginas sintéticas. No se indican número de tokens de entrenamiento, composición de los conjuntos ni si hubs de refuerzo en el original de cada modelo; tampoco detalles de la arquitectura interna del lector de líneas beyond la descripción del componente.

## Capacidades

- Reconocimiento de escritura manuscrita y lectura de páginas fotografiadas, incluyendo un paso previo de aplanado de página mediante UVDoc.
- Conversión de voz a texto con Whisper large-v3-turbo en 15 idiomas y flujo rápido específico para turco con CTC y LM de 3-gramas.
- Transcripción en streaming mientras se graba, mediante Nemotron 3.5 ASR Streaming 0.6B.
- Diarización de hablantes, prevista, mediante el modelo GGUF q8_0 de Nemotron.
- Búsqueda semántica de notas con EmbeddingGemma 2.
- Segmentación y ordenación de líneas de texto en página con modelos propios de Penra y modelos de caracteres para 15 idiomas.
- Funcionamiento completamente offline en dispositivo, sin servidor.
- Decodificación especulativa (drafter MTP) en la variante `penra-ocr-560`.
- No se documentan capacidades de tool calling, agentes, visión general más allá de la lectura de páginas, ni razonamiento de múltiples pasos.

## Casos de uso

- Digitalización de cuadernos manuscritos en el móvil: el flujo UVDoc, detector de líneas PaddleOCR, lector CTC por líneas y LM de caracteres permite convertir una foto de página en texto editable sin conexión, seleccionando el bundle según la memoria del dispositivo.
- Dictado de notas por voz en 15 idiomas: el empaquetado Whisper large-v3-turbo con ventana de 30 s y cuantización int4 cubre caso de uso de dictado de alta precisión en móviles con 8 GB de memoria o más.
- Dictado rápido en turco: el flujo `eg2_tr_fc8.tflite` con LM de 3-gramas y lista de unigramas prioriza latencia y consumo en dispositivos turcos de gama media.
- Transcripción en vivo durante la grabación de reuniones o clases: el codificador por pasos int8 de Nemotron 3.5 Streaming y su decodificador RNN-T permiten mostrar texto incremental sin esperar a que termine el audio.
- Búsqueda semántica de notas: EmbeddingGemma 2 en LiteRT-LM permite indexar y consultar notas por significado en local, sin subir contenido sensible a un servidor.
- Identificación de participantes en notas de reunión: la diarización GGUF q8_0, una vez integrada, permite etiquetar qué hablante produjo cada fragmento en transcripciones guardadas en el dispositivo.
- Apertura de libretas en varios idiomas: los modelos de caracteres para 15 idiomas más las listas de frecuencia de 50k palabras permiten validar y corregir el texto leído en función del idioma configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete completo ocupa 13,2 GB; el tamaño descargado efectivo depende del bundle que seleccione la app.
- Se distinguen bundles `1120` para móviles con 8 GB de RAM y `560` para GPU más lentas, además de Gemma 4 E2B para dispositivos con menos memoria.
- No hay estimaciones publicadas de VRAM, latencia ni throughput en la información disponible.
- Despliegue previsto en Android con LiteRT/TFLite; los modelos GGUF y ONNX presentes en el repositorio son artefactos adjuntos de la misma colección, sin documentación sobre motores recomendados.
- Las variantes `gpu-p1` están divididas para su uso en GPU y existe una variante `fp16safe` que corrige desbordamientos en aritmética fp16.

## Comparativa con modelos similares

No disponible. No se documentan modelos comparables ni cifras de rendimiento de esta colección frente a alternativas.

## Limitaciones y advertencias

- Licencia heterogénea por componente (Apache 2.0, MIT, CC BY-SA 4.0, OpenMDW 1.1 y licencia Penra propia); es imprescindible revisar el fichero LICENSE y las condiciones de cada fichero antes de uso comercial.
- El componente CC BY-SA 4.0 (embeddinggemma2-turkish-stt y listas FrequencyWords) impone obligaciones de atribución y compartición equivalente.
- La licencia de los modelos propios de Penra (lectores de línea, LM de caracteres, modelo de orden) se remite a la sección "see below" de la model card, no disponible en la información proporcionada.
- No hay datos de evaluación, por lo que se desconoce la tasa de error real de lectura manuscrita, de transcripción o de búsqueda.
- La firma de visión reducida a 560 tokens y el recorte de vocabulario pueden degradar la calidad frente a los modelos originales; no se cuantifica el impacto.
- El flujo rápido de turco por CTC no cubre los 15 idiomas de Whisper.
- La diarización figura como planificada, no disponible.
- Los modelos de carácter de línea requieren seleccionar el idioma correcto para evitar correcciones erróneas.
- Riesgo de alucinación propio de los modelos generativos subyacentes (Gemma 4 y Whisper) no cuantificado.
- El tamaño total del repositorio (13,2 GB) limita su uso en entornos con poco almacenamiento y obliga a descarga selectiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PenraApp/penra-models
- Aplicación Penra en Google Play: https://play.google.com/store/apps/details?id=com.penra.app
- embeddinggemma2-turkish-stt (mstkyvz): https://huggingface.co/mstkyvz/embeddinggemma2-turkish-stt
- Modelo base Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base EmbeddingGemma 2: https://huggingface.co/Google/embeddinggemma-300m
