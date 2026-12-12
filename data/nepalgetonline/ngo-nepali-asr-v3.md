# nepalgetonline/ngo-nepali-asr-v3

## Resumen

ngo-nepali-asr-v3 es un modelo de reconocimiento automático del habla (ASR) especializado en nepalí, desarrollado por el usuario nepalgetonline y publicado bajo licencia Apache-2.0. Se trata de un ajuste fino (fine-tune) del modelo openai/whisper-large-v3 completo, manteniendo sus 32 capas de encoder y 32 de decoder, con un total de 1.543.490.560 parámetros. El objetivo es resolver la baja calidad del ASR genérico en nepalí: Whisper-large-v3 sin ajustar obtiene un WER del 90,17% en FLEURS nepalí, lo que lo hace prácticamente inutilizable para este idioma.

El modelo se entrena sobre 584,678 horas de audio nepalí auditado en licencias (289.760 clips), incluyendo 117,063 horas de pódcasts de Nepal con licencias CC-BY-3.0/4.0. Incorpora aumentación de ruido rosa (35%) y de códec telefónico mu-law a 8 kHz (25%), lo que mejora el rendimiento en condiciones reales de telefonía y audio degradado. Su relevancia actual radica en que ofrece un rendimiento sustancialmente mejor que alternativas como Himalaya Whisper Turbo y W2V-BERT 2.0 en las suites evaluadas, con una licencia permisiva que facilita el uso comercial.

El modelo se distribuye con un conjunto completo de exportaciones listas para producción: safetensors en fp16 para transformers, GGML para whisper.cpp (f16, q8_0, q4_k) y MLX para Apple Silicon (fp16, 8bit, 4bit). Esto lo convierte en una opción práctica para despliegue tanto en servidores con GPU como en hardware de consumo y Macs con chip Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 32 capas encoder + 32 capas decoder |
| Parametros totales | 1.543.490.560 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16 (safetensors), GGML f16/q8_0/q4_k, MLX fp16/8bit/4bit |
| Idiomas soportados | Nepalí (ne) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGML (whisper.cpp), MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Whisper-large-v3 de OpenAI, un transformer encoder-decoder con 32 capas en cada bloque y 1,54B de parámetros. Se entrena sobre un corpus de 584,678 horas (289.760 clips) de audio nepalí con licencias auditadas: IndicVoices (CC-BY-4.0), Rasa (CC-BY-4.0), Common Voice 22 (CC0-1.0) y 460 vídeos de YouTube con licencias CC-BY-3.0/4.0. El pipeline de auditoría descarta explícitamente datos con licencias ShareAlike (OpenSLR-43/54) y Non-Commercial, y verifica que no haya solapamiento con el texto de test de FLEURS.

El entrenamiento incorpora aumentación de ruido rosa al 35%, aumentación de códec telefónico mu-law a 8 kHz al 25% y un peso 3× para los pódcasts de Nepal. También se aplica normalización de texto nepalí (ITN) solo durante el entrenamiento. El modelo incluye exportaciones verificadas para whisper.cpp y MLX; en Apple M5 Max se midió un RTF de 0,1040 (9,6× tiempo real) sobre un clip de 11,88 s de FLEURS nepalí.

## Capacidades

- Reconocimiento automático del habla en nepalí (transcripción de audio a texto en escritura devanagari).
- Robustez ante ruido: entrenado con aumentación de ruido rosa y evaluado en condiciones de 10-14 dB.
- Robustez telefónica: entrenado con códec mu-law a 8 kHz, con WER del 29,37% en telefonía.
- Transcripción de pódcasts y audio de canales de YouTube (WER del 10,06% en 3.438 clips de pódcasts no vistos).
- Soporte de decodificación greedy Seq2Seq con language="ne" y task="transcribe".
- Exportaciones listas para whisper.cpp (GGML) y Apple MLX, incluyendo cuantizaciones de 4 y 8 bits.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- Capacidad multilingüe limitada al nepalí; no se declaran otros idiomas.

## Casos de uso

