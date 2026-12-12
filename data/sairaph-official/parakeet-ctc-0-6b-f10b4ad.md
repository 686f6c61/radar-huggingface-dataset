# sairaph-official/parakeet-ctc-0.6b-f10b4ad

## Resumen

Parakeet-CTC-0.6B para LiteRT-LM es una adaptación del modelo de reconocimiento automático de voz `nvidia/parakeet-ctc-0.6b`, empaquetado como un único archivo `.litertlm` autocontenido para inferencia totalmente en dispositivo. El modelo original, desarrollado por NVIDIA, combina un codificador FastConformer de 600 millones de parámetros con un decodificador CTC (Connectionist Temporal Classification) no autorregresivo, lo que permite transcribir audio en una sola pasada hacia delante sin generación token a token.

Esta versión concreta, publicada por el usuario `sairaph-official` para su aplicación ASR Server, es una copia sin modificar del paquete de `litert-community/parakeet-ctc-0.6b` en el commit `f10b4ad`. Incluye el codificador cuantizado a INT8, el tokenizador SentencePiece de 1.024 tokens y los metadatos de preprocesado (`Speech2TextMetadata`: remuestreo a 16 kHz y front-end log-mel de 80 bins), todo dentro del mismo archivo, sin dependencias de Python ni de red.

