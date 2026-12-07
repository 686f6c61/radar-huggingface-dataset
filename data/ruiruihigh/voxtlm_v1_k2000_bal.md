# RuiRuihigh/voxtlm_v1_k2000_Bal

## Resumen

VoxtLM v1 k2000 Bal es un modelo de lenguaje decodificador (decoder-only) que opera conjuntamente sobre texto y unidades discretas de habla, entrenado con la receta VoxtLM de ESPnet sobre el backbone `facebook/opt-350m`. Lo desarrolla el usuario RuiRuihigh y se publica como checkpoint de ESPnet, no como exportación estándar de Transformers. Su propósito es unificar tareas de reconocimiento automático del habla (ASR), generación de unidades de habla para síntesis (TTS) y continuación de texto o de unidades mediante marcadores de tarea, todo dentro de un mismo modelo autorregresivo.

El modelo emplea representaciones de habla extraídas con HuBERT-base (capa 6) y cuantizadas con un codebook k-means de 2.000 entradas. El vocabulario es conjunto: SentencePiece unigram BPE de 10.000 tokens que mezcla texto y unidades discretas. El checkpoint subido (`valid.acc.best.pth`) se resuelve a partir de `18epoch.pth` y se conserva byte a byte de los artefactos de entrenamiento originales, sin reentrenamiento.

