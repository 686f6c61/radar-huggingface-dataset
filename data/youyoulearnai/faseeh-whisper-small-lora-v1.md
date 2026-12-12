# youyoulearnAI/faseeh-whisper-small-lora-v1

## Resumen

Faseeh-whisper-small-lora-v1 es un adaptador LoRA (PEFT) entrenado sobre el modelo base `openai/whisper-small` para la transcripción automática de recitaciones coránicas en escritura árabe uthmaní completa, incluyendo diacríticos (harakat). Lo desarrolla el usuario youyoulearnAI en el marco del proyecto Faseeh, y su propósito es resolver un problema muy concreto: los modelos Whisper genéricos fallan de forma severa al transcribir texto coránico con vocales, porque el modelo base apenas ha visto este dominio durante su preentrenamiento.

El adaptador pesa aproximadamente 28 MB y se aplica sobre un transformer encoder-decoder de tipo Whisper-small, con unos 244 millones de parámetros en el modelo base. La ventana de audio de Whisper está limitada a 30 segundos por segmento, lo que condiciona el diseño de cualquier pipeline de inferencia que lo use.

Su relevancia radica en la mejora drástica que consigue sobre el modelo base: reduce el CER estricto con harakat de 51,97 % a 4,95 % y el WER del 103,37 % al 19,67 % sobre un conjunto de validación fijo de 402 versículos. Es una adaptación ligera, con licencia Apache 2.0 y entrenada en una única Tesla T4, lo que la hace reproducible y desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | ~244 M en el modelo base; adaptador LoRA de ~28 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (límite nativo de Whisper); `max_new_tokens=256` en el ejemplo de uso |
| Tipos de cuantizacion | no disponible en la model card (el adaptador se publica en safetensors; el base admite fp16) |
| Idiomas soportados | Árabe (recitación coránica, escritura uthmaní con harakat) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el base `openai/whisper-small` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `openai/whisper-small`, un transformer encoder-decoder con atención estándar. La configuración LoRA es `r=32`, `lora_alpha=64`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj` y `out_proj`. El entrenamiento usó `learning_rate=0.0003`, `warmup_steps=50`, scheduler coseno, batch efectivo de 32 y 3 épocas, lo que equivale a 492 pasos. Se ejecutó en una Tesla T4 en fp16 con un pico de VRAM de 8,9 GB.

Los datos provienen de un subconjunto compacto del dataset `FaisaI/tadabur`: 5.240 versículos de entrenamiento, aproximadamente 17,16 horas de audio a 16 kHz mono, más 402 versículos en un conjunto de validación fijo disjunto (`val_fixed`). No se menciona en la model card el uso de RLHF ni DPO; el ajuste es supervisado sobre pares audio-transcripción. La innovación principal no es arquitectónica sino de dominio: especializar un modelo pequeño y barato en un registro lingüístico muy específico con muy pocas horas de audio.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe coránico con salida en escritura uthmaní completa, incluyendo harakat.
- Transcripción de recitaciones de audio WAV a 16 kHz mono de hasta 30 segundos por segmento.
- Generación de texto con `language="arabic"` y `task="transcribe"` mediante la API de Transformers.
- Integración sencilla con PEFT: el adaptador se puede fusionar con `merge_and_unload()` y desplegar como un modelo Whisper estándar.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No tiene capacidades de visión, audio más allá de la transcripción ni modo de razonamiento.
- Capacidad multilingüe limitada al árabe; no se documenta soporte de otros idiomas.

## Casos de uso

- Transcripción de recitaciones para aplicaciones de estudio coránico: el adaptador convierte audio de recitadores en texto uthmaní con vocales, lo que permite búsquedas exactas y comparación con el texto canónico.
- Generación de subtítulos sincronizados para vídeos de recitación: al trabajar con segmentos de hasta 30 segundos, encaja en pipelines que dividen el audio en versículos o fragmentos y transcriben cada uno por separado.
- Verificación de memorización (hifz): comparar la transcripción del estudiante con el texto de referencia para detectar omisiones o sustituciones, usando el CER como métrica de proximidad.
- Indexación y búsqueda semántica de archivos de audio coránico: transcribir un corpus de recitaciones y construir un índice de texto para recuperación por versículo o palabra.
- Herramientas de accesibilidad para personas con discapacidad auditiva en contextos religiosos: subtitulado en tiempo casi real de recitaciones en directo, con la salvedad de la latencia de segmentación.
- Investigación lingüística y fonética: análisis de corpus de recitación con anotación automática de texto vocalizado, útil para estudios de tajweed o de variación de recitadores.
- Prototipado de bajo coste: al requerir solo una T4 para el ajuste y un adaptador de 28 MB, es adecuado para experimentos académicos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `FaisaI/tadabur` (`val_fixed`, 402 versículos). No están verificados de forma independiente (`verified: false`).

| Métrica | Baseline (`openai/whisper-small` zero-shot) | LoRA v1 (step 492) |
|---|---|---|
| CER uthmaní estricto (con harakat) | 51,97 % | 4,95 % |
| WER uthmaní estricto (con harakat) | 103,37 % | 19,67 % |
| CER letras base (normalizado) | 13,66 % | 4,48 % |
| WER letras base (normalizado) | 36,36 % | 14,35 % |

Curva de progresión sobre `val_fixed`:

| Step | Época | eval_loss | CER uthmaní estricto | CER letras base |
|---|---|---|---|---|
| 123 | 0,75 | 0,1462 | 8,43 % | 7,95 % |
| 246 | 1,50 | 0,1078 | 5,62 % | 5,06 % |
| 369 | 2,25 | 0,0917 | 5,06 % | 4,51 % |
| 492 | 3,00 | 0,0893 | 4,95 % | 4,49 % |

## Requisitos de hardware

- VRAM para inferencia: el modelo base en fp16 ocupa aproximadamente 0,5 GB; con el adaptador fusionado, el consumo total es inferior a 1 GB en fp16. El pico de 8,9 GB documentado corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, RTX 3060 o superior funciona sin problemas. Para lotes grandes, A100 o H100 no son necesarios pero aceleran el throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia puntual con latencia mayor.
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial de la model card), vLLM si se fusiona el adaptador en un checkpoint Whisper estándar, y llama.cpp/Ollama solo si se convierte el modelo a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la model card. La latencia vendrá dominada por la duración del audio y el hardware; con 30 s de audio por segmento, se espera un tiempo de inferencia del orden de segundos en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | CER uthmaní | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faseeh-whisper-small-lora-v1 | ~244 M + LoRA | 30 s | 4,95 % (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-small (zero-shot) | ~244 M | 30 s | 51,97 % (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1,55 B | 30 s | no disponible | Apache 2.0 | Hugging Face |
| Modelos ASR árabes genéricos | variable | variable | no disponible | variable | variable |

La comparación directa con Whisper-large-v3 no está documentada por el autor; no se dispone de cifras de CER uthmaní para ese modelo en la información proporcionada. La ventaja principal de este adaptador frente a alternativas más grandes es el coste computacional (28 MB de adaptador, entrenamiento en una T4) y la especialización en un dominio muy concreto.

## Limitaciones y advertencias

- Entrenado con solo ~17 horas de recitaciones limpias de `FaisaI/tadabur`; la generalización a otros recitadores, estilos o calidades de audio no está validada.
- Las pausas largas (waqf) en medio de un versículo pueden provocar ocasionalmente un corte anticipado de la transcripción.
- La v1 transcribe en uthmaní estándar, pero no detecta errores fonéticos finos de tajweed (qalqala, ghunna, madd, makharij) ni se autocorrige; eso queda para una futura v2 con dataset anotado de errores.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como indicativos.
- No hay datos publicados sobre sesgos, tasa de alucinación en audio ruidoso ni comportamiento fuera del dominio coránico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper también debe cumplir su propia licencia (Apache 2.0), sin conflictos conocidos.
- El límite de 30 segundos por segmento obliga a segmentar audio largo en pipelines de producción, lo que añade complejidad y posibles errores en las fronteras.
- No se documentan cuantizaciones oficiales ni conversión a GGUF; el despliegue en CPU requeriría trabajo adicional no cubierto por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youyoulearnAI/faseeh-whisper-small-lora-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/FaisaI/tadabur
- Librería PEFT: https://huggingface.co/docs/peft
