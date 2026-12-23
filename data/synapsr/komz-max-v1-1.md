# Synapsr/komz-max-v1.1

## Resumen

Komz Max v1.1 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (brezhoneg), cubriendo los dialectos KLT (kerneveg, leoneg, tregerieg) y el gwenedeg o vannetais, además de francés. Lo desarrollan Synapsr y Lumy en Brest, y se distribuye en formato CTranslate2 como reemplazo directo de faster-whisper. Deriva de openai/whisper-large-v3-turbo (809M parámetros) mediante destilación desde un comité de tres arquitecturas (Whisper-Large-v3 1,55B, Whisper-Large-v3-Turbo 809M y Qwen3-ASR 2B) filtrado por consenso entre arquitecturas, combinado con datos de oro verificados por humanos y entrenamiento con detección de voz calibrada.

Su relevancia radica en que el bretón es un idioma de recursos limitados con muy pocos modelos ASR públicos de calidad; Komz Max v1.1 declara WER de 10,93-12,55 % en distintos conjuntos de evaluación, frente a valores de 27-47 % de baselines externos como whisper-small-br o w2v-bert-br. El repositorio ocupa 2,4 GB e incluye pesos FP16 (1,62 GB) y cuantizados int8 (776 MB) con pérdida de precisión prácticamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), destilado desde comité de Whisper-Large-v3, Whisper-Large-v3-Turbo y Qwen3-ASR 2B |
| Parametros totales | 809M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (raiz) e int8_float16 (carpeta `int8/`) |
| Idiomas soportados | bretón (br) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura encoder-decoder de Whisper-Large-v3-Turbo (809M parámetros) y se destila a partir de un comité de profesores de tres arquitecturas distintas: Whisper-Large-v3 (1,55B, 32 capas), Whisper-Large-v3-Turbo (809M) y Qwen3-ASR (2B). Las predicciones se filtran mediante consenso entre arquitecturas, lo que reduce el ruido de etiquetado típico de la destilación con un único profesor. El entrenamiento se complementa con datos de bretón verificados al 100 % por humanos y con una estrategia de detección de voz calibrada en doble formato, orientada a reducir las alucinaciones en segmentos sin habla.

La innovación técnica más destacable es la reducción de alucinaciones no relacionadas con voz: el autor declara un 8,08 % en modo greedy y un 13,13 % con beam=5 sobre música, sintonías y silencio sin VAD, frente al 31,0 % de Komz Max v1.0 y al 90-100 % de modelos externos. Además, la cuantización int8 no degrada la precisión en el conjunto Selaou (12,55 % de WER en FP16 e INT8) y mejora ligeramente en Common Voice 22 (10,93 % INT8 frente a 11,00 % FP16).

## Capacidades

- Reconocimiento automático del habla en bretón (KLT y gwenedeg/vannetais) y francés, incluido audio rural y radio.
- Transcripción bilingüe bretón-francés en un mismo modelo.
- Detección de voz calibrada integrada, con baja tasa de alucinación en segmentos sin habla.
- Compatible con faster-whisper y CTranslate2, lo que permite decodificación greedy o con beam search.
- Inferencia rápida en GPU: 61-99× RT con FP16 y 70-105× RT con INT8 según el autor.
- No dispone de soporte de tool calling, agentes, visión ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- **Transcripción de radio y medios en bretón**: el modelo está evaluado específicamente sobre un conjunto de radio bretón verificado por expertos (Selaou, 363 clips, WER 12,55 %), lo que lo hace adecuado para archivar y subtitular emisiones en bretón.
- **Subtitulado automático de contenido audiovisual bilingüe**: al cubrir bretón y francés, puede transcribir entrevistas o programas donde los hablantes alternan idiomas, con detección de voz que evita alucinaciones en pausas y música.
- **Servicios de accesibilidad para hablantes de vannetais**: el conjunto ciego de Vannetais/Gwenedeg obtiene 10,30 % de WER, el mejor dato declarado para ese dialecto, útil en aplicaciones de dictado o transcripción para comunidades que usan esa variante.
- **Procesado por lotes de archivos de audio en servidor**: con 61-105× RT en GPU y formato CTranslate2, puede integrarse en pipelines de transcripción masiva mediante faster-whisper sobre GPU (por ejemplo, RTX 5090 según las cifras del autor).
- **Despliegue en entornos con GPU modesta**: la versión int8 (776 MB) mantiene el WER en Selaou y mejora en Common Voice 22, lo que permite servir el modelo con menos memoria y mayor velocidad sin perder calidad apreciable.
- **Investigación lingüística y creación de corpus**: útil para generar transcripciones iniciales de grabaciones en bretón que después se revisan manualmente, dado su WER de dos cifras en datos verificados y su licencia MIT permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Menor WER es mejor.

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Selaou Expert Verified Breton Radio (363 clips) | WER FP16 | 12,55 % |
| Selaou Expert Verified Breton Radio (363 clips) | WER INT8 | 12,55 % |
| Mozilla Common Voice 22.0 Breton Test (2.865 clips, 0 % leak) | WER FP16 | 11,00 % |
| Mozilla Common Voice 22.0 Breton Test (2.865 clips, 0 % leak) | WER INT8 | 10,93 % |
| Vannetais / Gwenedeg Blind Test (559 clips) | WER FP16 | 10,30 % |
| Public Gold Breton Rural Test (1.902 clips disjuntos) | WER FP16 | 33,29 % |

