# nl1cs/vi-asr-2b

## Resumen

Vi-ASR-2B es un modelo de reconocimiento automático del habla (ASR) bilingüe vietnamita-inglés desarrollado por el usuario nl1cs, afinado a partir de CohereLabs/cohere-transcribe-2.0. Está orientado a transcripción verbatim con especial énfasis en code-switching denso entre vietnamita e inglés, un escenario frecuente en contextos reales de Vietnam pero mal cubierto por los sistemas ASR convencionales.

Con 2.147.268.983 parámetros (4,29 GB en BF16), combina un encoder Conformer de 48 capas y dimensión 1280 con un decoder Transformer de 8 capas y dimensión 1024. Se distribuye en safetensors dentro del ecosistema transformers, es compatible con AutoProcessor y AutoModelForSpeechSeq2Seq, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que el autor reporta resultados de WER que sitúan al modelo en primera posición en su benchmark interno de 14 conjuntos de prueba (31.363 enunciados) frente a sistemas como eliana-asr-2.0-vi, mai-transcribe-2, cohere-transcribe-2.0, elevenlabs-scribe-v2 y gemini-3.5-transcribe, además de un WER medio de 3,40% en el Open ASR Leaderboard de Hugging Face para vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (48 capas, 1280 de dimensión) + decoder Transformer (8 capas, 1024 de dimensión); seq2seq de speech |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados por el autor; pesos publicados en BF16 |
| Idiomas soportados | vietnamita (vi) e inglés (en), con code-switching vi-en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo Conformer para la parte acústica y Transformer para la parte lingüística. El encoder tiene 48 capas Conformer con dimensión de modelo 1280 y el decoder 8 capas Transformer con dimensión 1024, sumando 2.147.268.983 parámetros. El checkpoint pesa exactamente 4.294.767.502 bytes en BF16 y se distribuye en un único archivo model.safetensors.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens o horas de audio, la composición del dataset ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específicas. El modelo deriva de un fine-tune de CohereLabs/cohere-transcribe-2.0, y la model card destaca como innovación práctica el diseño de prompt de transcripción con modo verbatim y gestión de chunks de audio (audio_chunk_index), así como la capacidad de mantener calidad en code-switching denso sin LM externo en decodificación greedy.

## Capacidades

- Reconocimiento automático del habla en vietnamita e inglés, incluyendo audio con alternancia de idiomas dentro de una misma frase.
- Decodificación greedy (num_beams=1) y búsqueda por haces (beam-4 documentado).
- Modo de transcripción verbatim y control de idioma ("vi" o modo automático "auto").
- Gestión de audio por chunks mediante el índice devuelto por el procesador.
- Compatible con la API estándar de transformers para speech-to-text (AutoProcessor + AutoModelForSpeechSeq2Seq).
- Funciona sin LM externo en decodificación greedy, según los benchmarks reportados.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones bilingües vietnamita-inglés: el modelo procesa audio con saltos de idioma dentro de la misma intervención y devuelve texto verbatim, lo que resulta adecuado para actas donde no se puede normalizar el contenido.
- Subtitulado y transcripción de contenido audiovisual para creadores vietnamitas que mezclan inglés técnico en sus videos: el WER reportado de 3,15% en code-switching denso lo hace viable para producción de subtítulos.
- Atención al cliente en centros de llamadas de Vietnam: la decodificación greedy con 0 salidas vacías en el benchmark real-world evita transcripciones perdidas en segmentos cortos (MCV ≤3,5 s, WER 4,64%).
- Documentación clínica: el conjunto vietmed del benchmark obtiene 11,66–12,00% de WER, lo que permite usarlo como borrador de transcripción asistida por un revisor humano en entornos médicos.
- Procesamiento de audio con acentos regionales: el modelo reporta 1,80% de WER en la categoría regional_accents del test wild_hard_test, útil para plataformas que atienden a usuarios de distintas regiones de Vietnam.
- Pipelines de ASR en entornos con ruido: 3,50% de WER en categoría noisy_realworld, apto para grabaciones de campo o entornos no controlados.
- Despliegue en servidores propios con transformers y GPU consumer o profesional, ya que el modelo cabe en cuantización BF16 en GPUs de 24 GB o superiores y no requiere servicios en la nube.

## Benchmarks y rendimiento

### Benchmark interno vi-asr-bench (14 conjuntos, 31.363 enunciados, WER % en decodificación offline sin LM externo)

