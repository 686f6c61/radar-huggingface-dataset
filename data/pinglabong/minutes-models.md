# pinglabong/minutes-models

## Resumen

Thonburian Whisper (distil large-v3, Thai) para WhisperKit es una conversión a Core ML del modelo `biodatlab/distill-whisper-th-large-v3`, desarrollado por el Biomedical and Data Lab de la Universidad Mahidol (Tailandia) y empaquetado por el usuario `pinglabong` para su ejecución en dispositivos Apple. El modelo resuelve el reconocimiento automático de voz (ASR) en tailandés sobre iPhone, permitiendo transcripción en el propio dispositivo sin enviar audio a servidores externos. Es la pieza central de la aplicación Minutes, que lo utiliza para transcribir reuniones y notas de voz en tailandés.

Técnicamente se trata de una destilación de Whisper large-v3 (arquitectura transformer encoder-decoder de OpenAI) especializada en tailandés, convertida al formato Core ML con cuantización de pesos a 6 bits mediante paletización k-means. El repositorio ocupa 0,6 GB y se distribuye con licencia MIT. Su relevancia actual radica en que demuestra un flujo completo de despliegue de ASR de alta calidad en hardware de consumo Apple, un caso poco frecuente en el ecosistema de modelos abiertos.

La información pública disponible es escasa: el repositorio no tiene descargas ni interacciones, y la model card se limita a describir el proceso de conversión. No se han publicado métricas de rendimiento propias de esta versión Core ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 destilado), convertido a Core ML |
| Parametros totales | no disponible (modelo destilado de Whisper large-v3; el original large-v3 tiene 1.550 M, el destilado no especifica cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | pesos paletizados a 6 bits por tensor (k-means); encoder y decoder en float16 durante la conversion |
| Idiomas soportados | tailandes (th) exclusivamente |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage` sin compilar, `.mlmodelc` para el front end mel) |

## Arquitectura y entrenamiento

El modelo subyacente es una destilación de Whisper large-v3, la arquitectura encoder-decoder de OpenAI basada en transformer con atención multi-cabeza. El encoder procesa espectrogramas mel de 128 bins y el decoder genera tokens de texto con alineación de marcas de tiempo. La destilación reduce el coste computacional respecto al large-v3 original, lo que facilita su ejecución en dispositivos móviles. El modelo fue ajustado sin prompts de contexto, según indica la model card, y está especializado únicamente en tailandés.

La conversión a Core ML se realizó con las definiciones de modelo de `whisperkittools`: encoder con SDPA `SplitHeadsQ`, decoder con SDPA `Cat`, cabezas de alineación token-timestamp, precisión float16 y operaciones compatibles con iOS 16. Posteriormente los pesos se paletizaron a 6 bits por tensor mediante k-means. El front end mel (`MelSpectrogram.mlmodelc`) se tomó sin cambios del paquete `openai_whisper-large-v3-v20240930_626MB` de Argmax, ya que el espectrograma mel es idéntico para todos los modelos large-v3 de 128 bins. Los `.mlpackage` se distribuyen sin compilar y la aplicación los compila en el dispositivo.

## Capacidades

- Reconocimiento automático de voz en tailandés, con marcas de tiempo por token.
- Transcripción en el dispositivo (on-device) sin conexión a red.
- Ejecución en iPhone mediante WhisperKit y Core ML.
- Generación de marcas de tiempo alineadas con el audio (token-timestamp alignment heads).
- No soporta otros idiomas: el modelo está entrenado y ajustado solo para tailandés.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No soporta visión, audio de entrada más allá del propio ASR, ni otras modalidades.

## Casos de uso

- Transcripción de reuniones en tailandés en iPhone: la aplicación Minutes usa el modelo para convertir audio de reuniones en texto directamente en el dispositivo, sin subir grabaciones a la nube y con marcas de tiempo para localizar cada intervención.
- Notas de voz personales: el usuario graba una nota hablada en tailandés y el modelo la transcribe en local, lo que resulta adecuado por su bajo consumo y su funcionamiento sin conexión.
- Subtitulado de vídeos en tailandés: las marcas de tiempo por token permiten generar subtítulos sincronizados para contenido grabado, procesando el audio por segmentos de 30 segundos.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en entornos tailandeses, aprovechando la inferencia on-device para preservar la privacidad.
- Dictado en aplicaciones de productividad: integración del modelo en apps de notas o correo para dictar texto en tailandés sin depender de servicios externos.
- Investigación en ASR de bajos recursos: el modelo sirve como referencia para estudiar destilación y cuantización de Whisper en lenguas con pocos recursos, dado que su licencia MIT permite reutilización y modificación.
- Procesamiento por lotes de archivos de audio en macOS: aunque el empaquetado está orientado a iPhone, la conversión Core ML puede ejecutarse en Mac con el runtime adecuado para transcribir archivos de audio en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo Core ML para Apple Silicon, se ejecuta sobre memoria unificada, no sobre VRAM dedicada. El repositorio ocupa 0,6 GB, lo que da una idea del orden de magnitud de los pesos.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está pensado para la Neural Engine y la GPU integrada de los chips Apple (A-series y M-series).
- Cabe en GPU de consumo: sí, en cualquier iPhone compatible con iOS 16 o superior y en Macs con Apple Silicon. No está pensado para GPU NVIDIA.
- Opciones de despliegue: WhisperKit (Argmax) sobre Core ML; el paquete incluye los `.mlpackage` que la app compila en el dispositivo. No se distribuyen pesos en GGUF ni safetensors para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| pinglabong/minutes-models (este) | destilado de large-v3, cifra no disponible | audio de 30 s por segmento | tailandes | MIT | Core ML | Hugging Face, 0 descargas |
| biodatlab/distill-whisper-th-large-v3 | destilado de large-v3 | audio de 30 s por segmento | tailandes | MIT | safetensors (modelo original) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | audio de 30 s por segmento | multilingue (99 idiomas) | MIT | safetensors, GGUF, Core ML | Hugging Face, ampliamente desplegado |
| argmaxinc/whisperkit-coreml | varios tamanos | audio de 30 s por segmento | multilingue | MIT | Core ML | Hugging Face |

La comparativa se limita a modelos de la misma familia porque no se dispone de datos de rendimiento de esta conversión concreta. Frente al Whisper large-v3 original, este modelo sacrifica cobertura multilingüe a cambio de una destilación y cuantización que reducen el coste de inferencia en dispositivos Apple.

## Limitaciones y advertencias

- Solo reconoce tailandés; cualquier audio en otro idioma producirá transcripciones incorrectas o vacías.
- El modelo fue ajustado sin prompts de contexto, por lo que no admite condicionamiento por prompt para mejorar la transcripción.
- No se han publicado métricas de precisión (WER) de esta conversión Core ML, por lo que su calidad real en producción es desconocida.
- La cuantización a 6 bits puede degradar ligeramente la precisión respecto al modelo original en safetensors.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio musical.
- Sesgos lingüísticos y dialectales: el entrenamiento se centró en tailandés estándar, por lo que los dialectos regionales pueden transcribirse con menor exactitud.
- El repositorio no tiene descargas ni interacciones, lo que reduce la validación comunitaria disponible.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI y de Argmax en las porciones correspondientes.
- El despliegue está atado al ecosistema Apple (Core ML, iOS 16 o superior); no hay pesos portables a otras plataformas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pinglabong/minutes-models
- Modelo base: https://huggingface.co/biodatlab/distill-whisper-th-large-v3
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- Paquete Core ML de referencia de Argmax: https://huggingface.co/argmaxinc/whisperkit-coreml
- Whisper large-v3 de OpenAI: https://huggingface.co/openai/whisper-large-v3
