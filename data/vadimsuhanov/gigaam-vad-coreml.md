# vadimsuhanov/gigaam-vad-coreml

## Resumen

GigaAM VAD Core ML es una conversión no oficial del modelo de detección de actividad de voz (VAD) GigaAM v4 de ai-sage al formato Core ML de Apple. El autor, vadimsuhanov, ha exportado el checkpoint original de PyTorch a un paquete `.mlpackage` que puede ejecutarse de forma nativa en Apple Silicon (macOS 26 o superior), manteniendo la fidelidad numérica respecto al modelo de referencia. Se trata de un clasificador de audio que, a partir de características log-mel, produce una probabilidad de habla cada 40 ms en ventanas de hasta 10 segundos.

El modelo resuelve un problema muy concreto: disponer de un VAD ligero y local en el ecosistema Apple, sin depender de servicios externos ni de frameworks de Python en tiempo de ejecución. Al derivar de GigaAM v4, hereda el frontend acústico del modelo original (mono 16 kHz, 64 bins log-mel, FFT de 320 y hop de 160), pero no incluye el reconocimiento de voz como tal: el artefacto exportado es únicamente el detector de voz. La licencia MIT del proyecto original se mantiene.

Es relevante ahora porque permite integrar segmentación de voz en aplicaciones macOS/iOS con Core ML, aunque con las limitaciones propias de un export que no incluye el pipeline de streaming completo ni datos de validación acústica pública. El repositorio es pequeño (0,0 GB según Hugging Face), con 11 descargas y sin likes, lo que indica un artefacto de nicho y reciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal derivada de GigaAM v4 (clasificador de frames para VAD); arquitectura interna exacta no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 10 segundos (1000 frames de 10 ms) |
| Tipos de cuantización | Float32 ML Programs sin cuantización |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage); el modelo base está en PyTorch |

## Arquitectura y entrenamiento

El artefacto es un export a Core ML del checkpoint `180301a192bb45bc2b2ca122e0d4aab24ffe7a96` de GigaAM v4, con el código fuente de GigaAM en el commit `e9bbf2e773eedd217c6f0d3b89b9728c41332b7d`. La interfaz de entrada es un tensor Float32 de forma `[1, 64, 1000]` (64 bins log-mel × 1000 frames) junto con un entero Int32 `feature_length`; la salida es un tensor Float32 `[1, 250]` de logits, a los que se aplica sigmoid para obtener la probabilidad de habla cada 40 ms. La máscara de padding está incluida explícitamente en el export y fue verificada contra el modelo PyTorch sin padding.

El frontend acústico replica el del checkpoint original: audio mono a 16 kHz, 64 bins log-mel, FFT y ventana de 320 muestras, hop de 160, `center=false`, mel HTK sin normalización. Las ventanas y el filterbank exactos se trasladaron del checkpoint a un JSON (`vad_frontend.json` para el detector y `frontend.json` para ASR). La energía se acota al rango 1e-9…1e9 antes del logaritmo. El export se realizó con coremltools 9.0 y PyTorch 2.10.0, y se ejecuta en Apple Silicon con macOS 26 o superior. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card de GigaAM v4, no incluida en la información proporcionada.

## Capacidades

