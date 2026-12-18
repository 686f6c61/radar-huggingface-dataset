# Zyphra/zyphra-fusealign-v2

## Resumen

FuseAlign multilingual v2 es un modelo de alineamiento forzado a nivel de palabra (word-level forced aligner) desarrollado por Zyphra. Dado un audio y su transcripcion, predice el inicio y el fin de cada palabra sobre una rejilla de 1 ms, junto con una probabilidad de presencia. Es una reproduccion del trabajo FuseAlign (Vaidya et al., 2026) y no un modelo generativo de texto: su tarea es temporal, no linguistica.

La version v2 parte de v1 (un estudiante ruidoso multilingue entrenado sobre unas 25.000 horas de audio en 73 idiomas) y se ajusta finamente con habla neerlandesa segmentada manualmente del IFA Spoken Language Corpus, fusionandose despues mediante WiSE-FT. El resultado son fronteras de palabra mas cercanas a las etiquetas humanas: en TIMIT, v1 coloca los inicios y finales con un sesgo mediano de +10,5 y +16,6 ms, mientras que v2 lo reduce a +5,3 y +7,5 ms.

El checkpoint pesa 462.270.850 parametros y se distribuye en safetensors (PyTorch) y en dos GGUF (f32 y q8_0), con licencia Apache-2.0. Es relevante porque mejora de forma sustancial la precision a 25 ms frente a v1 y frente a Qwen3-ForcedAligner-0.6B en la mayoria de corpus evaluados, y porque incluye un port en C++/ggml para despliegue local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de alineamiento forzado; incluye encoder de texto Dia y detector de voz Silero VAD en los GGUF) |
| Parametros totales | 462.270.850 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32 (GGUF f32) y q8_0 (matmuls del transformer en Q8_0, resto de tensores Dia en BF16 y el resto en F32) |
| Idiomas soportados | no disponibles en metadatos; el entrenamiento de v1 cubre 73 idiomas y la evaluacion incluye neerlandes, ingles, mandarin, coreano, japones, espanol, portugues, frances, aleman y ruso |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y GGUF (f32 y q8_0) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible. La model card indica que el paquete PyTorch contiene FuseAlign en fp32 junto con el encoder de texto de Dia en bf16, y que los GGUF anaden pesos de Silero VAD (MIT). El modelo produce, por palabra, un inicio y un fin sobre una rejilla de 1 ms y una probabilidad de presencia, y dispone de una cabeza de presencia propia.

El entrenamiento de v1 consistio en 60.000 pasos partiendo del ajuste fino CJK del modelo multilingue, sobre aproximadamente 25.000 horas de audio en 73 idiomas, con etiquetas generadas por un profesor por idioma sobre audio limpio y aprendizaje a partir de audio aumentado. v2 se obtiene ajustando finamente v1 sobre el IFA Spoken Language Corpus v1.0 (habla neerlandesa leida y espontanea segmentada a mano): seis de sus ocho hablantes, 2.824 frases, 33.581 palabras y 3,8 horas, cada una en ambos microfonos, durante 3.000 pasos con batch 16 y tasa de aprendizaje maxima de 3e-5. La fusion se realiza con WiSE-FT: v1 + 0,75 x (fine-tune - v1), conservando la cabeza de presencia de v1. Los otros dos hablantes de IFA quedan reservados como conjunto de test. Ninguna de las dos versiones se entreno con audio de TIMIT ni de Buckeye.

## Capacidades

- Alineamiento forzado a nivel de palabra: devuelve inicio, fin y probabilidad de presencia por palabra sobre una rejilla de 1 ms.
- Alineamiento de formato largo: la model card remite al README de GitHub para el alineamiento de audio de larga duracion.
- Multilingue: v1 se entreno con 73 idiomas; la evaluacion de v2 cubre diez idiomas distintos.
- Integracion con PyTorch via `torch.hub` y el paquete `fusealign_hub` (version 0.2.0 o posterior carga este checkpoint por defecto).
- Despliegue en C++/ggml mediante CLI incluida en el repositorio de GitHub.
- Deteccion de actividad de voz integrada en los GGUF (Silero VAD).
- No es un modelo de generacion de texto ni de reconocimiento de voz: no transcribe audio, requiere la transcripcion como entrada.

## Casos de uso

