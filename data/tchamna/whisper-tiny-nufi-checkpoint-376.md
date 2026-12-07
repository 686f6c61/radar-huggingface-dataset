# tchamna/whisper-tiny-nufi-checkpoint-376

## Resumen

Whisper Tiny Nufi checkpoint-376 es un ajuste fino del modelo openai/whisper-tiny orientado al reconocimiento automático de voz (ASR) en idioma nufi (nuf), una lengua bantú hablada principalmente en la región del Bamun en Camerún. Lo desarrolla el usuario tchamna, que mantiene además un checkpoint de producción (whisper-tiny-nufi) y un Space de demostración para comparar ambos modelos sobre una misma grabación. El modelo se publica como un baseline intermedio dentro de una comparación local de fine-tuning mixto realizada el 6 de diciembre de 2026.

Técnicamente se trata de un transformer encoder-decoder de tipo Whisper en su variante tiny, con 37,76 millones de parámetros y un peso de repositorio de 0,2 GB, lo que lo sitúa en la gama más ligera de la familia Whisper. El checkpoint se entrenó a partir del checkpoint de producción 10956 mezclando ejemplos revisados del recolector nufi con ejemplos heredados del corpus anterior. Su relevancia es doble: por un lado, amplía la cobertura de una lengua de bajos recursos; por otro, documenta de forma explícita una mejora agregada de CER bruto del 21,83 % frente al 27,93 % del checkpoint de producción sobre un benchmark retenido de 1.204 clips, con la advertencia de que la mejora no es uniforme por clip.

