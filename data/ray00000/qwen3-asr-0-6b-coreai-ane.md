# Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE

## Resumen

Qwen3-ASR-0.6B-CoreAI-ANE es una conversión nativa a Apple Core AI (formato `.aimodel`) del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, publicada por el usuario Ray00000. Su objetivo es ejecutar inferencia de ASR completamente en el Neural Engine (ANE) de dispositivos Apple con iOS 27+ o macOS 27+, sin SDKs de inferencia de terceros. El bundle ocupa 674,9 MiB y está pensado para iPhone con 6 GB de RAM o más.

El modelo resuelve el problema del reconocimiento de voz en el dispositivo (on-device) con baja latencia y sin conexión: alcanza una velocidad de 25-30 veces el tiempo real en ANE de Apple Silicon, con una latencia de 304 ms para chino y 398 ms para inglés en la versión v2. Incluye soporte para sesgo de vocabulario (hotwords) mediante contexto de sistema, lo que mejora la recuperación de entidades propias en transcripciones.

Es relevante porque demuestra una cadena de conversión reproducible (usando apple/coreai-models y coreai-torch 0.4.3) que compila modelos de voz directamente a bytecode ANE nativo, con correcciones específicas para fallos de compilación en chips iPhone (h19p) y cuantización mixta 6/4 bits que reduce la latencia un 23 % respecto a la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio estilo Whisper (18 capas) + decoder transformer Qwen3 (28 capas, hidden=1024) |
| Parametros totales | 0.6B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 8 segundos por chunk (mel_chunks [8,1,128,100]); contexto de texto no disponible |
| Tipos de cuantizacion | Encoder: 6-bit Grouped KMeans g=16; Decoder: mixto 6-bit (atención/bordes) + 4-bit (FFN central); Embeddings: int8 simétrico por fila + escala FP16 |
| Idiomas soportados | Chino (zh), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI), `embed_tokens.safetensors`, tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-ASR-0.6B original, no un entrenamiento desde cero. La arquitectura se divide en dos componentes compilados a bytecode ANE: un encoder de audio de 18 capas estilo Whisper reescrito en layout BC1S nativo de ANE (Conv2d, SafeMaxAbsLayerNorm, BidirectionalSDPA) con ventana fija de 8 segundos y frontend log-mel de 128 bins a 16 kHz; y un decoder de 28 capas Qwen3 con hidden=1024, RMSNorm sustituido por SafeFTZMaxAbsRMSNorm para evitar desbordamientos FP16 y problemas de FTZ en ANE.

Las innovaciones técnicas destacables incluyen Split-Prefill (el prefill actualiza el KV cache sin ejecutar lm_head, hasta 128 tokens por llamada) y decodificación fusionada 100 % ANE con lm_head de una fila en 6 bits (Conv2d 1024→151936), argmax FP16 en dos etapas y Top-K 3 seguro en FP16, lo que reduce la latencia un 23 % respecto a la v1. También se corrigió un fallo específico de compilación offline en iPhone (h19p) mediante escalado max-abs 1/16 seguro para FTZ y suelos aditivos. Los embeddings se cargan por mmap en CPU con menos de 3 MiB de RAM residente y similitud coseno superior a 0.9999 frente a FP32. No se dispone de información sobre datos de entrenamiento, tokens o técnicas de alineación del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino, inglés y multilingüe.
- Inferencia completamente on-device en Apple Neural Engine, sin conexión a red.
- Sesgo de vocabulario mediante hotwords y glosarios de nombres propios usando contexto de sistema (etiquetas im_start).
- Procesamiento de audio en ventanas de 8 segundos con atención bloque-diagonal independiente, matemáticamente exacto para audio de 1 segundo o más.
- Tokenización offline embebida (tokenizer.json y tokenizer_config.json).
- Ejecución con huella de memoria ANE en caliente de aproximadamente 680-800 MiB.
- No se dispone de información sobre tool calling, agentes, visión u otras capacidades.

## Casos de uso

