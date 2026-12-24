# RuiRuihigh/voxtlm_v1_k2000_Bal

## Resumen

VoxtLM v1 (variante `lm1_k2000_Bal`) es un modelo de lenguaje decoder-only de tipo speech-text entrenado con la receta VoxtLM de ESPnet sobre el backbone `facebook/opt-350m`. Lo publica el usuario RuiRuihigh en Hugging Face y combina un OPT-350M con unidades de habla discretas extraidas de HuBERT-base (capa 6) mediante un codebook k-means de 2.000 entradas. El modelo resuelve cuatro tareas dentro de un unico espacio de tokens: reconocimiento automatico del habla (ASR), sintesis de habla a nivel de unidades discretas (TTS), continuacion de texto y continuacion de unidades de habla, seleccionables mediante marcadores de tarea.

Es relevante porque demuestra que un LM de texto de tamano pequeno (350M parametros) puede adaptarse a modalidades de voz discretizadas sin aumentar el vocabulario del modelo de forma significativa, usando un vocabulario BPE SentencePiece unigram de 10.000 tokens para texto y unidades. El checkpoint es un artefacto de ESPnet, no una exportacion de Transformers, y requiere un vocoder discreto compatible (`hubert_voc_v1Balk2000`) para producir audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ESPnet `transformer_opt`, backbone `facebook/opt-350m`) |
| Parametros totales | Aproximadamente 350M (backbone OPT-350M); cifra exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | OPT license (licencia "other", derivada de Meta OPT) |
| Formato de pesos | Checkpoint PyTorch de ESPnet (`valid.acc.best.pth`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only basado en OPT-350M implementado en ESPnet (`transformer_opt`). La representacion del habla se obtiene con HuBERT-base en la capa 6 discretizada mediante un codebook k-means de 2.000 entradas. Texto y unidades de habla comparten un vocabulario BPE SentencePiece unigram de 10.000 tokens, lo que permite entrenar un unico LM autorregresivo sobre ambas modalidades con marcadores de tarea para ASR, TTS, continuacion de texto y continuacion de habla.

El entrenamiento sigue el preset D_Bal con datos de LibriSpeech, LibriTTS, VCTK y LibriLight. Se optimiza con Adam, learning rate 0,0003, weight decay 0,000001, scheduler WarmupLR con 2.500 pasos de warmup, `batch_bins: 10000`, `accum_grad: 20`, 25.000 iteraciones por epoca, AMP activado y gradient clipping de 1,0. El checkpoint liberado es `valid.acc.best.pth` resuelto a partir de `18epoch.pth`; no se ha realizado ningun entrenamiento nuevo para esta publicacion. No consta el numero total de tokens vistos ni si hubo RLHF o DPO, que no se mencionan en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles sobre unidades discretas de HuBERT.
- Generacion de unidades de habla a partir de texto (TTS a nivel de unidades, con vocoder externo para waveform).
- Continuacion de texto autorregresiva (modelo de lenguaje textual).
- Continuacion de unidades de habla (modelo de lenguaje sobre unidades discretas).
- Modo mixto de tareas mediante marcadores de tarea dentro del prompt.
- Generacion con beam search, KV caching y maximo de 1.200 tokens en decoding TTS (TRAD-BS).
- Salida de audio a 16 kHz mono con 320 muestras por unidad (50 unidades por segundo) cuando se combina con el vocoder compatible.
- Soporte multimodal solo en texto y habla discreta; sin vision ni audio continuo.

## Casos de uso

- Reconocimiento del habla en ingles offline: el modelo transcribe unidades de HuBERT a texto con un 7,0% de WER en LibriSpeech test-clean, adecuado para pipelines de transcripcion en dispositivos con recursos limitados.
- Sintesis de voz controlada a nivel de unidades: combinado con `hubert_voc_v1Balk2000` permite generar habla sintetica con UTMOS 3,869, util para sistemas de lectura de texto con presupuesto de computo reducido.
- Investigacion en modelos de lenguaje multimodal discreto: el vocabulario compartido de 10.000 tokens BPE permte estudiar como un LM textual pequeno se adapta a unidades discretas de voz.
- Evaluacion de representaciones de habla: los resultados sWUGGY y sBLIMP permiten comparar la calidad fonetica y sintactica de las unidades de HuBERT capa 6.
- Continuacion de unidades de habla para generacion de datos sinteticos: el modelo puede extender secuencias de unidades de habla, util para aumentar corpus de entrenamiento en tareas de voz discretizada.
- Servicio experimental de ASR y TTS en un mismo modelo: con un unico checkpoint y marcadores de tarea se pueden servir las dos funcionalidades, simplificando despliegues de investigacion.
- Pruebas de decoding especulativo o beam search sobre modelos de habla discretos: la receta de ESPnet incluye configuraciones de decoding para TTS con maxlen y TRAD-BS, util en estudios de eficiencia.
- Generacion de habla en dominios con vocoder especifico: cualquier aplicacion que requiera control fino sobre las unidades generadas (prosodia, duracion) puede usar este LM como etapa intermedia.

## Benchmarks y rendimiento

### Modelado de lenguaje y reconocimiento

| Tarea | Metrica | Resultado |
|---|---|---:|
| TextLM | Perplejidad LibriSpeech test | 23,78 |
| TextLM | ZeroSpeech 2021 dev text sWUGGY | 83,06% |
| TextLM | ZeroSpeech 2021 dev text sBLIMP | 68,73% |
| SpeechLM | Perplejidad LibriSpeech test | 30,12 |
| SpeechLM | ZeroSpeech 2021 dev speech sWUGGY | 59,86% |
| SpeechLM | ZeroSpeech 2021 dev speech sBLIMP | 54,17% |
| ASR | WER LibriSpeech test-clean | 7,0% |
| ASR | WER LibriSpeech test-other | 18,0% |
| ASR | WER LibriSpeech pooled test | 12,5% |

### Text-to-speech en 1.000 enunciados de LibriTTS

| Metrica | Resultado |
|---|---:|
| Whisper WER | 4,46% |
| Whisper CER | 2,23% |
| UTMOS | 3,869 |
| Correlacion de F0 | 0,2229 |
| SpeechBERTScore | 0,8118 |

La muestra fija contiene 466 enunciados test-clean y 534 test-other, con beam size 5, maximo de 1.200 tokens generados, KV caching y TRAD-BS. Las transcripciones para WER y CER provienen de Whisper large-v3. La perplejidad se asocia al CLSP evaluation job 1802026 y los scores de ZeroSpeech al job 1802253.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: no disponible; el repo ocupa 1,3 GB, por lo que el checkpoint completo cargado en FP32 rondaria aproximadamente 1,4 GB de pesos, pero no se especifica el overhead.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano (350M) cabe en GPU consumer tipo RTX 3060 o superiores.
- Cabe en GPU consumer: previsiblemente si (tamano de 350M), aunque no hay confirmacion explicita en la informacion.
- Opciones de despliegue: ESPnet (receta `egs2/voxtlm_v1/lm1_k2000_Bal`) y descarga con `huggingface_hub.snapshot_download`. No hay exportaciones a vLLM, llama.cpp, Ollama ni TGI documentadas por ser checkpoint ESPnet.
- Vocoder requerido para TTS: `hubert_voc_v1Balk2000` de RuiRuihigh/ljspeech-discrete-vocoders, sujeto a acceso al repositorio.
- Latencia y throughput: no disponible.
- Dependencia adicional: descargar y cachear `facebook/opt-350m` o apuntar `lm_conf.opt_name` a una instantanea local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxtLM v1 k2000 Bal (este) | ~350M (OPT-350M) | no disponible | ASR WER test-clean 7,0%, test-other 18,0%; perplejidad text 23,78 | OPT license | Hugging Face, ESPnet checkpoint |
| VoxtLM v1 ttskmeans | ~350M (previsible) | no disponible | no disponible | OPT license | variante con codebook especifico; no comparable directamente |
| VoxtLM v1 D_3M | ~350M (previsible) | no disponible | no disponible | OPT license | variable de preset; no comparable directamente |

No hay datos publicados en la informacion proporcionada sobre otros modelos de habla discreta comparables (por ejemplo, SpeechLM o Generative Spoken Language Modeling) que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo es exclusivamente en ingles; no se ha documentado soporte multilingue.
- El codebook k-means de 2.000 entradas es especifico de este checkpoint: los indices no se pueden intercambiar con las variantes `ttskmeans` ni D_3M, aunque tambien tengan 2.000 entradas.
- TTS requiere obligatoriamente el vocoder `hubert_voc_v1Balk2000`; no se debe sustituir por `hubert_voc_v1Balk2000_ttskmeans` ni por un vocoder WavLM o fonologico.
- Es un checkpoint ESPnet y no funciona como `AutoModelForCausalLM` de Transformers; el despliegue en stack de transformers no esta soportado.
- La licencia OPT impone restricciones comerciales: el repositorio no concede derechos adicionales sobre los datos de entrenamiento y las licencias de datasets upstream (LibriSpeech, LibriTTS, VCTK, LibriLight) siguen aplicando.
- El modelo puede alucinar en la transcripcion o la generacion de habla, como cualquier LM autorregresivo; la perplejidad de SpeechLM (30,12) es sustancialmente peor que la de TextLM (23,78).
- La correlacion de F0 en TTS es baja (0,2229), lo que indica poca fidelidad prosodica en el pitch generado.
- No hay datos sobre longitud de contexto efectiva, cuantizacion soportada ni throughput, por lo que la planificacion de produccion requiere medir en el propio entorno.
- El repo se publico en diciembre de 2026 con 0 descargas y 0 likes; no hay comunidad ni soporte asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RuiRuihigh/voxtlm_v1_k2000_Bal
- Vocoder compatible: https://huggingface.co/RuiRuihigh/ljspeech-discrete-vocoders
- Receta ESPnet (revision verificada `1cca72076925a63a1c0330d8d108f5cb7ac95907`): https://github.com/RuiRuihigh/espnet/tree/voxtlm_v1_v2_experiments/egs2/voxtlm_v1/lm1_k2000_Bal
- Licencia OPT: https://github.com/facebookresearch/metaseq/blob/main/projects/OPT/MODEL_LICENSE.md
- Modelo base: https://huggingface.co/facebook/opt-350m
