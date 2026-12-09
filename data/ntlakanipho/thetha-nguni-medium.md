# Ntlakanipho/thetha-nguni-medium

## Resumen

Thetha Nguni Medium es un ajuste fino de `openai/whisper-medium` (769 millones de parámetros) especializado en el reconocimiento automático del habla para isiXhosa, isiZulu y english sudafricano. Lo desarrolla Ntlakanipho en el marco del proyecto abierto Thetha, que documenta de forma transparente cada experimento, split de datos y fallo del proceso de entrenamiento. El modelo resuelve un problema concreto: la escasez de sistemas ASR de calidad para lenguas nguni, idiomas aglutinantes y de bajos recursos donde los modelos multilingües genéricos rinden muy por debajo de lo aceptable en producción.

La innovación principal es el uso de un modo unificado (`language="sw"`) que transcribe las tres lenguas sin necesidad de conmutar manualmente el idioma, lo que simplifica el despliegue en contextos reales de Sudáfrica donde la alternancia de código (code-switching) entre isiXhosa, isiZulu e inglés es habitual. El modelo se distribuye con licencia CC-BY-4.0, lo que permite uso comercial con atribución.

Es relevante ahora porque demuestra que un especialista de 769M parámetros puede superar a modelos multilingües mucho mayores (como Meta Omnilingual CTC 1B v2) en las seis pruebas donde ambos fueron evaluados, con mejoras de hasta 5,14 puntos de WER en FLEURS isiZulu. El repositorio ocupa 3,8 GB y los pesos están en formato safetensors, listos para `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parámetros totales | 763.857.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantización | float16 en GPU; int8 vía CTranslate2 (paridad pendiente de validación en R-0045) |
| Idiomas soportados | isiXhosa (xh), isiZulu (zu), inglés sudafricano (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con atención estándar diseñado para ASR. Se trata de un ajuste fino supervisado sobre el checkpoint base, no de un entrenamiento desde cero. El autor documenta el proceso como la ejecución R-0044 ("Thetha Nguni v2") del proyecto Thetha, con selección de checkpoint bajo el criterio `nguni_full` y 5.000 pasos adicionales de entrenamiento respecto a la versión R-0043.

Los datos de entrenamiento provienen de `google/fleurs` y `dsfsi-anv/za-african-next-voices` (corpus Swivuriso), según declara la model card. No se especifica en la información disponible el número exacto de tokens ni la composición detallada del dataset. La evaluación se realizó con decodificación beam-5, `compression_ratio_threshold=2.4` como guarda de repetición y el modo unificado `language="sw"`. El autor reporta cero reintentos de la guarda en 14.824 clips de test en GPU fp16, lo que indica estabilidad de decodificación. No se menciona RLHF ni DPO; es un ajuste fino supervisado clásico.

## Capacidades

- Transcripción automática de voz a texto en isiXhosa, isiZulu e inglés sudafricano bajo un único modo de idioma (`sw`).
- Manejo de alternancia de código entre las tres lenguas sin conmutador manual.
- Evaluación con CER y WER, métricas adecuadas para lenguas aglutinantes donde un solo carácter erróneo invalida la palabra completa.
- Robustez ante clips de 1 a 30 segundos; los clips superiores a 30 s se excluyen en la evaluación.
- Decodificación con beam search (beam-5) y guarda de repetición para evitar bucles degenerados.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.
- No se documentan capacidades multilingües fuera de las tres lenguas declaradas.

## Casos de uso

- Subtitulado automático de contenido audiovisual en isiXhosa e isiZulu: el modelo genera transcripciones con CER por debajo del 5 % en FLEURS y puede exportarse a `.srt`/`.vtt` mediante Thetha Studio, lo que lo hace adecuado para televisiones y plataformas sudafricanas.
- Atención al cliente en centros de llamadas: transcripción de conversaciones multi-turno en las tres lenguas con un único pipeline, sin necesidad de detectar el idioma antes de transcribir.
- Documentación clínica y legal dictada: la baja tasa de error en NCHLT (1,61 % CER en isiZulu, 1,79 % en isiXhosa) permite transcribir dictados con revisión humana ligera.
- Investigación lingüística y corpus: generación de transcripciones a gran escala de grabaciones de campo en lenguas nguni, con métricas documentadas que permiten estimar la calidad esperada.
- Accesibilidad: subtitulado en directo de clases y eventos en Sudáfrica, donde la alternancia isiXhosa/isiZulu/inglés es frecuente y los sistemas genéricos fallan.
- Moderación y análisis de contenido de audio: transcripción de emisiones de radio y pódcast para indexación y búsqueda, aprovechando el rendimiento en habla no guionizada (3,1 % CER en Swivuriso isiZulu no guionizado).
- Despliegue en el borde: al ser un modelo de 769M parámetros, puede ejecutarse en GPU de consumo o en CPU con cuantización int8 para aplicaciones móviles o embebidas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`). CER y WER en porcentaje; menor es mejor.