- Transcripción de reuniones en el dispositivo: el modelo procesa audio de campo lejano (evaluado en WenetSpeech test_meeting con CER del 6,60 %) sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado y notas de voz en apps iOS: con latencia de 304 ms en chino y 398 ms en inglés y velocidad 25-30 veces el tiempo real, permite transcripción casi instantánea en apps de mensajería o grabadoras.
- Dictado con vocabulario específico: el soporte de hotwords y glosarios permite mejorar la recuperación de nombres propios y términos técnicos (recuperación de entidades del 93,3 % en audio de reloj a 24 kbps AAC).
- Asistentes de voz offline: al ejecutarse íntegramente en ANE sin SDKs de terceros, se integra en asistentes que deben funcionar sin conectividad.
- Transcripción de audio comprimido de wearable: el modelo mantiene CER del 1,87 % en audio far-field AAC a 24 kbps, útil para grabar y transcribir desde relojes o auriculares.
- Procesamiento por lotes en macOS: la misma conversión puede ejecutarse en macOS 27+ con Apple Silicon para pipelines de transcripción local en escritorio.
- Evaluación y prototipado de modelos ASR en Apple Core AI: sirve como referencia reproducible de conversión y compilación ANE para desarrolladores que quieran portar otros modelos.

## Benchmarks y rendimiento

| Split de benchmark | CER ↓ | Recuperación de entidades ↑ | Velocidad (RTF ↓) |
|---|---:|---:|---:|
| WenetSpeech test_meeting (15 clips reales far-field) | 6,60 % | — | 0,064 |
| Chino/inglés limpio multi-hablante (10 clips) | 0,93 % | 55/60 (91,7 %) | 0,048 |
| Reloj 24 kbps AAC far-field (10 clips) | 1,87 % | 56/60 (93,3 %) | 0,047 |
| Reloj 24 kbps AAC far-field + hotwords (10 clips) | 1,63 % | 56/60 (93,3 %) | 0,049 |

Datos adicionales: latencia de decodificación en ANE de Apple Silicon de 304 ms (ZH) y 398 ms (EN) con la v2 Split-Prefill + FFN 4-bit, con paridad carácter a carácter del 100 % frente a la v1 y una reducción de latencia del 23 %. No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM/RAM: huella ANE en caliente de aproximadamente 680-800 MiB; bundle total de 674,9 MiB.
- Hardware objetivo: iPhone con 6 GB de RAM o más, con iOS 27+; también macOS 27+ con Apple Silicon.
- GPU: no aplica; la inferencia se ejecuta en el Neural Engine (ANE), no en GPU.
- Cabe en dispositivos consumer: sí, en iPhone compatibles con iOS 27 (chips h16p, h17p, h18p, h19p verificados en compilación).
- Opciones de despliegue: Apple Core AI nativo (xcrun coreai-build compile con --preferred-compute neural-engine); no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 304 ms ZH / 398 ms EN por decodificación; RTF de 0,047-0,064 según split, equivalente a 25-30 veces el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreAI-ANE | 0.6B | Ventana 8 s por chunk | Apache 2.0 | Hugging Face (Core AI) | Conversión ANE para iOS 27+ |
| Qwen/Qwen3-ASR-0.6B (base) | 0.6B | no disponible | Apache 2.0 | Hugging Face | Modelo original sin conversión ANE |
| Otros ASR on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de plataforma: requiere iOS 27+ o macOS 27+ y chips Apple Silicon compatibles; no funciona en otros sistemas.
- Ventana de audio fija de 8 segundos por chunk; audios más largos requieren segmentación y concatenación.
- Idiomas limitados a chino, inglés y multilingüe según la model card; no se detalla la cobertura completa del resto de idiomas.
- Riesgo de alucinación y errores en audio far-field o con ruido (CER del 6,60 % en reuniones reales).
- La recuperación de entidades sin hotwords es del 91,7 %, inferior al 93,3 % con hotwords; en dominios con nombres propios conviene configurar glosarios.
- Licencia Apache 2.0 permite uso comercial, pero la conversión depende de apple/coreai-models (BSD-3-Clause) y de la licencia del modelo base.
- Repositorio con pocas descargas (107) y un solo like; es una conversión comunitaria, no oficial de Qwen ni de Apple.
- No se dispone de información sobre sesgos del modelo base ni sobre comportamiento en dominios específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Herramienta de conversión: https://github.com/apple/coreai-models
- Catálogo Echo: https://huggingface.co/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v2/catalog.json
- Catálogo Echo (espejo CN): https://hf-mirror.com/Ray00000/Qwen3-ASR-0.6B-CoreAI-ANE/resolve/main/v2/catalog-cn.json
