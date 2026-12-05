# wellCh4n/lyric-aligner

## Resumen

LyricAligner es un modelo neuronal especializado en la alineacion forzada de letra cantada sobre notas melodicas vocales transcritas. Desarrollado por el usuario wellCh4n y publicado en Hugging Face bajo licencia Apache 2.0, resuelve un problema muy concreto dentro del campo de la recuperacion de informacion musical (MIR): asignar cada token de letra (caracteres chinos mandarin y palabras en ingles) a la nota vocal que le corresponde en el tiempo, gestionando fenomenos musicales complejos como la rearticulacion sobre la misma altura, las silabas aspiradas o no afinadas, las continuaciones de melisma y los tramos de canto no reconocidos.

El modelo combina un refinador de notas vocales (`VocalNoteRefiner`, basado en convoluciones 1D y una BiGRU a 100 Hz) con un emparejador acustico (`AcousticNoteLyricMatcher`, un transformer de tres capas con atencion cruzada bidireccional y cabezas contextuales de NULL/SKIP), rematado por un decodificador Viterbi monotonico exacto con prior temporal grueso. El conjunto pesa solo 6,77 millones de parametros (25,84 MiB en safetensors), lo que lo hace extremadamente ligero para su tarea.

Su relevancia actual radica en que ofrece alineacion de letra a nivel de nota con robustez frente a condiciones degradadas (sangrado de acompanamiento, fusiones de notas, jitter de fronteras), con resultados superiores al 96 % de precision nota-caracter en benchmarks de canto como GTSinger-CN, Opencpop y M4Singer, y con soporte de inferencia sin caracteristicas acusticas (fallback cero-acustico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VocalNoteRefiner (1D-ResConv a 100 Hz + BiGRU) + AcousticNoteLyricMatcher (transformer de 3 capas Dual-Stream Pre-LN, d_model=256, nhead=8, atencion cruzada bidireccional, cabezas NULL/SKIP + Viterbi monotonico exacto) |
| Parametros totales | 6.769.062 (6,77 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de notas y tokens, no texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32, 25,84 MiB) |
| Idiomas soportados | Mandarin (caracteres) e ingles (aproximado); vocabulario fonetico de 58 tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo custom, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura se divide en dos modulos. El primero, `VocalNoteRefiner`, opera sobre curvas acusticas a 100 Hz (hop de 10 ms) mediante convoluciones residuales 1D y una BiGRU, y propone candidatos de division de notas y de recuperacion de notas aspiradas. El segundo, `AcousticNoteLyricMatcher`, es un transformer de tres capas con pre-normalizacion y doble flujo que aplica atencion cruzada bidireccional entre la representacion de notas y la de tokens de letra, con `d_model=256` y 8 cabezas. Sobre sus salidas actuan cabezas contextuales que predicen emparejamientos NULL (token sin nota) y SKIP (nota sin token), y un decodificador Viterbi monotonico exacto que impone monotonia estricta con un prior temporal grueso y una puerta de rollback de candidatos.

El vocabulario fonetico consta de 58 tokens para mandarin e ingles aproximado, con reglas G2P especificas para canto (por ejemplo, `谁 -> sh+ei`, `哦 -> ou`) y 18 caracteristicas de contraste consonante/final. El modelo acepta entradas opcionales: log-posteriores foneticos a 10 ms (`[58, T]`), probabilidades de frontera, cinco canales DSP (RMS en dB normalizado, derivada de RMS, flux espectral, ratio de alta frecuencia y ZCR), pista F0 de RMVPE, rejilla de pulsos y audio a 16 kHz. Dispone de un modo de fallback cero-acustico cuando no se dispone de estas caracteristicas.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la evaluacion se realizo sobre particiones no vistas de GTSinger-CN, Opencpop y M4Singer.

## Capacidades

- Alineacion forzada de letra cantada a nivel de nota, con resolucion temporal de 10 ms.
- Manejo de rearticulacion sobre la misma altura (same-pitch split) mediante el refinador de notas.
- Recuperacion de silabas aspiradas o no afinadas (breathy/unpitched) usando F0 y periodicidad.
- Gestion de continuaciones de melisma (slur) y de tramos de canto no reconocidos.
- Prediccion de tokens NULL (letra sin nota asignada) y SKIP (nota sin letra), util para rechazar ecos de estribillo y ad-libs finales.
- Soporte de mandarin (caracteres) e ingles aproximado a traves del vocabulario fonetico y reglas G2P especificas de canto.
- Funcionamiento con o sin caracteristicas acusticas (fallback cero-acustico).
- API programatica `align_notes` con parametros ajustables (`skip_bias`, `time_prior_weight`, `time_prior_tol`, `use_refiner`).
- No es un modelo generativo de texto ni soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Subtitulado karaoke automatico: el modelo asigna cada caracter de la letra a su nota vocal con precision de decimas de segundo, lo que permite generar resaltados sincronizados por silaba en reproductores de karaoke.
- Produccion musical y edicion vocal: dado un MIDI vocal transcrito y la letra, el alineador identifica que nota corresponde a cada silaba, facilitando el ajuste de pitch y la cuantizacion en el DAW.
- Entrenamiento de modelos de sintesis de canto (SVS): la alineacion nota-letra de alta precision sirve como etiquetado automatico para construir corpus de canto con pares texto-melodia.
- Investigacion en MIR: evaluacion y benchmarking de sistemas de transcripcion vocal, ya que el modelo tolera fusiones de notas, jitter de fronteras y sangrado de acompanamiento.
- Limpieza de transcripciones de canto: el rechazo de ecos de estribillo y ad-libs finales (NULL F1 de hasta 97,06 % en Opencpop) permite filtrar tokens espurios en letras automaticas.
- Herramientas de accesibilidad musical: generacion de letras sincronizadas para personas con discapacidad auditiva que siguen la melodia, con resolucion de 10 ms.
- Analisis de repertorio: alineacion masiva de catalogos de canciones para estudiar correspondencias entre metrica lirica y estructura melodica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre particiones no vistas (condiciones limpia, degradada y con inicio vocal + degradada):

| Dataset | Condicion | Note-Char Acc | Char F1 (±50 ms) | Char F1 (±80 ms) | Slur F1 | Same-Pitch Split F1 (±50 ms) | Breathy Recovery F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| GTSinger-CN | Clean | 98,00 % | 93,12 % | 96,53 % | 83,39 % | 61,73 % | 47,84 % |
| GTSinger-CN | Degraded | 97,75 % | 92,73 % | 96,21 % | 82,89 % | 59,84 % | 48,10 % |
| GTSinger-CN | Vowel-Onset + Degraded | 96,71 % | 91,74 % | 95,64 % | 81,19 % | 64,40 % | 47,92 % |
| Opencpop | Clean | 98,93 % | 95,29 % | 98,32 % | 59,51 % | 31,72 % | 47,62 % |
| Opencpop | Degraded | 98,98 % | 95,47 % | 98,71 % | 59,51 % | 36,98 % | 47,62 % |
| Opencpop | Vowel-Onset + Degraded | 99,32 % | 94,43 % | 98,65 % | 55,32 % | 38,59 % | 50,48 % |
| M4Singer | Clean | 98,19 % | 93,63 % | 97,41 % | 86,29 % | 67,99 % | 50,88 % |
| M4Singer | Degraded | 97,65 % | 92,74 % | 96,56 % | 85,20 % | 65,36 % | 50,31 % |
| M4Singer | Vowel-Onset + Degraded | 96,24 % | 91,39 % | 95,25 % | 81,67 % | 63,90 % | 41,90 % |

Pruebas de estres de rechazo (modelo puro, sin prior temporal):

| Dataset | Condicion de estres | Note-Char Acc | Char F1 (±80 ms) | NULL F1 |
|---|---|---:|---:|---:|
| GTSinger-CN | Eco de estribillo corto + degradado | 96,78 % | 95,92 % | 80,33 % |
| GTSinger-CN | Ad-lib final + degradado | 96,83 % | 96,26 % | 92,99 % |
| Opencpop | Eco de estribillo corto + degradado | 98,55 % | 98,23 % | 95,24 % |
| Opencpop | Ad-lib final + degradado | 98,14 % | 98,34 % | 97,06 % |
| M4Singer | Eco de estribillo corto + degradado | 97,03 % | 96,32 % | 85,12 % |
| M4Singer | Ad-lib final + degradado | 96,72 % | 96,15 % | 93,81 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en FP32 (25,84 MiB de safetensors) mas los tensores intermedios de las curvas acusticas; no requiere cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para audios de pocos minutos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es un LLM y no encaja en esos motores).
- Latencia y throughput: no disponibles en la informacion proporcionada; dado su tamano (6,77 M de parametros), se espera inferencia en milisegundos por cancion en GPU y en decimas de segundo en CPU.

