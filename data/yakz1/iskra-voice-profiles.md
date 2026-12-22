# yakz1/iskra-voice-profiles

## Resumen

Iskra Voice Profiles es un paquete de pesos y artefactos de inferencia para un modelo de síntesis de voz (text-to-speech) obtenido por ajuste fino de NVIDIA MagpieTTS 357M. Lo publica el usuario yakz1 en Hugging Face y se distribuye en dos formatos equivalentes: GGUF para el runtime nativo NVIDIA NeMo-Speech.cpp (macOS Metal y Windows) y archivos .nemo para NVIDIA NeMo Speech en CPU. El ajuste fino corresponde al checkpoint de 450 pasos denominado Iskra Dracula e incorpora tres presets de voz integrados (R02, R04 y R06), con R04 como opción por defecto.

El modelo resuelve la generación de audio hablado en inglés a partir de texto sin necesidad de grabaciones de referencia: los presets están embebidos en los pesos y el endpoint local acepta el nombre del preset. El repositorio incluye además el códec de audio NanoCodec, el tokenizador, lanzadores, sumas de verificación y ficheros de verificación de la inferencia.

La relevancia práctica reside en que empaqueta un TTS de 283,9 millones de parámetros con despliegue local reproducible (endpoints compatibles con la API de audio de OpenAI) y verificación byte a byte frente al camino original de NeMo condicionado por referencia. El repositorio ocupa 2,5 GB y acumula 218 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de NVIDIA MagpieTTS (modelo TTS neuronal con códec de audio NanoCodec) |
| Parametros totales | 283.866.885 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | GGUF (magpie-f16.gguf, nanocodec-f16.gguf) y NeMo (.nemo: magpie.nemo, nanocodec.nemo) |
| Modelo base | nvidia/magpie_tts_multilingual_357m (finetune) |
| Libreria | NeMo |
| Tamano del repositorio | 2,5 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del checkpoint NVIDIA MagpieTTS 357M, identificado en los metadatos como `nvidia/magpie_tts_multilingual_357m` en la revisión `446bff55e1fe3d3aa29c771574e7d2b0fa322990`. La generación de audio emplea el códec NVIDIA NanoCodec fijado en la revisión `fc00890b604aa2de298d2641ffc6c5f6caf8c4d7`, correspondiente a la variante de 22 kHz, 1,89 kbps y 21,5 fps. La arquitectura interna de MagpieTTS no se describe en la información disponible.

El ajuste fino se denomina "Iskra Dracula" y consta de 450 pasos. Como resultado, los tres presets de voz (R02, R04 y R06) quedan integrados en el checkpoint y en la tabla de hablantes, de modo que ambos formatos (GGUF y NeMo) comparten exactamente el mismo checkpoint entrenado y la misma tabla de voces. No se documentan en la información disponible el número de tokens de audio utilizados, la composición del dataset de ajuste ni si hubo etapas de RLHF o DPO.

Un elemento técnico destacable es la verificación de fidelidad: el fichero `nemo/verification.json` registra acuerdo PCM byte a byte con el camino original de NeMo condicionado por referencia usando la misma semilla, y `gguf/metal-verification.json` recoge las renderizaciones nativas con nombre. Los lanzadores comprueban los hashes del modelo, el códec y el tokenizador antes de arrancar el servidor.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida de audio gestionada por NanoCodec a 22 kHz.
- Tres presets de voz integrados: R02, R04 (por defecto) y R06, seleccionables por nombre sin necesidad de grabaciones de referencia.
- Endpoint HTTP local compatible con la API de audio: `GET /v1/models` y `GET /v1/audio/voices` listan los presets, y `POST /v1/audio/speech` acepta los identificadores `magpietts` (GGUF/nativo) y `magpie-450` (NeMo).
- Ejecución en macOS con Metal mediante NVIDIA NeMo-Speech.cpp, y en Windows con backends CPU, CUDA o Vulkan según la build y el driver.
- Ejecución en CPU mediante NVIDIA NeMo Speech con el entorno fijado a la revisión `8e1deee609bf5cbf59f993c51c7d15378ec9d5f9` del repositorio NVIDIA-NeMo/Speech.
- No se documentan capacidades de clonación de voz cero-shot, control de emociones, ni soporte multilingüe más allá del inglés.

## Casos de uso

