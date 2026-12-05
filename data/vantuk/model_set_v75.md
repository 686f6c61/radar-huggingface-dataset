# Vantuk/model_set_v75

## Resumen

Vantuk/model_set_v75 es un conjunto de modelos empaquetado para traduccion de voz a voz (speech-to-speech) en dispositivo, disenado especificamente para el SoC Qualcomm Snapdragon 8 Elite (SM8650) con aceleracion NPU mediante QNN HTP v75. No se trata de un unico modelo de lenguaje, sino de un pipeline completo de 388 ficheros (1,877 GB) que encadena deteccion de idioma hablado, reconocimiento automatico del habla, comprobacion de disponibilidad de fuente, traduccion automatica y sintesis de voz. Lo publica el usuario Vantuk bajo licencia Apache 2.0.

El componente central de traduccion es un modelo de lenguaje de 1.601.173.504 parametros (segun los safetensors del repo) cuantizado a Q4_0 y empaquetado en GGUF con un contexto de 32k, identificado en la model card como "Tier 2A Hy-MT2-1.8B-Q4_0-enviko32k". El resto de etapas se apoyan en modelos especializados: ECAPA para LID en NPU, Gipformer INT8 para ASR de vietnamita, SenseVoice INT8 para ASR de ingles y coreano, y voces Piper para TTS en coreano, vietnamita e ingles.

