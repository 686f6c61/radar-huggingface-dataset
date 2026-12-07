# parthsinghfluidtouch/live-transcription-model

## Resumen

Live transcription model es una conversión a Core ML del modelo Nemotron 3.5 ASR Streaming 0.6B de NVIDIA, publicada por el usuario parthsinghfluidtouch. Se trata de un sistema de reconocimiento automático del habla (ASR) en streaming, diseñado para transcripción en vivo directamente en el dispositivo (on-device) sobre iOS/iPadOS, aprovechando la Neural Engine (ANE) de los chips Apple Silicon. El modelo emplea una arquitectura Conformer para el codificador y un decodificador RNN-T, con aproximadamente 600 millones de parámetros.

La relevancia de esta ficha radica en que empaqueta el modelo base de NVIDIA en formato Core ML (`.mlmodelc`), con cuantización mixta orientada a la ANE, y ofrece ocho variantes organizadas por dos vocabularios (latín y multilingüe completo) y cuatro niveles de latencia (560 ms, 1120 ms, 2240 ms y 4480 ms). Soporta ocho idiomas declarados (inglés, español, francés, italiano, portugués, alemán, chino y japonés), con más de 100 idiomas adicionales accesibles mediante `prompt_id` según la model card upstream.

El repositorio es una copia sin modificar de la carpeta `multilingual/1120ms/` del modelo de FluidInference, con licencia OpenMDW-1.1. Su interés práctico es permitir transcripción en tiempo real y privada en dispositivos Apple, sin depender de servicios en la nube, con un equilibrio controlado entre latencia y throughput.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + RNN-T (decodificador) |
| Parámetros totales | 0,6 B (600 millones, según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa chunks de audio de 560/1120/2240/4480 ms) |
| Tipos de cuantización | Encoder con precisión mixta LAYERPOS [42,13]: primeras y últimas 3 capas Conformer en INT8, 18 capas centrales en 6 bits palettizado (~55 % de reducción frente a FP16); formato Core ML |
| Idiomas soportados | en, es, fr, it, pt, de, zh, ja (y más de 100 adicionales vía `prompt_id` según la model card upstream) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Core ML (`.mlmodelc`) |
| Tamaño del repositorio | 0,7 GB |
| Librería | fluidaudio |
| Modelo base | nvidia/nemotron-3.5-asr-streaming-0.6b |
| Vocabularios | `latin/` (2828 tokens, en/es/fr/it/pt/de) y `multilingual/` (13087 tokens, todos los idiomas) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura híbrida Conformer + RNN-T, habitual en ASR en streaming: el codificador Conformer combina autoatención y convoluciones para capturar dependencias locales y globales del audio, mientras que el decodificador RNN-T permite alineación y decodificación incremental sin necesidad de segmentar el audio completo. La versión publicada aquí es una conversión a Core ML optimizada para la Neural Engine de Apple Silicon, con cuantización mixta del codificador (INT8 en las capas extremas y 6 bits palettizado en las 18 capas centrales), lo que reduce el tamaño del codificador aproximadamente un 55 % frente a FP16.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card upstream indica que esta conversión se construyó sobre la actualización del checkpoint base del 29 de mayo de 2026. La innovación técnica destacable es la optimización específica para la ANE: los bundles están ajustados a un *tiling* de atención concreto, de modo que el nivel de 2240 ms es el recomendado por su equilibrio entre latencia, throughput y calidad, mientras que el de 560 ms queda fuera de ese *tiling* y presenta menor rendimiento y calidad.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia configurable (560 ms, 1120 ms, 2240 ms o 4480 ms por chunk).
- Transcripción multilingüe en ocho idiomas declarados: inglés, español, francés, italiano, portugués, alemán, chino y japonés.
- Detección automática de idioma en la variante `multilingual/1120ms/` incluida en este repositorio.
- Selección explícita de idioma en inferencia mediante el parámetro de lenguaje (por ejemplo, `--language de-DE`).
- Salida con puntuación y formato de texto natural para lenguas de escritura latina; para chino y japonés se evalúa con CER al no existir límites de palabra.
- Ejecución on-device en iOS/iPadOS mediante la Neural Engine, sin necesidad de conexión a la nube.
- Integración con la librería FluidAudio, que enruta automáticamente el idioma a la carpeta correspondiente.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en vivo en iOS/iPadOS: la variante de 2240 ms ofrece un equilibrio adecuado entre latencia (2,5 s) y throughput (≈ 130-150 RTFx en lenguas latinas), suficiente para subtitulado casi en tiempo real sin salir del dispositivo.
- Subtitulado en directo de eventos y clases: el nivel de 1120 ms permite una latencia de 1,25 s con calidad cercana a la máxima en lenguas latinas (≈ 103-109 RTFx), adecuado para proyección de subtítulos.
- Notas de voz y dictado offline: al ejecutarse en la ANE, el modelo permite transcribir grabaciones sin conexión y con privacidad de datos, útil en entornos sanitarios o corporativos con requisitos de confidencialidad.
- Aplicaciones de accesibilidad: transcripción continua para personas con discapacidad auditiva, con la variante de 560 ms cuando se exige latencia subsegundo, asumiendo la penalización de calidad y throughput.
- Análisis de llamadas y atención al cliente: procesamiento por lotes de audio grabado con la variante de 4480 ms para transcripciones de formato largo, con WER similar al de 2240 ms en lenguas latinas.
- Transcripción multilingüe de contenido audiovisual: la variante `multilingual/` cubre chino y japonés además de las lenguas latinas, con CER de 18,57 % en chino y 13,79 % en japonés en el nivel de 2240 ms.
- Integración en apps nativas Apple: mediante FluidAudio y `ModelRegistry.repoOverrides`, una app iOS puede apuntar a este repositorio y descargar el bundle adecuado según el idioma detectado.

