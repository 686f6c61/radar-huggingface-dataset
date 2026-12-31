# yakz1/iskra-voice-profiles

## Resumen

Iskra Voice Profiles es un modelo de síntesis de voz (text-to-speech) derivado de NVIDIA MagpieTTS 357M, publicado por el usuario yakz1 en Hugging Face. El modelo parte de la arquitectura Magpie en la librería NeMo de NVIDIA y se ha afinado durante 450 pasos adicionales a partir del checkpoint original de tres lectores, incorporando grabaciones reales de Dracula y voz sintética generada con Eleven v4 Turbo para dos de las voces nuevas.

La versión actual, denominada Iskra Magpie 450, amplía el conjunto original a cinco perfiles de voz predefinidos (Rowan, Ellis, Morgan, Nastenka y Narrator_Intro), con Ellis como voz por defecto. Los presets están integrados en el modelo, de modo que el endpoint local no necesita grabaciones de referencia para generar audio. Esta característica simplifica la integración en aplicaciones y pipelines que requieren una identidad de voz estable sin gestionar clonación en tiempo de inferencia.

Es relevante porque se publica en dos formatos —GGUF con runtime nativo NVIDIA NeMo-Speech.cpp (MacOS Metal, Windows) y archivos NeMo ejecutables en CPU— con endpoints compatibles con la API de OpenAI (`/v1/models`, `/v1/audio/speech`), lo que facilita su despliegue en entornos locales o de edge sin depender de infraestructura GPU. El modelo se ha verificado con coincidencia byte a byte de PCM frente a la ruta original de NeMo con condiciones de referencia al mismo seed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MagpieTTS 357M (síntesis de voz neuronal, NeMo) con códec neural NanoCodec |
| Parámetros totales | 284.200.199 (checkpoint de pesos completos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no basado en ventana de contexto) |
| Tipos de cuantización | F16 en los archivos GGUF publicados (Magpie F16 y NanoCodec F16) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | GGUF (magpie-f16.gguf, nanocodec-f16.gguf) y archivos NeMo (.nemo) más tokenizer y manifiesto |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MagpieTTS 357M de NVIDIA, un sistema de síntesis de voz neuronal basado en el stack NeMo Speech que combina un modelo de generación de tokens acústicos con el códec neural NanoCodec de NVIDIA (22 kHz, 1,89 kbps, 21,5 fps). El modelo emplea un tokenizer propio y una tabla de altavoces integrada ("baked speaker table") que contiene los cinco presets; no se realiza condicionamiento por referencia en tiempo de inferencia.

El entrenamiento partió del checkpoint original de tres lectores (paso 450) y continuó durante 450 pasos adicionales. Para las voces nuevas Nastenka y Narrator_Intro se emplearon grabaciones reales de Dracula y voz sintética generada con Eleven v4 Turbo. No se detalla en la información disponible el volumen total de tokens, la composición del dataset ni la existencia de fases de RLHF o DPO. La verificación publicada incluye coincidencia byte a byte de PCM frente a la ruta NeMo condicionada por referencia al mismo seed, así como comprobaciones de los endpoints para renders cortos; la calidad en formato largo sigue en evaluación.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con cinco perfiles de voz predefinidos: Rowan, Ellis (por defecto), Morgan, Nastenka y Narrator_Intro.
- Generación de audio a 22 kHz mediante el códec NanoCodec de NVIDIA.
- Endpoints HTTP compatibles con la API de OpenAI: `GET /v1/models`, `GET /v1/audio/voices`, `POST /v1/audio/speech`.
- Presets embebidos en el modelo: no requiere grabaciones de referencia en inferencia.
- Ejecución local en macOS con Metal y en Windows (CPU, CUDA o Vulkan según build), además de CPU con NeMo Speech en Python.
- Compatibilidad con clientes de la revisión anterior de tres voces (IDs R02, R04 y R06 redirigidos a Rowan, Ellis y Morgan).
- No dispone de tool calling, agentes, visión ni capacidades multimodales más allá de la conversión de texto a audio.

## Casos de uso