Es relevante como pieza de investigación para quienes trabajan en modelos de habla discretos con ESPnet y quieren reproducir o comparar variantes de VoxtLM. Conviene subrayar que los índices del codebook son específicos de esta variante (D_Bal, no `ttskmeans` ni D_3M) y no son intercambiables con otras variantes aunque compartan 2.000 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ESPnet `transformer_opt`) sobre backbone `facebook/opt-350m` |
| Parametros totales | 350M (backbone OPT-350M; total exacto del checkpoint no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint FP en formato ESPnet `.pth`) |
| Idiomas soportados | en (ingles) |
| Licencia | other / opt-license (derivada de Meta OPT) |
| Formato de pesos | `.pth` de ESPnet (no es `safetensors` ni GGUF; no es exportación `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador autorregresivo que toma como base `facebook/opt-350m` y lo adapta mediante la receta `transformer_opt` de ESPnet. La entrada de habla se representa con HuBERT-base en la capa 6, cuantizada con un codebook k-means de 2.000 clusters; texto y unidades de habla comparten un vocabulario BPE unigram de 10.000 tokens. Las tareas (ASR, TTS en unidades, continuación de texto, continuación de habla) se distinguen mediante marcadores de tarea en la secuencia.

El entrenamiento usa el preset D_Bal con datos de LibriSpeech, LibriTTS, VCTK y LibriLight. La configuración registrada incluye optimizador Adam con learning rate 0,0003 y weight decay 0,000001, scheduler WarmupLR con 2.500 pasos de calentamiento, `batch_bins: 10000` con `accum_grad: 20`, 25.000 iteraciones por época, AMP activado y clipping de gradiente 1,0. El checkpoint publicado corresponde a `valid.acc.best.pth` resuelto desde `18epoch.pth`. No se realizó entrenamiento nuevo para esta subida y no se incluyen el estado del optimizador, los datos de entrenamiento ni la descarga del OPT base.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de unidades discretas HuBERT.
- Generación de unidades de habla para TTS (texto a unidades discretas, que después requieren vocoder).
- Continuación de texto autorregresiva.
- Continuación de secuencias de unidades de habla.
- Conmutación entre tareas mediante marcadores de tarea en la secuencia.
- Modelado conjunto texto-habla en un único vocabulario BPE.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no (solo inglés).
- Capacidades especiales (visión, audio de entrada directa, modo thinking): no disponibles.

## Casos de uso

- Investigación en modelos de habla discretos: sirve como punto de partida reproducible para estudiar el paradigma VoxtLM con unidades HuBERT K2000 en ESPnet, comparando variantes D_Bal frente a `ttskmeans` o D_3M.
- Síntesis de voz en pipeline de dos etapas: el modelo genera secuencias de unidades discretas a partir de texto y estas se convierten a波形 mediante el vocoder compatible `hubert_voc_v1Balk2000` (HiFi-GAN discreto entrenado en LJSpeech, salida 16 kHz mono, 50 unidades/s).
- Reconocimiento del habla experimental: uso de la tarea ASR con unidades HuBERT para evaluar la calidad de la cuantización K2000 sobre LibriSpeech/LibriTTS.
- Continuación de texto condicionada por habla: experimentos de modelado conjunto donde el contexto de habla guía la generación textual.
- Benchmarking interno de vocoders y codebooks: al fijar el codebook (SHA256 `2d85de41...506b3d`), permite aislar el efecto del vocoder o del LM en métricas CER/WER y UTMOS22.
- Reproducción de experimentos académicos: el repositorio incluye `config.yaml`, `bpe.model`, `km_2000.mdl` y `checksums.sha256`, lo que facilita la verificación byte a byte de los artefactos.
- Base para fine-tuning en habla en inglés: al derivar de OPT-350M, puede adaptarse a dominios concretos siempre que se respete la licencia OPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se está preparando una comparación nueva sobre las mismas 100 utterances de test de LibriTTS usadas por los modelos Phonological y WavLM, con política de beam 5, maxlen 1200, fallback a greedy y luego a top-p 0,9 con temperatura 1,0, y métricas Whisper large-v3 CER/WER y UTMOS22 strong. Las puntuaciones se añadirán solo tras completarse y verificarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del backbone (350M parámetros) y el repo de 1,3 GB, es esperable que quepa en GPUs consumer, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. El comando de ejemplo usa `--ngpu 1`, sin especificar modelo de GPU.
- ¿Cabe en GPU consumer?: probablemente sí por tamaño, pero no confirmado en la documentación.
- Opciones de despliegue: ESPnet (receta `egs2/voxtlm_v1/lm1_k2000_Bal`, revisión verificada `1cca72076925a63a1c0330d8d108f5cb7ac95907`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no ser una exportación estándar de Transformers.
- Vocoder requerido: `hubert_voc_v1Balk2000` de `RuiRuihigh/ljspeech-discrete-vocoders` (`generator-400000steps.pkl` y `config.yml`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxtLM v1 k2000 Bal (este) | 350M (OPT-350M) | no disponible | ASR + TTS unidades + continuación | opt-license | Hugging Face (ESPnet) |
| Variante `ttskmeans` del mismo autor | 350M (OPT-350M) | no disponible | ASR + TTS unidades | opt-license | Hugging Face |
| Variante D_3M del mismo autor | 350M (OPT-350M) | no disponible | ASR + TTS unidades | opt-license | Hugging Face |
| Modelo Phonological / WavLM (referencias de evaluación) | no disponible | no disponible | ASR + TTS unidades | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo publicado en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Los índices del codebook son específicos de esta variante (D_Bal) y no son intercambiables con `ttskmeans` ni D_3M, aunque todas usen 2.000 entradas.
- No es una exportación estándar de Transformers: requiere ESPnet y la receta correspondiente para la inferencia.
- El estado del optimizador, los datos de entrenamiento y la descarga del OPT base no están incluidos; hay que descargar y cachear `facebook/opt-350m` antes de la inferencia offline.
- Las salidas de unidades de habla deben convertirse de vuelta desde BPE y pasarse por el vocoder compatible; no se debe sustituir por `hubert_voc_v1Balk2000_ttskmeans` ni por un vocoder WavLM/fonológico.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del backbone OPT-350M y de los corpus LibriSpeech/LibriTTS/VCTK/LibriLight.
- Licencia OPT: los pesos derivan de Meta OPT y quedan sujetos a la OPT license; el repositorio no concede derechos adicionales sobre los datos de entrenamiento subyacentes. Verificar compatibilidad con uso comercial antes de producción.
- No se han publicado métricas de calidad (CER/WER, UTMOS22) todavía; la evaluación está pendiente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RuiRuihigh/voxtlm_v1_k2000_Bal
- Receta ESPnet (GitHub): https://github.com/RuiRuihigh/espnet/tree/voxtlm_v1_v2_experiments/egs2/voxtlm_v1/lm1_k2000_Bal
- Vocoder compatible: https://huggingface.co/RuiRuihigh/ljspeech-discrete-vocoders
- Licencia OPT: https://github.com/facebookresearch/metaseq/blob/main/projects/OPT/MODEL_LICENSE.md
- Modelo base: https://huggingface.co/facebook/opt-350m
