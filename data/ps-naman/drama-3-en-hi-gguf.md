# ps-naman/drama-3-en-hi-gguf

## Resumen

`ps-naman/drama-3-en-hi-gguf` es una cuantización GGUF del modelo de síntesis de voz `fishaudio/drama-3`, especializada en inglés, hindi (en escritura devanagari) y alternancia de código hinglish. El modelo original es un TTS expresivo de 44,1 kHz con arquitectura Sparse MoE de 35,9B parámetros totales y 3B activos, desarrollado por Fish Audio; esta versión ha sido podada de forma heterogénea por el usuario ps-naman para reducir el número de expertos enrutados de 10.240 a 5.392 (52,66 % restantes) sin reentrenamiento.

La motivación de la ficha es de índole práctica: el checkpoint oficial en FP8 pesa 38,6 GB y no cabe en una GPU de 16 GB, mientras que esta variante ocupa 13,448 GiB y logra mantener las 40 capas residentes en una RTX 4080 a 3,61× tiempo real, sin offloading a CPU. El repo se actualizó por última vez el 23 de diciembre de 2026 y tiene un volumen de descargas y likes muy bajo (1 descarga, 0 likes), lo que conviene tener en cuenta a la hora de evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (transformer con expertos enrutados por capa), poda heterogénea REAP + MAEP, refit ridge de `shared_expert.down_proj` |
| Parametros totales | 35,9B en el modelo base `fishaudio/drama-3`; tras poda, 5.392 de 10.240 expertos enrutados (52,66 %) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K` (expertos enrutados, imatrix EN+HI), `Q8_0` (denso/compartido/embed/tower), `F32` (routers), `F16` (codec) |
| Idiomas soportados | Inglés y hindi (devanagari), con soporte de hinglish; el base declara 83+ idiomas |
| Licencia | `fish-audio-community-license-v1.0` (other) |
| Formato de pesos | GGUF (requiere `audio.cpp`, release `v0.9.8-mr3-acemusic` o superior) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` (checkpoint V2 del 29 de octubre de 2026, commit `78e5ab7`) es un TTS expresivo MoE disperso de 35,9B parámetros totales con 3B activos, capaz de generar audio a 44,1 kHz. Esta variante no reentrena pesos: aplica una poda estructural con cero backpropagation sobre los pesos FP8/BF16 originales mediante un proceso de cinco pasos. Primero se calibró con un corpus de 310 clips (41,3 minutos, 97.285 tokens) repartido en cinco cubetas: hindi devanagari (`google/fleurs` `hi_in` y `SPRINGLab/IndicTTS-Hindi`), inglés y estilos emocionales (`google/fleurs` `en_us` y `ylacombe/expresso`), hinglish curado, actuación expresiva con etiquetas como `[sighs]`, `[laughs]` y `[whispers]`, y diálogos de dos hablantes.

Sobre ese corpus se ejecutó un perfilado REAP + MAEP Lang-Max capa a capa directamente desde los safetensors block-FP8 128×128, sin pasar por una cuantización Q4 intermedia que acumulase error. El hallazgo principal es que el hindi y el inglés comparten el 81,29 % de sus expertos acústicos Top-64 en las 40 capas pese a usar escrituras distintas, mientras que aproximadamente el 18,7 % son específicos de idioma; el objetivo Lang-Max protege ambos idiomas y las transiciones de código (93,39 % de retención REAP en hindi, 92,71 % en inglés, 94,46 % en hinglish). A continuación se reajustó en forma cerrada `shared_expert.down_proj` en 36 de las 40 capas (reduciendo el MSE de reconstrucción hasta un 14 %), se asignó de forma heterogénea el número de expertos por capa mediante programación dinámica con objetivo de coseno medio 0,9579 y mínimo 0,9026, y se exportó directamente de FP8 a Q4_K con una imatrix diagonal de 518 tensores (Hessiano EN+HI). Las capas L0, L1, L2 y L36 quedan protegidas con 256 expertos, `lm_head` se recorta sin pérdida a las filas `[EOS, sem_0..4095]` (4.097 filas) y las capas profundas L20–L39 se comprimen hasta 64–96 expertos.

## Capacidades

