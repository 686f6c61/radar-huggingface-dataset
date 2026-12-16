# sivasub987/kiku-asr-teacher-175m

## Resumen

Kiku ASR teacher `zip259_all` 175M es un modelo de reconocimiento automatico del habla (ASR) basado en Zipformer transducer, publicado por el usuario sivasub987 dentro del proyecto Kiku. No es un modelo entrenado desde cero: es un fine-tune de X-ASR-zh-en (Apache-2.0) al que se extendio el vocabulario a 12.006 piezas y se continuo el entrenamiento sobre un corpus mixto de 5.906.071 cortes y 12.196,17 horas de audio.

El modelo se publica exclusivamente como profesor offline para experimentos de destilacion, no como reconocedor desplegable. Su relevancia es documental y de investigacion: permite reproducir la referencia detras de los resultados de 9,33 % WER (256 cortes de Part 6) y 10,25 % WER (panel completo de 3.684 cortes) que se usan en los experimentos de destilacion de Kiku.

El repositorio contiene unicamente pesos, configuracion, tokenizador y benchmarks; no incluye audio, transcripciones ni el estudiante entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer en streaming, submuestreo 4x, log-mel de 80 dimensiones, RNN-T podado, sin cabeza CTC |
| Parametros totales | 175.825.388 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de chunks dinamica con left-context masking durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms, ta, zh, yue, nan |
| Licencia | other (research-preview) |
| Formato de pesos | PyTorch (`model.pt`, state dict `model_avg`) |

## Arquitectura y entrenamiento

El modelo es un Zipformer transducer con seis stacks de dimensiones de encoder `192, 256, 512, 768, 512, 256` y numero de capas por stack `2, 2, 4, 5, 4, 2`. El decoder y el joiner tienen dimension 512, y el vocabulario es de 12.006 piezas con tokenizador SentencePiece (`bpe.model` + `tokens.txt` + `extension.json`). Usa submuestreo 4x sobre caracteristicas log-mel de 80 dimensiones y RNN-T podado, sin cabeza CTC.

El entrenamiento parte de los pesos de X-ASR-zh-en (Apache-2.0) y continua con la receta de fine-tune de X-ASR, `base_lr` 0,00225, con enmascarado dinamico de chunk y left-context. El roster de entrenamiento registrado por el checkpoint suma 5.906.071 cortes y 12.196,17 horas e incluye LibriSpeech, GigaSpeech, NSC6/MNSC, Sidon SG/MY, datos de YouTube malasio etiquetados por profesor, corpus de tamil y malayo (IndicVoices, Kathbath, Shrutilipi, SpringInX, Vaani, Zhagaram, Emilia malayo/tamil) y voz sintetica Maya2 TTS en tamil y tanglish. El checkpoint es `zip259_all/checkpoint-892000.pt`.

## Capacidades

- Reconocimiento automatico del habla offline en modo greedy full-context.
- Transcripcion en ingles, malayo, tamil, mandarin, cantonés y hokkien (nan).
- Soporte multilingue con un unico tokenizador de 12.006 piezas.
- Streaming nativo por la arquitectura Zipformer transducer, aunque los benchmarks publicados son offline.
- Funcion como profesor offline para generacion de etiquetas y destilacion de caracteristicas suaves.
- No dispone de tool calling, function calling, modo thinking, vision ni audio generativo.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Generacion de etiquetas pseudo-reales para destilacion: el modelo puede transcribir corpus no etiquetados en ingles y malayo para producir etiquetas de profesor que entrenen un estudiante mas pequeno, aprovechando su WER de 4,11 % en LibriSpeech test-clean.
- Destilacion de caracteristicas suaves offline: al exponer el state dict completo y la configuracion del encoder, permite extraer representaciones intermedias para entrenar un estudiante desde cero sin depender de etiquetas duras.
- Referencia de reproducibilidad en investigacion: los ficheros `benchmarks/teacher_bench.json` y `receipts/teacher_provenance.json` permiten verificar hashes, conteo de parametros y resultados WER/CER en paneles concretos.
- Estudio de ASR multilingue en el sudeste asiatico: util para analizar el comportamiento de un transducer Zipformer sobre malayo, tamil, mandarin, cantonés y hokkien con un mismo vocabulario.
- Analisis de brechas por idioma: los resultados publicados (4,11 % en ingles frente a 44,40 % en tamil o 60,26 % CER en hokkien) sirven para disenar estrategias de aumento de datos o ajuste fino por lengua.
- Base para experimentos de extension de vocabulario: el tokenizador de 12.006 piezas y el `extension.json` documentan como se amplio el vocabulario original de X-ASR-zh-en, util como plantilla para otros fine-tunes.