El modelo no incluye información sobre licencia en la model card ni en los metadatos de Hugging Face, y su uso previsto es la transcripción de audio en nufi. Dado que se apoya en whisper-tiny, hereda la arquitectura, la tokenización y el preprocesado de audio del modelo original de OpenAI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (Whisper tiny procesa ventanas de audio de 30 s; no se documenta en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nufi (nuf) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-tiny, un transformer encoder-decoder con atención multi-cabeza estándar y preprocesado de audio basado en espectrogramas log-Mel. No se documenta en la model card ningún cambio arquitectónico respecto al modelo base: se mantienen las dimensiones, el vocabulario y el tokenizador de Whisper tiny. El checkpoint publicado corresponde al paso 376 de entrenamiento, descrito por el autor como baseline de partida dentro de una comparación local de fine-tuning mixto.

El entrenamiento parte del checkpoint de producción 10956 y combina ejemplos revisados del recolector nufi con ejemplos heredados del corpus legacy. No se especifican en la información disponible el número total de tokens de audio, la composición exacta del dataset, la duración de las grabaciones ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Tampoco se detallan hiperparámetros como tasa de aprendizaje, tamaño de lote o número de épocas. La única métrica de evaluación publicada es el CER bruto agregado sobre un benchmark retenido de 1.204 clips, que se comenta en la sección de benchmarks.

## Capacidades

- Reconocimiento automático de voz en nufi a partir de audio de entrada, con salida de transcripción textual.
- Transcripción de letras y alfabeto: la model card indica que el reconocimiento del alfabeto mejoró de forma acusada respecto al checkpoint de producción.
- Transcripción de palabras sueltas y de frases completas, aunque con CER ligeramente superior al checkpoint de producción en estas dos categorías según el autor.
- Procesamiento de grabaciones de audio subidas por el usuario a través del Space de demostración asociado.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking.
- No se documenta capacidad de traducción, visión, audio generativo ni diálogo multiturno.
- Capacidad multilingüe limitada al idioma nufi; no se declaran otros idiomas en los metadatos.

## Casos de uso

- Transcripción de entrevistas y testimonios en nufi: el modelo convierte grabaciones de campo en texto para su posterior análisis lingüístico o antropológico, aprovechando que está entrenado específicamente sobre corpus nufi revisado.
- Documentación y preservación lingüística: permite digitalizar material oral en una lengua de bajos recursos y generar corpus textuales alineados con audio para futuros entrenamientos.
- Evaluación comparativa de checkpoints: al estar publicado junto al checkpoint de producción y a un Space de comparación, sirve para contrastar ambos modelos sobre una misma grabación y decidir cuál desplegar.
- Subtitulado de vídeos y pódcasts en nufi: su tamaño reducido (37,76 M de parámetros, 0,2 GB) facilita la integración en pipelines de generación de subtítulos con requisitos de cómputo modestos.
- Prototipado rápido de ASR en entornos con recursos limitados: al derivar de whisper-tiny, puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto antes de escalar a modelos mayores.
- Investigación en fine-tuning de lenguas de bajos recursos: el checkpoint documenta un experimento de mezcla de datos (recolector revisado más corpus legacy) que puede replicarse o compararse en estudios sobre adaptación de Whisper.
- Asistencia a transcripción en atención al ciudadano o servicios públicos locales: útil para convertir consultas orales en nufi a texto registrable, siempre que se valide la calidad por clip dado que la mejora no es uniforme.

## Benchmarks y rendimiento

La model card reporta resultados sobre un benchmark retenido compartido de 1.204 clips, comparando el checkpoint-376 con el checkpoint de producción 10956:

| Metrica | checkpoint-376 | checkpoint-10956 (produccion) |
|---|---|---|
| CER bruto agregado | 21,83 % | 27,93 % |

El autor indica que el reconocimiento del alfabeto mejoró de forma acusada, mientras que el CER de frases y de palabras sueltas fue ligeramente superior en el checkpoint-376. No se publican resultados desglosados por categoría, ni métricas WER, ni comparaciones con otros modelos ASR en nufi. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 37,76 M de parámetros y el repositorio ocupa 0,2 GB; en fp16 rondaría los 75-80 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en tarjetas con 4 GB o más, como GTX 1650, RTX 3050, RTX 4060 o superiores. Para lotes grandes o despliegue concurrente se recomiendan A10, L4 o A100, aunque el modelo es tan pequeño que la GPU no suele ser el cuello de botella.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 4 GB de VRAM, e incluso puede ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, vLLM no aplica de forma estándar a ASR, llama.cpp no soporta Whisper de forma nativa, Ollama no está orientado a ASR; las vías habituales son transformers, faster-whisper (previa conversión) y el Space de Hugging Face del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de whisper-tiny, la latencia esperada es baja en GPU y moderada en CPU, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tchamna/whisper-tiny-nufi-checkpoint-376 | 37,76 M | ventanas de 30 s (heredado de Whisper tiny) | nufi | no disponible | Hugging Face |
| tchamna/whisper-tiny-nufi (produccion) | no disponible en la informacion | ventanas de 30 s (heredado de Whisper tiny) | nufi | no disponible | Hugging Face |
| openai/whisper-tiny (base) | 37,76 M | ventanas de 30 s | multilingue (99 idiomas) | MIT (modelo original de OpenAI) | Hugging Face, OpenAI |

La comparación principal es interna: el checkpoint-376 mejora el CER agregado frente al checkpoint de producción (21,83 % frente a 27,93 %) sobre el mismo benchmark de 1.204 clips, a costa de un CER ligeramente peor en frases y palabras sueltas. Frente a whisper-tiny original, el ajuste fino restringe el modelo al nufi pero debería mejorar sustancialmente la precisión en ese idioma; no se dispone de cifras del modelo base sobre el benchmark nufi para cuantificar la diferencia.

## Limitaciones y advertencias

- La mejora de CER es agregada y el propio autor advierte que no garantiza mejor rendimiento en cada clip individual; conviene validar por muestra antes de desplegar.
- El CER de frases y de palabras sueltas es ligeramente superior al del checkpoint de producción, por lo que no es un reemplazo universal de este.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de un despliegue en producción.
- Modelo entrenado únicamente en nufi; no se declaran otros idiomas y probablemente degrade en audio en otras lenguas.
- Al derivar de whisper-tiny, hereda sus limitaciones de alucinación en audio ruidoso o silencioso, típicas de la familia Whisper.
- No se documentan sesgos específicos del corpus nufi, pero al entrenarse sobre un recolector y un corpus legacy podría reflejar desequilibrios de hablantes, género o registro.
- No se especifican los detalles del dataset de entrenamiento ni el proceso de revisión, lo que dificulta auditar la calidad y la representatividad de los datos.
- El checkpoint corresponde a un paso intermedio (376) de un experimento comparativo, no necesariamente a un modelo final optimizado.
- No se documenta soporte de cuantización ni de formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tchamna/whisper-tiny-nufi-checkpoint-376
- Checkpoint de producción: https://huggingface.co/tchamna/whisper-tiny-nufi
- Space de demostración y comparación: https://huggingface.co/spaces/tchamna/nufi-asr
- Modelo base: https://huggingface.co/openai/whisper-tiny