- Detección de actividad de voz (VAD): clasifica cada frame de 10 ms y agrega la salida en probabilidades cada 40 ms.
- Procesamiento por ventanas de hasta 10 segundos, con recorte del tramo incompleto final mediante la longitud real declarada.
- Manejo de padding: la máscara está integrada en el grafo exportado, de modo que los frames de relleno no afectan a la salida.
- Entrada de características precalculadas: el modelo no incluye el frontend de audio dentro del paquete; la aplicación debe calcular el log-mel con los parámetros indicados.
- Ejecución local en Apple Silicon mediante Core ML, con `computeUnits=.all` (sin garantía de que todas las operaciones se ejecuten en la ANE).
- Idiomas: ruso e inglés declarados, aunque al ser un VAD la noción de idioma es poco relevante más allá del entrenamiento acústico.
- No realiza diarización ni identificación de hablantes.
- No incluye capacidades de ASR, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Segmentación previa a ASR en aplicaciones macOS: usar el VAD para recortar silencios antes de enviar audio a un motor de transcripción, reduciendo el coste computacional y las alucinaciones en tramos sin habla.
- Detección de inicio y fin de turno en asistentes de voz locales: el modelo emite una probabilidad cada 40 ms, suficiente para disparar la captura cuando el usuario empieza a hablar y cortarla cuando deja de hacerlo.
- Filtrado de audio en grabaciones de reuniones: procesar la pista completa por ventanas de 10 segundos y conservar únicamente los tramos con probabilidad alta de voz antes de archivar o transcribir.
- Control de calidad en pipelines de datos de voz: descartar clips sin habla en un corpus de entrenamiento, ejecutando el detector de forma nativa en un Mac sin dependencias de Python.
- Ahorro energético en apps de dictado: mantener el micrófono en un modo de bajo consumo y activar el reconocimiento solo cuando el VAD confirme actividad, aprovechando la ejecución en Apple Silicon.
- Preprocesado en herramientas de subtitulado: alinear segmentos de voz con la línea temporal del vídeo, ya que la salida por frames permite construir una marca de tiempos con resolución de 40 ms.
- Prototipado rápido en Xcode: integrar el `.mlpackage` directamente en una app Swift y validar el comportamiento del VAD sin montar un entorno de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que el artefacto pasó una verificación numérica frente al checkpoint de PyTorch fijado, con agregados en `conversion.json`, pero no se aportan métricas acústicas ni comparaciones con otros VAD. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en Apple Silicon mediante Core ML, no en GPU NVIDIA.
- GPU recomendadas: no aplica. Requiere un Mac con Apple Silicon y macOS 26 o superior.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip de la serie M; el tamaño del paquete es mínimo (repositorio de 0,0 GB).
- Opciones de despliegue: Core ML nativo (compilación del `.mlpackage` desde la app), con `computeUnits=.all`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. La ventana máxima de 10 segundos y la resolución de 40 ms condicionan la granularidad temporal, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM VAD Core ML (este) | VAD en Core ML | hasta 10 s | ru, en | MIT | Hugging Face, ejecución en Apple Silicon |
| GigaAM v4 (ai-sage) | Modelo base (ASR/VAD) | no disponible | ru, en | MIT | Hugging Face, PyTorch |
| Silero VAD | VAD | no disponible en la información | multilingüe | MIT | Repositorio público, ampliamente usado |
| WebRTC VAD | VAD clásico (no neuronal) | tramas cortas | independiente del idioma | BSD | Librería integrada en navegadores |

La comparación con Silero VAD y WebRTC VAD se ofrece como referencia de categoría; no se dispone de datos de rendimiento de este export que permitan una comparación cuantitativa. El modelo base GigaAM v4 es la referencia directa, y este artefacto es una conversión de su detector de voz.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es ai-sage, y el soporte depende de vadimsuhanov.
- El paquete no incluye el frontend de audio: la aplicación debe calcular el log-mel con los parámetros exactos (16 kHz, 64 bins, FFT 320, hop 160, `center=false`, mel HTK sin normalización) o los resultados serán incorrectos.
- Al dividir el PCM en fragmentos hay que conservar 160 muestras para la siguiente ventana STFT; de lo contrario se producen discontinuidades.
- El VAD no identifica hablantes ni sustituye a un sistema de diarización.
- No incluye el pipeline de streaming completo; el export cubre solo el detector.
- La verificación numérica frente a PyTorch no demuestra superioridad acústica frente a otros VAD o modelos ASR.
- No hay datos públicos de validación con audio real, sesgos ni tasas de error.
- Requiere macOS 26 o superior y Apple Silicon; no es portable a otras plataformas sin reconversión.
- `computeUnits=.all` no garantiza que todas las operaciones se ejecuten en la Neural Engine.
- Aunque la licencia es MIT, conviene revisar el texto completo en el archivo LICENSE del repositorio antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vadimsuhanov/gigaam-vad-coreml
- Modelo base GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de código de GigaAM (referenciado por commit en la model card): no disponible como URL en la información proporcionada
- Paper de GigaAM: no disponible en la información proporcionada
- Demo: no disponible