- Narración de contenidos en local: generar locuciones en inglés para vídeos, pódcast o audiolibros ejecutando el endpoint en un Mac con Metal o en un PC Windows, sin depender de servicios en la nube y con el preset R04 como voz por defecto.
- Integración en aplicaciones con API compatible con OpenAI: el endpoint expone `POST /v1/audio/speech` y `GET /v1/models`, por lo que un cliente existente que apunte a la API de audio de OpenAI puede redirigirse al servidor local cambiando la URL base.
- Asistentes y avisos por voz en escritorio: usar el runtime nativo para leer notificaciones, respuestas de un asistente o resultados de un pipeline en macOS o Windows con latencia local y sin salida de datos a terceros.
- Generación por lotes en servidor CPU: con los archivos .nemo y `serve.py`, producir grandes volúmenes de audio en un entorno Linux/CPU sin GPU, verificando los archivos al arranque.
- Evaluación de voces y selección de preset: comparar R02, R04 y R06 sobre el mismo texto para escoger la voz más adecuada a un producto antes de fijarla en producción.
- Pruebas de reproducibilidad y auditoría: emplear los ficheros de verificación (`nemo/verification.json`, `gguf/metal-verification.json`) y las sumas de comprobación para validar que un despliegue produce el mismo PCM que la referencia con la misma semilla.
- Prototipado de interfaces de voz: alimentar un front-end web o de escritorio con el endpoint local para validar flujos de conversación hablada antes de escalar a un TTS comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la verificación de acuerdo PCM byte a byte con el camino original de NeMo condicionado por referencia a la misma semilla, recogida en `nemo/verification.json`, y las renderizaciones nativas registradas en `gguf/metal-verification.json`. No se proporcionan métricas objetivas como MOS, WER ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 283,9 millones de parámetros en F16, los pesos ocupan del orden de 0,57 GB, a lo que hay que sumar el códec NanoCodec y las activaciones; el repositorio completo ocupa 2,5 GB.
- GPU recomendadas: no se especifican modelos concretos. El camino GGUF se verificó en macOS con Metal; en Windows se admiten backends CPU, CUDA y Vulkan según la build y el driver instalado.
- GPU de consumo: no hay confirmación en la información disponible de que se haya probado en GPUs de consumo concretas (RTX 4090, etc.). El tamaño de pesos sugiere que cabría en GPUs de consumo con suficiente VRAM, pero no está verificado.
- Despliegue: NVIDIA NeMo-Speech.cpp (runtime nativo, macOS Metal y Windows) y NVIDIA NeMo Speech (Python, CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Iskra Voice Profiles (este) | 283.866.885 | No disponible | Inglés | NVIDIA Open Model License | GGUF, .nemo | Finetune de 450 pasos con presets R02/R04/R06 integrados |
| NVIDIA MagpieTTS 357M (base) | ~357M (según nombre del checkpoint) | No disponible | Multilingüe (según nombre del checkpoint) | NVIDIA Open Model License | NeMo | Modelo original; requiere condición por referencia para la voz |
| NVIDIA NanoCodec | No disponible | No disponible | No aplica | NVIDIA Open Model License | NeMo, GGUF | Códec de audio 22 kHz, 1,89 kbps, 21,5 fps; se usa como componente, no como TTS |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste fino frente a otros TTS de tamaño similar.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en este ajuste fino, pese a que el modelo base se denomine "multilingual".
- La licencia es la NVIDIA Open Model License, no una licencia permisiva estándar; es necesario revisar sus términos antes de cualquier uso comercial o redistribución. El repositorio incluye `LICENSE.pdf` y `NOTICE`.
- El GGUF se verificó únicamente en macOS Metal; los comandos para Windows se ofrecen como guía de configuración y no consta verificación equivalente en CUDA o Vulkan.
- El camino NeMo en CPU exige un entorno construido en una revisión concreta de NVIDIA-NeMo/Speech (`8e1deee609bf5cbf59f993c51c7d15378ec9d5f9`), lo que puede complicar la reproducibilidad si esa revisión cambia.
- Solo hay tres presets de voz fijos (R02, R04, R06); no se documenta clonación de voz ni control de estilo o emoción.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni de latencia, por lo que la evaluación en producción debe hacerse por cuenta del integrador.
- El autor del repositorio es un usuario individual (yakz1) con 0 likes y 218 descargas; conviene auditar los ficheros y las sumas de comprobación antes de desplegarlo.
- No se documentan sesgos conocidos del modelo ni riesgos específicos de alucinación en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yakz1/iskra-voice-profiles
- Carpeta GGUF: https://huggingface.co/yakz1/iskra-voice-profiles/tree/main/gguf
- Carpeta NeMo: https://huggingface.co/yakz1/iskra-voice-profiles/tree/main/nemo
- Modelo base NVIDIA MagpieTTS 357M: https://huggingface.co/nvidia/magpie_tts_multilingual_357m/tree/446bff55e1fe3d3aa29c771574e7d2b0fa322990
- Códec NVIDIA NanoCodec: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps/tree/fc00890b604aa2de298d2641ffc6c5f6caf8c4d7
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia incluida en el repositorio: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/LICENSE.pdf
- Aviso de atribución: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/NOTICE
- Verificación NeMo: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/nemo/verification.json
- Verificación Metal: https://huggingface.co/yakz1/iskra-voice-profiles/blob/main/gguf/metal-verification.json
- Runtime NVIDIA NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Guía de instalación de NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp/blob/main/docs/install.md
- Releases de NeMo-Speech.cpp para Windows: https://github.com/NVIDIA/NeMo-Speech.cpp/releases/latest
- Repositorio NVIDIA-NeMo/Speech (revisión fijada): https://github.com/NVIDIA-NeMo/Speech/tree/8e1deee609bf5cbf59f993c51c7d15378ec9d5f9
