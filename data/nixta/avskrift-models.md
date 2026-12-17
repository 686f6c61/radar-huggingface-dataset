# niXta/avskrift-models

## Resumen

Avskrift CoreML model collection es un repositorio agregado publicado por el usuario niXta que reúne artefactos CoreML compilados para la app iOS Avskrift, orientada al reconocimiento de voz y la diarización de hablantes en sueco (código de idioma `sv`). No es un modelo único entrenado desde cero, sino una colección de pesos adaptados y redistribuidos a partir de modelos upstream de terceros: variantes de KB-Whisper (base, small, medium y large) de KBLab, el modelo de diarización Nemotron-3-Diarization de NVIDIA, un modelo de traducción Opus-MT de Helsinki-NLP, Parakeet TDT 0.6B v3 de FluidInference y dos conversiones del modelo sueco Pianissimo de KlangAI.

El repositorio ocupa 4,5 GB e incluye nueve artefactos con licencias de pesos distintas (Apache-2.0, CC-BY-4.0, OpenMDW-1.1 y licencia propia por modelo), además de manifiestos `files.json` con hashes SHA-256 y ficheros `version.json` para verificación de integridad en el cliente. Su relevancia es acotada: no introduce arquitecturas ni resultados nuevos, sino que empaqueta modelos existentes en formato CoreML con cuantización específica (float16, palettización de 6 y 4 bits) para ejecución en dispositivos Apple con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: encoder-decoder tipo Whisper (KB-Whisper), TDT (Parakeet/Pianissimo), diarización (Nemotron-3) y traducción neuronal (Opus-MT) |
| Parametros totales | No disponible de forma agregada; por artefacto varía entre aproximadamente 150 MB y 894 MB en bytes de runtime |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CoreML float16; palettización de 6 bits (KB-Whisper medium) y 4 bits (KB-Whisper large); embeddings en float16 |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | `per-model-licenses` (Apache-2.0, CC-BY-4.0, OpenMDW-1.1 y otras según artefacto) |
| Formato de pesos | CoreML (`.mlmodelc`/`.mlpackage`), con manifiestos `files.json` y `version.json` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: todos los artefactos son conversiones o adaptaciones de modelos upstream. Las variantes KB-Whisper (base, small, medium y large) son fine-tunes en sueco del Whisper de OpenAI, convertidas a CoreML con `whisperkittools`; las versiones medium y large aplican palettización de 6 y 4 bits respectivamente para reducir el tamaño, manteniendo los embeddings en float16. Pianissimo es un fine-tune sueco de NVIDIA Parakeet v3 convertido al contrato de componentes de FluidAudio, con una variante `split4` que divide el encoder en cuatro partes para dispositivos con 3 GB de memoria que no pueden mapear el fichero completo.

Parakeet TDT 0.6B v3 se incluye como componentes compilados de FluidInference sin reconversión adicional. Nemotron-3-Diarization corresponde a los ficheros monolíticos `fast` y `offline` de FluidInference, con marcador de pesos GA 2026-09-23; la model card advierte de una limitación del compilador ANE en modo offline. Opus-MT (`opus-mt-sv-coreml`) deriva de un modelo de traducción multilingüe de Helsinki-NLP. No se especifican tokens de entrenamiento, composición de datasets ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en sueco mediante las variantes KB-Whisper y Parakeet/Pianissimo.
- Diarización de hablantes (identificación de quién habla en cada segmento) con Nemotron-3-Diarization.
- Traducción automática desde sueco mediante el artefacto Opus-MT.
- Ejecución local en dispositivos iOS mediante el runtime CoreML.
- Verificación de integridad de descargas mediante hashes SHA-256 en `files.json` y fijado de revisiones de Hugging Face.
- Variantes optimizadas por memoria: palettización de 6/4 bits y encoder dividido en cuatro partes para dispositivos de 3 GB.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de reuniones en sueco en iOS: las variantes KB-Whisper permiten transcribir audio localmente sin enviar datos a la nube, con la variante large en 4 bits para mayor precisión y medium en 6 bits para un equilibrio memoria/calidad.
- Identificación de participantes en grabaciones: Nemotron-3-Diarization segmenta el audio por hablante, útil para actas o resúmenes atribuidos a cada interlocutor.
- Subtitulado y traducción de contenido sueco: combinando KB-Whisper o Parakeet para ASR con Opus-MT para traducir la transcripción a otros idiomas.
- Aplicaciones de accesibilidad en dispositivos con poca memoria: la variante `pianissimo-sv-coreml-split4` está pensada para dispositivos con 3 GB de RAM que no pueden cargar el encoder completo.
- Procesamiento offline en entornos sin conectividad: el empaquetado CoreML permite inferencia local en el dispositivo, con verificación de integridad previa a la activación.
- Integración en pipelines de la app Avskrift: los manifiestos `files.json` y `version.json` permiten fijar versiones concretas y verificar hashes antes de activar cada modelo, facilitando despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de las model cards originales son resultados upstream y no mediciones nuevas de esta release.

