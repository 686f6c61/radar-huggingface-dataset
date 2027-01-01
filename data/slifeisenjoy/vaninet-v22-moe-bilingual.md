# slifeisenjoy/vaninet-v22-moe-bilingual

## Resumen

VaniNet-ALA v2.2-MoE es un modelo de reconocimiento automático del habla (ASR) bilingüe hindi-inglés de 37,68 millones de parámetros, desarrollado por el usuario slifeisenjoy y publicado en Hugging Face. Emplea una arquitectura propia denominada VaniNet-ALA (`v2_moe`), que combina atención anclada-local ("Anchor-Local Attention"), una capa FFN de mezcla de expertos dispersa con top-2 y una cabeza CTC, todo entrenado desde cero sin encoder ASR preentrenado ni modelo de lenguaje externo.

El modelo se entrenó sobre un corpus curado de 196,76 horas (76.294 enunciados: 47.498 en hindi y 28.796 en inglés) procedente de FLEURS, LibriSpeech, IndicVoices-R Hindi, Kathbath y VoiceArena Monsoon. La versión v2.2 es una continuación por reinicio en caliente de 6.000 pasos (2,73 horas en una Tesla T4) desde los pesos de v2.1, sin datos ni cambios de arquitectura nuevos.

Su relevancia radica en ser un artefacto de investigación reproducible y de bajo coste computacional (151 MB en fp32) para ASR bilingüe de recursos limitados y despliegue en el borde, aunque el propio autor lo describe explícitamente como una línea base de investigación y no como un sistema de ASR de nivel de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VaniNet-ALA `v2_moe`: Anchor-Local Attention + FFN MoE disperso top-2 + cabeza CTC |
| Parametros totales | 37.682.146 (~37,7 M) |
| Parametros activos | no disponible (MoE top-2; no se detalla el reparto exacto por experto) |
| Longitud de contexto | no disponible (ventana de entrada de audio no especificada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | Hindi (`hi`, devanagari) e inglés (`en`, alfabeto latino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`best.pt`, 151 MB fp32; `last.pt` reanudable, 453 MB) |

Otros datos de interés: tokenizador BPE a nivel de byte compartido con vocabulario de 512 (`[blank]=0`, `[unk]=1`, sha256 `d571991526cbaa8b…`); biblioteca `pytorch`; pipeline `automatic-speech-recognition`; tamaño del repositorio 6,6 GB.

## Arquitectura y entrenamiento

La red VaniNet-ALA `v2_moe` es un reconocedor CTC de extremo a extremo construido desde cero. Combina un mecanismo de atención denominado Anchor-Local Attention con una capa feed-forward de mezcla de expertos dispersa que activa los dos expertos principales (top-2). La salida se decodifica mediante CTC con un tokenizador BPE de nivel de byte compartido entre hindi e inglés, con vocabulario de 512 entradas.

El entrenamiento se realizó sobre el corpus `vani-bilingual-scale-v1` (76.294 enunciados, 196,76 horas), compuesto por FLEURS, LibriSpeech, IndicVoices-R Hindi, Kathbath y VoiceArena Monsoon. La v2.2 parte de `best.pt` de v2.1 (paso 17.500) con un ciclo coseno nuevo: 6.000 pasos de optimización, LR máximo de 1,0e-4, warmup de 300 pasos, decaimiento coseno hasta el 5 %, lote efectivo de 64, precisión fp16 sobre una única Tesla T4 y 5 épocas sobre el mismo corpus. El tiempo total fue de 9.810,7 segundos (2,73 h). La pérdida de validación en el conjunto de desarrollo escalado de 905 enunciados bajó a 0,4843 (v2.1: 0,5008, una mejora relativa del 3,3 %). No se aplicó RLHF ni DPO; se empleó decodificación beam-8 con búsqueda de prefijo y restricción de caracteres UTF-8 completos.

## Capacidades

- Reconocimiento de voz offline (ASR) en hindi e inglés con salida en devanagari y alfabeto latino respectivamente.
- Decodificación CTC con búsqueda greedy (beam-1) y beam search con prefijo (beam-8) y restricción de caracteres UTF-8 completos.
- Transcripción bilingüe dentro de un mismo modelo y un mismo tokenizador BPE a nivel de byte.
- Modelo compacto (37,7 M de parámetros, 151 MB en fp32) apto para entornos de recursos limitados y despliegue en el borde.
- Arquitectura MoE top-2 y atención anclada-local como innovación de eficiencia computacional.
- Métricas de evaluación soportadas: WER, CER y OIWER (métrica oficial `voi_oiwer` para VoiceArena Monsoon).
- No dispone de capacidades de generación de texto libre, tool calling, agentes, visión ni audio más allá del reconocimiento del habla.
- No se ha documentado modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de audio en hindi para sistemas de atención al cliente: el modelo puede transcribir llamadas o mensajes de voz en devanagari con un coste de memoria de 151 MB, lo que permite ejecutarlo en servidores modestos o incluso en dispositivos locales.
- Subtitulado bilingüe de contenidos educativos: con soporte conjunto de hindi e inglés y un tokenizador compartido, sirve para generar subtítulos de vídeos o clases en ambos idiomas sin cambiar de modelo.
- Investigación sobre arquitecturas MoE aplicadas a habla: el modelo es una línea base reproducible desde cero que permite estudiar el efecto de la mezcla de expertos top-2 y de la atención anclada-local frente a transformers densos en ASR.
- Evaluación comparativa de recursos limitados: sirve como referencia para medir cómo escala un modelo de 37,7 M de parámetros desde 43,6 h hasta 196,76 h de datos, con métricas públicas (FLEURS, LibriSpeech, VoiceArena Monsoon).
- Prototipado en el borde: su tamaño permite integrarlo en demostradores de transcripción offline en placas o dispositivos con poca memoria, siempre que no se requiera precisión de producción.
- Investigación sobre métricas OIWER: el modelo y sus scripts permiten reproducir evaluaciones con la métrica `voi_oiwer` sobre híndico y otros conjuntos normalizados.
- Sistemas de búsqueda por voz en aplicaciones de bajo coste en hindi, donde un modelo tan ligero puede correr en tiempo real en hardware moderado.

## Benchmarks y rendimiento

WER, CER y OIWER en porcentaje (menor es mejor). Decodificación beam-8 en v2.1 y v2.2; greedy en el piloto. Curated = test curado con hablantes disjuntos; FLEURS = split `test`; LibriSpeech = `test-clean`; Monsoon = test público de VoiceArena.

| Conjunto | Idioma | Enunciados | Métrica | Piloto v2-MoE (greedy) | v2.1 beam-8 | v2.2 beam-8 | v2.2 vs v2.1 | v2.2 vs piloto |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Curated test | hi | 94 | WER | 64,56 | 37,48 | **36,18** | −3,5 % | −44,0 % |
| Curated test | hi | 94 | CER | 28,96 | 15,48 | **14,89** | −3,8 % | −48,6 % |
| Curated test | hi | 94 | OIWER | 63,99 | 37,48 | **36,18** | −3,5 % | −43,5 % |
| Curated test | en | 407 | WER | 40,84 | 25,23 | **23,88** | −5,4 % | −41,5 % |
| Curated test | en | 407 | CER | 17,63 | 10,23 | **9,47** | −7,5 % | −46,3 % |
| FLEURS `test` | hi | 418 | WER | 64,15 | 38,35 | **37,49** | −2,2 % | −41,6 % |
| FLEURS `test` | hi | 418 | CER | 28,75 | 16,21 | **15,98** | −1,4 % | −44,4 % |
| FLEURS `test` | hi | 418 | OIWER | 63,06 | 38,32 | **37,45** | −2,3 % | −40,6 % |
| FLEURS `test` | en | 647 | WER | 68,44 | 55,27 | **54,16** | −2,0 % | −20,9 % |
| FLEURS `test` | en | 647 | CER | 33,95 | 26,00 | **25,00** | −3,9 % | −26,4 % |
| LibriSpeech `test-clean` | en | 2.620 | WER | 42,55 | 25,88 | **24,73** | −4,4 % | −41,9 % |
| LibriSpeech `test-clean` | en | 2.620 | CER | 17,93 | 9,89 | **9,38** | −5,2 % | −47,7 % |
| VoiceArena Monsoon `test` (público) | hi | 753 | WER | 83,23 | 59,43 | **58,70** | −1,2 % | −29,5 % |
| VoiceArena Monsoon `test` (público) | hi | 753 | CER | 46,53 | 30,16 | **29,65** | −0,9 % | −36,3 % |
| VoiceArena Monsoon `test` (público) | hi | 753 | OIWER | 80,39 | 55,18 | **54,14** | −1,9 % | −32,7 % |

Resultados con decodificación greedy (beam-1):

| Conjunto | Idioma | Métrica | v2.1 greedy | v2.2 greedy | Δ greedy |
|---|---|---:|---:|---:|---:|
| Curated test | hi | WER / CER / OIWER | 39,12 / 15,77 / 38,95 | 37,48 / 15,05 / 37,52 | −4,2 % / −4,6 % / −3,7 % |
| Curated test | en | WER / CER | 25,71 / 10,46 | 24,21 / 9,66 | −5,8 % / −7,7 % |
| FLEURS `test` | hi | WER / CER / OIWER | 39,73 / 16,37 / 39,09 | 38,90 / 16,14 / 38,22 | −2,1 % / −1,4 % / −2,2 % |
| FLEURS `test` | en | WER / CER | 55,65 / 26,18 | 54,47 / 25,21 | −2,1 % / −3,7 % |
| LibriSpeech `test-clean` | en | WER / CER | 26,23 / 10,09 | 25,09 / 9,55 | −4,3 % / −5,4 % |
| VoiceArena Monsoon `test` (público) | hi | WER / CER / OIWER | 61,14 / 30,16 / 56,42 | 60,51 / 29,92 / 55,61 | −1,0 % / −0,8 % / −1,4 % |

Sobre el leaderboard público de VoiceArena Monsoon-hi, el OIWER público de v2.2 (54,14) sigue siendo aproximadamente 1,9 veces la última puntuación pública listada (28,12) y unas 4,5 veces la del puesto 30 (12,12), con 46 sistemas listados a 1 de enero de 2027 (el ranking se calcula sobre el conjunto privado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 37,7 M de parámetros y pesos fp32 (151 MB), la inferencia cabe cómodamente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluyendo el runtime de PyTorch.
- GPU recomendadas: el autor entrenó en una única Tesla T4; para inferencia es suficiente una T4, una RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, cualquier GPU con 2 GB de VRAM o más; también es viable en CPU para inferencia offline, aunque el rendimiento no está documentado.
- Opciones de despliegue: el repositorio se distribuye con pesos PyTorch (`best.pt`, `last.pt`) y código en `github.com/samadrehman/vani-asr`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput: no disponibles en la información proporcionada. El único dato de tiempos es el entrenamiento: 6.000 pasos en 9.810,7 s (2,73 h) con lote efectivo de 64 en una Tesla T4.
- El tamaño del repositorio (6,6 GB) incluye artefactos adicionales más allá de los 151 MB del checkpoint principal.

## Comparativa con modelos similares

En la información disponible no se proporcionan tablas comparativas con modelos de terceros de la misma categoría. El propio autor sí ofrezca comparaciones internas entre las versiones piloto v2-MoE, v2.1 y v2.2 del mismo modelo (ver la sección de benchmarks). Para modelos ASR bilingües o de ASR en hindi de terceros no hay datos disponibles en esta ficha.

| Apartado | VaniNet-ALA v2.2-MoE | Modelos comparables de terceros |
|---|---|---|
| Parámetros | 37,7 M | no disponible |
| Contexto / ventana de audio | no disponible | no disponible |
| Idiomas | hindi, inglés | no disponible |
| Licencia | CC-BY-4.0 | no disponible |
| Rendimiento comparativo | no disponible frente a terceros | no disponible |

## Limitaciones y advertencias

- Es un artefacto de investigación e ingeniería, no un sistema de ASR de producción, tal como admite el propio autor.
- Riesgo alto de errores de transcripción: los WER rondan el 24-59 % según el conjunto (por ejemplo, 24,73 % en LibriSpeech test-clean y 58,70 % en VoiceArena Monsoon público), muy por encima de sistemas de referencia de líderes.
- En el leaderboard popular de VoiceArena Monsoon-hi, su OIWER público (54,14) está aproximadamente a 1,9 veces la última puntuación pública (28,12) y a unas 4,5 veces la del puesto 30 (12,12).
- Cobertura de idiomas limitada a hindi e inglés; no se ha probado ni documentado con otros idiomas ni con mezcla de código estricta.
- No es una presentación al Open ASR Leaderboard; las métricas tienen un alcance de evaluación reducido (por ejemplo, 94 enunciados en el conjunto curado en hindi).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero debe respetarse la licencia de las fuentes de datos (también CC-BY-4.0).
- No se documentan sesgos específicos, pero al estar entrenado con corpus parcialmente de dominio público (FLEURS, LibriSpeech, IndicVoices-R, Kathbath, VoiceArena Monsoon), la distribución de acentos, dominios y calidad de audio no es representativa de grabaciones reales en producción.
- La decodificación CTC con beam-8 mejora los resultados pero no está documentada su latencia en producción.
- El modelo no soporta gasto de contexto largo en audio; la ventana de entrada no está especificada.
- El proceso de entrenamiento está muy limitado en pasos y datos (6.000 pasos, 5 épocas, 196,76 h); no debe asumirse generalización fuera de la distribución de los conjuntos de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slifeisenjoy/vaninet-v22-moe-bilingual
- Versión piloto v2-MoE: https://huggingface.co/slifeisenjoy/vaninet-ala-v2-moe-bilingual
- Versión v2.1: https://huggingface.co/slifeisenjoy/vaninet-v21-moe-bilingual
- Repositorio de código: https://github.com/samadrehman/vani-asr
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
- LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- IndicVoices-R Hindi: https://huggingface.co/datasets/SPRINGLab/IndicVoices-R_Hindi
- Kathbath (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Kathbath
- VoiceArena Monsoon Hindi (test): https://huggingface.co/datasets/VoiceArena/Monsoon_hi_test
