# Synapsr/komz-max-v1

## Resumen

Komz Max v1.0 es un modelo de reconocimiento automático del habla (ASR) bilingüe para bretón (incluyendo las variantes KLT —Kerneveg, Leoneg y Tregerieg— y el gwenedeg o vannetais) y francés, desarrollado por Synapsr y Lumy en Brest (komz.bzh). Se construye como un ajuste fino completo desde los pesos originales de `openai/whisper-large-v3-turbo` (809M parámetros), partiendo de cero y sin contaminación heredada de Common Voice, sobre 1.951,7 horas únicas (2.338,7 horas efectivas) de audio curado con ROVER-3.

El modelo aborda el problema de la transcripción de bretón, un idioma de bajos recursos con pocos sistemas ASR competitivos, y lo hace manteniendo la capacidad de alternancia de código (code-switching) con francés. Su relevancia radica en que combina un WER muy inferior al de las alternativas abiertas en bretón (33,84 % en Public Gold frente a 40,43 % del mejor baseline abierto) con una reducción drástica de alucinaciones en segmentos sin habla gracias a la calibración Calm-Whisper (de 76 % a 31 % en HardNegs sin VAD).

Se distribuye en formato CTranslate2, compatible directamente con `faster-whisper`, con pesos FP16 (1,62 GB) e INT8 cuantizados (777 MB), bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) ajustado desde `openai/whisper-large-v3-turbo` |
| Parametros totales | 809M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (raiz, 1,62 GB) e INT8 (`int8_float16`, subcarpeta `int8/`, 777 MB) |
| Idiomas soportados | bretón (br) y francés (fr), con alternancia de código entre ambos |
| Licencia | MIT |
| Formato de pesos | CTranslate2 |
| Tamano del repositorio | 2,4 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

Komz Max v1.0 parte de los pesos originales de Whisper Large v3 Turbo (809M parámetros, arquitectura encoder-decoder de transformer con ventana de audio de 30 segundos) y se reentrena desde cero, evitando la contaminación de Common Voice que afectaba a versiones anteriores. El entrenamiento emplea 1.951,7 horas únicas (2.338,7 horas efectivas) de audio curado mediante ROVER-3, cubriendo las variantes KLT y gwenedeg del bretón junto con francés.

El ajuste incorpora varias técnicas destacables: refinamiento con Top-3 SWA (Stochastic Weight Averaging), 2D WiSE-FT contra el ancla vanilla de OpenAI, y la calibración quirúrgica de la self-attention del decoder conocida como Calm-Whisper (arXiv:2505.12969). Esta última reduce las alucinaciones en segmentos sin voz de 76 % a 31 % en el conjunto HardNegs-100 sin VAD, con un impacto mínimo en la precisión de transcripción (el WER pre-Calm era de 32,75 % en Public Gold frente a 33,84 % post-Calm).

## Capacidades

- Reconocimiento automático del habla en bretón (KLT y gwenedeg/vannetais) y francés, con soporte de alternancia de código entre ambos idiomas.
- Transcripción de audio de hasta 30 segundos por ventana, con gestión de audio más largo mediante segmentación estándar de Whisper.
- Reducción de alucinaciones en silencios y segmentos no verbales mediante la calibración Calm-Whisper.
- Compatible con `faster-whisper` y el ecosistema CTranslate2, lo que permite inferencia acelerada en GPU y CPU.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo ASR.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de archivos de radio y televisión en bretón: el modelo logra un 13,55 % de WER en el conjunto Selaou-Expert (365 clips de radio) sin bucles de repetición, lo que lo hace adecuado para digitalizar archivos de emisoras bretonas.
- Subtitulado de contenido audiovisual bilingüe bretón-francés: su entrenamiento en alternancia de código permite transcribir entrevistas o programas donde los hablantes cambian de idioma dentro de una misma frase.
- Archivística y patrimonio oral: con 33,84 % de WER en Public Gold (2.725 clips rurales y variados), es la mejor opción abierta para transcribir grabaciones dialectales de las distintas variantes del bretón.
- Atención al cliente o servicios públicos en Bretaña: puede integrarse en sistemas de transcripción de llamadas o mostradores donde se atiende en bretón y francés, gracias a su licencia MIT que permite uso comercial sin restricciones.
- Investigación lingüística y corpus: permite generar transcripciones a escala de grabaciones de campo para estudios dialectológicos del gwenedeg, una variante con pocos recursos.
- Sistemas de accesibilidad para hablantes de bretón: transcripción en tiempo real de clases, conferencias o reuniones con despliegue en GPUs de consumo mediante la versión INT8 de 777 MB.

## Benchmarks y rendimiento

Evaluación unificada con `benchmark_v1_unified.py` (normalización común, `without_timestamps=True`, `beam_size=5`). WER en %, menor es mejor.

