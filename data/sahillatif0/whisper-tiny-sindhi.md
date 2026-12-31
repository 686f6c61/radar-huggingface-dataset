# sahillatif0/whisper-tiny-sindhi

## Resumen

`whisper-tiny-sindhi` es un ajuste fino completo de `openai/whisper-tiny` (39 millones de parametros) especializado en reconocimiento automatico del habla (ASR) para sindhi en escritura perso-arabe (سنڌي). Lo publica el usuario `sahillatif0` bajo licencia Apache 2.0 y su proposito es resolver un caso de nicho: el modelo base de Whisper apenas reconoce sindhi (mas del 100 % de WER segun el autor), mientras que este ajuste lo lleva a un 28,93 % de WER en el subconjunto de sindhi puro de FLEURS.

El modelo se disena para inferencia local en entornos muy restringidos: movil, navegador, CPU o como eslabon previo en pipelines de LLM. El repositorio ocupa 0,1 GB y el autor indica tamanos de 79,5 MB en FP16 y 43,9 MB en la variante CTranslate2 INT8, lo que lo hace viable en dispositivos sin GPU.

Su relevancia actual radica en que demuestra que un modelo de 39M de parametros, con un ajuste fino bien dirigido sobre 8.143 clips, puede ofrecer transcripcion utilizable en un idioma de bajos recursos como el sindhi; ademas forma parte de una familia escalonada (tiny, small y medium) que permite elegir el compromiso entre precision y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, `WhisperForConditionalGeneration`) |
| Parametros totales | 37.760.640 (metadatos del Hub; el autor redondea a 39M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | FP16 (79,5 MB) y CTranslate2 INT8 (43,9 MB) en la variante `faster-whisper-tiny-sindhi-int8` |
| Idiomas soportados | sindhi (`sd`, escritura perso-arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); variante en CTranslate2 para faster-whisper |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (full fine-tune) del encoder-decoder de Whisper en su version tiny, entrenado en `float32` con `fp16=True`. El entrenamiento uso 8.143 clips de audio: 3.443 del split `sd_in` de `google/fleurs` (train) mas 4.700 clips verificados en perso-arabe de "Rasa". Los hiperparametros declarados son `lr=5e-5`, planificador coseno de learning rate, `warmup_steps=400`, tamano de batch 16, 10 epocas, dropout de 0,05 y SpecAugment con mascaras de 0,05 sobre frecuencia y tiempo.

El mejor checkpoint se selecciono en el paso 4.750 (9,33 epocas), con 26,47 % de WER y 11,97 % de CER sobre un conjunto de evaluacion de 300 ejemplos. La model card describe el ajuste como "full fine-tune" de los 39M de parametros, sin innovaciones tecnicas adicionales documentadas (no se menciona RLHF, DPO ni decodificacion especulativa). En la practica el modelo conserva la arquitectura y el tokenizer multilingue de Whisper; la especializacion en sindhi proviene exclusivamente del ajuste sobre datos etiquetados en ese idioma.

## Capacidades

- Transcripcion de voz a texto en sindhi (escritura perso-arabe) desde audio a 16 kHz.
- Generacion de transcripciones con beam search (la evaluacion usa 5 beams, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`).
- Integracion nativa con `transformers` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- Uso como modelo de baja latencia en entornos de inferencia restringidos (CPU, movil, navegador) gracias a su tamano de 39M de parametros.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en las etiquetas) y con pipeline `automatic-speech-recognition`.
- No se documentan capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni agentes; el modelo es de un solo idioma y una sola tarea.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en sindhi: el modelo convierte audio de 30 segundos por ventana en texto, adecuado para archivos de video o podcasts que hoy no cuentan con subtitulos automaticos en este idioma.
- Atencion al cliente en sindhi: integradores podrian añadir un paso de ASR antes de enviar la transcripcion a un LLM, permitiendo que usuarios que hablan sindhi interactuen con sistemas de chat sin escribir en un teclado habilitado para ese idioma.
- Notas de voz en aplicaciones moviles: con 43,9 MB en INT8 (variante CTranslate2), el modelo cabe en el aplicativo de un telefono y permite transcribir mensajes de voz localmente sin conexion.
- Archivo y preservacion linguistica: investigadores con corpus de audio en sindhi pueden transcribir grabaciones historicas o etnograficas para construir conjuntos de datos etiquetados.
- Esbozo de subtitulos para revision humana: en flujos de edicion profesional, la transcripcion automatica sirve como primera pasada que un corrector revisa; el 11,38 % de CER en sindhi puro permite reducir a la mitad el tiempo de anotacion manual.
- Pipelines de LLM para accesibilidad: el modelo se situa al inicio de un pipeline de voz a voz, alimentando texto al LLM y este a un TTS como el modelo companion `sahillatif0/sindhi-tts`.
- Deteccion rapida de contenido de audio en servidores de bajo coste: con 39M de parametros y compatibilidad con inferencia en CPU, se pueden procesar lotes de audio en entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metricas no verificadas, `verified: false`):

| Conjunto | WER | CER | Tamano |
|---|---|---|---|
| FLEURS `sd_in` test, todos (`n=980`), 5-beam | 32,86 % | 14,53 % | 980 clips |
| FLEURS `sd_in` test, sindhi puro (`n=737`) | 28,93 % | 11,38 % | 737 clips |
| Conjunto de evaluacion interno (`eval=300`, paso 4.750) | 26,47 % | 11,97 % | 300 clips |

Comparativa publicada por el autor dentro de la familia sindhi:

| Modelo | Parametros | Tamano CT2 INT8 | Sindhi puro (`n=737`) | Todos FLEURS (`n=980`) |
|---|---:|---:|---:|---:|
| `whisper-medium-sindhi` | 769M | 738 MB | 16,17 % WER / 5,56 % CER | 19,97 % WER / 8,60 % CER |
| `whisper-small-sindhi` | 244M | 249,6 MB | 19,44 % WER / 6,88 % CER | 22,48 % WER / 9,12 % CER |
| `whisper-tiny-sindhi` (este modelo) | 39M | 43,9 MB | 28,93 % WER / 11,38 % CER | 32,86 % WER / 14,53 % CER |
| Base `openai/whisper-tiny` | 39M | — | >100 % WER | >100 % WER |

## Requisitos de hardware

- VRAM estimada: del orden de 1-2 GB para inferencia en FP16 con `transformers`, aunque el modelo en si ocupa 79,5 MB; en la variante CTranslate2 INT8, 43,9 MB de disco y consumo de memoria cercano a los cientos de MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe incluso en entornos de CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, sin restricciones practicas (GTX 1060, RTX 3060, RTX 4090, integradas y Apple Silicon).
- Opciones de despliegue: `transformers` con `WhisperForConditionalGeneration`, `faster-whisper` mediante la variante CTranslate2 INT8 (`sahillatif0/faster-whisper-tiny-sindhi-int8`), y pipeline `automatic-speech-recognition` del Hub. Los tags indican compatibilidad con la inferencia de Hugging Face (Inference Endpoints).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo menciona que el modelo esta optimizado para inferencia "ultrarrapida" y de bajo consumo de memoria.
- Audio de entrada: 16 kHz mono, ventanas de 30 segundos (constante de Whisper).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER sindhi puro | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `whisper-tiny-sindhi` | 39M | Ventana de 30 s | 28,93 % | Apache 2.0 | Hugging Face (repo + variante CTranslate2 intent8) |
| `whisper-small-sindhi` | 244M | Ventana de 30 s | 19,44 % | no especifica (mismo autor, familia) | Hugging Face |
| `whisper-medium-sindhi` | 769M | Ventana de 30 s | 16,17 % | no especifica (mismo autor, familia) | Hugging Face |
| `openai/whisper-tiny` (base) | 39M | Ventana de 30 s | >100 % | MIT (Whisper original) | Hugging Face |

## Limitaciones y advertencias

- Precision limitada por el tamano: con 39M de parametros y 28,93 % de WER en sindhi puro, la tasa de errores es alta para dictado de precision; el autor mismo recomienda `whisper-small-sindhi` o `whisper-medium-sindhi` cuando se prioriza la exactitud.
- Los resultados de WER y CER provienen de la model card y estan marcados como no verificados; conviene reproducirlos antes de usarlos en produccion.
- Riesgo de alucinacion: Whisper tiende a inventar texto en fragmentos de silencio o ruido, especialmente en modelos tiny cuando el audio no coincide con la distribucion de entrenamiento.
- Sesgo de dominio: el entrenamiento se basa en FLEURS y en un conjunto no detallado denominado "Rasa"; el rendimiento puede degradarse en acentos no vistos, audio telefónico comprimido o audio con ruido ambiental.
- Solo un idioma: la model card no documenta deteccion de idioma ni transcripcion multilingue; no usar como modelo generico para otros idiomas.
- Audio siempre a 16 kHz y ventanas de 30 s; no hay soporte declarado para audio de larga duracion mas alla del troceado manual o del pipeline de chunking de `transformers`.
- Licencia Apache 2.0: uso comercial permitido con atribucion; no obstante, si se reutiliza el modelo en un servicio, debe cumplirse la licencia del modelo base original (MIT, de OpenAI) y la del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/whisper-tiny-sindhi
- Variante CTranslate2 INT8: https://huggingface.co/sahillatif0/faster-whisper-tiny-sindhi-int8
- Variante Small: https://huggingface.co/sahillatif0/whisper-small-sindhi
- Variante Medium: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Modelo TTS companion: https://huggingface.co/sahillatif0/sindhi-tts
- Repositorio GitHub del autor: https://github.com/Sahillatif0/sindhi-asr
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