- Subtitulado y karaoke: dado un audio y su transcripcion, el modelo genera marcas de tiempo por palabra con precision de milisegundos, lo que permite resaltar palabras sincronizadas en reproductores o generar subtitulos con temporizacion fina.
- Segmentacion de corpus para investigacion en fonetica: alinear grabaciones con sus transcripciones permite extraer segmentos por palabra o por unidad para analisis acustico, con la ventaja de que las fronteras de v2 se acercan a las etiquetas manuales (sesgo mediano de +5,3 y +7,5 ms en TIMIT).
- Entrenamiento y evaluacion de modelos de voz: generar etiquetas temporales para audio no anotado y construir conjuntos de datos alineados que alimenten sistemas de TTS, ASR o reconocimiento de emociones.
- Control de calidad de transcripciones: la probabilidad de presencia por palabra permite detectar palabras ausentes o mal colocadas y localizar discrepancias entre el audio y el texto transcrito.
- Edicion de audio basada en texto: al conocer el intervalo exacto de cada palabra, se pueden cortar, sustituir o silenciar fragmentos concretos de una grabacion a partir de su transcripcion.
- Despliegue en dispositivo o servidor sin GPU: la variante GGUF q8_0 ocupa 0,51 GB e incluye VAD, lo que permite ejecutar el alineador en C++/ggml en entornos con recursos limitados.
- Procesado de llamadas y reuniones: alinear transcripciones de conversaciones largas para construir indices temporales navegables o alimentar analitica por turno de palabra.

## Benchmarks y rendimiento

Porcentaje de palabras con una frontera desviada mas de 50 ms (error asimetrico del paper); menor es mejor. v2 y v1 se ejecutan con el paquete PyTorch en CUDA, un clip por forward; Qwen3-ForcedAligner-0.6B con qwen-asr 0.0.6 en bf16 y clips completos.

| Corpus | v2 | v1 | Qwen3-FA |
| --- | ---: | ---: | ---: |
| IFA Dutch (gold, hablantes reservados) | 7,19 | 15,96 | — |
| TIMIT | 7,45 | 7,92 | 20,17 |
| Buckeye | 7,15 | 7,23 | 24,60 |
| Buckeye AlignBench-like | 13,64 | 13,71 | 43,68 |
| AMI-silver | 34,38 | 34,22 | 58,22 |
| TIMIT-long | 7,62 | 8,21 | 20,04 |
| BZNSYP Mandarin (gold) | 15,44 | 15,44 | 28,04 |
| Seoul Corpus Korean (gold) | 18,01 | 22,43 | 33,58 |
| FLEURS Mandarin | 17,34 | 17,97 | 11,06 |
| FLEURS Japanese | 13,97 | 13,34 | 8,38 |
| FLEURS Korean | 6,95 | 7,80 | 11,53 |
| FLEURS Spanish | 8,46 | 15,43 | 11,71 |
| FLEURS Portuguese | 7,16 | 9,20 | 10,24 |
| FLEURS French | 7,24 | 13,34 | 12,35 |
| FLEURS German | 8,62 | 13,99 | 13,91 |
| FLEURS Russian | 8,22 | 10,60 | 11,18 |

Otros datos publicados:

- A 25 ms la mejora es mayor: TIMIT pasa de 51,74 a 26,14 %, Buckeye de 46,28 a 28,85 % e IFA de 51,21 a 22,00 %.
- Una regresion: en BZNSYP las palabras desviadas mas de 300 ms suben del 0,07 % al 0,13 % (de 53 a 99 de 74.826), principalmente palabras con caracteres poco frecuentes colocadas en el hueco de una vecina.
- Las referencias de FLEURS son salida de Montreal Forced Aligner, no etiquetas manuales; el resto de conjuntos gold si estan anotados a mano. Qwen3-FA no incluye el neerlandes entre sus idiomas.
- FA-Bench 2.1, F1 de marcas de tiempo de palabra a 20 ms: 0,503 (v1) frente a 0,699 (v2).
- Nyra Speech Timing, Acc@50ms: Buckeye de 83,3 a 89,2 y TIMIT de 80,6 a 87,2.

## Requisitos de hardware