| Modelo | Public Gold Full (2.725) | Selaou-Expert (365) | Selaou-v1 (410) | Vannetais Blind (559) | CV22 Full (2.865) | FR Radio 20 | HardNegs-100 (RAW / +VAD) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Komz Max v1.0 INT8 (Calm-Whisper) | 33,84 | 13,55 | 13,56 | 10,23 / 10,17 | 14,28 | 9,18 | 31,0 / 41,0 |
| Komz Max v1.0 FP16 (Calm-Whisper) | 33,95 | 13,56 | 13,60 | 10,09 / 10,21 | 14,40 | 9,37 | 31,0 / 42,0 |
| Komz Max v1.0 FP16 (pre-Calm) | 32,75 | 13,43 | 13,43 | 10,03 / 10,13 | 14,86 | 9,18 | 76,0 / 43,0 |
| Komz Max v0.5 (FP16) | 37,40 | 14,09 | 14,11 | 12,50 / 13,28 | 5,55 (con fuga CV) | 11,28 | 72,0 / 38,0 |
| Komz Pro v0.5 (Parakeet-TDT 627M) | 42,50 | 16,93 | 17,08 | 16,98 | 15,87 | 9,75 | 46,0 / — |
| Komz Mini v0.5 (FastConformer 115M) | 41,49 | 17,77 | 17,68 | 20,78 | 16,23 | 11,85 | 30,0 / — |
| LumyAgency/bretagne-whisper-ct2 | 56,21 | 13,96 | 14,25 | 33,25 | 1,60 (con fuga CV) | 94,07 | 100,0 / — |
| gweltou/whisper-small-br (244M) | 40,43 | 37,01 | 36,31 | 39,56 | 27,66 | 106,12 | 90,0 / — |
| gweltou/vosk-model-br | 49,03 | 31,21 | 31,25 | 44,06 | 28,17 | 98,85 | 97,0 / — |
| gweltou/w2v-bert-br | 77,85 | 50,09 | 50,18 | 50,83 | 36,04 | 99,43 | 65,0 / — |
| gweltou/mhubert-br | 82,49 | 60,76 | 61,14 | 62,94 | 47,46 | 98,47 | 92,0 / — |
| facebook/mms-1b-all (bre) | 87,62 | 69,08 | 69,21 | 73,85 | 52,86 | 88,53 | 99,0 / — |
| openai/whisper-large-v3-turbo | 156,65 | 124,94 | 128,43 | 124,14 | 103,25 | 4,59 | 100,0 / — |

Nota de transparencia: `bretagne-whisper` (1,60 %) y `Komz Max v0.5` (5,55 %) presentan solapamiento de frases con Common Voice. Komz Max v1.0 se entrenó desde los pesos vanilla de OpenAI con un firewall de fuga 7-way 0/0/0, por lo que su 14,28–14,40 % en CV22 es completamente limpio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB con pesos FP16 y unos 0,8 GB con INT8 (`int8_float16`), más el overhead de activaciones y buffers de CTranslate2.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo escala bien en RTX 4090, RTX 5090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas desde 4 GB de VRAM (por ejemplo GTX 1650, RTX 3050 o superiores) usando la versión INT8.
- Opciones de despliegue: `faster-whisper` (recomendado, compatible con CTranslate2), servidores basados en CTranslate2; también puede ejecutarse en CPU con INT8.
- Latencia y throughput: el autor reporta 84–131× tiempo real (RT) en RTX 5090 con la versión INT8, con precisión casi idéntica a FP16 (13,55 % frente a 13,56 % en Selaou-Expert).

## Comparativa con modelos similares

| Modelo | Parametros | Public Gold WER | Selaou-Expert WER | CV22 WER | FR Radio WER | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Komz Max v1.0 (INT8) | 809M | 33,84 | 13,55 | 14,28 | 9,18 | MIT |
| gweltou/whisper-small-br | 244M | 40,43 | 37,01 | 27,66 | 106,12 | no disponible |
| LumyAgency/bretagne-whisper-ct2 | Whisper Large | 56,21 | 13,96 | 1,60 (con fuga) | 94,07 | no disponible |
| facebook/mms-1b-all (bre) | 1B | 87,62 | 69,08 | 52,86 | 88,53 | no disponible |
| openai/whisper-large-v3-turbo | 809M | 156,65 | 124,94 | 103,25 | 4,59 | MIT |

Komz Max v1.0 supera a todos los modelos abiertos en bretón en Public Gold y Vannetais, y es el único que mantiene un rendimiento razonable en francés (9,18 % de WER) junto con el bretón. El Whisper vanilla de OpenAI solo es competitivo en francés (4,59 %), pero falla completamente en bretón (156,65 %).

## Limitaciones y advertencias

- El repositorio está marcado como versión archivada: el autor recomienda usar `Synapsr/komz-max-v1.1`, que mejora el WER en Selaou (12,55 %), CV22 (10,93 %) y francés (5,07 %), y reduce las alucinaciones RAW en un factor de 3,7.
- Riesgo de alucinación en segmentos sin habla: aunque Calm-Whisper lo reduce al 31 % en HardNegs-100 sin VAD, sigue siendo un porcentaje significativo; se recomienda usar VAD en producción.
- El WER en bretón sigue siendo alto en audio rural y variado (33,84 % en Public Gold), por lo que la transcripción automática requiere revisión humana para usos críticos.
- En francés, el WER (9,18 %) es peor que el del Whisper vanilla (4,59 %); si el caso de uso es solo francés, el modelo base es mejor opción.
- La longitud de contexto y los detalles de la ventana de audio no están documentados explícitamente en la model card; se asumen los 30 s estándar de Whisper.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantías explícitas sobre sesgos dialectales ni sobre el rendimiento en variantes del bretón no representadas en el entrenamiento.
- El modelo es exclusivamente ASR; no debe usarse para tareas de generación de texto, razonamiento o visión.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v1
- Versión recomendada (v1.1): https://huggingface.co/Synapsr/komz-max-v1.1
- Colección Komz — Breton Speech-to-Text: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Komz Max v0.5: https://huggingface.co/Synapsr/komz-max-v0.5
- Komz Pro v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Komz Mini v0.5: https://huggingface.co/Synapsr/komz-mini-v0.5
- Sitio del proyecto: https://komz.bzh
- Paper Calm-Whisper: https://arxiv.org/abs/2505.12969
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
