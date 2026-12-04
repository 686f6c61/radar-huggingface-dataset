# vedikagupta0/whisper-turbo-hi-disfluency

## Resumen

Whisper-turbo-hi-disfluency es un ajuste fino del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo` desarrollado por el usuario vedikagupta0. A diferencia de un ASR convencional, el modelo no transcribe audio de forma directa: se emplea como clasificador de huecos (gap classifier) sobre una transcripción limpia ya existente, y su tarea consiste en decidir si entre dos palabras consecutivas debe insertarse una muletilla o disfluencia del hindi (hasta 50 clases de relleno distintas) o si, por el contrario, no procede insertar nada.

El problema que aborda es la restauración de disfluencias en corpus de hindi: dado un audio y su transcripción limpia, el modelo reconstruye las vacilaciones, repeticiones y rellenos que el hablante produjo realmente. Esto resulta relevante para la investigación en lingüística de corpus, evaluación de sistemas de ASR y generación de datos de entrenamiento más fieles a la oralidad espontánea.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper large-v3-turbo, con 808.878.080 parámetros y pesos en formato safetensors. La información disponible no detalla la longitud de contexto ni los tipos de cuantización soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con atención estándar y decodificación autorregresiva, y se ajusta fino sobre los datos de entrenamiento DLP 26T3 NPPE-2. El uso previsto no es la transcripción directa de audio, sino la clasificación de huecos: para cada frontera entre palabras de una transcripción limpia, el modelo puntúa la probabilidad de "nada" frente a 50 clases de relleno definidas en el fichero `gap_config.json`, e inserta una muletilla cuando la diferencia de log-probabilidad entre relleno y "nada" supera un sesgo de 1,5.

La información proporcionada no especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es precisamente ese planteamiento de clasificación de huecos asistida por audio, que reformula la restauración de disfluencias como una tarea de decisión binaria condicionada por contexto acústico y textual.

## Capacidades

- Clasificación de huecos entre palabras sobre una transcripción limpia de hindi, con 50 clases de relleno configurables.
- Inserción condicionada de disfluencias mediante umbral de log-probabilidad (sesgo de 1,5).
- Procesamiento conjunto de audio y texto: utiliza la señal acústica para decidir la inserción.
- Especialización monolingüe en hindi.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio más allá del uso como entrada para la clasificación.
- No se documenta un modo de razonamiento explícito (thinking mode).

## Casos de uso

- Restauración de disfluencias en corpus orales de hindi: dado un audio y su transcripción limpia, el modelo reconstruye las muletillas del hablante para generar versiones fieles a la oralidad, útil en lingüística de corpus.
- Evaluación de sistemas de ASR: comparar la transcripción limpia de referencia con la restauración de disfluencias permite medir cuánta información oral se pierde en la normalización.
- Generación de datos de entrenamiento para ASR: producir transcripciones con disfluencias realistas a partir de corpus limpios para aumentar la robustez de modelos acústicos frente al habla espontánea.
- Investigación en habla espontánea: analizar la distribución y frecuencia de las 50 clases de relleno en distintos hablantes o dominios mediante el clasificador de huecos.
- Anotación asistida de corpus: proponer inserciones de muletillas que un anotador humano revisa, reduciendo el coste de etiquetado manual de disfluencias.
- Estudios de fluidez y planificación del discurso: cuantificar la densidad de vacilaciones por segmento para analizar la carga cognitiva del hablante.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER por fila (validación, 135 filas) | 0,1409 |
| WER de corpus (validación, 135 filas) | 0,0526 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 808,9 millones de parámetros, en precisión completa (fp32) rondaría 3,2 GB de pesos, y en fp16 aproximadamente 1,6 GB, a lo que habría que sumar memoria para activaciones y el encoder de audio.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente en fp16.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con al menos 8 GB de VRAM en fp16, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: no disponible; al ser un modelo Whisper en safetensors, sería compatible con frameworks de inferencia para transformers, aunque no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-hi-disfluency | 808.878.080 | no disponible | WER de corpus 0,0526 (validación propia) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 809 M aprox. | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Alternativas de restauración de disfluencias en hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en restauración de disfluencias para hindi.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta hindi, según la model card.
- Uso restringido: no es un ASR autónomo; requiere audio y una transcripción limpia previa como entradas.
- Dependencia de configuración externa: las 50 clases de relleno y el umbral de sesgo (1,5) están definidos en `gap_config.json`, por lo que el comportamiento depende de ese fichero.
- Validación limitada: las métricas publicadas proceden de solo 135 filas de validación, lo que reduce la fiabilidad estadística de los resultados.
- Riesgo de alucinación: al insertar rellenos en función de umbrales de probabilidad, puede añadir disfluencias inexistentes en el audio o omitir las reales.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre un corpus concreto (DLP 26T3 NPPE-2) puede reflejar los sesgos de ese dataset en cuanto a hablantes, registro y dominio.
- Licencia MIT: permite uso comercial, pero no se documentan garantías ni soporte del autor.
- Sin datos de cuantización ni de despliegue en producción: la información disponible no cubre estos aspectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedikagupta0/whisper-turbo-hi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