La model card añade además un 5,07 % de WER en francés limpio (300 clips) y un 8,08 % de alucinación RAW en negativos duros sin VAD (greedy), con 13,13 % en beam=5.

## Requisitos de hardware

- **VRAM estimada**: los pesos FP16 ocupan 1,62 GB y los int8 unos 776 MB; con buffers de inferencia de Whisper, cabe holgadamente en GPUs con 4-6 GB de VRAM.
- **GPU recomendadas**: el autor reporta 61-99× RT (FP16) y 70-105× RT (INT8) en una RTX 5090; cualquier GPU NVIDIA con soporte CUDA y suficiente VRAM puede ejecutarlo.
- **Consumer GPU**: sí, cabe en GPUs de gama media y alta (RTX 3060, RTX 4070, RTX 4090, etc.) y también en GPUs con 4 GB o más.
- **Opciones de despliegue**: CTranslate2 y faster-whisper (formato nativo del repo); al derivar de Whisper, los pesos podrían convertirse a otros runtimes compatibles con Whisper, aunque el repo solo distribuye CTranslate2.
- **Latencia y throughput**: 61-99× RT con FP16 y 70-105× RT con INT8 en RTX 5090 según el autor; no hay cifras publicadas para CPU u otras GPUs.

## Comparativa con modelos similares

Datos de la matriz comparativa de la model card del autor (WER en %, menor es mejor):

| Modelo | Arquitectura | Public Gold Rural | Selaou Expert | Vannetais Blind | CV22 Full | Licencia |
|---|---|---:|---:|---:|---:|---|
| Komz Max v1.1 (FP16) | Whisper Turbo 809M · CT2 | 33,29 | 12,55 | 10,30 | 11,00 | MIT |
| Komz Max v1.1 (INT8) | Whisper Turbo 809M · CT2 | 33,42 | 12,55 | 10,46 | 10,93 | MIT |
| Komz Pro v1 (INT8) | Parakeet-TDT 627M · Sherpa | 40,41 | 16,11 | 12,73 | 16,14 | no disponible |
| Komz Mini v1 (INT8) | FastConformer 115M · Sherpa | 40,04 | 16,67 | 14,05 | 16,26 | no disponible |
| LumyAgency/bretagne-whisper-ct2 | Whisper Large | 56,21 | 13,96 | 33,25 | 1,60 (con fuga CV) | no disponible |
| gweltou/whisper-small-br | Whisper Small 244M | 40,43 | 37,01 | 39,56 | 27,66 | no disponible |
| gweltou/vosk-model-br | Kaldi / Vosk | 49,03 | 31,21 | 44,06 | 28,17 | no disponible |

Komz Max v1.1 lidera en los cuatro conjuntos bretón evaluados frente a los baselines externos, con la mayor ventaja en el conjunto ciego de vannetais (10,30 % frente a 33,25-44,06 %). Los modelos de la propia familia Komz Pro y Mini ofrecen alternativas para CPU y móvil a cambio de mayor WER.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente publicada.
- El WER en el conjunto Public Gold Breton Rural (33,29 %) es notablemente alto en comparación con los demás conjuntos, lo que indica que el audio rural y ruidoso sigue siendo un punto débil.
- Riesgo de alucinación en segmentos sin habla: aunque reducido frente a versiones previas (8,08 % greedy), sigue presente; se recomienda usar VAD en producción.
- El modelo solo cubre bretón y francés; no debe esperarse buen rendimiento en otros idiomas.
- La licencia MIT permite uso comercial, pero el modelo deriva de openai/whisper-large-v3-turbo (licencia MIT), por lo que conviene conservar las atribuciones correspondientes.
- No hay datos publicados sobre sesgos demográficos, acentos concretos fuera de los dialectos bretón evaluados ni rendimiento en audio de muy baja calidad.
- El repositorio es pequeño en adopción (32 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v1.1
- Sitio del proyecto: https://komz.bzh
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Familia Komz Pro v1: https://huggingface.co/Synapsr/komz-pro-v1
- Familia Komz Mini v1: https://huggingface.co/Synapsr/komz-mini-v1
- Versión previa Komz Max v1.0: https://huggingface.co/Synapsr/komz-max-v1
- Versión previa Komz Max v0.5: https://huggingface.co/Synapsr/komz-max-v0.5
- Conjunto Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
