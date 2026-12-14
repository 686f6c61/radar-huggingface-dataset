# watertang/M5-TTS-50M-ONNX-iOS-Lite

## Resumen

M5-TTS-50M-ONNX-iOS-Lite es una derivacion cuantizada del modelo de sintesis de voz ASLP-lab/M5-TTS-50M-ONNX, publicada por el usuario watertang. Se trata de una version optimizada para inferencia local en dispositivos iOS y macOS mediante ONNX Runtime en CPU, con cuantizacion weight-only INT8 y un tamano total de 369,78 MB, frente a los 1.856,57 MB del repositorio completo original. El modelo base es un TTS multilingue de aproximadamente 50 millones de parametros desarrollado por ASLP@NPU y LycheeAI Lab, descrito en el informe tecnico arXiv:2611.10162.

La relevancia de esta ficha radica en que demuestra que un modelo TTS compacto puede ejecutarse de forma totalmente offline en hardware Apple, con latencias de primer PCM de 114-118 ms y un factor de tiempo real (RTF) de 0,334 en un Apple M3 Ultra. Esto lo hace adecuado para aplicaciones de accesibilidad, asistentes de voz embebidos y lectura por voz en dispositivos sin conexion.

La derivacion mantiene las activaciones en FP32 mientras cuantiza los pesos, una decision tecnica deliberada para evitar la degradacion severa que la cuantizacion dinamica de activaciones provoca en modelos TTS de solo 50M de parametros. El modelo conserva las capacidades multilingues del original (chino mandarin, ingles, aleman, frances, japones, coreano) y anade soporte para code-switching chino-ingles y acentos como cantonés y sichuanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en language model con multi-token prediction y codec decoder causal (arquitectura M5-TTS del modelo base) |
| Parametros totales | ~50M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only INT8 (MatMulNBits 8-bit, block_size=32), INT8 per-row simetrico en tablas de embeddings de audio, FP16 en pesos Conv/ConvTranspose sensibles, activaciones FP32 |
| Idiomas soportados | zh, en, de, fr, ja, ko; ademas code-switching zh-en, cantonés (accent=yue) y sichuanés (accent=chuan) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (backbone.onnx, depth_frame.onnx, codec_decoder_cached.onnx) + binarios M5Q8 (text_embeddings.qint8.bin) y M5TK1 (tokenizer.bin) |

## Arquitectura y entrenamiento

El modelo base M5-TTS-50M es un text-to-speech de escala mini descrito como un language model multilingue y multidialecto con multi-token prediction. La derivacion iOS-Lite conserva la estructura en tres componentes ONNX: un backbone (34,38 MB tras cuantizacion), un modulo depth_frame (75,66 MB) que incluye las tablas de embeddings de audio, y un codec decoder causal con estado (187,17 MB). El codec de audio subyacente es Qwen3-TTS-Tokenizer-12Hz, con licencia Apache 2.0.

Las modificaciones de cuantizacion son especificas: se eliminan wrappers Identity, se aplica MatMulNBits 8-bit simetrico con block_size=32 sobre los MatMul, se cuantizan las dos tablas Gather de embeddings de audio de 67 MB a INT8 per-row con escala FP16, y se mantienen en FP16 los pesos Conv, ConvTranspose y del cuantizador del codec decoder, con Cast a FP32 para el computo, preservando la fidelidad acustica. Las activaciones permanecen en FP32 en todo el grafo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz multilingue en chino mandarin, ingles, aleman, frances, japones y coreano.
- Code-switching chino-ingles dentro de una misma emision.
- Soporte de acentos y dialectos: cantonés (accent=yue) y sichuanés (accent=chuan).
- Clonacion de voz (voice cloning) segun los tags del modelo.
- Streaming de audio mono a 24 kHz con decodificacion de codec causal con estado (codec_decoder_cached.onnx).
- Inferencia totalmente offline en dispositivo, sin dependencia de red.
- Carga rapida y baja latencia de primer PCM gracias al formato mmap de text_embeddings.qint8.bin y al estado de codec precacheado.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Lectura por voz en aplicaciones iOS: el modelo puede integrarse en apps de lectura de articulos o libros, sintetizando texto a audio en streaming a 24 kHz sin conexion, con una latencia de primer PCM de 114-118 ms que permite iniciar la reproduccion casi de inmediato.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla embebido puede usar el modelo para narrar contenido de la interfaz en varios idiomas, aprovechando el soporte multilingue y el bajo consumo de un modelo de 50M de parametros.
- Asistentes de voz offline en macOS: un asistente de escritorio puede generar respuestas habladas localmente sin enviar texto a la nube, lo que reduce la exposicion de datos y funciona en entornos sin conectividad.
- Aprendizaje de idiomas: la aplicacion puede pronunciar frases en chino, ingles, aleman, frances, japones o coreano, e incluso alternar chino e ingles en una misma frase para practicar code-switching.
- Audiolibros y podcasts generados: con clonacion de voz, un creador puede generar narraciones con una voz de referencia consistente, usando el formato de streaming para reproducir mientras se sintetiza.
- Senalizacion y anuncios en kioscos o sistemas embebidos Apple: el modelo puede generar avisos hablados en varios idiomas en un dispositivo macOS o iOS sin infraestructura de servidor, gracias a su tamano de 369,78 MB y a la integracion con ONNX Runtime CPU.
- Prototipado de TTS en investigacion: al ser una derivacion cuantizada con licencia Apache 2.0 y formatos binarios documentados (M5Q8, M5TK1), sirve como base para experimentos de despliegue en hardware Apple.