## Comparativa con modelos similares

No se dispone de datos de comparacion directa con otros alineadores de letra en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LyricAligner | 6,77 M | Transformer + Viterbi monotonico | Mandarin, ingles aprox. | Apache 2.0 | Hugging Face |
| Alternativas MIR (p. ej. CTC-based aligners) | no disponible | CTC / HMM | no disponible | no disponible | no disponible |

No disponible informacion sobre benchmarks cruzados con herramientas como Montreal Forced Aligner, WhisperX o alineadores especificos de canto.

## Limitaciones y advertencias

- El soporte de idiomas se limita a mandarin (caracteres) e ingles aproximado; no se documenta cobertura de otras lenguas.
- El vocabulario fonetico de 58 tokens y las reglas G2P estan disenados para canto en mandarin e ingles; el rendimiento fuera de ese dominio no esta evaluado.
- La recuperacion de silabas aspiradas (Breathy Recovery F1) se situa en torno al 42-51 %, claramente por debajo del resto de metricas; es el punto mas debil del modelo.
- La division sobre la misma altura (Same-Pitch Split F1) es baja en Opencpop (31-39 %), lo que indica dificultad para separar rearticulaciones en ese corpus.
- Riesgo de alucinacion de alineaciones: al ser un modelo discriminativo con decodificacion Viterbi, puede forzar emparejamientos erroneos cuando la letra de entrada no coincide con el audio; el parametro `skip_bias` permite mitigarlo.
- Requiere caracteristicas acusticas opcionales (F0, DSP, log-posteriores) para maximo rendimiento; el fallback cero-acustico degrada la calidad.
- El modelo no es generativo ni conversacional; no debe usarse para tareas de texto, codigo o razonamiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las licencias de los datasets de entrenamiento subyacentes (GTSinger, Opencpop, M4Singer) si se redistribuyen derivados.
- El uso de `trust_remote_code=True` implica ejecutar codigo del autor; auditar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wellCh4n/lyric-aligner
- Dataset GTSinger (referencia de evaluacion): no disponible en la informacion proporcionada
- Dataset Opencpop (referencia de evaluacion): no disponible en la informacion proporcionada
- Dataset M4Singer (referencia de evaluacion): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