- Atención al cliente automatizada: el endpoint OpenAI-compatible permite sustituir un TTS en la nube por una instancia local, manteniendo una identidad de voz consistente (Ellis por defecto) sin grabaciones de referencia.
- Audiolibros y locuciones de narración: los perfiles Narrator_Intro y Nastenka están orientados a narración en inglés y son apropiados para contenido editorial con voces diferenciadas.
- Doblaje y generación de contenido en pipelines de CI/CD: los archivos GGUF y NeMo pueden integrarse en scripts de build para renderizar locuciones de marketing o intros de vídeo en entornos sin GPU.
- Prototipado de asistentes de voz en macOS o Windows: el runtime nativo NVIDIA NeMo-Speech.cpp (Metal o Windows) permite levantar el endpoint en estaciones de trabajo sin servidores dedicados.
- Aplicaciones de accesibilidad: conversión de texto a voz en local para lectores de pantalla o avisos hablados, con presets que cubren voces masculinas y femeninas.
- Servicios en edge o sistemas embebidos sin internet: al ejecutarse en CPU (NeMo) o en Metal/Vulkan, permite escenarios donde el audio no puede salir del dispositivo por motivos de privacidad.
- Integración en aplicaciones compatibles con la API de OpenAI: los clientes existentes que consumen `/v1/audio/speech` pueden apuntar al endpoint local cambiando únicamente la base URL y el ID de modelo (`magpietts` en el runtime nativo, `magpie-450` en NeMo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La verificación documentada se limita a coincidencia byte a byte de PCM entre la ruta GGUF/Metal y la ruta NeMo con referencia al mismo seed, y a comprobaciones de render corto en ambos endpoints; no hay métricas objetivas de calidad (MOS, WER) ni latencia/throughput públicamente documentadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. El tamaño del repositorio (4,6 GB) cubre los dos formatos y activos auxiliares; el checkpoint de pesos tiene unos 284,2 M de parámetros, por lo que en F16 el modelo principal ronda el medio gigabyte, más el códec NanoCodec.
- GPU recomendadas: no disponible; la verificación oficial se realizó en macOS con Metal. El runtime Windows soporta builds CUDA, Vulkan y CPU.
- Cabe en GPU consumer: plausible por el tamaño reducido del modelo, aunque no se publica una lista de GPUs verificadas.
- Opciones de despliegue: NVIDIA NeMo-Speech.cpp (macOS Metal, Windows CPU/CUDA/Vulkan) y NeMo Speech en Python sobre CPU (revisión fijada `8e1deee609bf5cbf59f993c51c7d15378ec9d5f9`). Endpoints locales con API OpenAI-compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yakz1/iskra-voice-profiles | 284,2 M | no aplica | NVIDIA Open Model License | GGUF y NeMo | 5 presets de voz, inglear, runtime local Metal/Windows/CPU |
| nvidia/magpie_tts_multilingual_357m | ~357 M (nominal) | no aplica | NVIDIA Open Model License | NeMo | Modelo base oficial de NVIDIA, multilingüe |
| nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps | no disponible | no aplica | NVIDIA Open Model License | NeMo | Códec neural empleado como componente |

No se dispone de datos de rendimiento objetivos para realizar comparaciones cuantitativas con alternativas de la misma categoría (tamaño o tarea).

## Limitaciones y advertencias

- Solo soporta inglés ("en" en los metadatos del Hub), a pesar de estar derivado de un modelo base multilingüe.
- Los datos de entrenamiento para dos voces (Nastenka, Narrator_Intro) proceden de grabaciones reales de Dracula y voz sintética de Eleven v4 Turbo; la calidad en formatos largos está aún en evaluación y solo se han verificado renders cortos.
- Las licencias implicadas son NVIDIA Open Model License: es necesario revisar los términos para uso comercial y redistribución; el repositorio incluye LICENSE.pdf y NOTICE con la atribución a NVIDIA.
- Los pesos GGUF publicados solo se han verificado en macOS con Metal; las rutas CUDA y Vulkan en Windows son builds soportadas pero no confirmadas con la misma verificación.
- Existe riesgo de artefactos propios de TTS neural (prosodia, pronunciación) en entradas fuera de dominio; no se documentan métricas de calidad (MOS/WER) que lo cuantifiquen.
- Los IDs de voz R02, R04 y R06 de la revisión anterior quedan redirigidos a Rowan, Ellis y Morgan: clientes antiguos deben actualizar la referencia si pretenden mantener la voz original.
- Dependencia de revisiones fijadas de los artefactos de NVIDIA (MagpieTTS 357M, NanoCodec y NeMo Speech): cambios en esas fuentes pueden romper la replicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yakz1/iskra-voice-profiles
- Modelo base MagpieTTS 357M: https://huggingface.co/nvidia/magpie_tts_multilingual_357m/tree/446bff55e1fe3d3aa29c771574e7d2b0fa322990
- Códec NanoCodec: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps/tree/fc00890b604aa2de298d2641ffc6c5f6caf8c4d7
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia incluida en el repo: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/LICENSE.pdf
- Aviso de atribución: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/NOTICE
- Runtime NVIDIA NeMo-Speech.cpp (documentación de instalación): https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/install.md
- Releases NeMo-Speech.cpp (Windows): https://github.com/NVIDIA/NeMo-Speech.cpp/releases/latest
- NeMo Speech (revisión fijada): https://github.com/NVIDIA-NeMo/Speech/tree/8e1deee609bf5cbf59f993c51c7d15378ec9d5f9
- Verificación NeMo: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/nemo/verification.json
- Verificación Metal: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/gguf/metal-verification.json
- Árbol de la revisión anterior de tres voces: https://huggingface.co/yakz1/iskra-voice-profiles/tree/44f86dc7b84bc3bdb3c6a1a840b62c4fd0357c0e
- Carpeta GGUF: https://huggingface.co/yakz1/iskra-voice-profiles/tree/main/gguf
- Carpeta NeMo: https://huggingface.co/yakz1/iskra-voice-profiles/tree/main/nemo