Su relevancia radica en que traslada un modelo ASR de calidad producción a entornos móviles y de borde (Android, iOS, macOS, Linux y C++) mediante el runtime LiteRT-LM de Google, con variantes compiladas AOT para aceleradores NPU de Qualcomm, MediaTek y Google Tensor. El modelo está especializado exclusivamente en inglés y su licencia es CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-CTC (codificador FastConformer + decodificador CTC no autorregresivo, decodificación greedy) |
| Parámetros totales | 600 millones (0,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 5 segundos (500 frames mel a 10 ms → 63 frames a 80 ms); audio de longitud arbitraria mediante ventanas solapadas |
| Tipos de cuantización | INT8 (dynamic range) y FP32; variantes NPU AOT compiladas |
| Idiomas soportados | inglés (`en`; alfabeto en minúsculas con espacios y apóstrofos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.litertlm` (bundle autocontenido) y `.tflite` (grafo suelto; INT8 y FP32) |

## Arquitectura y entrenamiento

El modelo es un codificador FastConformer-CTC no autorregresivo. Procesa 500 frames mel (ventana de 5 segundos a 10 ms por frame) y los reduce a 63 frames de salida a 80 ms por frame, aplicando después un decodificador CTC greedy con colapso de repeticiones y eliminación de tokens blank (`CtcDecoder`). Al no ser autorregresivo, toda la ventana se infiere en una sola pasada hacia delante, lo que reduce latencia frente a arquitecturas encoder-decoder basadas en atención autoregresiva.

Para audio de longitud arbitraria, el pipeline emplea ventanas deslizantes de 5 segundos con solapamiento configurable (`overlap_ratio` entre 0,4 y 0,75), emisión temprana del primer fragmento con warm-start y alineación de costuras mediante programación dinámica sobre marcas de tiempo de frame (`TimestampTextMerger`). El paquete incluye el front-end de preprocesado (remuestreador a 16 kHz mono y log-mel Slaney de 80 bins) y un tokenizador SentencePiece de 1.024 tokens, de modo que el archivo no requiere código Python ni conexión de red. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias; esos datos corresponden a la model card original de NVIDIA, no incluida aquí.

## Capacidades

- Transcripción de voz a texto en inglés totalmente en dispositivo, sin conexión de red ni backend en la nube.
- Procesamiento de audio de longitud arbitraria mediante ventanas deslizantes de 5 segundos con solapamiento configurable y alineación de costuras por marcas de tiempo.
- Emisión temprana del primer fragmento (warm-start) para reducir la latencia percibida en transcripción en streaming.
- Acepta WAV mono o multicanal a cualquier frecuencia de muestreo; el remuestreo a 16 kHz mono es automático.
- Salida en streaming de segmentos confirmados y no confirmados.
- Decodificación CTC greedy no autorregresiva en una sola pasada por ventana.
- Ejecución en CPU y GPU mediante LiteRT-LM Omni, y en NPU mediante variantes AOT para SoC concretos.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni otras capacidades multimodales; es exclusivamente un modelo ASR.

## Casos de uso

- **Dictado y entrada de voz en aplicaciones móviles**: integrado en apps Android e iOS mediante LiteRT-LM Omni, el modelo transcribe en el propio dispositivo sin enviar audio a servidores, lo que preserva la privacidad y elimina la dependencia de conectividad.
- **Subtitulado en tiempo real de reuniones y clases**: las ventanas de 5 segundos con emisión temprana y solapamiento configurable permiten generar subtítulos con latencia baja a partir de un flujo de micrófono continuo.
- **Transcripción de archivos de audio de larga duración**: el pipeline de ventanas deslizantes con `TimestampTextMerger` maneja grabaciones de duración arbitraria, adecuado para notas de voz, entrevistas o podcasts en inglés.
- **Asistentes de voz sin conexión**: aplicaciones de borde que necesitan reconocimiento de comandos y dictado en entornos sin red (vehículos, dispositivos industriales, zonas rurales) pueden ejecutar el modelo en CPU ARM64 con instrucciones `SDOT`/`I8MM`.
- **Procesamiento en NPU de dispositivos de gama alta**: las variantes AOT para Snapdragon 8 Gen 1 a 8 Elite Gen 5, Dimensity 9000 a 9400 y Google Tensor G3 permiten descargar el cómputo del codificador a la NPU y liberar CPU.
- **Pipelines de accesibilidad**: transcripción local de voz para personas con discapacidad auditiva en aplicaciones de escritorio (macOS, Linux, C++) sin coste recurrente de API ni envío de datos a terceros.
- **Integración en aplicaciones de escritorio y herramientas CLI**: el runner `omni_runner` y la API C++ permiten incorporar ASR en herramientas de línea de comandos o aplicaciones nativas que procesan lotes de WAV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: la variante INT8 ocupa 597 MB en disco y en memoria (4 veces menos que los 2,35 GB de la variante FP32); las variantes NPU AOT ocupan entre 1,18 y 1,21 GB.
- **GPU recomendadas**: no se especifican GPU de escritorio concretas; el runtime LiteRT-LM Omni soporta backend CPU y GPU en Android, iOS, macOS, Linux y C++.
- **Aceleradores NPU soportados**: Google Tensor G3; Qualcomm Snapdragon SM8450, SM8550, SM8650, SM8750, SM8850, SA8255, SA8295; MediaTek MT6877, MT6878, MT6879, MT6897, MT6983, MT6985, MT6989, MT6991, MT6993, MT8171, MT8188, MT8189.
- **CPU**: la cuantización INT8 acelera la inferencia en ARM64 móvil mediante instrucciones SIMD `SDOT`/`I8MM`.
- **Cabe en hardware de consumo**: sí; con 597 MB en INT8 es apto para dispositivos móviles y equipos de escritorio convencionales.
- **Opciones de despliegue**: LiteRT-LM Omni (`OmniEngine` / `omni_runner`) para el bundle `.litertlm`; SDK LiteRT directamente para los `.tflite` sueltos; compilación con Bazel y Android NDK según la guía de LiteRT-LM.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Parakeet-CTC-0.6B (esta ficha, LiteRT-LM) | 600 M | ventana de 5 s, audio arbitrario por solapamiento | inglés | CC-BY-4.0 | `.litertlm`, `.tflite`; CPU, GPU y NPU en dispositivo |
| nvidia/parakeet-ctc-0.6b (original) | 600 M | no disponible en la información proporcionada | inglés | no disponible en la información proporcionada | pesos NeMo/PyTorch; requiere Python |
| litert-community/parakeet-ctc-0.6b (origen del paquete) | 600 M | idéntico a esta ficha | inglés | CC-BY-4.0 | `.litertlm`, `.tflite`; idéntico a esta ficha |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de otros modelos ASR alternativos (por ejemplo, Whisper u otros) para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- **Idioma único**: solo transcribe inglés; no soporta otros idiomas ni cambio de idioma en la misma sesión.
- **Alfabeto restringido**: la salida usa un alfabeto en minúsculas con espacios y apóstrofos; no se contemplan mayúsculas, signos de puntuación ricos ni otros caracteres.
- **Riesgo de alucinación y errores en audio ruidoso**: como todo modelo ASR, puede producir transcripciones incorrectas con audio de baja calidad, acentos no representados en el entrenamiento o solapamiento de hablantes; no se han publicado tasas de error en la información disponible.
- **Sesgos**: no se documentan en la información proporcionada las características del dataset de entrenamiento ni posibles sesgos demográficos o dialectales.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución; es obligatorio conservar la atribución a NVIDIA y a los autores originales del paquete.
- **Copia no modificada**: este repositorio es una réplica byte a byte del paquete de `litert-community`; cualquier corrección o actualización debe buscarse en el repositorio original.
- **Dependencia del runtime**: el bundle `.litertlm` requiere LiteRT-LM Omni; los `.tflite` sueltos exigen que la aplicación anfitriona implemente el preprocesado mel, la decodificación CTC y la detokenización.
- **Variantes NPU ligadas a SoC**: los archivos AOT compilados solo funcionan en la familia de SoC para la que se compilaron; no son portables entre fabricantes.
- **Sin datos de rendimiento**: no hay benchmarks publicados en la información disponible, por lo que la evaluación en producción debe hacerse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sairaph-official/parakeet-ctc-0.6b-f10b4ad
- Paquete original de LiteRT: https://huggingface.co/litert-community/parakeet-ctc-0.6b/tree/f10b4adb8ecac38207c2391b5c961aaa4e4d3ea3
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- Guía de compilación de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
- SDK LiteRT (muestras ASR): https://github.com/google-ai-edge/LiteRT/tree/main/litert/samples/asr
- Paper de referencia (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
