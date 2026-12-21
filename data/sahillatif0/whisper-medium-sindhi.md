# sahillatif0/whisper-medium-sindhi

## Resumen

Whisper Medium Sindhi es un modelo de reconocimiento automático del habla (ASR) especializado en sindhi, desarrollado por sahillatif0 mediante ajuste fino de `openai/whisper-medium`. Su propósito es transcribir audio hablado en sindhi a texto en escritura persoárabe sindhi (سنڌي), un caso de uso históricamente mal cubierto por los modelos multilingües de Whisper, que sobre este idioma superan el 100 % de WER y producen alucinaciones en devanagari, jemer o inglés.

El modelo parte de la arquitectura encoder-decoder Transformer de Whisper Medium (769 M parámetros) y se ha adaptado con LoRA (r=32, alpha=64) sobre las proyecciones de atención y las capas feed-forward, con los pesos fusionados en un checkpoint estándar de `transformers` en FP16. El resultado es un modelo de 763,8 M parámetros con pesos en `safetensors` de 1,46 GB, licencia CC-BY-4.0 y soporte nativo de la pipeline `automatic-speech-recognition` de Hugging Face.

Su relevancia radica en que reduce el WER en el split de test de FLEURS sindhi (`sd_in`) hasta el 19,97 % (CER del 8,60 %), frente a más del 100 % del modelo base, y mantiene un 17,50 % de WER sobre voces no vistas del corpus SaUrSiSynth. Además, el autor publica variantes en CTranslate2 (FP16 e INT8) para despliegue en CPU y GPU con `faster-whisper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.857.920 (769 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (safetensors); CTranslate2 float16 e int8 en repositorios derivados |
| Idiomas soportados | Sindhi (`sd`), salida en escritura persoárabe sindhi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (PyTorch, FP16); CTranslate2 en los repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder-decoder Transformer con atención estándar, entrenado originalmente por OpenAI para transcripción y traducción multilingüe sobre audio de 30 segundos. El ajuste fino se realizó con LoRA de rango 32 y alpha 64 sobre los módulos `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, y los adaptadores se fusionaron en los pesos finales, de modo que la inferencia no requiere cargar LoRA por separado.

