# Ntlakanipho/thetha-nguni-medium

## Resumen

Thetha Nguni Medium es un ajuste fino del modelo de reconocimiento automático del habla (ASR) `openai/whisper-medium` (769 millones de parámetros) especializado en tres lenguas de Sudáfrica: isiXhosa, isiZulu y inglés sudafricano. Lo desarrolla Ntlakanipho dentro del proyecto abierto Thetha, que documenta de forma transparente cada experimento, partición de datos y fallo. Su propuesta diferencial es un **modo unificado** (`language="sw"`) que transcribe las tres lenguas sin necesidad de seleccionar el idioma manualmente, lo que simplifica el despliegue en entornos multilingües y con cambio de código.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper Medium (contexto de audio de 30 segundos, entrada mel-espectrograma de 80 canales) y se ha reentrenado sobre corpus sudafricanos de bajo recursos como FLEURS, NCHLT y Swivuriso (dsfsi-anv/za-african-next-voices). La relevancia actual reside en que cubre lenguas nguni con una calidad que, según el autor, supera a modelos multilingües mucho mayores como Meta Omnilingual CTC 1B v2 en los seis benchmarks donde ambos fueron evaluados.

Es un modelo compacto (3,8 GB de repositorio, pesos safetensors) pensado para inferencia en GPU consumer y CPU, con licencia CC-BY-4.0 que permite uso comercial con atribución. La model card reporta además paridad CPU `int8` verificada y cero reintentos de guarda en 14.824 clips de test en GPU `fp16`, lo que indica estabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.857.920 (~764 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | float16 (GPU), int8 (CPU, vía CTranslate2); otras no documentadas |
| Idiomas soportados | isiXhosa (xh), isiZulu (zu), inglés sudafricano (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (transformers); conversión a CTranslate2 para inferencia |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `openai/whisper-medium`, un transformer encoder-decoder con 764 millones de parámetros entrenado originalmente por OpenAI para ASR multilingüe y traducción de voz. La entrada es un espectrograma mel de 80 canales sobre ventanas de 30 segundos; el decoder genera tokens de texto condicionados por tokens de idioma y tarea. El ajuste se realizó en el marco del proyecto Thetha (run R-0044, "Thetha Nguni v2"), partiendo de un checkpoint previo (R-0043) y añadiendo 5.000 pasos de entrenamiento adicionales bajo una selección de checkpoint denominada `nguni_full`.

Los datos de entrenamiento provienen de FLEURS (`google/fleurs`), NCHLT (corpus de isiZulu, isiXhosa e inglés sudafricano) y Swivuriso (`dsfsi-anv/za-african-next-voices`). La model card no detalla el número exacto de horas ni la composición porcentual del dataset. La innovación principal es el **modo unificado** con `language="sw"`, que evita el selector de idioma y permite manejar cambio de código entre las tres lenguas. La evaluación se hizo con CTranslate2 `float16`, `beam_size=5` y una guarda de repetición de Whisper (`compression_ratio_threshold=2.4`); no se documenta uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en isiXhosa, isiZulu e inglés sudafricano bajo un único modo de idioma (`sw`).
- Manejo de cambio de código (code-switching) entre las tres lenguas, aunque la model card menciona un objetivo de code-switching no alcanzado en el run R-0041.
- Transcripción de clips de hasta 30 segundos por ventana; clips más largos requieren segmentación previa (VAD o chunking).
- Generación de subtítulos en formatos `.srt`, `.vtt` y `.txt` mediante la herramienta Thetha Studio (con `ffmpeg` y Silero VAD).
- Inferencia en GPU (`float16`) y CPU (`int8`) con paridad verificada en ambos entornos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- **Transcripción de reuniones y entrevistas en lenguas nguni**: el modelo procesa audio de hasta 30 segundos por ventana con `beam_size=5`, adecuado para actas y subtitulado de sesiones donde se alterna isiXhosa, isiZulu e inglés.
- **Subtitulado automático de vídeo**: Thetha Studio genera `.srt` y `.vtt` con VAD para segmentar; un ensayo de 903 segundos se completó en 12 m 48 s (0,85× tiempo real) con 143 cues monotónicos válidos.
- **Atención al ciudadano en administraciones sudafricanas**: el modo unificado elimina la necesidad de que el usuario seleccione idioma, útil en líneas de atención telefónica multilingües.
- **Transcripción de medios de comunicación locales**: la cobertura de isiZulu e isiXhosa con CER bajo (3,80 % y 2,95 % en Swivuriso) permite indexar archivos de radio y televisión.
- **Investigación lingüística y creación de corpus**: el modelo sirve para anotar grabaciones de campo en lenguas de bajos recursos, con CER del 1,61 % en NCHLT isiZulu.
- **Despliegue en CPU para entornos sin GPU**: la paridad `int8` verificada (0,48–0,56× tiempo real en portátil de 8 hilos) permite transcribir en servidores modestos o equipos de campo.
- **Accesibilidad**: generación de transcripciones para personas con discapacidad auditiva en contenidos en lenguas nguni, donde los ASR comerciales suelen fallar.

## Benchmarks y rendimiento

Resultados declarados por el autor (GPU `float16`, `beam_size=5`, modo unificado `sw`). Menor es mejor. CER = tasa de error de carácter; WER = tasa de error de palabra.

| Benchmark | Clips | Thetha Nguni v2 (R-0044) CER / WER | Thetha Nguni v1 (R-0043) | Meta Omnilingual 1B v2 | Whisper Medium original |
|---|---:|---:|---:|---:|---:|
| FLEURS `zu_za` (isiZulu) | 822 | **4,93 / 23,57** | 6,39 / 30,30 | 5,22 / 28,71 | 32,33 / 120,75 |
| Swivuriso `zul` (isiZulu cotidiano) | 1.628 | **3,80 / 18,25** | no disponible | no disponible | no disponible |
| NCHLT isiZulu (test) | no disponible | **1,61 / 10,73** | no disponible | no disponible | no disponible |
| Swivuriso `xho` (isiXhosa cotidiano) | no disponible | **2,95 / 14,20** | no disponible | no disponible | no disponible |
| FLEURS `xh_za` (isiXhosa) | no disponible | **5,11 / 25,75** | no disponible | no disponible | no disponible |
| NCHLT isiXhosa (test) | no disponible | **1,79 / 10,21** | no disponible | no disponible | no disponible |
| NCHLT inglés sudafricano (test) | no disponible | **0,69 / 2,54** | no disponible | no disponible | no disponible |

El autor reporta que el modelo supera a Meta Omnilingual CTC 1B v2 en los seis benchmarks donde ambos fueron evaluados, con una diferencia de 5,14 puntos WER en FLEURS `zu_za` (IC 95 %: 4,12–6,26, bootstrap pareado de 5.000 remuestreos sobre 342 IDs de frase, `seed=1`) y 0,29 puntos CER (IC 95 %: 0,05–0,54). Se advierte de que la comparación enfrenta un especialista de 3 lenguas con decodificación beam-5 frente a un modelo CTC de 1.600 lenguas con decodificador greedy. En CPU `int8`, FLEURS `xh_za` da 5,79 % CER frente a 6,03 % en GPU `fp16`, y FLEURS `zu_za` 5,27 % frente a 5,34 %.

## Requisitos de hardware

- **VRAM estimada**: en `float16` el modelo ocupa aproximadamente 1,5 GB de pesos; con overhead de inferencia (CTranslate2 o transformers) se recomienda entre 2 y 4 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con 4 GB o más, como RTX 3060, RTX 4060, RTX 4090, A100 o H100. Para lotes grandes o baja latencia, A100/H100; para uso individual, RTX 4090 o superior.
- **GPU consumer**: sí cabe en tarjetas de gama media como RTX 3060 (12 GB) o RTX 4060 (8 GB) con holgura.
- **CPU**: viable en `int8` con CTranslate2; el autor reporta 0,48–0,56× tiempo real en un portátil de 8 hilos.
- **Opciones de despliegue**: transformers (safetensors), CTranslate2 (`float16`/`int8`), potencialmente llama.cpp/Ollama no documentado para ASR; vLLM y TGI no están orientados a Whisper de forma estándar.
- **Latencia y throughput**: 0,85× tiempo real en un ensayo de 903 s con VAD y `int8`; en GPU `fp16` con `beam_size=5` la latencia es menor pero no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto audio | Licencia | CER/WER destacado |
|---|---:|---|---|---|---|
| Thetha Nguni Medium (este) | 764 M | xh, zu, en (SA) | 30 s | CC-BY-4.0 | FLEURS zu: 4,93 / 23,57 |
| Meta Omnilingual CTC 1B v2 | 1.000 M | 1.600 lenguas | no disponible | no disponible en la información | FLEURS zu: 5,22 / 28,71 |
| Whisper Medium original | 764 M | 99 lenguas | 30 s | MIT (OpenAI) | FLEURS zu: 32,33 / 120,75 |
| Thetha Nguni v1 (R-0043) | 764 M | xh, zu, en (SA) | 30 s | CC-BY-4.0 | FLEURS zu: 6,39 / 30,30 |

La comparación con Meta Omnilingual debe interpretarse con cautela: el modelo de Meta cubre 1.600 lenguas con decodificador greedy, mientras que Thetha es un especialista de tres lenguas con beam-5. Frente a Whisper Medium original, la mejora en isiZulu es drástica (de 120,75 a 23,57 WER en FLEURS `zu_za`), lo que confirma el valor del ajuste fino para lenguas de bajos recursos.

## Limitaciones y advertencias

- **Sesgos**: al entrenarse con corpus sudafricanos concretos (FLEURS, NCHLT, Swivuriso), puede presentar sesgo hacia variedades y hablantes representados en esos datasets; no se documentan análisis de sesgo por género, edad o acento.
- **Alucinación**: como todo modelo generativo de ASR, puede producir texto inventado en silencios o audio ruidoso; se mitiga con la guarda `compression_ratio_threshold=2.4`, pero no se elimina.
- **Contexto limitado**: ventanas de 30 segundos; audio más largo requiere segmentación con VAD, lo que puede cortar palabras y degradar la transcripción en fronteras de segmento.
- **Idioma**: solo cubre isiXhosa, isiZulu e inglés sudafricano; no se debe usar con otras lenguas nguni (p. ej. siSwati, isiNdebele) ni con inglés no sudafricano sin validación.
- **Code-switching**: la model card menciona un objetivo de code-switching no alcanzado en el run R-0041; el rendimiento en cambio de código real puede ser inferior al de audio monolingüe.
- **Licencia**: CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la licencia; revisar obligaciones de atribución en productos derivados.
- **Producción**: los benchmarks son declarados por el autor y no verificados de forma independiente (`verified: false` en el model-index); conviene replicar la evaluación en el dominio propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ntlakanipho/thetha-nguni-medium
- Repositorio del proyecto Thetha: https://github.com/2Ntlaks/isixhosa-speech-ai
- Demo en navegador (R-0039 isiXhosa small): https://ntlakanipho-thetha.static.hf.space/index.html
- Scoreboard de voz sudafricana: https://ntlakanipho-thetha.static.hf.space/scoreboard.html
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Swivuriso (za-african-next-voices): https://huggingface.co/datasets/dsfsi-anv/za-african-next-voices