## Benchmarks y rendimiento

Protocolo: decodificacion greedy full-context sobre el mismo orden PCM/cut que el harness de Kiku (`eval_bench258.py`), WER/CER brutos con `score_bench258.py` (NFKC casefold, puntuacion eliminada, espacios colapsados, sin limpieza por LLM). Los paneles son reutilizados, no tests independientes nuevos.

| Panel | Clips | Metrica | Profesor |
|---|---:|---|---:|
| `nsc_part6_test_refined` (slice de 256 clips) | 256 | WER | 9,33 % |
| `nsc_part6_test_refined` (completo) | 3.684 | WER | 10,25 % |
| `librispeech_test_clean` | 2.620 | WER | 4,11 % |
| `mnsc_valid` | 1.500 | WER | 24,43 % |
| `sasrbench` | 3.747 | WER | 19,80 % |
| `fleurs_ms_my_test` | 749 | WER | 14,94 % |
| `fleurs_ta_in_test` | 591 | WER / PER | 44,40 % / 44,39 % |
| `fleurs_cmn_hans_cn_test` | 945 | CER | 23,76 % |
| `fleurs_yue_hant_hk_test` | 819 | CER | 32,21 % |
| `hokkien_held` | 323 | CER | 60,26 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 175,8 M de parametros en fp32 el state dict ocupa aproximadamente 0,7 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: requiere codigo compatible con X-ASR/icefall Zipformer (no incluido en el repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiku ASR teacher `zip259_all` 175M | 175,8 M | no disponible | 4,11 % WER LibriSpeech test-clean; 10,25 % WER Part 6 | research-preview | Hugging Face |
| X-ASR-zh-en (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face / icefall |
| Whisper large-v3 | 1.550 M | 30 s por ventana | no disponible en esta ficha | MIT | OpenAI / Hugging Face |
| Zipformer base de icefall | no disponible | no disponible | no disponible | Apache-2.0 | icefall/k2 |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; el modelo solo se compara internamente con el estudiante de Kiku, cuyos resultados no se publican en este repositorio.

## Limitaciones y advertencias

- No es un reconocedor listo para produccion: el propio autor indica que no cumple los objetivos de calidad y que es solo un profesor offline.
- Rendimiento muy desigual por idioma: fuerte en ingles y malayo, debil en tamil (44,40 % WER), mandarin (23,76 % CER), cantonés (32,21 % CER) y hokkien (60,26 % CER).
- Los paneles de benchmark son reutilizados y no tests independientes; no se han completado auditorias de independencia de hablante/sesion, solapamiento ni cambios de idioma.
- El roster de entrenamiento mezcla datos reales, etiquetados por profesor y sinteticos, por lo que no es una linea base limpia solo con datos reales.
- La licencia es `other` con nombre `research-preview`: no se autoriza explicitamente el uso comercial y las condiciones concretas no estan detalladas en la informacion disponible.
- Los pesos requieren codigo compatible con X-ASR/icefall Zipformer y el tokenizador de 12.006 piezas; no cargan con el tokenizador de 4.000 piezas del estudiante.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones e inserciones en la transcripcion.
- El repositorio no incluye audio, transcripciones ni datos de entrenamiento, por lo que la reproducibilidad del entrenamiento es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/kiku-asr-teacher-175m
- X-ASR (modelo base, Apache-2.0): no disponible en la informacion proporcionada
- icefall/k2 (framework Zipformer): no disponible en la informacion proporcionada
- Ficheros internos del repo: `teacher-175m/model.pt`, `teacher-175m/config.json`, `teacher-175m/tokenizer/`, `benchmarks/teacher_bench.json`, `benchmarks/teacher_bench.md`, `receipts/teacher_provenance.json`, `NOTICE.md`
