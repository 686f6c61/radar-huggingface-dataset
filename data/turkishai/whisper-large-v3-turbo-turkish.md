# turkishai/whisper-large-v3-turbo-turkish

## Resumen

Whisper Large v3 Turbo Turkish es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo` especializado en transcripción de audio en turco. Lo ha desarrollado Selim Çavaş, y esta ficha de `turkishai` redistribuye los pesos originales bajo licencia MIT con material adicional en turco (tarjeta, ejemplos y pruebas de voz).

El modelo parte de la arquitectura encoder-decoder Transformer de Whisper en su variante Turbo, con 808.878.080 parámetros y 3,2 GB de pesos en safetensors. La variante Turbo de Whisper reduce las capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad del encoder.

Es relevante porque ofrece una alternativa abierta y ligera (808 M de parámetros frente a los 1.550 M de Whisper large-v3) para ASR en turco, entrenada sobre una muestra del 25 % del subconjunto turco de Common Voice 17.0 y con un WER declarado de 18,92 sobre el split de test de ese dataset. Con solo 45 descargas en el Hub, es un modelo reciente (creado el 24 de diciembre de 2026) y todavía poco validado por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) |
| Parámetros totales | 808.878.080 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por chunk en el pipeline de ejemplo) |
| Tipos de cuantización | No disponible (pesos en safetensors fp16/fp32; admite cuantización a 8 y 4 bits vía herramientas genéricas no documentadas en la card) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `openai/whisper-large-v3-turbo`, un encoder-decoder Transformer diseñado para ASR. Whisper procesa audio en ventanas de 30 segundos y genera texto con un decoder autorregresivo; la variante Turbo reduce el número de capas del decoder para aumentar el throughput sin degradar la calidad del encoder.

El ajuste fino se realizó sobre el subconjunto turco de `mozilla-foundation/common_voice_17_0`. El autor indica que solo pudo entrenar con el 25 % de los datos turcos disponibles por limitaciones de GPU en Colab. Hiperparámetros: `learning_rate` 1e-5, `train_batch_size` 16, `eval_batch_size` 8, optimizador Adam (betas 0,9 y 0,999, epsilon 1e-8), scheduler lineal con 500 steps de warmup, 4.000 steps de entrenamiento, semilla 42 y mixed precision Native AMP. No se documenta RLHF ni DPO.

La evolución del entrenamiento muestra una mejora sostenida del WER en validación: 24,44 → 20,97 → 19,62 → 18,92 en los pasos 1.000, 2.000, 3.000 y 4.000 respectivamente, con una pérdida de validación mínima de 0,301 en el paso 3.000.

## Capacidades

- Reconocimiento automático del habla en turco (`automatic-speech-recognition`).
- Transcripción de audio con marcas de tiempo (`return_timestamps=True` en el pipeline de ejemplo).
- Procesamiento por chunks de 30 segundos con `chunk_length_s=30` y batching (`batch_size=16`).
- Uso en comandos de voz cortos, según la card.
- Generación de subtítulos automáticos para vídeos en turco, según la card.
- No hay soporte documentado de tool calling, agentes ni modos de razonamiento.
- No es un modelo multimodal ni genera imagen/audio.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el pipeline de Whisper acepta chunks de 30 s y `batch_size` alto, por lo que puede procesar grabaciones largas dividiéndolas en ventanas y reconstruyendo las marcas de tiempo.
- Subtitulado automático de vídeo en turco: el soporte de `return_timestamps` permite generar archivos SRT/VTT a partir del audio, adecuado para canales de vídeo o plataformas de formación.
- Comandos de voz en aplicaciones de hogar conectado: el modelo está pensado por el autor para "voice commands" cortos; con 808 M de parámetros cabe en una GPU consumer y responde con baja latencia para órdenes de una frase.
- Atención al cliente con transcripción y análisis posterior: aunque el modelo solo transcribe, puede alimentar a un LLM turco posterior para clasificar intenciones, extraer entidades o resumir llamadas.
- Generación de datasets etiquetados en turco: transcripción masiva de audios para construir corpus de entrenamiento o sistemas de evaluación de ASR.
- Accesibilidad: transcripción de vídeos, pódcast o contenido educativo en turco para personas con discapacidad auditiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `mozilla-foundation/common_voice_17_0`, configuración `tr`, split `test`:

| Dataset | Métrica | Valor |
|---|---|---|
| Common Voice 17.0 (tr, test) | WER | 18,9229 |
| Evaluación del entrenamiento | Loss | 0,3123 |

Evolución del WER en validación durante el entrenamiento:

| Epoch | Step | Validation loss | WER |
|---|---|---|---|
| 1,6 | 1.000 | 0,3187 | 24,4415 |
| 3,2 | 2.000 | 0,3123 | 20,9720 |
| 4,8 | 3.000 | 0,3010 | 19,6183 |
| 6,4 | 4.000 | 0,3123 | 18,9229 |

No se han publicado comparativas con otros modelos turcos en la información disponible.

## Requisitos de hardware

- Inferencia en fp16: aproximadamente 1,6 GB de VRAM para los pesos más overhead del pipeline; en fp32, en torno a 3,2 GB.
- Cabe en GPUs consumer de gama media-alta (RTX 3060, RTX 4060, RTX 4090) y también en GPUs de datacenter (A100, H100) sin problemas.
- Para `batch_size` alto en producción (el ejemplo usa 16), se recomienda al menos 8 GB de VRAM.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")` (documentado en la card). No hay receta oficial para vLLM, llama.cpp, Ollama o TGI, aunque Whisper se ha portado a `faster-whisper`, `whisper.cpp` y Ollama en otros repositorios.
- Latencia y throughput: no disponibles en la información proporcionada. La variante Turbo está diseñada para reducir latencia respecto a Whisper large-v3, pero no hay números publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Licencia | ASR turco |
|---|---|---|---|---|
| `turkishai/whisper-large-v3-turbo-turkish` (este) | 808 M | Ventanas de 30 s | MIT | Sí, fine-tune específico (WER 18,92 en CV17 tr) |
| `selimc/whisper-large-v3-turbo-turkish` | 808 M | Ventanas de 30 s | MIT | Origen de los pesos de este repositorio |
| `openai/whisper-large-v3-turbo` | ~808 M | Ventanas de 30 s | MIT/Apache (según repo original) | Multilingüe, sin especialización explícita en turco |
| `openai/whisper-large-v3` | ~1.550 M | Ventanas de 30 s | MIT/Apache | Multilingüe, mayor coste computacional |

