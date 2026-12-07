# PenraApp/penra-models

## Resumen

Penra offline models es un repositorio de artefactos de inferencia empaquetados y convertidos por PenraApp para su aplicación de notas Penra en Android. No se trata de un modelo único entrenado desde cero, sino de una colección de ficheros en formatos LiteRT (`.litertlm`), TFLite, ONNX y GGUF que la aplicación descarga para ejecutar reconocimiento de escritura manual, conversión de voz a texto y búsqueda semántica de notas completamente en el dispositivo, sin servidor. El repositorio agrupa conversiones de modelos abiertos de terceros (Gemma 4 E4B y E2B, EmbeddingGemma 2, Whisper large-v3-turbo, NVIDIA Nemotron 3.5 ASR Streaming 0.6B, UVDoc de PaddlePaddle, PP-OCRv6) junto con componentes propios de Penra (lector de líneas con LoRA y cabeza CTC, modelos de carácter por idioma y un modelo de ordenación de líneas).

El dato de parámetros totales reportado en safetensors es de 99.260.363, aunque esta cifra no describe un modelo monolítico: corresponde a la suma de los pesos en formato safetensors presentes en el repositorio, que mezcla componentes de distinto tamaño y función. El repositorio ocupa 10,8 GB e incluye 506 descargas y ningún "like" en el momento de la consulta. La licencia es mixta y depende del fichero: Apache 2.0 para los derivados de Gemma 4, EmbeddingGemma 2 y PaddleOCR, MIT para Whisper, OpenMDW 1.1 para Nemotron y CC BY-SA 4.0 para el modelo turco de mstkyvz y las listas de palabras.

La relevancia actual del repositorio reside en su enfoque de despliegue: ofrece variantes seleccionables según la memoria del teléfono (8 GB frente a menos), firmas de visión de 1120 y 560 tokens, decodificación especulativa con un drafter MTP, cuantización int4 e int8 y particionado para GPU con una variante segura en fp16. Es un caso práctico de empaquetado on-device multi-modelo más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: bundles LiteRT-LM basados en Gemma 4 (E4B y E2B), encoder de visión EmbeddingGemma 2 con LoRA y cabeza CTC, encoder-decoder Whisper large-v3-turbo, RNN-T de Nemotron 3.5 ASR Streaming 0.6B, UVDoc (PaddlePaddle), detector PP-OCRv6 medium y modelos de carácter y ordenación propios |
| Parametros totales | 99.260.363 (suma de pesos safetensors del repositorio; no corresponde a un modelo único) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; firma de visión de 1120 o 560 tokens en los bundles OCR) |
| Tipos de cuantizacion | int4 (encoder Whisper), int8 (lector de líneas, encoder de streaming Nemotron, modelo turco CTC), precisión mixta (decoder Whisper), q8_0 (GGUF de diarización), fp16 (variante GPU segura) |
| Idiomas soportados | 15 idiomas en Whisper; modelos de carácter para turco, checo, danés, alemán, inglés, español, finés, francés, italiano, neerlandés, noruego, polaco, portugués, rumano y sueco; turco específico en el modelo CTC |
| Licencia | Mixta: Apache 2.0, MIT, OpenMDW 1.1 y CC BY-SA 4.0 según el fichero |
| Formato de pesos | LiteRT-LM (`.litertlm`), TFLite, ONNX, GGUF, safetensors, binarios propios (`.bin`) y JSON de tokenizer |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento unificado. Los bundles `penra-ocr-1120.litertlm`, `penra-ocr-560.litertlm` y `penra-e2b-1120.litertlm` son conversiones de Gemma 4 E4B y E2B a LiteRT-LM, con vocabulario recortado y una firma de visión de 1120 o 560 tokens; la variante de 560 tokens incorpora además un drafter MTP para decodificación especulativa. El lector de líneas `penra-lines-reader-r5b` reutiliza el encoder de visión de EmbeddingGemma 2 sin modificar y añade LoRA y una cabeza CTC entrenadas por Penra; se distribuye en versión CPU int8 con una firma por anchura de línea y en dos partes para GPU, una de ellas reescrita para ser exacta bajo aritmética fp16 (las entradas de normalización se escalan antes de elevar al cuadrado, porque la variante `gpu-p1` original desborda en fp16).

