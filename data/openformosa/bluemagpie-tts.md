# OpenFormosa/BlueMagpie-TTS

## Resumen

BlueMagpie-TTS es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenFormosa, orientado a la generación de habla en mandarín y en texto mixto mandarín/inglés (code-switching). Se distribuye como un checkpoint de inferencia V1 bajo licencia Apache 2.0, con la salvedad de que los vectores de hablante incluidos quedan excluidos de dicha licencia y se restringen a uso de investigación. El modelo resuelve el problema de la síntesis bilingüe natural en un contexto donde la mayoría de sistemas TTS abiertos están optimizados para un único idioma.

La relevancia actual del modelo radica en su soporte explícito de code-switching chino-inglés y en su diseño de condicionamiento por hablante: permite generar voz a partir de un único embedding de referencia extraído de audio, sin necesidad de transcripción del clip de referencia. El repositorio ocupa 31,5 GB e incluye pesos del modelo, pesos del AudioVAE, tokenizer, configuración y documentación de uso, pero no estado de optimizador, registros de entrenamiento ni metadatos del dataset.

La librería de inferencia es propia (`bluemagpie`), distribuida vía GitHub, y el modelo se sirve también en un Space de Hugging Face con un perfil de parada distinto al de evaluación offline. No se han publicado en la información disponible datos sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de audio con AudioVAE y condicionamiento por embedding de hablante de 192 dimensiones) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa texto por fragmentos; CLI con `--chunk-chars` configurable, por defecto 80 caracteres) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (mandarín) e inglés, incluido texto mixto mandarín/inglés |
| Licencia | Apache 2.0 (vectores de hablante incluidos excluidos; solo investigación) |
| Formato de pesos | no disponible (checkpoint PyTorch; incluye pesos del modelo y del AudioVAE, tokenizer y config) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema TTS con un componente AudioVAE para la representación y decodificación de audio, y un mecanismo de condicionamiento por embedding de hablante. El condicionamiento se realiza mediante un vector de 192 dimensiones L2-normalizado, que puede provenir de un centroide precalculado o de un embedding extraído de audio de referencia con ventanas de 3,0 s y salto de 1,5 s (`speaker_embedding_from_wav`). El modelo opera con un número configurable de pasos de inferencia (`inference_timesteps`, por defecto 10) y guiado por classifier-free guidance (`cfg_value`, por defecto 2,0).

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio excluye explícitamente el estado de optimizador, el estado del scheduler, los logs de entrenamiento, los registros privados de hablantes y los metadatos del dataset de entrenamiento. La release se describe como una "selected two-mode recovery release", lo que sugiere que las ramas experimentales se descartan cuando degradan la ruta de referencia de hablante en producción.

## Capacidades

- Síntesis de voz en mandarín y en texto mixto mandarín/inglés (code-switching), con preservación de puntuación en el pipeline de texto largo.
- Dos modos de condicionamiento mutuamente excluyentes: solo centroide (`centroid-only`) y solo audio de referencia de hablante (`speaker-reference-audio-only`).
- Extracción de embedding de hablante desde un clip de referencia de al menos 3 segundos, sin necesidad de transcripción del audio de referencia.
- Control de parada de generación mediante umbral (`stop_threshold`) y número de aciertos consecutivos (`stop_consecutive`), con política distinta para evaluación offline (0,65 / 2) y para el endpoint interactivo del Space (umbral inicial 0,50 que baja progresivamente hasta 0,05).
- Generación de texto largo mediante CLI, con fragmentación por caracteres, pausas conscientes de la puntuación, crossfade entre fragmentos y ajuste de RMS por fragmento.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada o modo de pensamiento.

## Casos de uso

- Síntesis de voz bilingüe para asistentes: el modelo genera habla en mandarín con inserción natural de términos en inglés, adecuado para interfaces conversacionales dirigidas a usuarios bilingües en Taiwán o comunidades chinas en entornos anglófonos.
- Clonación de voz con consentimiento: a partir de un clip de referencia de 3 segundos se extrae un embedding de 192 dimensiones que condiciona toda la generación, lo que permite construir una voz consistente para un hablante sin reentrenar el modelo.
- Audiolibros y contenido largo en mandarín: el CLI `scripts/generate_tts.py` fragmenta el texto (por defecto 80 caracteres por fragmento, mínimo 12), reutiliza el mismo embedding de hablante en todos los fragmentos y aplica crossfade de 80 ms y ajuste de RMS de 4 dB para mantener coherencia prosódica y de volumen.
- Localización de vídeo y doblaje: el soporte de code-switching permite doblar contenido que mezcla frases en mandarín e inglés sin cambiar de modelo ni de voz entre segmentos.
- Investigación en TTS multilingüe: la separación entre modos de condicionamiento (centroide frente a audio de referencia) facilita experimentos controlados sobre el impacto del condicionamiento de hablante en la calidad de síntesis.
- Evaluación reproducible de sistemas TTS: la política de parada fija (`stop_threshold=0.65`, `stop_consecutive=2`, sin retry ni best-of-N) permite comparar resultados de forma determinista entre ejecuciones.
- Demos interactivas: el Space alojado expone el checkpoint con una política de parada adaptativa que corrige el ritmo de reproducción solo después de detener la generación, evitando que el control de tempo alargue el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 31,5 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá de si se carga en `float32`, `float16` o `bfloat16`, dato no especificado.
- El ejemplo de la model card usa `device="cuda"` sin indicar GPU concreta.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es probable que requiera GPU de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: librería propia `bluemagpie` (instalable con `pip install -e ".[speaker]"`), más `soundfile` para escritura de audio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce el número de pasos de inferencia por defecto (10) y el valor de CFG (2,0), pero no se publican tiempos por segundo de audio generado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS bilingüe chino-inglés con condicionamiento por embedding de hablante) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los vectores de hablante incluidos en el repositorio están excluidos de la licencia Apache 2.0 y se restringen a uso de investigación; su uso comercial requiere verificación adicional por parte del usuario.
- El modelo solo debe usarse con voces propias o con audio de referencia cuyo hablante haya dado consentimiento explícito.
- El clip de referencia debe tener al menos 3 segundos; clips más cortos pueden degradar la calidad del embedding.
- El modo `speaker-reference-audio-only` usa un único embedding promediado por ventanas para toda la petición, lo que puede perder variaciones prosódicas locales del hablante de referencia.
- Los tokens de referencia en bruto se describen como una ruta de investigación evaluada por separado, no como una función estable de producción.
- La política de parada del Space interactivo (umbral adaptativo desde 0,50 hasta 0,05) difiere de la de evaluación offline (0,65 / 2); los resultados entre ambos entornos no son directamente comparables.
- El endpoint del Space no ejecuta ASR, verificación de hablante, reranking de candidatos ni reintentos de validación de salida, por lo que no aplica salvaguardas adicionales sobre el contenido generado.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma más allá del par zh/en.
- El repositorio no incluye metadatos del dataset de entrenamiento, lo que impide auditar la composición de los datos.
- No se especifican requisitos de VRAM ni GPUs soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/BlueMagpie-TTS
- Repositorio GitHub: https://github.com/OpenFormosa/BlueMagpie-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/voidful/BlueMagpie-TTS-Demo