No hay datos públicos de WER de los modelos base en turco dentro de la información proporcionada, por lo que no se puede cuantificar la ganancia del fine-tune frente a `openai/whisper-large-v3-turbo` directamente.

## Limitaciones y advertencias

- Entrenado solo con el 25 % de los datos turcos disponibles en Common Voice 17.0 por limitaciones de GPU, según el autor; el modelo está lejos de su potencial teórico.
- El WER de 18,92 no está verificado (`verified: false` en el model-index) y procede de una sola métrica.
- No hay datos sobre sesgos, alucinaciones ni robustez ante ruido, acento o dominio (médico, legal, técnico).
- Solo soporta turco de forma explícita; es un fine-tune de un modelo multilingüe, pero la card no documenta comportamiento en otros idiomas.
- El modelo es transcripción pura: no hace post-procesado, corrección de puntuación ni normalización; la card menciona problemas con verbos omitidos en los datos de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones explícitas, pero el repositorio es una redistribución de pesos de `selimc/whisper-large-v3-turbo-turkish`; conviene citar la fuente original.
- Con solo 45 descargas y 0 likes en el momento de redactar la ficha, el modelo carece de validación comunitaria y de reportes de uso en producción.
- El pipeline de ejemplo carga el modelo por `selimc/whisper-large-v3-turbo-turkish`, no por el ID de esta redistribución; ajustar el `model_id` al repositorio `turkishai/whisper-large-v3-turbo-turkish` si se usa esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turbo-turkish
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Origen de los pesos: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish
- Repositorio de pesos citado: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish/tree/e914cebbaa5f7eefd2b77c2441f2d9a5e30e0286
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset relacionado: https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/whisper-large-v3-turbo-turkish.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Otros modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