Su relevancia actual radica en que demuestra un pipeline multilingue completo (vietnamita, ingles y coreano) ejecutable en un telefono movil de gama alta sin conexion a la nube, combinando ejecucion en NPU (QNN HTP v75) para las etapas neuronales ligeras y en CPU con `llama.cpp` y extensiones Arm KleidiAI (`+dotprod+i8mm`) para la traduccion. Es un caso practico de despliegue edge con `sherpa-onnx`, `llama.cpp` y `piper-tts`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: ECAPA (LID), Gipformer (ASR), SenseVoice (ASR), transformer de traduccion en GGUF, Piper (TTS) |
| Parametros totales | 1.601.173.504 (modelo de traduccion, segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (sufijo `32k` del checkpoint de traduccion) |
| Tipos de cuantizacion | Q4_0 (traduccion); INT8 (ASR Gipformer y SenseVoice); cuantizacion QNN para NPU (LID, source-readiness, decodificador TTS) |
| Idiomas soportados | vietnamita, ingles, coreano (ASR y TTS); traduccion entre ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (traduccion), ONNX (ASR, LID, TTS), datos eSpeak-NG |

## Arquitectura y entrenamiento

El repositorio no es un modelo unico sino un conjunto orquestado. La etapa de traduccion emplea un transformer decoder-only de aproximadamente 1,8B parametros (1.601.173.504 reales en safetensors) cuantizado a Q4_0 en GGUF, con contexto de 32k y orientado a traduccion multilingue entre vietnamita, ingles y coreano. Se ejecuta en CPU mediante `llama.cpp` compilado con Arm KleidiAI para kernels `+dotprod+i8mm`, lo que acelera la inferencia INT8 en CPUs ARM modernas.

Las etapas de percepcion y sintesis usan arquitecturas especializadas: ECAPA-TDNN para deteccion de idioma hablado, Gipformer (INT8) para ASR de vietnamita, SenseVoice (INT8) para ASR de ingles y coreano, y voces Piper con decodificadores cuantizados para QNN HTP v75. La model card no aporta informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa; el enfasis esta en la particion heterogenea NPU/CPU y en el uso de `sherpa-onnx` como runtime de ASR.

## Capacidades

- Traduccion de voz a voz entre vietnamita, ingles y coreano en un pipeline unico.
- Deteccion automatica de idioma hablado (spoken LID) en NPU.
- Reconocimiento automatico del habla con modelos INT8 optimizados para CPU.
- Comprobacion de disponibilidad de fuente (source readiness) para decidir si el audio es traducible.
- Sintesis de voz con voces Piper especificas por idioma (coreano KSS, vietnamita VAIS-1000, ingles Lessac).
- Conversion grafema-fonema para ingles y vietnamita mediante datos eSpeak-NG.
- Ejecucion completamente en dispositivo, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.

## Casos de uso

- Traduccion simultanea en conversaciones presenciales: el pipeline captura audio, detecta idioma, transcribe, traduce y sintetiza la respuesta en el idioma del interlocutor, todo en el telefono.
- Asistentes de viaje sin conectividad: al ejecutarse en dispositivo, funciona en zonas sin red, util para interpretacion vietnamita-ingles-coreano en aeropuertos o estaciones.
- Atencion al cliente en mostrador multilingue: un dispositivo con SM8650 puede mediar entre cliente y agente sin enviar audio a terceros, reduciendo exposicion de datos.
- Subtitulado y doblaje en tiempo real de reuniones: la etapa de ASR y traduccion puede alimentar transcripciones traducidas y audio sintetizado para participantes remotos.
- Aplicaciones de accesibilidad: conversion de voz a voz en otro idioma para usuarios con discapacidad auditiva o del habla, con latencia baja al evitar la nube.
- Prototipado de pipelines edge para investigacion: el conjunto sirve como referencia reproducible de particion NPU/CPU con QNN, `sherpa-onnx` y `llama.cpp` para evaluar latencias y consumo en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Snapdragon 8 Elite (SM8650) con NPU QNN HTP v75.
- VRAM/RAM estimada: el repo ocupa 1,877 GB en disco; en ejecucion el modelo de traduccion Q4_0 de ~1,8B requiere aproximadamente 1-1,5 GB de RAM, mas las etapas ASR/TTS y buffers.
- GPU recomendadas: no aplica; el diseno es para NPU Qualcomm y CPU ARM. En escritorio podria ejecutarse la etapa de traduccion en CPU o GPU via `llama.cpp`, pero las etapas QNN no son portables.
- Cabe en consumer GPU: la etapa de traduccion si (una RTX 4090 o incluso GPUs con 4-8 GB); el pipeline completo esta pensado para movil.
- Opciones de despliegue: `llama.cpp` (traduccion), `sherpa-onnx` (ASR), runtime QNN (NPU), `piper-tts` (sintesis).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vantuk/model_set_v75 | ~1,8B (traduccion) + ASR/TTS | 32k | Pipeline speech-to-speech on-device | Apache 2.0 | Hugging Face |
| SeamlessM4T (Meta) | ~2,3B | no disponible | Speech-to-speech multilingue | CC-BY-NC (variantes) | Hugging Face |
| Whisper + NLLB (pipeline) | variable | variable | ASR + traduccion texto | MIT / CC-BY-NC | Hugging Face |

La comparativa es orientativa: el conjunto de Vantuk esta optimizado para un SoC concreto y no publica metricas, mientras que las alternativas son modelos genericos con evaluaciones publicas. No hay datos de rendimiento comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre tres idiomas (vietnamita, ingles, coreano); no es un modelo multilingue general.
- Dependencia fuerte del hardware Qualcomm SM8650 y QNN HTP v75; las etapas NPU no funcionan en otras plataformas.
- No se documentan sesgos, datos de entrenamiento ni evaluacion de calidad de traduccion.
- Riesgo de alucinacion y errores de traduccion inherente a un modelo de ~1,8B cuantizado a Q4_0.
- La cuantizacion INT8/Q4_0 puede degradar precision en ASR y traduccion frente a versiones de mayor precision.
- Sin benchmarks publicados, no es posible validar calidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes subyacentes (Piper, SenseVoice, Gipformer, ECAPA) antes de redistribuir.
- El repo incluye 388 ficheros; la gestion de versiones y la integridad de los artefactos QNN requieren verificacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/Vantuk/model_set_v75
- `llama.cpp`: https://github.com/ggerganov/llama.cpp
- `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx
- `piper-tts`: https://github.com/rhasspy/piper
- eSpeak-NG: https://github.com/espeak-ng/espeak-ng
- Qualcomm QNN: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
- Arm KleidiAI: https://github.com/ARM-software/kleidiai