| Benchmark | Clips | Thetha Nguni v2 (fp16) CER / WER | Thetha Nguni v1 (fp16) | Meta Omnilingual 1B (bf16) | Whisper Medium original |
|---|---:|---:|---:|---:|---:|
| FLEURS zu_za (isiZulu) | 822 | 4,93 / 23,57 | 6,39 / 30,30 | 5,22 / 28,71 | 32,33 / 120,75 |
| Swivuriso zul (isiZulu cotidiano) | 1.628 | 3,80 / 18,25 | — | — | — |
| NCHLT isiZulu | no disponible | 1,61 / 10,73 | — | — | — |
| Swivuriso xho (isiXhosa cotidiano) | 2.145 | 2,95 / 14,20 | 3,19 / 14,97 | 4,74 / 25,35 | — |
| FLEURS xh_za (isiXhosa) | no disponible | 5,11 / 25,75 | — | — | — |
| NCHLT isiXhosa | no disponible | 1,79 / 10,21 | — | — | — |
| NCHLT inglés sudafricano | no disponible | 0,69 / 2,54 | — | — | — |

El autor reporta que el modelo supera a Meta Omnilingual CTC 1B v2 en las seis pruebas donde ambos fueron evaluados, con una diferencia de 5,14 puntos de WER en FLEURS isiZulu (intervalo de confianza del 95 %: 4,12–6,26, bootstrap pareado de 5.000 remuestreos sobre 342 identificadores de frase distintos). En Swivuriso isiZulu no guionizado el CER baja a 3,1 % y el WER a 15,8 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en fp16 para los pesos (769M parámetros × 2 bytes), más overhead de activaciones y decodificación; en la práctica unos 2–3 GB en GPU.
- En int8 vía CTranslate2, el modelo ocupa alrededor de 0,8 GB, apto para CPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es pequeño para GPUs de datacenter.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o RTX 3050 portátiles.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), CTranslate2 (usado en la evaluación del autor con fp16 e int8), potencialmente llama.cpp no aplica (es ASR, no LLM), vLLM no soporta Whisper de forma nativa estándar; Faster-Whisper es una alternativa práctica basada en CTranslate2.
- Latencia y throughput: no se publican cifras concretas en la información disponible. El autor menciona 14.824 clips de test procesados en GPU fp16 sin fallos de la guarda de repetición, lo que sugiere un throughput estable, pero sin valores numéricos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER/WER FLEURS zu_za | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Thetha Nguni Medium | 769M | xh, zu, en | 4,93 / 23,57 | CC-BY-4.0 | Hugging Face |
| Meta Omnilingual CTC 1B v2 | 1B | ~1.600 lenguas | 5,22 / 28,71 | no disponible en la información | no disponible en la información |
| Whisper Medium original | 769M | ~99 lenguas | 32,33 / 120,75 | MIT (OpenAI) | Hugging Face, OpenAI |

El modelo especializado supera al multilingüe de Meta en isiZulu pese a tener menos parámetros, y supera con enorme margen al Whisper Medium original, que no está entrenado específicamente para lenguas nguni. La comparación con Meta debe matizarse: el autor señala que se compara un especialista de tres lenguas con beam-5 frente a un modelo CTC de 1.600 lenguas con decodificador greedy empaquetado, y que Swivuriso zul e inglés sudafricano no tienen ejecución de Meta 1B.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- Solo cubre tres lenguas; no es un modelo multilingüe general y fallará en otras lenguas africanas o internacionales.
- Los clips de audio superiores a 30 segundos se excluyen en la evaluación; el comportamiento con audio largo no está documentado.
- La paridad entre CPU int8 y GPU fp16 está pendiente de validación (ejecución R-0045 en cola); los huecos previos de int8 fueron de +0,02 a +0,18 CER, por lo que puede esperarse una degradación leve en cuantización.
- Riesgo de alucinación y bucles de repetición mitigado con `compression_ratio_threshold=2.4`, pero no eliminado; en producción conviene mantener la guarda.
- No se documentan sesgos específicos de género, edad o acento; el rendimiento en hablantes no nativos o con acentos regionales distintos a los del corpus de evaluación es desconocido.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y mantener la licencia en obras derivadas.
- El modelo se creó en diciembre de 2026 y tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción ni comunidad establecida.
- No se documentan limitaciones de contexto más allá de la ventana de 30 s inherente a Whisper.

## Enlaces

- Hugging Face: https://huggingface.co/Ntlakanipho/thetha-nguni-medium
- Repositorio del proyecto (código y Thetha Studio): https://github.com/2Ntlaks/isixhosa-speech-ai
- Demo en navegador (R-0039 isiXhosa small): https://ntlakanipho-thetha.static.hf.space/index.html
- Scoreboard en vivo de SA Speech: https://ntlakanipho-thetha.static.hf.space/scoreboard.html
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Swivuriso (za-african-next-voices): https://huggingface.co/datasets/dsfsi-anv/za-african-next-voices