## Requisitos de hardware

- VRAM/RAM estimada: entre aproximadamente 150 MB y 900 MB por artefacto según la variante; el repositorio completo ocupa 4,5 GB.
- GPU recomendadas: no disponible; los artefactos están orientados a Apple Neural Engine (ANE) y CPU de dispositivos iOS.
- Compatibilidad con GPU de consumo: no aplica directamente; el formato CoreML está pensado para hardware Apple (iPhone/iPad/Mac con Neural Engine).
- Opciones de despliegue: runtime CoreML en iOS; la variante `split4` está pensada para dispositivos con 3 GB de memoria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Avskrift CoreML model collection | Colección ASR/diarización/traducción | Sueco | per-model-licenses | CoreML | Agrega modelos upstream convertidos |
| KBLab/kb-whisper-large | ASR | Sueco | Apache-2.0 | PyTorch/safetensors | Modelo upstream original |
| nvidia/Nemotron-3-Diarization | Diarización | No disponible | OpenMDW-1.1 | No disponible | Modelo upstream original |
| FluidInference/parakeet-tdt-0.6b-v3-coreml | ASR | No disponible | CC-BY-4.0 | CoreML | Componentes CoreML upstream |

## Limitaciones y advertencias

- No es un modelo único: es una colección de artefactos con licencias distintas; el uso comercial debe revisarse artefacto por artefacto.
- La licencia `per-model-licenses` exige consultar la tabla de licencias del README y los ficheros `licenses/` incluidos en cada artefacto.
- El idioma soportado es únicamente sueco (`sv`).
- La model card advierte de una limitación conocida del compilador ANE en modo offline para Nemotron-3-Diarization, que debe probarse con la configuración real de runtime de la app.
- Los resultados de benchmarks de las model cards originales no son mediciones de esta release.
- El repositorio no contiene audio original, transcripciones de usuario, credenciales ni información de cuentas de la app.
- No se documentan sesgos, tasas de alucinación ni latencias medidas.
- La colección no implica respaldo de los autores upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/niXta/avskrift-models
- Licencias por modelo: https://huggingface.co/niXta/avskrift-models/blob/main/README.md#model-licenses
- KBLab/kb-whisper-base: https://huggingface.co/KBLab/kb-whisper-base
- KBLab/kb-whisper-large: https://huggingface.co/KBLab/kb-whisper-large
- KBLab/kb-whisper-medium: https://huggingface.co/KBLab/kb-whisper-medium
- KBLab/kb-whisper-small: https://huggingface.co/KBLab/kb-whisper-small
- nvidia/Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-gmq: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-deu_eng_fra_por_spa-gmq
- FluidInference/parakeet-tdt-0.6b-v3-coreml: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- KlangAI/pianissimo-sv: https://huggingface.co/KlangAI/pianissimo-sv
