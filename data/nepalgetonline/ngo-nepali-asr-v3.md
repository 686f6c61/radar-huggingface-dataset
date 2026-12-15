# nepalgetonline/ngo-nepali-asr-v3

## Resumen

`ngo-nepali-asr-v3` es un modelo de reconocimiento automático del habla (ASR) especializado en nepalí, desarrollado por el usuario `nepalgetonline` y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (*fine-tuning*) del backbone completo `openai/whisper-large-v3` (32 capas de codificador y 32 de decodificador, 1.543.490.560 parámetros totales), entrenado sobre 584,678 horas (289.760 clips) de audio en nepalí con licencias auditadas, incluidas 117,063 horas de pódcasts nepalíes con licencia CC-BY-3.0/4.0.

El modelo aborda un problema concreto: la escasez de sistemas ASR precisos y con licencia permisiva para nepalí, un idioma de bajos recursos con escasa cobertura en los modelos multilingües generalistas. Whisper large-v3 sin ajustar obtiene un WER del 90,17 % en FLEURS nepalí, mientras que esta versión lo reduce al 24,50 %, una mejora sustancial que lo sitúa como una alternativa práctica para transcripción en nepalí con robustez añadida frente a ruido y audio telefónico de 8 kHz.

La relevancia actual radica en su triple formato de exportación verificado (Safetensors FP16, GGML para `whisper.cpp` y MLX para Apple Silicon) y en su pipeline de datos auditado sin componentes ShareAlike ni Non-Commercial, lo que facilita su adopción tanto en investigación como en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), 32 capas de codificador y 32 de decodificador |
| Parámetros totales | 1.543.490.560 (1,54 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | FP16 (Safetensors), GGML f16 / q8_0 / q4_k, MLX fp16 / 8bit / 4bit |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGML (whisper.cpp), MLX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3` completo, manteniendo las 32 capas de codificador y 32 de decodificador y sus 1.543.490.560 parámetros. Se ha ajustado sobre 584,678 horas (289.760 clips) de audio en nepalí procedente de `ai4bharat/IndicVoices` (CC-BY-4.0), `ai4bharat/Rasa` (CC-BY-4.0), `fsicoli/common_voice_22_0` (CC0-1.0) y 460 vídeos de YouTube con licencias CC-BY-3.0/4.0 auditadas, además de 117,063 horas de pódcasts nepalíes CC-BY. El pipeline de datos aplica un filtro automático que excluye contenido ShareAlike (OpenSLR-43/54) y Non-Commercial (CC-BY-NC), y declara cero solapamientos con el texto de test de FLEURS.

El entrenamiento incorpora aumentación de datos orientada a condiciones reales: un 35 % de ruido rosa, un 25 % de simulación de códec telefónico mu-law a 8 kHz y una ponderación 3× de los pódcasts CC-BY de Nepal. También se aplica normalización de texto nepalí (*ITN*) solo durante el entrenamiento. Cabe señalar que las transcripciones de los pódcasts, tanto en el split de entrenamiento como en los splits de evaluación de pódcasts, son pseudo-etiquetas generadas por IndicConformer, no transcripciones anotadas por humanos; las referencias humanas son FLEURS `ne_np` y Common Voice 22 `ne-NP`.

## Capacidades

- Reconocimiento automático del habla en nepalí con decodificación Seq2Seq greedy (`language="ne"`, `task="transcribe"`).
- Transcripción robusta en audio ruidoso (evaluado con ruido de 10-14 dB).
- Transcripción de audio telefónico de 8 kHz con códec mu-law.
- Manejo de audio de pódcasts y grabaciones de campo con canales y condiciones diversas.
- Salida en escritura devanagari normalizada.
- Exportación a múltiples runtimes: Transformers, `whisper.cpp` (GGML) y MLX para Apple Silicon.
- No dispone de soporte documentado de *tool calling*, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de pódcasts y medios nepalíes: el modelo está entrenado específicamente con 117 horas de pódcasts CC-BY y obtiene un 10,06 % de WER frente a pseudo-etiquetas en 3.438 clips de canales no vistos, por lo que es adecuado para indexación y subtitulado de contenido de audio largo en nepalí.
- Atención al cliente telefónica: con un 29,37 % de WER en audio de 8 kHz con códec telefónico, puede alimentar sistemas de transcripción de llamadas o IVR en nepalí donde la calidad del audio es limitada.
- Subtitulado y accesibilidad: la generación de transcripciones en devanagari permite crear subtítulos para vídeo y contenido educativo en nepalí, un idioma con escasa oferta de herramientas ASR.
- Investigación lingüística y corpus: el modelo puede usarse para transcribir grabaciones de campo y construir corpus anotados en nepalí, aprovechando su licencia Apache 2.0 para redistribución de derivados.
- Integración en aplicaciones móviles o de escritorio: las exportaciones GGML (q8_0, q4_k) y MLX (8bit, 4bit) permiten ejecutar la transcripción en local en Apple Silicon (RTF 0,1040, unas 9,6× en tiempo real en un clip de 11,88 s en Apple M5 Max) o en CPU con `whisper.cpp`.
- Pipelines de búsqueda y análisis de audio: la transcripción de archivos de audio en nepalí puede alimentar motores de búsqueda textual o sistemas de análisis de contenido para medios y organismos públicos.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia reproducible (con splits fijados y hashes SHA-256) para comparar sistemas ASR en nepalí.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con decodificación greedy FP16 en CUDA y puntuación WER/CER normalizada en devanagari:

| Suite | WER (%) | CER (%) | Notas |
|---|---:|---:|---|
| FLEURS Nepali (subconjunto fijado de 200 clips) | 24,50 | 8,20 | Referencia humana |
| FLEURS Nepali (split completo de 726 clips) | 25,84 | 8,36 | Referencia humana |
| FLEURS ruidoso (10-14 dB) | 27,12 | 9,53 | Referencia humana |
| Códec telefónico 8 kHz | 29,37 | 10,57 | Referencia humana |
| Common Voice 22 `ne-NP` | 24,70 | No disponible | Referencia humana |
| Pódcasts de Nepal (3.438 clips) | 10,06 | 3,39 | Frente a pseudo-etiquetas IndicConformer |

Comparativa declarada por el autor en las mismas suites:

| Modelo | FLEURS-200 | Ruidoso | 8 kHz Phone |
|---|---:|---:|---:|
| NGO ASR v3 (1,54 B) | 24,50 % | 27,12 % | 29,37 % |
| Himalaya Whisper Turbo | 24,97 % | 27,67 % | 31,12 % |
| NGO ASR v2 (809 M) | 30,44 % | 33,73 % | 36,01 % |
| W2V-BERT 2.0 (1k CTC) | 41,84 % | 44,90 % | 51,12 % |
| OpenAI Whisper v3 | 90,17 % | 93,49 % | 94,93 % |

Mejoras declaradas frente a v2: entre -5,11 y -6,63 puntos porcentuales de WER en FLEURS-200, FLEURS-726, ruido y telefonía, y -1,24 pp en 400 clips de pódcasts no vistos. Frente a Himalaya Whisper Turbo en telefonía: -1,75 pp (IC 95 % [-3,27; -0,30]).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB para los pesos (1,54 B parámetros) más overhead de activaciones y ventana de audio de 30 s; en la práctica, entre 4 y 6 GB en GPU.
- Cuantizaciones GGML: q8_0 y q4_k reducen el uso de memoria por debajo de 2 GB, aptas para CPU y equipos con poca VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 y H100 para despliegue de alto rendimiento en servidor.
- Compatible con GPU de consumo: sí, en RTX 3060/4060 o superiores en FP16, y en equipos sin GPU mediante `whisper.cpp` con cuantización.
- Apple Silicon: soporte MLX verificado (fp16, 8bit, 4bit); rendimiento medido de RTF 0,1040 (9,6× tiempo real) en Apple M5 Max con un clip de 11,88 s.
- Opciones de despliegue: Transformers, `whisper.cpp` (GGML), MLX, y servidores compatibles con la API de inferencia de Hugging Face (`endpoints_compatible`). No se documenta soporte explícito de vLLM ni TGI.
- Latencia y throughput: no disponibles más allá del dato de MLX en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER FLEURS-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NGO ASR v3 | 1,54 B | Ventana Whisper de 30 s | 24,50 % | Apache 2.0 | Hugging Face (Safetensors, GGML, MLX) |
| Himalaya Whisper Turbo | No disponible | Ventana Whisper | 24,97 % | No disponible | No disponible |
| NGO ASR v2 | 809 M | Ventana Whisper | 30,44 % | No disponible | No disponible |
| W2V-BERT 2.0 (1k CTC) | No disponible | No disponible | 41,84 % | No disponible | No disponible |
| OpenAI Whisper large-v3 | 1,54 B | Ventana Whisper de 30 s | 90,17 % | MIT (según el modelo base) | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente publicada.
- Las métricas de pódcasts (10,06 % WER) se calculan frente a pseudo-etiquetas generadas por IndicConformer, no frente a transcripciones humanas, por lo que no son directamente comparables con las métricas de FLEURS o Common Voice.
- El modelo solo soporta nepalí (`ne`); no está entrenado ni evaluado para otros idiomas.
- Riesgo de alucinación y errores en segmentos de audio con ruido extremo, música o hablantes con acentos no representados en el corpus de entrenamiento.
- El WER en telefonía de 8 kHz (29,37 %) sigue siendo alto para aplicaciones críticas; conviene validar en el dominio concreto antes de producción.
- Aunque la licencia es Apache 2.0 y el pipeline de datos excluye ShareAlike y Non-Commercial, el modelo base Whisper large-v3 tiene su propia licencia que debe respetarse en la redistribución.
- El repositorio ocupa 14,3 GB, lo que incluye las exportaciones GGML y MLX además de los Safetensors; hay que prever espacio de almacenamiento.
- No se documentan sesgos específicos más allá de los inherentes a los datos de entrenamiento (predominio de ciertos canales de pódcasts y de Common Voice).
- No hay información sobre latencia o throughput en GPU de servidor (A100/H100), solo en Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio MLX: https://github.com/ml-explore/mlx
