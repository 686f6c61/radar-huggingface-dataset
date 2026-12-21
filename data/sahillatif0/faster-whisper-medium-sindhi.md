# sahillatif0/faster-whisper-medium-sindhi

## Resumen

Faster-whisper-medium-sindhi es un modelo de reconocimiento automático del habla (ASR) para sindhi, derivado de `openai/whisper-medium` (769 millones de parámetros) y convertido a CTranslate2 en precisión FP16 para su uso con la librería `faster-whisper`. Lo publica el usuario `sahillatif0` y su objetivo es transcribir audio hablado en sindhi a escritura perso-árabe (`سنڌي`), preservando caracteres propios de la lengua como `ڪ`, `ڳ`, `ٻ`, `ڏ`, `ڇ`, `ڻ` y `ڱ`. El modelo base de OpenAI obtiene más del 100 % de WER en sindhi y alucina con frecuencia texto en devanagari, jemer o inglés, por lo que este ajuste fino resuelve un problema real de baja disponibilidad de ASR para una lengua de bajos recursos.

El modelo se ha afinado con LoRA (`r=32`, `lora_alpha=64`) sobre módulos de atención y feed-forward, con los pesos fusionados en un checkpoint independiente. El repositorio ocupa 1,5 GB y ofrece pesos CTranslate2 FP16 listos para GPU (`float16`, `int8_float16`) o CPU (`int8`). Con decodificación de 5 haces alcanza un 19,97 % de WER y un 8,60 % de CER en el split de test de `google/fleurs` (`sd_in`), y un 8,22 % de WER en validación de `ai4bharat/Rasa`. Es relevante ahora porque demuestra que un ajuste fino ligero sobre un Whisper medium puede llevar el ASR de una lengua perso-árabe de bajos recursos a cifras utilizables en producción, con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | 769 millones (heredados de `openai/whisper-medium`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (`float16`), `int8_float16`, `int8` |
| Idiomas soportados | sindhi (`sd`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`); el repositorio base ofrece `safetensors` en PyTorch FP16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper medium: un encoder-decoder transformer con 769 millones de parámetros, entrenado originalmente por OpenAI sobre pares audio-texto multilingües. En este caso se parte de `openai/whisper-medium` y se aplica un ajuste fino con LoRA (`r=32`, `lora_alpha=64`, módulos objetivo `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`), cuyos adaptadores se fusionan posteriormente en los pesos finales. Después, el checkpoint se exporta a CTranslate2 en FP16 para reducir latencia y huella de memoria en inferencia.

Los datos de entrenamiento proceden de `google/fleurs` (`sd_in`, 3.443 clips de entrenamiento) y de `ai4bharat/Rasa` (4.500 clips en sindhi transliterados a escritura perso-árabe). No se documenta en la información disponible si hubo fases de RLHF o DPO; el proceso descrito es únicamente ajuste supervisado con LoRA. Como salvaguardas de decodificación se recomienda fijar `language="sd"`, `without_timestamps=True`, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`, parámetros que el autor señala como necesarios para evitar repeticiones, especialmente ante acrónimos en latín incrustados en el audio.

## Capacidades

- Reconocimiento automático del habla en sindhi con salida en escritura perso-árabe (`سنڌي`), preservando las letras específicas del alfabeto sindhi.
- Transcripción de audio de hasta 30 segundos por segmento, con segmentación automática de audio más largo mediante `faster-whisper`.
- Filtrado de voz (VAD) integrado en la librería de inferencia (`vad_filter=True`) para eliminar silencios y ruido no vocal.
- Ejecución en GPU (`float16`, `int8_float16`) y en CPU (`int8`) con el mismo artefacto CTranslate2.
- Decodificación con haz de búsqueda (5 haces en las evaluaciones publicadas) y control de repeticiones mediante `no_repeat_ngram_size` y `repetition_penalty`.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales más allá del audio de entrada.
- Capacidad multilingüe limitada al sindhi; no se documenta soporte fiable para otros idiomas.

## Casos de uso

- Transcripción de emisiones de radio y televisión en sindhi: el modelo se ha evaluado sobre audio de radio no visto con un CER del 5,42 % en FP16, por lo que es adecuado para digitalizar archivos sonoros de medios locales y generar subtítulos o índices de búsqueda.
- Atención al cliente y call centers en sindhi: permite transcribir conversaciones telefónicas para análisis de calidad, detección de temas y generación de resúmenes posteriores, siempre con preprocesado de audio para mitigar el ruido de fondo.
- Subtitulado automático de vídeo en plataformas regionales: la salida en escritura perso-árabe con marcas de tiempo opcionales (aunque el autor recomienda desactivarlas) permite generar pistas de subtítulos para contenido en sindhi.
- Documentación clínica o administrativa dictada: transcripción de notas de voz en sindhi para digitalizar formularios y registros en entornos con poca disponibilidad de ASR para esta lengua.
- Sistemas de búsqueda y archivado de audio: indexación de grabaciones parlamentarias, educativas o judiciales en sindhi para permitir búsquedas por texto sobre el contenido hablado.
- Despliegue en dispositivos de borde o sin GPU: la variante `int8` ocupa 738 MB y funciona en CPU con unos 1,5–2 GB de RAM, lo que permite integrarla en servidores modestos o equipos locales para transcripción offline.
- Investigación en lenguas de bajos recursos: sirve como punto de partida para experimentos de ASR en sindhi y como referencia reproducible con scripts de entrenamiento y evaluación publicados en el repositorio GitHub del autor.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card (no verificados de forma independiente). Todas las métricas usan texto normalizado en perso-árabe sindhi y decodificación con 5 haces.

| Conjunto de evaluacion | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, solo sindhi puro sin latín ni dígitos) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validación retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| `SaUrSiSynth` test con voces no vistas (zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Además, el autor reporta paridad de cuantización en CTranslate2 sobre 25 segundos de radio sindhi no vista: CER del 5,42 % entre PyTorch FP16 y CTranslate2 INT8, y CER del 5,47 % entre CTranslate2 FP16 y CTranslate2 INT8, con inferencia en CPU aproximadamente 2 veces más rápida y la mitad de tamaño de descarga en la versión INT8.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,5–2 GB para los pesos (1,46 GB de descarga) más el overhead de activaciones y buffers de decodificación; en la práctica cabe en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el cuello de botella será la latencia del encoder de audio, no la memoria.
- Cabe en GPU de consumo: sí, en RTX 3050/3060/4060/4090 y en GPUs integradas con suficiente memoria compartida si se usa `int8_float16`.
- Ejecución en CPU: viable con `compute_type="int8"`; la variante `int8` ocupa 738 MB y requiere unos 1,5–2 GB de RAM.
- Opciones de despliegue: `faster-whisper` (CTranslate2) es la vía principal; el repositorio base `sahillatif0/whisper-medium-sindhi` en `safetensors` permite usar `transformers`, vLLM no aplica a ASR, y llama.cpp/Ollama no soportan Whisper en CTranslate2. Para servidores de inferencia se puede envolver `faster-whisper` en un servicio HTTP propio.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que CTranslate2 INT8 en CPU es aproximadamente 2 veces más rápido que FP16 con CER casi idéntico (5,47 % frente a 5,42 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER en sindhi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sahillatif0/faster-whisper-medium-sindhi` (este) | 769 M | Whisper 30 s por segmento | 19,97 % FLEURS `sd_in`; 8,22 % Rasa | CC-BY-4.0 | Hugging Face, CTranslate2 FP16 e INT8 |
| `openai/whisper-medium` | 769 M | Whisper 30 s por segmento | >100 % en sindhi (según el autor) | MIT (modelo original) | Hugging Face, `transformers`, CTranslate2 |
| `sahillatif0/whisper-medium-sindhi` | 769 M | Whisper 30 s por segmento | mismo ajuste, formato PyTorch | CC-BY-4.0 | Hugging Face, `safetensors` FP16 |
| `sahillatif0/faster-whisper-medium-sindhi-int8` | 769 M | Whisper 30 s por segmento | paridad con FP16 (CER 5,47 % en radio) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 (738 MB) |

No se dispone de datos de otros modelos ASR específicos para sindhi en la información proporcionada, por lo que la comparativa se limita a las variantes del propio autor y al modelo base de OpenAI.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión cae de forma notable con ruido de fondo intenso (40,50 % de WER a 5 dB SNR) y con cambio de código rápido entre inglés y sindhi.
- Los acrónimos en latín incrustados en el audio pueden provocar repeticiones si no se aplican las salvaguardas de decodificación (`no_repeat_ngram_size=6`, `without_timestamps=True`, `repetition_penalty=1.05`).
- Riesgo de alucinación en segmentos con silencio, música o audio muy degradado; se recomienda activar `vad_filter=True` y revisar manualmente las transcripciones críticas.
- Soporte limitado al sindhi; no debe usarse como modelo multilingüe general ni para otros idiomas perso-árabes sin validación previa.
- La licencia CC-BY-4.0 permite uso comercial y no comercial con atribución; es obligatorio acreditar al autor y mantener la referencia a la licencia en productos derivados.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; el número de descargas (28) y de likes (0) indica que el modelo es reciente y con poca validación comunitaria.
- La información sobre longitud de contexto y latencia absoluta no está disponible en la documentación publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Repositorio base en PyTorch: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante INT8 para CPU: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Código, scripts de entrenamiento y evaluación: https://github.com/Sahillatif0/sindhi-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo base original: https://huggingface.co/openai/whisper-medium