- Síntesis de voz (TTS) expresiva a 44,1 kHz con control de estilo y marcadores de emoción entre corchetes (`[sighs]`, `[laughs]`, `[whispers]`).
- Clonación de voz (voice cloning) a partir de audio de referencia.
- Generación de diálogos de dos hablantes con etiquetas de turno (`<|speaker:0|>` y equivalentes).
- Soporte nativo de inglés y de hindi en devanagari, con manejo explícito de alternancia de código hinglish dentro de la misma locución.
- Control determinista por semilla (`--seed`), útil para reproducibilidad en evaluación.
- Ejecución offline en GPU con backend CUDA mediante `audio.cpp` (`--task tts --family fish_drama3`).
- El modelo base declara 83+ idiomas, pero esta versión podada solo conserva de forma fiable los idiomas de calibración.

## Casos de uso

- Audiolibros y narración expresiva en inglés o hindi: el modelo permite controlar emoción y pausas con marcadores entre corchetes y mantener latencia interactiva (3,61× tiempo real) en una GPU de 16 GB, lo que hace viable generar capítulos completos en local sin depender de API.
- Asistentes de voz para el mercado indio con mezcla hinglish: es uno de los pocos modelos abiertos con soporte explícito de code-switching entrenado mediante un objetivo de calibración bilingüe, adecuado para chatbots donde el usuario alterna inglés y hindi en la misma frase.
- Doblaje de vídeo y contenido corto: con clonación de voz y marcadores de estilo se puede replicar el timbre de un locutor y generar pistas sincronizadas en local, evitando subir material sensible a servicios en la nube.
- Generación de diálogos radiofónicos o podcasts sintéticos de dos hablantes: las etiquetas `<|speaker:N|>` permiten producir conversaciones con voces distintas en una sola pasada.
- Integración en pipelines de accesibilidad: síntesis en tiempo real para lectores de pantalla o interfaces de control por voz en dispositivos con GPU de 16 GB o superior, con la ventaja de que la cuantización Q4_K cabe íntegra en VRAM.
- Evaluación de investigaciones sobre poda de MoE: el repo incluye 48 WAV de referencia A/B, JSON de evaluación y el plan DP (`reports/rtx4080_q4k_primary.json`), lo que lo convierte en un caso reproducible para estudiar técnicas REAP sin reentrenamiento.

## Benchmarks y rendimiento

Evaluación A/B sobre 24 prompts retenidos (6 hindú, 6 inglés, 6 hinglish, 6 diálogos expresivos de dos hablantes), con transcripción mediante `faster-whisper large-v3-turbo`. Se compara el checkpoint V2 sin podar (22,97 GiB, 10.240 expertos) con esta versión podada (13,45 GiB, 5.392 expertos).

| Categoría (6 prompts) | Baseline 256E (22,97 GiB) | Podado EN+HI (13,45 GiB) | Delta |
|---|---:|---:|---:|
| Inglés | 7,25 % WER / 7,27 % CER (6/6) | 7,25 % WER / 7,27 % CER (6/6) | 0,00 % (idéntico) |
| Expresivo / 2 hablantes | 17,59 % WER / 14,36 % CER (6/6) | 17,59 % WER / 14,36 % CER (6/6) | 0,00 % (idéntico) |
| Hinglish (code-switching) | 48,87 % WER / 41,89 % CER (6/6) | 48,87 % WER / 41,72 % CER (6/6) | -0,17 % CER (diferencia de transliteración en Whisper; audio idéntico) |
| Hindi (devanagari) | 28,82 % WER / 10,28 % CER (6/6) | 31,79 % WER / 11,38 % CER (6/6) | +1,10 % CER |
| Total (24/24) | 25,63 % WER / 18,45 % CER | 26,37 % WER / 18,68 % CER | +0,23 % CER con -47,3 % de expertos y -9,52 GiB |

Métricas de eficiencia en RTX 4080 (16 GB):

