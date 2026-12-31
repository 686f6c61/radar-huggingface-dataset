# sahillatif0/whisper-medium-sindhi

## Resumen

Whisper Medium Sindhi es un modelo de reconocimiento automático del habla (ASR) especializado en sindhi, desarrollado por sahillatif0 como un ajuste fino de `openai/whisper-medium`. Su propósito es transcribir audio hablado en sindhi a texto en escritura perso-árabe sindhi (سنڌي), preservando caracteres específicos del idioma como ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ y ڱ. El modelo base de OpenAI puntúa por encima del 100 % de WER en sindhi y tiende a alucinar texto en devanagari, jemer o inglés, por lo que este ajuste cubre un hueco real en ASR para un idioma de bajos recursos.

El modelo tiene 763.857.920 parámetros (aproximadamente 769 M) y se distribuye en formato safetensors FP16 con un tamaño de repositorio de 1,5 GB. Se entrenó mediante LoRA con r=32 y alpha=64 sobre `google/fleurs` (sd_in, 3.443 clips de entrenamiento) y `ai4bharat/Rasa` (4.500 clips transliterados a perso-árabe), y los adaptadores se fusionaron en pesos independientes. Alcanza un 19,97 % de WER y un 8,60 % de CER en el conjunto de test de FLEURS sindhi.

