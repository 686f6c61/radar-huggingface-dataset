# sahillatif0/faster-whisper-medium-sindhi-int8

## Resumen

`sahillatif0/faster-whisper-medium-sindhi-int8` es una adaptación cuantizada a INT8 del modelo de reconocimiento automático del habla `whisper-medium` de OpenAI, ajustada específicamente para transcribir voz en sindhi y emitir texto en escritura perso-árabe sindhi (`سنڌي`). Lo publica el desarrollador independiente sahillatif0 y se distribuye en formato CTranslate2 para su uso con la librería `faster-whisper`.

La relevancia del modelo radica en que el `whisper-medium` original obtiene cifras de WER superiores al 100 % en sindhi y alucina con frecuencia texto en devanagari, jemer o inglés. Tras un ajuste con LoRA sobre datos de FLEURS y Rasa, esta versión alcanza un 19,97 % de WER y un 8,60 % de CER en el test `sd_in` de FLEURS, con 769 millones de parámetros de arquitectura base y una ventana de contexto de audio propia de Whisper.

El repositorio pesa 738 MB gracias a la cuantización INT8, lo que permite ejecutar la transcripción en CPU con un consumo de RAM estimado de 1,5 a 2 GB. Se publica bajo licencia CC-BY-4.0, compatible con uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), exportado a CTranslate2 |
| Parametros totales | 769 millones (modelo base `openai/whisper-medium`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio estandar de Whisper medium) |
| Tipos de cuantizacion | INT8 (este repositorio); Float16 disponible en el repositorio hermano `faster-whisper-medium-sindhi`; FP16 en safetensors en `whisper-medium-sindhi` |
| Idiomas soportados | Sindhi (`sd`), con salida forzada en escritura perso-árabe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (INT8); 738 MB de tamano de repositorio |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder de 769 millones de parámetros especializado en reconocimiento de voz. El ajuste se realizó mediante LoRA con rango 32, `lora_alpha=64` y modulos objetivo `q_proj`, `v_proj`, `k_proj`, `out_proj`, `fc1` y `fc2`, y los adaptadores se fusionaron en pesos independientes antes de la exportación a CTranslate2. Posteriormente se aplicó cuantización INT8 para la versión publicada en este repositorio.

Los datos de entrenamiento proceden de `google/fleurs` (configuración `sd_in`, 3443 clips de entrenamiento) y de `ai4bharat/Rasa` (4500 clips en sindhi transliterados a escritura perso-árabe). La model card recomienda guardrails de decodificación: forzar `language="sd"`, desactivar timestamps (`without_timestamps=True`), fijar `no_repeat_ngram_size=6` y `repetition_penalty=1.05` para evitar repeticiones con acrónimos en latín. La evaluación se realizó con decodificación por haz de 5 y normalización de texto que preserva caracteres sindhi específicos como `ک` (U+06A9) frente a `ڪ` (U+06AA).

## Capacidades

- Reconocimiento automático del habla en sindhi con salida en escritura perso-árabe, preservando caracteres propios como `ڪ`, `ک`, `ڳ`, `ٻ`, `ڏ`, `ڇ`, `ڻ` y `ڱ`.
- Transcripción de audio limpio de estudio o lectura, con tasas de error significativamente menores que el modelo base de Whisper.
- Inferencia en CPU con baja huella de memoria mediante CTranslate2 INT8.
- Compatibilidad con `faster-whisper` y sus opciones de VAD (`vad_filter=True`) y gestión de repeticiones.
- Capacidad de transcribir voces no vistas en entrenamiento (evaluación zero-shot sobre voces sintéticas de SaUrSiSynth).
- No se documenta soporte explícito de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Subtitulado y transcripción de archivos de audio en sindhi para medios de comunicación o archivos regionales: el modelo procesa audio en CPU con 1,5–2 GB de RAM, lo que permite desplegarlo en servidores modestos sin GPU.
- Digitalización de contenido radiofónico antiguo en sindhi: con `vad_filter=True` y los guardrails de decodificación, se pueden transcribir grabaciones de emisoras pakistaníes con un CER del 8,60 % en FLEURS y del 5,42–5,47 % en radio no vista según la model card.
- Generación de subtítulos para plataformas de vídeo de bajo presupuesto: el peso de 738 MB permite incluirlo en contenedores ligeros o entornos de borde con presupuesto de memoria reducido.
- Investigación en ASR de bajos recursos: el modelo sirve como punto de partida para estudios comparativos o para fine-tuning adicional sobre dominios específicos del sindhi.
- Integración en aplicaciones móviles o de escritorio con transcripción offline: la exportación CTranslate2 INT8 está pensada para despliegue en CPU y latencia razonable en equipos sin GPU.
- Evaluación y benchmarking en escritura perso-árabe: útil para proyectos que necesitan una línea base funcional en sindhi frente a los más de 100 % de WER del Whisper medium original.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (decodificación por haz de 5, texto normalizado):

