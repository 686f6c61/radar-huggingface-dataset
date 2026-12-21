# windmaple/Qwen3-ASR-1.7B-LiteRT-ANE

## Resumen

Qwen3-ASR-1.7B-LiteRT-ANE es una distribucion precompilada del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Qwen, empaquetada por el usuario windmaple para su ejecucion en el Apple Neural Engine (ANE) mediante LiteRT y LiteRT-LM. El artefacto principal es un bundle autocontenido `.litertlm` de 2,2 GiB que incluye un codificador de audio compilado para ANE con ventana de 5 segundos, un decodificador de 28 capas Qwen3-1.7B tambien compilado para ANE y un embedder INT8 que se ejecuta en CPU.

La relevancia de esta ficha es practica: permite ejecutar un modelo ASR de 1.700 millones de parametros completamente en local sobre silicio de Apple (macOS 27+ o iOS 27+), sin depender de la nube y con aceleracion NPU. Soporta 29 idiomas, entre ellos espanol, ingles, chino, arabe, frances, aleman, japones, coreano y hindi. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas) + codificador de audio (log-mel a embeddings), compilado para Apple Neural Engine via Core AI |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B); el bundle incluye codificador de audio, LM y embedder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de cache en prefill/decode; ventana de audio de 5 segundos por chunk |
| Tipos de cuantizacion | Pesos INT8 comprimidos con computo FP16 en ANE; embedder INT8 en CPU |
| Idiomas soportados | 29: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM Omni), `.tflite` (modelos ANE independientes), `.aimodel` embebido |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla que combina un codificador de audio con un transformer de lenguaje Qwen3 de 28 capas y 1.700 millones de parametros. En esta distribucion, el codificador de audio procesa espectrogramas log-mel de `[1, 128, 500]` (ventana de 5 segundos) y produce embeddings de prompt de `[1, 73, 2048]`; el LM opera con `prefill_128` y `decode` sobre una cache de 512 tokens. El codificador tiene 1.778 de 1.779 operaciones descargadas al ANE, y el LM tiene 2.421 de 2.477 en prefill y 2.110 de 2.167 en decode, quedando solo castings FP16 a FP32 en el host.

La compilacion AOT (ahead-of-time) se realiza con `litert-torch`, LiteRT y LiteRT-LM de Google AI Edge, generando artefactos Core AI portables para Apple Silicon. El embedder se mantiene en CPU INT8 porque `EmbeddingLookupText` de LiteRT-LM ejecuta `TF_LITE_EMBEDDER` en CPU en macOS/iOS. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si hubo RLHF/DPO en la model card proporcionada.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 29 idiomas, incluido espanol.
- Transcripcion on-device con aceleracion en Apple Neural Engine (NPU).
- Procesamiento de audio en ventanas de 5 segundos con cache de 512 tokens.
- Ejecucion local sin conexion en macOS 27+ e iOS 27+.
- Integracion con LiteRT-LM Omni runner y con el SDK de LiteRT para Apple Core AI.
- Soporte de cuantizacion INT8 con computo FP16 en ANE.
- No se mencionan capacidades de tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en local en Mac: el bundle `.litertlm` procesa audio en ventanas de 5 segundos sobre ANE, permitiendo transcribir reuniones sin enviar datos a la nube y con latencia baja en Apple Silicon.
- Subtitulado de video en tiempo casi real en macOS: usando el codificador de audio ANE y el LM de 28 capas, se pueden generar subtitulos en espanol o ingles para contenido grabado.
- Aplicaciones iOS de notas de voz: el modelo cabe en un dispositivo iPhone/iPad con iOS 27+ y ejecuta la transcripcion en el NPU, util para apps de dictado o accesibilidad.
- Atencion al cliente con transcripcion de llamadas: en un Mac mini o Mac Studio como servidor local, se pueden transcribir llamadas en varios idiomas (es, en, fr, de, etc.) sin coste de API.
- Investigacion en ASR multilingue: los artefactos `.tflite` independientes permiten experimentar con el codificador de audio y el LM por separado en pipelines de LiteRT SDK.
- Procesamiento de audio confidencial en entornos regulados: al ejecutarse completamente on-device, es adecuado para sectores sanitarios o legales donde el audio no puede salir del dispositivo.
- Integracion en pipelines de accesibilidad: transcripcion de voz a texto en apps de macOS/iOS para usuarios con discapacidad auditiva, aprovechando el soporte de 29 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecucion en dispositivo: Apple Silicon Mac con macOS 27.0+ o iPhone/iPad con iOS 27.0+.
- Compilacion AOT: macOS arm64 o Linux x86_64 con Python 3.14 y paquetes `ai-edge-litert-nightly` y `ai-edge-litert-sdk-apple-coreai-nightly`.
- Tamano del bundle principal: 2,2 GiB (`.litertlm`); artefactos independientes: 305 MiB (audio encoder), 1,7 GiB (prefill/decode), 298 MiB (embedder). Tamano total del repo: 4,7 GB.
- Aceleracion: Apple Neural Engine (NPU) via Core AI; el embedder se ejecuta en CPU INT8.
- No cabe en GPU consumer NVIDIA; esta orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: LiteRT-LM Omni runner (`omni_runner --backend=npu`), SDK de LiteRT para Apple Core AI en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-1.7B-LiteRT-ANE | 1.700 M | 512 tokens de cache, ventana audio 5 s | Apache-2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3-ASR-1.7B (base) | 1.700 M | no disponible | Apache-2.0 | Hugging Face, multiplataforma |
| Whisper large-v3 (referencia) | 1.550 M | 30 s de audio | MIT | Hugging Face, multiplataforma |

La comparativa con Whisper large-v3 se incluye como referencia de categoria ASR de tamano similar, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de plataforma: solo funciona en Apple Silicon con macOS 27+ o iOS 27+; no es desplegable en Linux, Windows ni GPU NVIDIA.
- Ventana de audio limitada a 5 segundos por chunk en el bundle `.litertlm`; audios mas largos requieren segmentacion.
- Cache de contexto de 512 tokens, lo que limita el contexto de decodificacion.
- El embedder se ejecuta en CPU INT8, lo que puede introducir un cuello de botella frente al resto del pipeline en ANE.
- No se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible; el rendimiento real en espanol no esta verificado.
- Riesgo de alucinacion inherente a modelos ASR en audio con ruido, acentos marcados o idiomas poco representados.
- Dependencia de paquetes nightly (`ai-edge-litert-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`) y Python 3.14, lo que implica posible inestabilidad de API.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar las condiciones de atribucion del modelo base Qwen3-ASR-1.7B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/windmaple/Qwen3-ASR-1.7B-LiteRT-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- LiteRT: https://github.com/google-ai-edge/LiteRT
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- litert-torch: https://github.com/google-ai-edge/litert-torch
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
