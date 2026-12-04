# pobojar/disfluency-v27

## Resumen

disfluency-v27 es un sistema de restauración de disfluencias para hindi publicado por el usuario pobojar en Hugging Face. No se trata de un modelo único, sino de un conjunto de artefactos: cinco modelos CTC (fold0 a fold4) obtenidos al afinar ai4bharat/indicwav2vec-hindi sobre transcripciones verbatim del conjunto de entrenamiento de la competición Kaggle "DLP 26T3 NPPE-2: Automatic Disfluency Restoration", más un modelo logístico condicional (gap_model.json) que selecciona la secuencia de muletillas y vacilaciones para cada hueco entre palabras del texto limpio.

El problema que resuelve es concreto: dada una grabación en hindi y su transcripción limpia, reconstruir la transcripción verbatim, es decir, recuperar los rellenos ("eh", "um" y equivalentes en hindi) y las hesitaciones que el transcriptor limpio ha eliminado. Para ello combina la verosimilitud teacher-forced de un ASR zero-shot grande (ARTPARK-IISc/whisper-large-v3-vaani-hindi) con la verosimilitud CTC media de los cinco modelos afinados, y un logit entrenado que convierte ambas señales en probabilidades sobre un vocabulario de secuencias de relleno.

Es relevante ahora porque aborda una tarea poco cubierta en ASR: la restauración de disfluencias a partir de audio y texto limpio, útil para evaluación de sistemas de reconocimiento, generación de datos verbatim y análisis lingüístico. El repositorio ocupa 3,2 GB, los pesos están en float16 y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (indicwav2vec-hindi) con cabeza CTC, afinado; más un modelo logístico condicional externo |
| Parametros totales | no disponible (repo de 3,2 GB con cinco checkpoints en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 100 s o 12 clips por lote en entrenamiento) |
| Tipos de cuantizacion | no disponible; pesos publicados en float16 |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según tags); gap_model.json en JSON |

## Arquitectura y entrenamiento

El núcleo son cinco instancias de ai4bharat/indicwav2vec-hindi, un modelo de reconocimiento de voz basado en Wav2Vec2 preentrenado para lenguas indias, afinado con pérdida CTC sobre las transcripciones verbatim del conjunto de entrenamiento de la competición. Cada fold se entrena con las otras cuatro particiones de un split fijo de 5 folds, con semilla 100 + fold, AdamW con learning rate 5e-5, warm-up lineal del 10 % y decaimiento a lo largo de un esquema de 10 épocas, detenido tras la época 3. Los lotes contienen como máximo 100 s de audio o 12 clips, el codificador de características permanece congelado y se usa precisión mixta. Los pesos se publican en float16.

La segunda pieza es gap_model.json, un logit condicional que, para cada hueco entre palabras del texto limpio, puntúa un conjunto de candidatos de secuencias de relleno: la opción vacía, las secuencias frecuentes en el conjunto de entrenamiento y las que detectan ASR zero-shot. Las puntuaciones provienen de la verosimilitud teacher-forced de whisper-large-v3-vaani-hindi sobre la frase completa y de la verosimilitud CTC media de los cinco folds. El logit incluye la estandarización de características, el vocabulario de secuencias y las estadísticas de entrenamiento con las que se construyen los candidatos, además de los recuentos de palabras usados para normalizar fragmentos en el texto limpio. La selección final por hueco escoge la secuencia con menor distancia esperada de edición a nivel de palabra. Para filas con texto limpio vacío se usa la unión de rellenos detectados por Vaani-Hindi y por Qwen/Qwen3-ASR-1.7B-hf.

## Capacidades

- Restauración de disfluencias en hindi: dado un clip de audio y su transcripción limpia, inserta rellenos y hesitaciones para producir una transcripción verbatim.
- Reconocimiento de voz CTC en hindi mediante los cinco modelos afinados, con puntuación de verosimilitud por secuencia.
- Puntuación teacher-forced de frases completas mediante un ASR externo (whisper-large-v3-vaani-hindi).
- Selección probabilística de secuencias de relleno por hueco mediante un logit condicional entrenado.
- Manejo de filas con texto limpio vacío mediante fusión de detecciones de dos ASR zero-shot.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la tarea descrita.
- Capacidad multilingüe limitada al hindi.