## Benchmarks y rendimiento

Resultados sobre FLEURS test (splits completos) según la model card upstream. RTFx = segundos de audio procesados por segundo de reloj (mayor es mejor). WER para lenguas latinas; CER para chino y japonés.

| Idioma | Carpeta | Vocab | 560 ms (RTFx / error) | 1120 ms | 2240 ms | 4480 ms |
|---|---|---:|---:|---:|---:|---:|
| Inglés | latin | 2828 | 58 / 9,43 % | 103 / 8,89 % | 130 / 8,96 % | 122 / 9,02 % |
| Español | latin | 2828 | 58 / 4,95 % | 106 / 4,76 % | 140 / 4,80 % | 136 / 4,77 % |
| Francés | latin | 2828 | 57 / 9,68 % | 105 / 9,44 % | 130 / 9,52 % | 124 / 9,42 % |
| Italiano | latin | 2828 | 59 / 5,68 % | 109 / 5,45 % | 147 / 5,41 % | 150 / 5,40 % |
| Portugués | latin | 2828 | 59 / 6,38 % | 108 / 6,11 % | 141 / 6,14 % | 141 / 6,18 % |
| Alemán | latin | 2828 | 59 / 10,83 % | 107 / 9,78 % | 144 / 9,83 % | 142 / 9,83 % |
| Chino | multilingual | 13087 | 22 / 19,48 % C | 27 / 18,75 % C | 89 / 18,57 % C | 90 / 18,05 % C |
| Japonés | multilingual | 13087 | 21 / 14,61 % C | 26 / 13,77 % C | 84 / 13,79 % C | 89 / 13,82 % C |
| Multilingüe (en) | multilingual | 13087 | 23 / 9,15 % | 71 / 8,64 % | 80 / 8,76 % | 78 / 8,78 % |

Notas de la model card: el nivel de 560 ms queda fuera del *tiling* de atención entrenado y no se recomienda para chino, japonés ni multilingüe; el nivel de 2240 ms es el recomendado por defecto para todos los modelos. Los benchmarks se realizaron en Apple M5 Pro con macOS 26.5.

## Requisitos de hardware

- Ejecución prevista en Apple Silicon mediante Core ML y la Neural Engine; no se documentan requisitos para GPU NVIDIA u otros aceleradores.
- El repositorio ocupa 0,7 GB, aunque la carpeta incluida corresponde solo a `multilingual/1120ms/`; el conjunto completo upstream consta de ocho bundles.
- No se especifica VRAM ni memoria unificada mínima; al ser un modelo de 0,6 B cuantizado, se espera que quepa holgadamente en dispositivos Apple Silicon actuales, aunque no hay cifras oficiales en la información disponible.
- Despliegue mediante la librería FluidAudio en iOS/iPadOS; la model card menciona la posibilidad de añadir otras plataformas (por ejemplo, `android/`) en carpetas de nivel superior, pero no está implementado en este repositorio.
- Throughput medido en Apple M5 Pro: ≈ 130-150 RTFx en lenguas latinas con 2240 ms, ≈ 84-90 RTFx en chino/japonés/multilingüe con 2240 ms, y ≈ 21-27 RTFx en los niveles de 560-1120 ms para los vocabularios completos.
- No se dispone de datos de latencia ni throughput para otras GPU o plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Live transcription model (este) | 0,6 B | 8 declarados (+100 vía prompt_id) | Core ML (ANE) | OpenMDW-1.1 | Optimizado para iOS/iPadOS; RTFx 130-150 en latín a 2240 ms |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | Multilingüe (según model card upstream) | no disponible | no disponible | Modelo base de NVIDIA; sin conversión Core ML |
| FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML | 0,6 B | Multilingüe | Core ML | no disponible | Origen directo de esta copia; incluye los ocho bundles |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer comparaciones cuantitativas adicionales.

## Limitaciones y advertencias

- El repositorio solo contiene la carpeta `multilingual/1120ms/`; no incluye las variantes `latin/` ni los niveles de 560 ms, 2240 ms y 4480 ms, por lo que no se puede aprovechar el nivel recomendado de 2240 ms sin acudir al repositorio upstream de FluidInference.
- El nivel de 1120 ms está desaconsejado para chino, japonés y multilingüe (≈ 26-27 RTFx), justo la carpeta incluida aquí; para esos idiomas el rendimiento es notablemente inferior al del nivel de 2240 ms.
- Calidad limitada en lenguas latinas: WER entre 4,76 % (español) y 9,83 % (alemán) en FLEURS; en chino el CER alcanza 18,57 % y en japonés 13,79 %.
- El nivel de 560 ms queda fuera del *tiling* de atención entrenado, con menor throughput y calidad; no se recomienda salvo que se exija latencia subsegundo.
- Riesgo de errores en nombres propios, terminología técnica, acentos marcados y audio con ruido, habitual en sistemas ASR; no se documentan sesgos específicos.
- No se documentan capacidades de razonamiento, tool calling ni agentes; es exclusivamente un modelo ASR.
- Licencia OpenMDW-1.1: es necesario revisar el texto completo en el enlace indicado para confirmar las condiciones de uso comercial y de redistribución.
- La model card upstream menciona que el acceso al modelo de FluidInference requiere unirse a un servidor de Discord y enviar un mensaje a un usuario; esta copia se presenta como no modificada, pero conviene verificar la procedencia antes de usarla en producción.
- No hay datos de benchmarks para plataformas distintas de Apple Silicon; el rendimiento en otros entornos es desconocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/parthsinghfluidtouch/live-transcription-model
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio upstream de FluidInference: https://huggingface.co/FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML
- Librería FluidAudio: https://github.com/FluidInference/FluidAudio
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