## Benchmarks y rendimiento

Mediciones del autor en Apple M3 Ultra (6 hilos CPU, streaming adaptativo de 4/8/16 frames, estado de codec de referencia precacheado en nivel 2):

| Metrica | FP32 oficial (8 hilos) | iOS Lite WO-INT8 (6 hilos) |
|---|---:|---:|
| Tamano del bundle en runtime | 1.400 MB | 369,78 MB (−73,6%) |
| Carga + warm-up | 1.815 ms | 842 ms (2,15× mas rapido) |
| Latencia de primer PCM en caliente | 144,1 ms | 114-118 ms (~20% mas rapido) |
| Factor de tiempo real (RTF) | 0,413 (30,5 f/s) | 0,334 (38,0 f/s) |
| Estabilidad EOS (10 code-switching + 8 idiomas) | 100% | 100% |

El autor indica que el modelo se probo en hardware fisico iPhone con reproduccion limpia y natural en mandarin, ingles y code-switching chino-ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el bundle de runtime ocupa 369,78 MB, por lo que se necesita al menos ese espacio en memoria; en Apple Silicon se comparte entre CPU y GPU.
- GPU recomendadas: no requiere GPU; esta optimizado para ONNX Runtime CPU en Apple Silicon (probado en M3 Ultra). No se mencionan requisitos para A100, H100 o RTX 4090.
- Cabe en cualquier iPhone o Mac moderno con Apple Silicon; el autor confirma pruebas en iPhone fisico.
- Opciones de despliegue: ONNX Runtime CPU (version >= 1.24.2) con integracion nativa en Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: RTF de 0,334 (38,0 frames/s) y primer PCM en 114-118 ms en M3 Ultra con 6 hilos; la carga y warm-up es de 842 ms.
- Dependencia de ONNX Runtime 1.24.2 o superior y del formato binario M5Q8 para carga por mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano runtime |
|---|---|---|---|---|---|---|
| M5-TTS-50M-ONNX-iOS-Lite (este) | ~50M | no disponible | zh, en, de, fr, ja, ko + dialectos | Apache 2.0 | ONNX + M5Q8 | 369,78 MB |
| ASLP-lab/M5-TTS-50M-ONNX (base) | ~50M | no disponible | zh, en, de, fr, ja, ko + dialectos | Apache 2.0 | ONNX | 1.400 MB (FP32) |
| Qwen3-TTS-Tokenizer-12Hz (codec) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

La comparativa se limita al modelo base y al codec referenciado, ya que la informacion proporcionada no incluye otros modelos TTS comparables con datos verificables. No se dispone de datos de rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion weight-only INT8 con activaciones FP32 es una eleccion del autor para evitar degradacion; aun asi, puede introducir diferencias acusticas menores frente al FP32 original no cuantificadas en la model card.
- El modelo base es de solo 50M de parametros, por lo que la calidad y naturalidad puede ser inferior a la de modelos TTS de mayor escala; no se aportan metricas subjetivas (MOS) en la informacion disponible.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion o artefactos acusticos en entradas fuera de distribucion o textos muy largos; el autor solo reporta estabilidad EOS del 100% en un conjunto de 18 pruebas.
- La longitud de contexto no esta disponible, lo que limita la planificacion de textos largos.
- El soporte de idiomas se limita a los seis declarados mas los dialectos indicados; no se garantiza cobertura de otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el codec Qwen3-TTS-Tokenizer-12Hz tiene su propio aviso NOTICE que debe respetarse.
- Dependencia estricta de ONNX Runtime >= 1.24.2 y de los formatos binarios propios (M5Q8, M5TK1); no es portable a otros runtimes sin conversion.
- El modelo esta optimizado para Apple Silicon; el rendimiento en otras plataformas no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/watertang/M5-TTS-50M-ONNX-iOS-Lite
- Modelo base: https://huggingface.co/ASLP-lab/M5-TTS-50M-ONNX
- Codigo upstream: https://github.com/ASLP-lab/M5-TTS
- Informe tecnico: https://arxiv.org/abs/2611.10162
- Aviso del codec: NOTICE (incluido en el repositorio)
