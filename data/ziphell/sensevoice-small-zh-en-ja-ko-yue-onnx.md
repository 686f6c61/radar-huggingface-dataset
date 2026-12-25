# ziphell/sensevoice-small-zh-en-ja-ko-yue-onnx

## Resumen

SenseVoice-Small es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM (equipo de FunASR / Alibaba) que transcribe audio en chino, inglés, japonés, coreano y cantonés, con detección automática de idioma, normalización de texto inversa (ITN) y puntuación. Este repositorio concreto es un espejo byte a byte de la exportación ONNX int8 utilizada por sherpa-onnx, acompañada del modelo Silero VAD v5 en ONNX para trocear audio largo.

El modelo está pensado para inferencia en CPU y dispositivos de borde: el fichero `model.int8.onnx` ocupa unos 239 MB y el repositorio completo 0,2 GB, lo que permite desplegarlo sin GPU. La arquitectura subyacente es un encoder no autorregresivo con decodificación CTC sobre un vocabulario de 25.055 tokens que incluye tokens de control de texto enriquecido (idioma, emoción, evento).

Es relevante ahora porque ofrece una alternativa ligera y multilingüe (cinco idiomas asiáticos y el inglés) a modelos ASR más pesados, con cuantización dinámica int8 ya aplicada y un pipeline de troceado por VAD listo para producción en entornos sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder no autorregresivo con decodificación CTC (SenseVoice-Small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el modelo está diseñado para utterances cortos, con techo seguro de 15 s por fragmento |
| Tipos de cuantizacion | int8 dinámica (DynamicQuantizeLinear + MatMulInteger) |
| Idiomas soportados | auto, zh, en, ja, ko, yue |
| Licencia | FunASR Model Open Source License Agreement v1.1 (Silero VAD: MIT) |
| Formato de pesos | ONNX (opset 13) |

## Arquitectura y entrenamiento

El modelo es un encoder de reconocimiento de voz no autorregresivo que produce logits CTC sobre un vocabulario de 25.055 tokens. La entrada es un tensor `x` float32 de forma `[N, T, 560]`, correspondiente a características fbank de 80 dimensiones con apilado LFR de 7 frames y stride 6, junto con `x_length`, `language` y `text_norm`. La salida es `logits` float32 `[N, T, 25055]`, que incluye tokens de control de texto enriquecido para idioma, emoción y evento. El grafo usa opset 13 con cuantización int8 dinámica.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El repositorio incluye el script `export-onnx.py` del upstream para trazabilidad, y los pesos derivan de `FunAudioLLM/SenseVoiceSmall`. El pipeline de chunking recomendado usa Silero VAD v5 con ventanas de 512 muestras (32 ms a 16 kHz), umbral 0,5, silencio mínimo 0,5 s, habla mínima 0,25 s, habla máxima 15 s, fusión de huecos de 1,2 s y padding de 0,25 s / 0,45 s.

## Capacidades

- Reconocimiento automático del habla multilingüe en chino, inglés, japonés, coreano y cantonés, con detección automática de idioma (`language` = auto).
- Normalización de texto inversa (ITN) y puntuación en la salida.
- Etiquetado de emoción y de eventos acústicos mediante tokens de control en el vocabulario.
- Timestamps a nivel de token derivados del alineamiento CTC.
- Entrada de audio 16 kHz mono PCM.
- Troceado de audio largo mediante Silero VAD incluido en el repositorio.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y llamadas: el pipeline VAD + SenseVoice permite trocear audio largo en fragmentos de hasta 15 s y transcribir cada uno con timestamps por token, útil para generar actas con marcas temporales.
- Subtitulado automático multilingüe: la detección automática de idioma y la puntuación integrada permiten generar subtítulos en zh/en/ja/ko/yue sin postprocesado adicional.
- Atención al cliente por voz en CPU: al ocupar 239 MB en int8 y no requerir GPU, puede desplegarse en servidores modestos o en el borde para transcribir llamadas en tiempo casi real.
- Análisis de contenido audiovisual: los tokens de emoción y evento permiten filtrar o etiquetar segmentos con música o fondo sonoro (`<|BGM|>`) y detectar el tono emocional de las intervenciones.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps facilita construir índices de búsqueda sobre grabaciones largas troceadas por VAD.
- Aplicaciones de accesibilidad: dictado y transcripción en dispositivos sin GPU, con soporte para cinco idiomas asiáticos y el inglés.
- Preprocesado para pipelines de LLM: convertir voz en texto normalizado (ITN + puntuación) antes de pasar la transcripción a un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el modelo int8 ocupa 239 MB; el VAD, 644 KB. La huella en memoria es de unos cientos de MB, apta para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se especifican GPU concretas en la información disponible.
- Cabe en cualquier GPU de consumo (incluso integradas) y en dispositivos de borde, dado el tamaño del fichero ONNX.
- Opciones de despliegue: sherpa-onnx (referencia del export), runtime ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoice-Small (este repo) | no disponible (239 MB int8) | utterances cortos, techo 15 s por chunk | auto, zh, en, ja, ko, yue | FunASR Model License v1.1 | ONNX int8 |
| Whisper (small) | ~244 M | ventanas de 30 s | multilingüe amplio | MIT | safetensors, GGUF, ONNX |
| FunASR Paraformer | no disponible | utterances cortos | zh principalmente | FunASR Model License | ONNX |
| Silero STT | no disponible | utterances cortos | limitado | MIT / otras | ONNX |

Los datos de Whisper, Paraformer y Silero STT se incluyen como referencia general de categoría; no provienen de la información proporcionada sobre este repositorio.

## Limitaciones y advertencias

- El modelo puede alucinar en silencio o música (por ejemplo, emitiendo tokens como `"그."` o `"The."`); es necesario filtrar con VAD y/o el token de evento (`<|Speech|>`, `<|BGM|>`, etc.).
- Está diseñado para utterances cortos: los fragmentos de más de 15 s deben trocearse con VAD.
- La licencia FunASR Model Open Source License Agreement v1.1 permite uso comercial bajo sus términos, pero impone condiciones; hay que conservar los ficheros de licencia de SenseVoice y de Silero VAD (MIT) en cualquier redistribución.
- No se dispone de datos sobre sesgos, cobertura de acentos o rendimiento por idioma.
- El repositorio es un espejo de terceros (`ziphell`) con 0 descargas y 0 likes; conviene verificar la integridad con `SHA256SUMS` frente al upstream `csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`.
- No se especifican requisitos de normalización de audio más allá de 16 kHz mono PCM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziphell/sensevoice-small-zh-en-ja-ko-yue-onnx
- Upstream SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Upstream sherpa-onnx export: `csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17`
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