- Transcripción de pódcasts nepalíes: el modelo logra un WER del 10,06% y CER del 3,39% en 3.438 clips de pódcasts no vistos, lo que lo hace adecuado para generar transcripciones automáticas de programas de audio de larga duración.
- Subtitulado de vídeo en nepalí: con un WER del 25,84% en FLEURS-726, puede emplearse para generar subtítulos aproximados en contenido de YouTube y plataformas similares, con revisión humana posterior.
- Atención al cliente telefónica: el entrenamiento con códec mu-law a 8 kHz y el WER del 29,37% en telefonía permiten transcribir llamadas de centros de soporte en nepalí para análisis de calidad o generación de actas.
- Investigación lingüística y corpus: la licencia Apache-2.0 y las exportaciones en safetensors facilitan su uso en proyectos académicos de procesamiento del nepalí y construcción de corpus anotados.
- Despliegue en dispositivos Apple: las exportaciones MLX (fp16, 8bit, 4bit) con RTF de 0,1040 en M5 Max permiten transcripción en tiempo real o casi real en portátiles Mac sin GPU dedicada.
- Integración en pipelines de transcripción con whisper.cpp: las cuantizaciones GGML (f16, q8_0, q4_k) permiten ejecutar el modelo en CPU y en hardware de consumo, reduciendo costes de infraestructura frente a servidores GPU.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en contenido en nepalí, aprovechando la robustez ante ruido y telefonía.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en las suites de evaluación:

| Modelo | FLEURS-200 WER | Noisy WER | 8kHz Phone WER | FLEURS-726 WER | Podcasts 400 WER | FLEURS-200 CER |
|---|---:|---:|---:|---:|---:|---:|
| ngo-nepali-asr-v3 (1,54B) | 24,50% | 27,12% | 29,37% | 25,84% | 10,27% | 8,20% |
| Himalaya Whisper Turbo | 24,97% | 27,67% | 31,12% | 26,13% | 9,92% | 9,22% |
| ngo-nepali-asr-v2 (809M) | 30,44% | 33,73% | 36,01% | 30,98% | 11,48% | 10,57% |
| W2V-BERT 2.0 (1k CTC) | 41,84% | 44,90% | 51,12% | 40,19% | 28,83% | 12,76% |
| OpenAI Whisper v3 | 90,17% | 93,49% | 94,93% | 89,99% | 94,11% | 25,58% |

Resultados adicionales del modelo en splits held-out:

| Split | Clips | WER | CER |
|---|---:|---:|---:|
| Nepal Podcasts (completo) | 3.438 | 10,06% | 3,39% |
| FLEURS-726 | 726 | 25,84% | 8,36% |

El autor declara mejoras estadísticamente significativas frente a v2 (de -5,11 pp a -6,63 pp de WER) y frente a Himalaya en telefonía 8 kHz (-1,75 pp, IC 95% [-3,27, -0,30] pp).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB para los pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y memoria del runtime; en la práctica se recomienda al menos 6-8 GB de VRAM para fp16.
- Cuantización q8_0 (GGML): aproximadamente 1,6 GB de pesos; q4_k: aproximadamente 0,9 GB.
- GPU recomendadas: A100, H100, RTX 4090, RTX 3090 para fp16 en servidores; RTX 3060 (12 GB) o superior para fp16 en consumo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con fp16; en GPUs con 4-6 GB es preferible usar cuantizaciones GGML q8_0 o q4_k.
- Opciones de despliegue: transformers (safetensors fp16), whisper.cpp (GGML f16/q8_0/q4_k), Apple MLX (fp16/8bit/4bit).
- Latencia y throughput: RTF de 0,1040 (9,6× tiempo real) medido en Apple M5 Max con MLX sobre un clip de 11,88 s. No se dispone de datos de throughput en GPU CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLEURS-200 WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ngo-nepali-asr-v3 | 1,54B | No disponible (ventanas de 30 s) | 24,50% | Apache-2.0 | Hugging Face, whisper.cpp, MLX |
| Himalaya Whisper Turbo | No disponible | No disponible | 24,97% | No disponible | No disponible |
| ngo-nepali-asr-v2 | 809M | No disponible | 30,44% | Apache-2.0 (presumible) | Hugging Face |
| W2V-BERT 2.0 (1k CTC) | No disponible | No disponible | 41,84% | No disponible | No disponible |
| OpenAI Whisper v3 | 1,54B | Ventanas de 30 s | 90,17% | MIT (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el corpus se compone de fuentes con licencias permisivas (IndicVoices, Rasa, Common Voice, YouTube CC-BY), lo que puede infrarrepresentar variedades dialectales o registros no presentes en esas fuentes.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto que no corresponde al audio en segmentos con silencio, ruido extremo o audio musical.
- Limitaciones de idioma: solo soporta nepalí; no se declaran capacidades multilingües y el modelo base Whisper no se usa aquí para otros idiomas.
- Limitaciones de contexto: Whisper procesa ventanas de 30 s; para audio largo es necesario segmentar y gestionar la continuidad entre ventanas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que el corpus de entrenamiento excluye licencias ShareAlike y Non-Commercial; conviene revisar el archivo NOTICE para atribuciones de datasets.
- Caveat para producción: los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index); el WER del 24,50% en FLEURS-200 sigue siendo alto para aplicaciones de transcripción crítica sin revisión humana.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Apple MLX: https://github.com/ml-explore/mlx