Los datos de entrenamiento proceden de `google/fleurs` (configuración `sd_in`, 3.443 clips de entrenamiento) y de `ai4bharat/Rasa` (4.500 clips en sindhi transliterados a escritura persoárabe). No se especifica el número total de tokens de audio ni si hubo etapas de RLHF o DPO; el ajuste se presenta como supervisado sobre pares audio-transcripción. Como salvaguardas de decodificación, la model card recomienda fijar `language="sd"` o `"sindhi"`, `without_timestamps=True`, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`, parámetros que evitan bucles de repetición con acrónimos en latín.

## Capacidades

- Transcripción de voz en sindhi a texto en escritura persoárabe, preservando caracteres específicos del idioma (ڪ, ک, ڳ, ٻ, ڏ, ڇ, ڻ, ڱ).
- Reconocimiento automático del habla con decodificación por haz (5 beams en las evaluaciones publicadas).
- Funcionamiento sobre audio de hasta 30 segundos por ventana, con la posibilidad de segmentar audios más largos mediante la pipeline de `transformers`.
- Inferencia en GPU con FP16 y en CPU mediante las variantes CTranslate2 (float16 o int8).
- Compatibilidad con la pipeline `automatic-speech-recognition` de Hugging Face y con `faster-whisper`.
- No dispone de visión, audio generativo, tool calling ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de radios y boletines informativos en sindhi: el modelo se ha validado sobre un clip de radio de 25 segundos con voces no vistas, obteniendo un CER del 5,42 % en FP16 y del 5,47 % en INT8, lo que lo hace adecuado para digitalizar archivo sonoro de medios en sindhi.
- Subtitulado y accesibilidad para contenido audiovisual en sindhi: la pipeline de `transformers` permite generar transcripciones con `without_timestamps=True` para alimentar sistemas de subtítulos o índices de búsqueda.
- Atención al cliente y centros de llamadas en sindhi: el modelo puede transcribir grabaciones de llamadas para su posterior análisis, clasificación o archivado, con la ventaja de que la variante INT8 cabe en 1,5-2 GB de RAM y puede desplegarse en servidores sin GPU.
- Investigación lingüística y corpus de bajo recursos: al preservar grafemas sindhi diferenciados (ک frente a ڪ), sirve para construir corpus anotados y estudios fonéticos o morfológicos sobre sindhi.
- Integración en aplicaciones móviles o de borde: la variante `faster-whisper-medium-sindhi-int8` (738 MB) permite transcripción local en dispositivos con poca memoria, sin depender de servicios en la nube.
- Evaluación y benchmarking de ASR en lenguas de Pakistán: el modelo y sus scripts de evaluación publicados en GitHub permiten reproducir métricas sobre FLEURS y Rasa y comparar futuros ajustes finos.
- Preprocesado para pipelines de traducción o resumen: las transcripciones en persoárabe sindhi pueden alimentar modelos de traducción sindhi-inglés o sindhi-urdu en flujos documentales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub), con decodificación de 5 beams y texto normalizado en persoárabe sindhi:

| Split de evaluacion | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, sindhi puro sin latín ni dígitos) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validación retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| SaUrSiSynth (voces no vistas, zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| FLEURS, barrido de ruido (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización en CTranslate2 sobre un clip de radio sindhi de 25 segundos con voces no vistas: CER del 5,42 % entre PyTorch FP16 y CTranslate2 INT8, y CER del 5,47 % entre CTranslate2 FP16 e INT8, con un 100 % de salida en escritura persoárabe válida en las tres exportaciones. La variante INT8 es aproximadamente 2 veces más rápida en CPU y ocupa la mitad del espacio de descarga.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 1,5-2 GB de pesos más overhead de activaciones y decodificación; en la práctica, entre 3 y 4 GB de VRAM para audio de 30 segundos con 5 beams.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100, H100 o L4 para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más en FP16; la variante INT8 de CTranslate2 funciona en CPU con 1,5-2 GB de RAM.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` con CTranslate2 (float16, int8_float16 o int8), y los repositorios derivados `sahillatif0/faster-whisper-medium-sindhi` y `sahillatif0/faster-whisper-medium-sindhi-int8`. No se mencionan integraciones con vLLM, TGI ni Ollama, que no son habituales para Whisper.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que la variante INT8 de CTranslate2 es unas 2 veces más rápida en CPU que la FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en FLEURS sindhi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sahillatif0/whisper-medium-sindhi` | 769 M | 30 s por ventana | 19,97 % (test `sd_in`) | CC-BY-4.0 | Hugging Face, `transformers`, CTranslate2 |
| `openai/whisper-medium` (base) | 769 M | 30 s por ventana | >100 % en sindhi | MIT (modelo original) | Hugging Face, `transformers` |
| `openai/whisper-large-v3` | 1.550 M | 30 s por ventana | no disponible en la información | MIT (modelo original) | Hugging Face, `transformers` |
| `ai4bharat/indicwav2vec` u otros ASR índicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: el ajuste fino reduce el WER de más del 100 % a aproximadamente el 20 % en FLEURS sindhi y elimina las alucinaciones en devanagari y jemer descritas por el autor. No se han publicado comparaciones con Whisper Large v3 ni con modelos ASR específicos para lenguas índicas en la información disponible.

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión cae con ruido de fondo intenso (WER del 40,50 % a 5 dB SNR) y con cambio de código rápido entre inglés y sindhi.
- Los acrónimos en alfabeto latino pueden provocar repeticiones si no se aplican las salvaguardas de decodificación (`no_repeat_ngram_size=6`, `without_timestamps=True`).
- Solo cubre sindhi; no es un modelo multilingüe y no debe usarse para otros idiomas sin un ajuste adicional.
- La salida se limita a escritura persoárabe sindhi; no genera transcripciones en devanagari ni en alfabeto latino.
- Riesgo de alucinación en segmentos de silencio o audio muy degradado, comportamiento heredado de la familia Whisper.
- Licencia CC-BY-4.0: permite uso comercial y no comercial con atribución; es necesario citar al autor y respetar los términos de los datasets de origen (`google/fleurs` y `ai4bharat/Rasa`).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index del Hub; conviene reproducirlos antes de usarlos como referencia en producción.
- No se documentan sesgos demográficos ni evaluación por género o acento; el corpus de evaluación es limitado (980 clips en FLEURS, 269 en SaUrSiSynth).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Variante CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Variante CTranslate2 INT8: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Repositorio de código, entrenamiento y evaluación: https://github.com/Sahillatif0/sindhi-asr
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
