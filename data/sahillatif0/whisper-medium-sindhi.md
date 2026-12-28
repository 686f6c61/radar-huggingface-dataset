# sahillatif0/whisper-medium-sindhi

## Resumen

Whisper Medium Sindhi es un modelo de reconocimiento automático del habla (ASR) especializado en sindhi escrito en alfabeto perso-árabe, desarrollado por el usuario sahillatif0 como un ajuste fino de `openai/whisper-medium` (769 millones de parámetros). Su propósito principal es transcribir audio hablado en sindhi a texto en escritura perso-árabe (`سنڌي`), preservando las letras específicas de este idioma (`ڪ`, `ک`, `ڳ`, `ٻ`, `ڏ`, `ڇ`, `ڻ`, `ڱ`). El modelo base de OpenAI tiene un rendimiento inferior al 100 % de WER en sindhi y produce alucinaciones en devanagari, jemer o inglés; este ajuste reduce el WER en FLEURS a 19,97 % y el CER a 8,60 %.

El modelo tiene relevancia práctica como solución libre para un idioma de bajos recursos, con licencia CC-BY-4.0 que permite uso comercial con atribución. Se ofrece en tres formatos: pesos PyTorch en FP16 para `transformers` (1,46 GB), y dos exportaciones CTranslate2 para `faster-whisper`, una en FP16 y otra en INT8 de 738 MB pensada para CPU o entornos con poca memoria. La arquitectura subyacente es el encoder-decoder transformer de Whisper, ajustado mediante LoRA (r=32, alpha=64) que se fusionó en los pesos finales.

El contexto de la arquitectura de Whisper es de 30 segundos de audio por ventana, y el modelo se ha entrenado con datos de `google/fleurs` y `ai4bharat/Rasa`. Es un modelo de 769 millones de parámetros, tamaño medio dentro de la familia Whisper, que puede ejecutarse en GPU de consumo y, en su variante INT8, en CPU con 1,5–2 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium, ajuste fino con LoRA fusionado) |
| Parametros totales | 763.857.920 (~769 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (arquitectura Whisper) |
| Tipos de cuantizacion | FP16 (safetensors), CTranslate2 FP16 e INT8 |
| Idiomas soportados | Sindhi (sd), con salida en escritura perso-árabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16); CTranslate2 (float16 e int8) en repositorios separados |

## Arquitectura y entrenamiento