- VRAM estimada: el safetensors ocupa 1,34 GB (FuseAlign fp32 y encoder Dia bf16) y el GGUF f32 1,35 GB; el GGUF q8_0 ocupa 0,51 GB. La memoria de inferencia real no se especifica, pero el peso de los ficheros marca un minimo del orden de 1,5 GB en fp32 y de unos 0,6 GB en q8_0.
- GPU recomendadas: no se publican recomendaciones concretas. La evaluacion se ejecuto en CUDA con un clip por forward; por tamano, el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPU de datacenter (A100, H100) sin necesidad de paralelismo.
- Cabe en GPU consumer: si, con amplio margen, dado que el checkpoint completo en fp32 ronda 1,34 GB.
- Opciones de despliegue: paquete PyTorch `fusealign_hub` o `torch.hub`, y CLI en C++/ggml con los GGUF f32 y q8_0. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TIMIT, >50 ms) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Zyphra FuseAlign multilingual v2 | 462.270.850 | no disponible | 7,45 % | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Zyphra FuseAlign multilingual v1 | no disponible | no disponible | 7,92 % | Apache-2.0 | Hugging Face (`Zyphra/fusealign`) |
| Qwen3-ForcedAligner-0.6B | 0,6 B (segun nombre) | no disponible | 20,17 % | no disponible | Hugging Face (`Qwen/Qwen3-ForcedAligner-0.6B`) |

En los corpus evaluados, v2 supera a v1 en la mayoria de conjuntos (con la excepcion de AMI-silver y FLEURS japones, donde v1 es ligeramente mejor) y a Qwen3-ForcedAligner-0.6B en todos los corpus salvo FLEURS mandarin y FLEURS japones. Qwen3-FA no declara neerlandes entre sus idiomas, por lo que no hay comparacion en IFA Dutch.

## Limitaciones y advertencias

- Requiere la transcripcion como entrada: no realiza reconocimiento de voz; si el texto no coincide con el audio, la alineacion se degrada.
- La evaluacion en FLEURS usa referencias generadas por Montreal Forced Aligner, no etiquetas humanas, por lo que esos numeros no son directamente comparables con los conjuntos gold.
- Regresion conocida en BZNSYP: las palabras desviadas mas de 300 ms se duplican (de 0,07 % a 0,13 %), en su mayoria palabras con caracteres poco frecuentes colocadas en el hueco de una palabra vecina.
- El ajuste fino de v2 se realizo unicamente con habla neerlandesa del IFA; las mejoras en otros idiomas provienen de la fusion WiSE-FT y no de datos etiquetados especificos de esos idiomas.
- Los GGUF incorporan pesos de Silero VAD (MIT) y el checkpoint incluye el encoder de texto de Dia (Apache-2.0), con lo que la licencia efectiva es la combinacion de las condiciones de esos componentes.
- Los datos de entrenamiento de v2 (IFA Spoken Language Corpus v1.0) estan bajo GNU GPL y son propiedad de Nederlandse Taalunie y R.J.J.H. van Son; la model card afirma que no se incluye audio, etiquetas ni texto de IFA en los ficheros distribuidos.
- No se dispone de informacion sobre sesgos por idioma, acento o dominio mas alla de los corpus evaluados, ni sobre latencia o throughput en produccion.
- No se han publicado datos de contexto maximo ni de comportamiento con audios muy largos fuera de la variante TIMIT-long.

## Enlaces

- Hugging Face: https://huggingface.co/Zyphra/zyphra-fusealign-v2
- Version v1: https://huggingface.co/Zyphra/fusealign
- Repositorio y CLI C++/ggml: https://github.com/Zyphra/fusealign-multilingual
- Paper FuseAlign (Vaidya et al., 2026): https://arxiv.org/abs/2609.33650
- Paper WiSE-FT (Wortsman et al., 2022): https://arxiv.org/abs/2109.01903
- IFA Spoken Language Corpus: https://www.fon.hum.uva.nl/IFA-SpokenLanguageCorpora/IFAcorpus/
- Dataset Buckeye AlignBench-like: https://huggingface.co/datasets/Zyphra/buckeye-alignbench
- Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- FA-Bench: https://github.com/olewave/fa-bench
- Nyra Speech Timing Benchmark: https://github.com/nyrahealth/nyra_speech_timing_benchmark
- Dia-1.6B-0626 (encoder de texto): https://huggingface.co/nari-labs/Dia-1.6B-0626
- Silero VAD: https://github.com/snakers4/silero-vad