Los componentes de voz incluyen Whisper large-v3-turbo con un LoRA turco de Penra fusionado y separado en encoder (ventana de 30 s, pesos int4) y decoder con caché KV en precisión mixta; un modelo turco más rápido basado en `embeddinggemma2-turkish-stt` de mstkyvz con encoder EmbeddingGemma 2 y lector CTC int8, acompañado de un modelo de lenguaje de 3-gramas de turco hablado y una lista de palabras; y el encoder de streaming y el decoder RNN-T de NVIDIA Nemotron 3.5 ASR Streaming 0.6B en int8 para transcripción en vivo. Para el procesamiento de páginas se incluyen UVDoc para aplanar fotografías, el detector de líneas PP-OCRv6 medium en ONNX y un modelo propio de ordenación de líneas entrenado con páginas sintéticas. Los modelos de carácter por idioma y las listas de palabras de FrequencyWords completan la cadena de corrección. No se especifican volúmenes de tokens, composición del dataset ni si hubo RLHF o DPO en los componentes propios.

## Capacidades

- Reconocimiento de escritura manual sobre páginas fotografiadas, con aplanamiento previo de la imagen, detección de líneas, lectura línea a línea y ordenación en secuencia de lectura.
- Conversión de voz a texto con Whisper large-v3-turbo en 15 idiomas, con ventana de audio de 30 s y pesos int4 en el encoder.
- Transcripción en vivo durante la grabación mediante el encoder de streaming y el decoder RNN-T de Nemotron 3.5 ASR Streaming 0.6B.
- Reconocimiento de voz específico para turco con el modelo CTC basado en EmbeddingGemma 2, apoyado en un modelo de 3-gramas de turco hablado.
- Búsqueda semántica de notas mediante `embeddinggemma-2-text-270m.litertlm`, que indexa y recupera notas por significado.
- Corrección ortográfica y lingüística por idioma mediante modelos de carácter para 15 lenguas.
- Diarización de hablantes (quién habló y cuándo) mediante `nemotron-3-diarization-q8_0.gguf`, marcada como planificada en la model card.
- Selección adaptativa de bundle según la memoria del dispositivo y decodificación especulativa con drafter MTP en la variante de 560 tokens.
- Verificación de integridad de cada fichero mediante tamaño y SHA-256 declarados en `manifest.json`.

## Casos de uso