Whisper Medium Sindhi parte de `openai/whisper-medium`, un modelo de tipo encoder-decoder transformer con 769 millones de parámetros que procesa audio en ventanas de 30 segundos y genera transcripciones de forma autorregresiva. El ajuste fino se realizó con LoRA de rango 32 y alpha 64, aplicado a los módulos `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, y posteriormente fusionado en los pesos finales para obtener un modelo independiente.

Los datos de entrenamiento proceden de `google/fleurs` (configuración `sd_in`, 3.443 clips de entrenamiento) y de `ai4bharat/Rasa` (4.500 clips en sindhi transliterados al alfabeto perso-árabe). Durante la decodificación se aplican barreras de seguridad: idioma `sd` o `sindhi`, `without_timestamps=True`, `no_repeat_ngram_size=6` y `repetition_penalty=1.05`, orientadas a evitar bucles de repetición y alucinaciones. No se documenta el uso de RLHF ni DPO en el proceso de ajuste.

## Capacidades

- Transcripción de audio hablado en sindhi a texto en escritura perso-árabe (`سنڌي`).
- Preservación de caracteres específicos del sindhi (`ڪ`, `ک`, `ڳ`, `ٻ`, `ڏ`, `ڇ`, `ڻ`, `ڱ`), frente a la confusión de la base de OpenAI que alucina con otras escrituras.
- Decodificación con haz de búsqueda (evaluado con 5-beam) y control de repetición mediante `no_repeat_ngram_size` y `repetition_penalty`.
- Compatibilidad con la librería `transformers` (pipeline `automatic-speech-recognition`) y con `faster-whisper` mediante las exportaciones CTranslate2.
- Ejecución en GPU (FP16) y en CPU (variante INT8 de 738 MB, ~1,5–2 GB de RAM).
- No se documentan capacidades de traducción, reconocimiento de emociones, diarización de hablantes ni vision.

## Casos de uso

- Transcripción de archivos de radio o archivos de noticias en sindhi: el modelo convierte audio a texto perso-árabe y, con `num_beams=5`, `language="sindhi"` y `without_timestamps=True`, mantiene la coherencia en locuciones de broadcast. La variante INT8 permite procesar archivos sin GPU.
- Subtitulado automático de vídeos en sindhi para canales educativos o institucionales: se usa la API de `transformers` con ventanas de 30 segundos y se generan subtítulos en perso-árabe.
- Digitación de entrevistas o notas de voz en sindhi: el modelo permite transcribir grabaciones de campo y reducir la dependencia de transcripción manual en contextos con pocos recursos.
- Búsqueda y archivado de contenido oral sindhi: transcribir archivos de audio a texto permite indexar contenidos para buscadores y sistemas de gestión documental.
- Investigación lingüística sobre sindhi: el modelo genera transcripciones normalizadas que pueden usarse para análisis de texto o construcción de corpus.
- Integración en aplicaciones de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones de idioma sindhi, usando la exportación INT8 en dispositivos sin GPU.
- Evaluación y ajuste posterior: los pesos FP16 en safetensors sirven como punto de partida para nuevos ajustes finos en `transformers`.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y están declarados como no verificados.

| Conjunto de evaluación | Clips | Base `openai/whisper-medium` (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` (`sd_in` test, todos) | 980 | ~100 %+ | 19,97 % / 8,60 % |
| `google/fleurs` (`sd_in` test, solo sindhi puro sin latín ni dígitos) | 737 | — | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validación reservada) | 500 | — | 8,22 % / 2,35 % |
| Voces no vistas `SaUrSiSynth` (zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS (limpio / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (limpio) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Además, en un audio de radio sindhi de 25 segundos no visto: CER de 5,42 % en PyTorch FP16 frente a CTranslate2 INT8, y CER de 5,47 % entre CTranslate2 FP16 e INT8, con el 100 % de la salida en script perso-árabe válido en las tres exportaciones.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5–2 GB en FP16 para los pesos; se recomienda 3–4 GB de VRAM libre para la inferencia con `transformers` en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4090 o superiores; para cargas de producción, A100 o H100 si se procesan lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM. La variante CTranslate2 INT8 de 738 MB funciona en CPU con ~1,5–2 GB de RAM.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` con CTranslate2 (float16/int8_float16 en GPU, int8 en CPU). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no hay cifras publicadas de latencia o throughput, salvo la afirmación de que la variante CTranslate2 INT8 es aproximadamente 2 veces más rápida en CPU que FP16 con la mitad del tamaño de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Medium Sindhi (este) | ~769 M | 30 s de audio | WER 19,97 % en FLEURS `sd_in`; 17,50 % en SaUrSiSynth | CC-BY-4.0 | HF (safetensors + CTranslate2) |
| `openai/whisper-medium` (base) | ~769 M | 30 s de audio | >100 % WER en sindhi; alucina otras escrituras | MIT (modelo base) | HF |
| `faster-whisper-medium-sindhi` / int8 | ~769 M | 30 s de audio | Misma calidad que este (paridad de CER) | CC-BY-4.0 | HF |
| No se han encontrado otros modelos sindhi ASR comparables en la información disponible | — | — | — | — | — |

## Limitaciones y advertencias

- Entrenado principalmente con audio limpio de lectura y estudio; la precisión empeora con ruido de fondo intenso (5 dB SNR, WER 40,50 %).
- El cambio de código rápido entre inglés y sindhi degrada la precisión; los acrónimos en latín pueden provocar repeticiones si no se aplican las barreras de decodificación.
- Riesgo de alucinación en pasajes ambiguos o ruidosos; es necesario mantener `no_repeat_ngram_size=6`, `repetition_penalty=1.05`, `without_timestamps=True` y el idioma forzado a `sindhi`.
- Limitaciones de idioma: solo sinti, no se documentan otros idiomas ni traducción.
- Licencia CC-BY-4.0: uso comercial permitido con atribución; debe conservarse la mención al autor y los términos de la licencia.
- Las métricas declaradas no están verificadas por el Hub (`verified: false`); conviene validar en el conjunto de datos propio antes de producción.
- El conjunto de evaluación de voces no vistas `SaUrSiSynth` puede no representar la variabilidad real de acentos y grabaciones de campo.
- La ventana de contexto es de 30 segundos por segmento, lo que exige trocear audios largos.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Repositorio de código y scripts de entrenamiento: https://github.com/Sahillatif0/sindhi-asr
- Exportación CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Exportación CTranslate2 INT8: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
