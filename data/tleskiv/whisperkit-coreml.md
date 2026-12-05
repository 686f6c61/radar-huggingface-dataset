# tleskiv/whisperkit-coreml

## Resumen

WhisperKit Core ML es un conjunto de conversiones a formato Core ML del modelo de reconocimiento automatico del habla Whisper Large v3 Turbo, empaquetadas para su uso con la libreria WhisperKit de Argmax en iOS 17+ y macOS 14+ sobre Apple Silicon y el Neural Engine (ANE). Lo publica el usuario tleskiv en Hugging Face y deriva de dos modelos base: la version multilingue original de OpenAI (`openai/whisper-large-v3-turbo`, licencia MIT) y un ajuste fino en hebreo de ivrit.ai (`ivrit-ai/whisper-large-v3-turbo`, licencia Apache-2.0).

El valor del repositorio no esta en un modelo nuevo entrenado desde cero, sino en la optimizacion de la conversion: emplea atencion `Cat` SDPA y un `AudioEncoder` cuantizado con paletizacion de 6 bits, lo que reduce el artefacto MIL a unos 0.57 MB y elimina la duplicacion de valores atipicos dispersos. Segun el autor, esto acelera unas 10 veces la primera carga y especializacion del modelo en el ANE del dispositivo.

Se distribuye en dos variantes descargables de aproximadamente 720 MB y 695 MB respectivamente, pensadas para inferencia local en dispositivos Apple. Es relevante para desarrolladores que necesitan transcripcion de voz en el propio dispositivo, sin conexion y con baja latencia, especialmente en el nicho del hebreo, donde las opciones optimizadas para ANE son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) convertido a Core ML |
| Parametros totales | no disponible (deriva de Whisper Large v3 Turbo, tamano no declarado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper de 30 s, no confirmada en la card) |
| Tipos de cuantizacion | Paletizacion de 6 bits (AudioEncoder y TextDecoder), Float16 (TextDecoderContextPrefill y MelSpectrogram) |
| Idiomas soportados | Hebreo (variante `ivrit-ai`); multilingue (variante `openai`) |
| Licencia | Apache-2.0 (variante hebrea) y MIT (variante multilingue) |
| Formato de pesos | Core ML (`.mlmodelc`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large v3 Turbo, un transformer encoder-decoder para reconocimiento automatico del habla. Este repositorio no entrena el modelo: realiza la conversion de los pesos originales (PyTorch) a Core ML mediante el toolkit `whisperkittools` de Argmax, con el objetivo de ejecutar la inferencia en el Neural Engine de Apple. La innovacion tecnica esta en la conversion: atencion `Cat` SDPA en el encoder, paletizacion de 6 bits en `AudioEncoder` y `TextDecoder`, y valores atipicos dispersos en el decoder para preservar precision.

La model card reporta verificaciones de fidelidad de la conversion mediante PSNR entre la salida de PyTorch y la de Core ML: 39.6 dB para el `AudioEncoder`, 40.4 dB para el `TextDecoder`, 87.8 dB / 93.2 dB (K / V) para el `TextDecoderContextPrefill` y 67.3 dB para el `MelSpectrogram`. No se detallan datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF/DPO) porque el modelo base ya viene preentrenado; el ajuste fino en hebreo corresponde a ivrit.ai.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Transcripcion en hebreo con la variante `ivrit-ai_whisper-large-v3-turbo_660MB`.
- Transcripcion multilingue con la variante `openai_whisper-large-v3-v20240930_turbo_695MB`.
- Ejecucion local en dispositivo sobre Apple Silicon y Neural Engine (iOS 17+, macOS 14+).
- Inferencia sin conexion, sin depender de servicios en la nube.
- Carga inicial acelerada gracias a la especializacion en ANE (~10x mas rapida segun el autor).
- No se declaran capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en hebreo en el propio dispositivo: la variante `ivrit-ai` permite convertir audio a texto sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Subtitulado de video multilingue en macOS: la variante `openai` transcribe contenido en multiples idiomas localmente, integrable en flujos de edicion en Apple Silicon.
- Aplicaciones iOS de notas de voz: el tamano de descarga (~695-720 MB) y la ejecucion en ANE permiten transcripcion en tiempo real dentro de una app movil.
- Asistentes de accesibilidad: conversion de voz a texto para personas con dificultades auditivas, ejecutandose sin conexion en iPhone o iPad.
- Procesamiento por lotes de archivos de audio en un Mac: uso de WhisperKit para transcribir grandes volumenes de grabaciones en local, reduciendo costes frente a APIs en la nube.
- Investigacion en PLN para hebreo: base optimizada para experimentos de ASR en un idioma con pocos recursos, con licencia Apache-2.0 permisiva.
- Prototipado rapido en macOS: la conversion Core ML facilita integrar ASR en apps Swift sin gestionar pesos PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye verificaciones de fidelidad de la conversion (PSNR), no metricas de WER ni comparativas de precision.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para el Neural Engine y la memoria unificada de Apple Silicon. La huella de descarga es de ~695-720 MB.
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon (M-series) o dispositivos con ANE, iOS 17+ o macOS 14+.
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con chip M-series); no esta pensado para GPU NVIDIA.
- Opciones de despliegue: WhisperKit (Argmax) en iOS/macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato Core ML.
- Latencia y throughput: no disponibles; el autor indica una especializacion en ANE ~10x mas rapida en la primera carga, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tleskiv/whisperkit-coreml (este) | no disponible (Whisper Large v3 Turbo) | no disponible | Core ML | Apache-2.0 / MIT | Hugging Face, iOS/macOS |
| argmaxinc/whisperkit-coreml | no disponible | no disponible | Core ML | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | PyTorch / safetensors | MIT | Hugging Face |
| ivrit-ai/whisper-large-v3-turbo | no disponible | no disponible | PyTorch | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La deteccion automatica de idioma se degrada en el ajuste fino en hebreo, segun la model card de ivrit-ai; es obligatorio fijar `language: "he"` en `DecodingOptions`.
- Solo funciona en el ecosistema Apple (iOS 17+, macOS 14+); no es portable a otras plataformas sin reconversion.
- El formato Core ML no es compatible con herramientas estandar de inferencia como vLLM o llama.cpp.
- No se publican metricas de precision (WER) que permitan evaluar la calidad real de la transcripcion.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio ruidoso o silencios largos.
- La variante multilingue hereda la licencia MIT de OpenAI; la hebrea, Apache-2.0 de ivrit.ai; conviene revisar las condiciones de cada componente antes de uso comercial.
- El repositorio tiene pocas descargas (152) y un solo like, por lo que su adopcion y mantenimiento comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/tleskiv/whisperkit-coreml
- Modelo base hebreo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Modelo base multilingue: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio WhisperKit: https://github.com/argmaxinc/WhisperKit
- Toolkit de conversion: https://github.com/argmaxinc/whisperkittools
- WhisperKit Core ML de Argmax: https://huggingface.co/argmaxinc/whisperkit-coreml
- ivrit.ai: https://www.ivrit.ai/