- Digitalización de cuadernos y apuntes manuscritos: la cadena UVDoc, detector PP-OCRv6 y lector de líneas convierte una fotografía de página en texto estructurado, con corrección por modelo de carácter del idioma correspondiente. Es adecuada porque todo el proceso ocurre en el dispositivo y no requiere subir imágenes a un servidor.
- Notas de voz transcritas sin conexión: Whisper large-v3-turbo en int4 permite convertir grabaciones de hasta 30 s por ventana en texto en 15 idiomas, útil en entornos sin cobertura o con requisitos de privacidad.
- Subtitulado o dictado en vivo: el encoder de streaming y el decoder RNN-T de Nemotron generan texto mientras se graba, con una latencia adecuada para dictado en movilidad.
- Búsqueda semántica en un archivo personal de notas: el modelo de embeddings de 270M indexa las notas y recupera resultados por significado en lugar de por coincidencia literal, sin salir del teléfono.
- Dictado específico en turco: el modelo CTC int8 con modelo de 3-gramas de turco hablado ofrece una alternativa más rápida que Whisper para usuarios turcos, a costa de cubrir un solo idioma.
- Aplicaciones de accesibilidad: conversión de texto manuscrito y voz a texto en el propio dispositivo para usuarios con dificultades de lectura o escritura, sin depender de servicios en la nube.
- Procesamiento de documentos con requisitos de privacidad: al no enviar datos a servidores, la cadena de OCR y ASR encaja en entornos donde el contenido no puede salir del dispositivo.
- Investigación sobre despliegue on-device: el repositorio sirve como referencia de conversión a LiteRT, cuantización int4/int8, particionado GPU y decodificación especulativa en Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio se distribuye para ejecución en teléfonos Android, no para GPU de escritorio.
- Los bundles OCR están pensados para telefonos con 8 GB de memoria (`penra-ocr-1120.litertlm`) o con menos memoria (`penra-e2b-1120.litertlm`); la variante de 560 tokens está pensada para telefonos con GPU lenta.
- GPU de escritorio recomendadas: no disponible; el repositorio no documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible como dato documentado; los formatos LiteRT y TFLite están orientados a aceleradores móviles (GPU/NPU del teléfono).
- Opciones de despliegue: LiteRT-LM para los bundles `.litertlm`, intérprete TFLite para los `.tflite`, ONNX Runtime para `uvdoc.onnx` y `penra-lines-det-v6m.onnx`, y un runtime GGUF para `nemotron-3-diarization-q8_0.gguf`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la variante de 560 tokens es más rápida en telefonos con GPU lenta.
- Almacenamiento: el repositorio completo ocupa 10,8 GB, aunque la aplicación descarga un único bundle de lectura según la memoria del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penra offline models | 99.260.363 en safetensors (repositorio agregado) | no disponible | Suite on-device para OCR manuscrito, ASR y búsqueda semántica en Android | Mixta (Apache 2.0, MIT, OpenMDW 1.1, CC BY-SA 4.0) | Hugging Face, 506 descargas |
| Gemma 4 E4B / E2B | no disponible | no disponible | Modelos base de los bundles OCR de Penra | Apache 2.0 | Modelo abierto de origen |
| Whisper large-v3-turbo | no disponible | ventana de audio de 30 s | ASR multilingüe encoder-decoder | MIT | Modelo abierto de origen |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0,6B (según nombre) | no disponible | ASR en streaming RNN-T | OpenMDW 1.1 | Modelo abierto de origen |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo único: agregar sus pesos en una cifra de parámetros puede inducir a error al evaluar su tamaño real.
- La licencia es mixta y depende de cada fichero; el uso comercial exige revisar la licencia concreta del artefacto utilizado, en particular los componentes CC BY-SA 4.0 (modelo turco de mstkyvz y listas de palabras) y OpenMDW 1.1 (Nemotron).
- Los componentes propios de Penra (lector de líneas, modelos de carácter, modelo de ordenación) no documentan volúmenes de entrenamiento ni evaluación, por lo que su calidad fuera de los idiomas cubiertos es incierta.
- La diarización de hablantes está marcada como planificada, no como funcionalidad disponible.
- Whisper procesa ventanas de 30 s; no se documenta el comportamiento en grabaciones más largas.
- El modelo CTC turco cubre un único idioma y no sustituye a un ASR multilingüe.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez para ningún componente.
- La variante `gpu-p1` original del lector de líneas desborda en fp16; debe usarse `gpu-p1-fp16safe` en GPUs con aritmética fp16.
- El despliegue está orientado a Android mediante LiteRT y TFLite; no se documenta soporte para servidores, vLLM, llama.cpp, Ollama ni TGI.
- La integridad de los ficheros depende de la verificación de tamaño y SHA-256 de `manifest.json`; omitirla puede provocar fallos silenciosos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PenraApp/penra-models
- Aplicación Penra en Google Play: https://play.google.com/store/apps/details?id=com.penra.app
- Modelo base turco de referencia: https://huggingface.co/mstkyvz/embeddinggemma2-turkish-stt
- Listas de palabras FrequencyWords (Hermit Dave), commit 525f9b5: no disponible como enlace en la información proporcionada.