## Casos de uso

- Evaluación de sistemas ASR: generar transcripciones verbatim de referencia a partir de audio y texto limpio para medir la tasa de error real de transcriptores que eliminan disfluencias, usando los cinco folds como ensemble de puntuación.
- Generación de datos de entrenamiento verbatim: producir pares audio-transcripción con rellenos y hesitaciones para afinar modelos ASR que deban preservar disfluencias, aprovechando la licencia Apache 2.0.
- Análisis lingüístico de habla espontánea: cuantificar la frecuencia y distribución de muletillas en hindi a partir de corpus con transcripción limpia, insertando los rellenos probables por hueco.
- Investigación en restauración de disfluencias: el sistema sirve como línea base reproducible (WER medio de 0,1807 en validación out-of-fold) para comparar nuevos enfoques en la tarea de la competición.
- Post-procesado de subtitulado: a partir de subtítulos limpios y el audio original, reconstruir versiones verbatim para estudios de accesibilidad o investigación sociolingüística.
- Puntuación de hipótesis ASR: reutilizar los modelos CTC y el logit para puntuar secuencias candidatas en un pipeline de rescoring, integrando la verosimilitud de los folds con la del ASR teacher-forced.

## Benchmarks y rendimiento

Resultados de validación out-of-fold de 5 folds sobre las 900 filas de entrenamiento (logit reajustado por fold, con puntuaciones de modelos CTC no vistos):

| Prediccion | WER medio por fila |
|---|---:|
| Transcripcion limpia copiada | 0,239416 |
| Union de los dos ASR zero-shot | 0,19509 |
| Este sistema | 0,1807 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de 3,2 GB con cinco checkpoints float16 sugiere que cada fold individual requiere un orden de magnitud de unos cientos de MB a ~1 GB en inferencia, pero no se confirma.
- GPU recomendadas: no disponible; el entrenamiento usó precisión mixta y codificador congelado, lo que es compatible con GPUs de gama media, pero no se especifican modelos.
- Cabe en GPU consumer: probablemente sí para un fold individual, aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card menciona un notebook de inferencia que descarga el repo con huggingface_hub.snapshot_download; no se citan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CTC de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pobojar/disfluency-v27 | Ensemble CTC + logit para restauracion de disfluencias | no disponible | no disponible | WER 0,1807 (validacion propia) | Apache 2.0 | Hugging Face |
| ai4bharat/indicwav2vec-hindi | Wav2Vec2 CTC para hindi (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| ARTPARK-IISc/whisper-large-v3-vaani-hindi | Whisper large-v3 afinado para hindi, usado como teacher | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-ASR-1.7B-hf | ASR zero-shot, usado para filas con texto vacio | 1,7 B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo cubre hindi; no hay soporte para otras lenguas.
- El sistema depende de un texto limpio de entrada; no genera la transcripción verbatim desde cero sin él.
- El rendimiento se ha medido únicamente en las 900 filas del conjunto de entrenamiento de la competición, por lo que la generalización a otros dominios o acentos no está validada.
- El WER medio de 0,1807 sigue siendo alto en términos absolutos; la restauración de disfluencias es una tarea difícil y el sistema comete errores de inserción y omisión.
- Riesgo de alucinación de rellenos: el logit puede insertar muletillas que no aparecen en el audio, especialmente en huecos ambiguos.
- El pipeline requiere dos ASR externos (whisper-large-v3-vaani-hindi y Qwen3-ASR-1.7B-hf) además de los cinco folds, lo que aumenta la complejidad y los requisitos de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y de los ASR externos citados, no detalladas en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pobojar/disfluency-v27
- Modelo base: https://huggingface.co/ai4bharat/indicwav2vec-hindi
- ASR teacher: https://huggingface.co/ARTPARK-IISc/whisper-large-v3-vaani-hindi
- ASR zero-shot auxiliar: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Competición Kaggle: DLP 26T3 NPPE-2: Automatic Disfluency Restoration (sin URL directa en la información disponible)