| Modelo | Decode | bud500 | cv17 | fleurs | giga2 | lsvsc | phoab | vimd | vivos | Group A ↓ | vietmed | domain | massive | Group B ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nl1cs/vi-asr-2b | greedy (b=1) | 1,31 | 4,01 | 3,95 | 5,63 | 5,00 | 0,78 | 6,29 | 3,65 | 3,83 | 12,00 | 20,34 | 5,29 | 12,54 |
| nl1cs/vi-asr-2b | beam-4 (b=4) | 1,29 | 4,02 | 2,71 | 5,54 | 4,95 | 0,76 | 6,18 | 3,54 | 3,62 | 11,66 | 19,75 | 5,12 | 12,18 |
| eliana-asr-2.0-vi | greedy | 1,39 | 4,85 | 4,72 | 6,51 | 4,36 | 0,82 | 6,88 | 3,99 | 4,19 | 11,58 | 24,48 | 7,13 | 14,40 |
| mai-transcribe-2 | cloud | 1,43 | 6,88 | 2,62 | 4,75 | 5,34 | 0,76 | 8,49 | 3,70 | 4,25 | 12,62 | 22,41 | 6,41 | 13,81 |
| cohere-transcribe-2.0 | greedy | 3,43 | 5,52 | 2,78 | 5,49 | 5,63 | 0,77 | 8,14 | 4,04 | 4,47 | 11,59 | 22,74 | 6,42 | 13,58 |
| elevenlabs-scribe-v2 | cloud | 5,97 | 9,02 | 2,64 | 5,13 | 5,59 | 0,98 | 9,97 | 4,55 | 5,48 | 13,41 | 27,42 | 8,54 | 16,45 |
| gemini-3.5-transcribe | cloud | 6,19 | 17,51 | 3,03 | 5,77 | 5,52 | 1,57 | 8,80 | 7,90 | 7,04 | 13,08 | 29,20 | 10,66 | 17,65 |

Intervalos de confianza apareados al 95% (cluster-bootstrap, 10.000 remuestreos, seed 20261123) reportados por el autor:

- Greedy vs. eliana-asr-2.0-vi: Group A -0,36 [-0,56, -0,05]; Group B -1,85 [-2,28, -1,48].
- Greedy vs. mai-transcribe-2: Group A -0,42 [-0,67, -0,10]; Group B -1,27 [-1,85, -0,78].
- Beam-4 vs. eliana-asr-2.0-vi: Group A -0,57 [-0,67, -0,46]; Group B -2,22 [-2,66, -1,87].
- Beam-4 vs. cohere-transcribe-2.0: Group A -0,85 [-1,05, -0,69]; Group B -1,41 [-2,97, -0,50].

### Open ASR Leaderboard de Hugging Face (vietnamita)

| Modo | FLEURS WER ↓ | MCV WER ↓ | HF Avg ↓ | MCV ≤3,5s | Salidas vacías |
|---|---:|---:|---:|---:|---:|
| vi, b=1 | 3,92% | 4,09% | 4,00% | 4,67% | 0 |
| auto, b=1 | 3,95% | 4,07% | 4,01% | 4,64% | 0 |
| vi, b=4 | 2,71% | 4,10% | 3,40% | 4,96% | 0 |
| auto, b=4 | 2,69% | 4,11% | 3,40% | 4,90% | 0 |

### wild_hard_test (328 clips, code-switching vi-en real)

- Greedy (b=1): 3,21% WER global; dense_code_switch 3,15%; regional_accents 1,80%; noisy_realworld 3,50%; 0 salidas vacías.
- Beam-4 (b=4): 3,20% WER global.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan 4,29 GB; con overhead de activaciones, caché y procesador de audio, el modelo requiere previsiblemente entre 6 y 10 GB de VRAM en GPUs modernas, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para producción; cualquier GPU con al menos 12 GB de VRAM puede servir para inferencia puntual según tamaño de batch.
- Compatibilidad con GPU consumer: encaja en RTX 3090, RTX 4090 y RTX 4080 por tamaño de pesos; no se publican datos de latencia por GPU.
- Opciones de despliegue: transformers (AutoProcessor + AutoModelForSpeechSeq2Seq) y endpoints_compatible según los tags del Hub. No se menciona soporte verificado de vLLM, llama.cpp o Ollama, dado que es un modelo seq2seq de audio y no un LLM de texto puro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Group A ↓ | Group B ↓ |
|---|---|---:|---|---|---:|---:|
| nl1cs/vi-asr-2b | 2,15B | no disponible | vi, en (code-switching) | Apache 2.0 | 3,83 (greedy) / 3,62 (b=4) | 12,54 / 12,18 |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | no disponible | no disponible | 4,47 | 13,58 |
| eliana-asr-2.0-vi | no disponible | no disponible | vi | no disponible | 4,19 | 14,40 |
| mai-transcribe-2 (cloud) | no disponible | no disponible | vi | no disponible | 4,25 | 13,81 |
| gemini-3.5-transcribe (cloud) | no disponible | no disponible | multilingüe | no disponible | 7,04 | 17,65 |

La ficha también menciona un modelo complementario más pequeño del mismo autor, nl1cs/vi-asr-nano, con 523M en BF16 (297 MB en cuantización W4), recogido en la model card.

## Limitaciones y advertencias

- No se documentan análisis de sesgo demográfico ni de rendimiento por género o grupo social.
- El modelo puede producir alucinaciones en segmentos muy cortos, ruidosos o con música, aunque el autor reporta 0 salidas vacías en los conjuntos publicados.
- El ámbito lingüístico se limita a vietnamita e inglés; no hay evidencia de calidad en otros idiomas.
- La longitud máxima de audio procesable no está documentada; el uso recomendado por chunks puede fragmentar discursos largos.
- Todos los benchmarks son reportados y ejecutados por el autor del modelo; conviene validarlos en datos propios antes de producción.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales, siempre que se mantengan los avisos de la licencia.
- La versión publicada no incluye pesos cuantizados oficiales (GGUF, AWQ, GPTQ); las cuantizaciones deberán generarse localmente.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, y se creó el 28 de diciembre de 2026, por lo que la comunidad aún no ha auditado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/nl1cs/vi-asr-2b
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo complementario móvil: https://huggingface.co/nl1cs/vi-asr-nano