Su relevancia actual radica en que ofrece una alternativa abierta y comercialmente utilizable (CC-BY-4.0) para ASR en sindhi, con variantes cuantizadas en CTranslate2 (FP16 e INT8) que permiten ejecución en CPU con 738 MB de descarga y entre 1,5 y 2 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 (~769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (safetensors); CTranslate2 float16 e int8 en repositorios derivados |
| Idiomas soportados | Sindhi (sd) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (PyTorch FP16); CTranslate2 en variantes faster-whisper |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper medium de OpenAI: un transformer encoder-decoder con 769 M de parámetros orientado a transcripción de audio de hasta 30 segundos por ventana. El ajuste fino se realizó con LoRA (r=32, lora_alpha=64) sobre los módulos `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, y los adaptadores se fusionaron posteriormente en pesos independientes para su uso directo con `transformers`.

Los datos de entrenamiento combinan `google/fleurs` (configuración sd_in, 3.443 clips de entrenamiento) y `ai4bharat/Rasa` (4.500 clips de sindhi transliterados a escritura perso-árabe). La evaluación emplea texto normalizado en perso-árabe sindhi, preservando la distinción entre caracteres como ک (U+06A9) y ڪ (U+06AA), con decodificación de 5 beams. Se aplican guardrails de decodificación: `language="sd"` o `"sindhi"`, `without_timestamps=True`, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`.

## Capacidades

- Transcripción de voz a texto en sindhi con salida en escritura perso-árabe sindhi.
- Preservación de caracteres específicos del sindhi (ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ, ڱ).
- Reconocimiento robusto frente al modelo base: reduce el WER de más del 100 % a 19,97 % en FLEURS sd_in.
- Generalización a voces no vistas (17,50 % de WER en el conjunto SaUrSiSynth zero-shot).
- Ejecución en GPU (FP16) y en CPU mediante las variantes CTranslate2 (int8).
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face `transformers`.
- Soporte de decodificación con beams y parámetros de control de repetición.
- No dispone de capacidades de visión, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de emisiones de radio y boletines informativos en sindhi: el modelo mantiene un CER del 5,42 % en audio de radio no visto de 25 segundos, lo que lo hace adecuado para archivado y subtitulado de contenido broadcast.
- Subtitulado y accesibilidad para medios en sindhi: integrado en un pipeline de `transformers` o `faster-whisper`, permite generar transcripciones sincronizadas de vídeo y audio para plataformas de contenido regional.
- Atención al cliente y centros de llamadas en sindhi: la variante INT8 (738 MB, 1,5–2 GB de RAM) permite desplegar transcripción en servidores CPU sin GPU para registrar y analizar llamadas.
- Investigación lingüística y corpus de bajos recursos: el modelo facilita la creación de corpus transcritos en sindhi para estudios de dialectología, fonética o entrenamiento de modelos posteriores.
- Sistemas de dictado y notas de voz en aplicaciones móviles o de escritorio: la variante CTranslate2 INT8 es viable en dispositivos con recursos limitados para transcribir notas habladas en sindhi.
- Evaluación y benchmarking de ASR para idiomas de bajos recursos: sirve como línea base reproducible (FLEURS sd_in, Rasa, SaUrSiSynth) para comparar futuros modelos en sindhi.
- Pipelines de búsqueda y análisis de audio en archivos históricos: transcripción masiva de grabaciones en sindhi para indexación y recuperación de información.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con decodificación de 5 beams y texto normalizado en perso-árabe sindhi:

| Conjunto de evaluacion | Clips | Base openai/whisper-medium (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| google/fleurs (sd_in test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| google/fleurs (sd_in test, sindhi puro sin latín ni dígitos) | 737 | No disponible | 16,17 % / 5,56 % |
| ai4bharat/Rasa (validación held-out) | 500 | No disponible | 8,22 % / 2,35 % |
| SaUrSiSynth test (voces zero-shot no vistas) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| FLEURS barrido de ruido 100 clips (clean / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (clean) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización CTranslate2 (radio sindhi no visto de 25 s):
- PyTorch FP16 frente a CTranslate2 INT8: CER del 5,42 % (100 % de guion perso-árabe sindhi válido en las tres exportaciones).
- CTranslate2 FP16 frente a CTranslate2 INT8: CER del 5,47 % (inferencia CPU 2× más rápida con la mitad del tamaño de descarga).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5–2 GB en FP16 para los pesos, más overhead de activaciones y audio; se recomienda al menos 3–4 GB de VRAM para GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo cabe holgadamente en GPUs de consumo.
- Ejecución en CPU: viable con la variante `faster-whisper-medium-sindhi-int8` (738 MB de descarga, 1,5–2 GB de RAM) mediante `faster-whisper` con `device="cpu"` y `compute_type="int8"`.
- Opciones de despliegue: Hugging Face `transformers` (pipeline automatic-speech-recognition), `faster-whisper` con CTranslate2 (FP16 o INT8 en GPU, INT8 en CPU). No se mencionan vLLM, Ollama ni TGI para este modelo.
- Latencia y throughput: no se publican cifras concretas; el autor indica que CTranslate2 INT8 es aproximadamente 2× más rápido en CPU que CTranslate2 FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER sindhi (FLEURS sd_in) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-sindhi (este modelo) | 769 M | Ventana Whisper de 30 s | 19,97 % (declarado por el autor) | CC-BY-4.0 | Hugging Face (safetensors y CTranslate2) |
| openai/whisper-medium (base) | 769 M | Ventana Whisper de 30 s | >100 % (según el autor) | MIT (modelo base) | Hugging Face |
| whisper-large-v3 (base) | 1.550 M | Ventana Whisper de 30 s | No disponible para sindhi en la información | MIT (modelo base) | Hugging Face |

No se dispone de datos comparativos con otros modelos específicos de ASR en sindhi en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión se degrada con ruido de fondo intenso (5 dB SNR, con WER del 40,50 %) y con cambio de código rápido entre inglés y sindhi.
- Los acrónimos en latín incrustados pueden provocar repeticiones si no se aplican los guardrails de decodificación; se recomienda mantener `no_repeat_ngram_size=6` y `without_timestamps=True`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index.
- El modelo solo cubre sindhi; no es multilingüe ni soporta otras tareas distintas de ASR.
- Riesgo de alucinación inherente a Whisper en segmentos de silencio o audio ambiguo, aunque reducido frente al modelo base.
- La licencia CC-BY-4.0 permite uso comercial y no comercial con atribución; es necesario cumplir con los términos de atribución.
- No se publican datos sobre sesgos específicos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Variante CTranslate2 INT8: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Código, scripts de entrenamiento y evaluación: https://github.com/Sahillatif0/sindhi-asr
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