| Conjunto de evaluacion | Clips | Whisper medium base (WER / CER) | Este modelo (WER / CER) |
|---|---:|---:|---:|
| `google/fleurs` `sd_in` test (todos) | 980 | ~100 %+ / no disponible | 19,97 % / 8,60 % |
| `google/fleurs` `sd_in` test (solo sindhi puro, sin latino/digitos) | 737 | no disponible | 16,17 % / 5,56 % |
| `ai4bharat/Rasa` (validacion retenida) | 500 | no disponible | 8,22 % / 2,35 % |
| SaUrSiSynth test (voces zero-shot) | 269 | 101,25 % / 90,45 % | 17,50 % / 8,79 % |
| Barrido de ruido FLEURS (clean / 15 dB / 10 dB / 5 dB SNR) | 100 | 100,53 % (clean) | 26,03 % / 29,19 % / 33,35 % / 40,50 % |

Paridad de cuantización sobre 25 s de radio sindhi no vista: CER de 5,42 % para PyTorch FP16 frente a 5,47 % para CTranslate2 INT8, con inferencia aproximadamente 2 veces más rápida en CPU y la mitad del tamano de descarga para la versión INT8.

## Requisitos de hardware

- VRAM estimada: no requerida para la versión INT8 en CPU; la model card indica unos 1,5–2 GB de RAM en modo CPU con `compute_type="int8"`.
- GPU recomendadas: no especificadas en la información; el repositorio está optimizado para CPU. La versión FP16 del repositorio hermano permite ejecución en GPU mediante `faster-whisper` con `float16` o `int8_float16`.
- Cabida en GPU de consumo: no documentado específicamente; al ser un modelo de 769 M de parámetros, la versión FP16 (1,46 GB) cabe en tarjetas de consumo con al menos 2–3 GB de VRAM disponibles.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (documentado); la versión safetensors es compatible con `transformers`.
- Latencia y throughput: la model card indica que la versión CTranslate2 INT8 es unas 2 veces más rápida en CPU que la FP16 sobre el mismo hardware, sin cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | WER en sindhi |
|---|---|---|---|---|
| `sahillatif0/faster-whisper-medium-sindhi-int8` | 769 M | CTranslate2 INT8 (738 MB) | CC-BY-4.0 | 19,97 % (FLEURS `sd_in`) |
| `sahillatif0/whisper-medium-sindhi` | 769 M | PyTorch safetensors FP16 (1,46 GB) | CC-BY-4.0 | Mismo ajuste, sin cuantizar |
| `sahillatif0/faster-whisper-medium-sindhi` | 769 M | CTranslate2 FP16 (1,46 GB) | CC-BY-4.0 | Mismo ajuste, FP16 |
| `openai/whisper-medium` | 769 M | PyTorch safetensors | MIT (modelo base) | ~100 %+ (FLEURS `sd_in`, según la model card) |

No se ha identificado en la información proporcionada ningún otro modelo ASR específico para sindhi con el que comparar directamente.

## Limitaciones y advertencias

- Entrenado principalmente con audio de estudio y lectura limpia; la precisión cae con ruido intenso (WER del 40,50 % a 5 dB SNR) y con code-switching rápido entre inglés y sindhi.
- Los acrónimos incrustados en latín pueden provocar repeticiones si no se aplican los guardrails de decodificación; se recomienda mantener `no_repeat_ngram_size=6` y `without_timestamps=True`.
- Al forzar la decodificación en sindhi, el habla en otros idiomas (hindi, urdu) puede transcribirse incorrectamente como sindhi.
- Los resultados de benchmarks son declarados por el autor sin verificación independiente (marcados como `verified: false` en el `model-index`).
- El modelo está orientado a una única tarea (ASR en sindhi); no se documentan capacidades de traducción, razonamiento ni diálogo.
- No se ha publicado información sobre sesgos específicos del modelo.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución.

## Enlaces

- Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Repositorio de código y scripts de entrenamiento y evaluación: https://github.com/Sahillatif0/sindhi-asr
- Versión PyTorch FP16: https://huggingface.co/sahillatif0/whisper-medium-sindhi
- Versión CTranslate2 FP16: https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi
- Dataset de evaluación FLEURS: `google/fleurs` (configuración `sd_in`)
- Dataset de entrenamiento Rasa: `ai4bharat/Rasa`