| Métrica | FP8 oficial | Q4_K_S sin podar | Esta versión Q4_K podada |
|---|---:|---:|---:|
| Expertos enrutados | 10.240 (100 %) | 10.240 (100 %) | 5.392 (52,66 %) |
| Tamaño de fichero | 38,6 GB | 22,97 GiB | 13,448 GiB (-41,5 % frente a GGUF, -65 % frente a FP8) |
| Residencia en RTX 4080 | No cabe | Offload CPU (24/40 capas) | 40/40 capas en GPU (`cpu_layers=0`) |
| VRAM del modelo | ~45 GiB | Offload | 13,10 GiB (15,08 GiB de pico incluyendo el escritorio de Windows) |
| Velocidad en caliente | No aplica | ~0,25× tiempo real | 3,61× tiempo real (rango 3,40×–3,86×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de síntesis de voz; la única evaluación disponible es la A/B de WER/CER anterior.

## Requisitos de hardware

- VRAM estimada: 13,10 GiB de pesos para el fichero Q4_K (`13,448 GiB` de tamaño en disco); 15,08 GiB de pico en Windows incluyendo el escritorio.
- GPU recomendadas: RTX 4080 (validada, 16 GB), RTX 4070 Ti Super, RTX 5070 Ti y RTX 5080, todas con 16 GB o más y CUDA.
- Cabe en GPU de consumo: sí, en cualquier GPU de 16 GB o superior con CUDA. En tarjetas de 12 GB o menos no se documenta residencia completa.
- Opciones de despliegue: `audio.cpp` (CLI `audiocpp_cli.exe`, release `v0.9.8-mr3-acemusic` o superior) con backend CUDA y modo offline; no se menciona soporte para vLLM, llama.cpp ni Ollama, herramientas orientadas a texto. Para cargar conviene usar `--session-option moe_cpu_expert_layers=0` y limitar `--max-tokens` según la longitud del audio.
- Latencia y throughput: 3,61× tiempo real en RTX 4080 en condiciones de caché caliente (rango medido 3,40×–3,86×). No se reportan cifras de tiempo-a-primer-audio ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER/CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ps-naman/drama-3-en-hi-gguf` (esta ficha) | 35,9B totales / 3B activos; 5.392 expertos tras poda | No disponible | 26,37 % WER / 18,68 % CER (24 prompts) | Fish Audio Community License v1.0 | HF, GGUF de 13,45 GiB, 1 descarga |
| `fishaudio/drama-3` oficial (FP8/BF16) | 35,9B totales / 3B activos; 10.240 expertos | No disponible | Base de la evaluación anterior (25,63 % WER / 18,45 % CER medidos sobre el GGUF sin podar) | Fish Audio Community License v1.0 | HF, 38,6 GB |
| V2 sin podar `Q4_K_S` (Jmica) | 35,9B / 3B activos; 10.240 expertos | No disponible | 25,63 % WER / 18,45 % CER | Fish Audio Community License v1.0 | HF, 22,97 GiB, con offload en RTX 4080 |

No se dispone de datos de otros modelos comparables (por ejemplo, TTS open-weight de tamaño similar) dentro de la información proporcionada.

## Limitaciones y advertencias

- La licencia `fish-audio-community-license-v1.0` es de tipo "other": incluye condiciones específicas de uso comunitario y debe revisarse el `LICENSE` y el `NOTICE` antes de cualquier uso comercial. No es una licencia permisiva tipo Apache o MIT.
- El texto de la model card está redactado en inglés y en clave de rendimiento; no declara explícitamente riesgos de sesgo ni de alucinación. Como TTS puede generar prosodia inadecuada, artefactos o errores de pronunciación en nombres propios y en texto fuera de idioma.
- La poda degrada el hindi devanagari (+1,10 % CER frente al 10,28 % base), y el WER/CER medido en hinglish es alto (48,87 %), atribuido por el autor a transliteración en la transcripción más que al audio; conviene verificarlo manualmente en casos reales.
- La evaluación se apoya en 24 prompts generados y en un transcriber automático (`faster-whisper`), no en juicios humanos de MOS, por lo que la valoración de calidad perceptual es limitada.
- El modelo solo está calibrado para inglés, hindi y hinglish: el resto de los 83+ idiomas del base puede degradarse tras la poda.
- Requiere una herramienta específica (`audio.cpp` v0.9.8-mr3-acemusic) y no se documenta compatibilidad con ecosistemas más extendidos.
- No se especifica la longitud de contexto ni el formato de referencia para la clonación de voz, datos necesarios para planificar producciones largas.
- El repo tiene 1 descarga y 0 likes: el soporte comunitario y las pruebas independientes son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ps-naman/drama-3-en-hi-gguf
- Modelo base `fishaudio/drama-3`: https://huggingface.co/fishaudio/drama-3
- Herramienta `audio.cpp` (release v0.9.8-mr3-acemusic): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Licencia y NOTICE: referenciados en el repo (`LICENSE`, `NOTICE`)
- Artefactos de evaluación citados en el repo: `eval_ab/`, `reports/profile_report.json`, `reports/rtx4080_q4k_primary.json`, `reports/eval_results.json`
