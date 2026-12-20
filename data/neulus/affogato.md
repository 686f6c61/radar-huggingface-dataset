# neulus/affogato

## Resumen

Affogato es un modelo ONNX para alineación de letras de canciones sobre audio, desarrollado por el usuario neulus y publicado en Hugging Face bajo licencia MIT. Se basa en Whisper y emplea un cabezal CTC para producir alineaciones temporales entre la transcripción de la letra y la señal musical, un problema distinto de la transcripción convencional porque exige sincronizar texto y audio con precisión de milisegundos.

El modelo tiene 87,0 M de parámetros más 95,4 K adicionales (según la salida del propio README) y se distribuye en un repositorio de 0,7 GB en formato ONNX, con el pipeline declarado como automatic-speech-recognition. La model card reporta métricas de evaluación sobre los conjuntos jamendolyrics y jamendolyrics++, con una precisión de alineación (pco) del 96,30 % y 95,05 % respectivamente, y latencias medianas de 28,4 ms y 90,0 ms.

Es relevante para desarrolladores que necesitan generar karaokes, subtítulos sincronizados o anotaciones temporales de letras en audio musical sin depender de servicios externos, ya que el modelo es pequeño, exportable a ONNX y de licencia permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper con cabezal CTC (según tags de la model card) |
| Parámetros totales | 87,0 M + 95,4 K |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que el modelo combina una arquitectura Whisper con un cabezal CTC (Connectionist Temporal Classification) para realizar alineación de letras sobre audio musical. El pipeline declarado es automatic-speech-recognition y el etiquetado incluye music, lyrics-alignment y ctc. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es el uso de CTC sobre Whisper para obtener alineaciones temporales precisas entre letra y audio, evaluadas en los conjuntos jamendolyrics y jamendolyrics++ con métricas de precisión (pco) superiores al 95 %. No se dispone de más detalles sobre el procedimiento de entrenamiento o la función de pérdida.

## Capacidades

- Alineación de letras de canciones con audio, produciendo marcas temporales por fragmento de texto.
- Reconocimiento automático de voz (pipeline automatic-speech-recognition).
- Salida basada en CTC, adecuada para alineación forzada (forced alignment) de transcripciones.
- Ejecución mediante ONNX, lo que facilita el despliegue en entornos con runtime ONNX.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de karaokes y subtítulos sincronizados: el modelo alinea la letra con el audio y produce marcas temporales que pueden convertirse a formatos SRT, LRC o ASS para reproductores y aplicaciones de karaoke.
- Anotación de catálogos musicales: permite etiquetar automáticamente canciones con tiempos por línea de letra para plataformas de streaming o archivos personales.
- Herramientas de edición de vídeo y audio: integración en pipelines que necesitan subtitular vídeos musicales con precisión temporal sin depender de APIs externas.
- Investigación en MIR (Music Information Retrieval): generación de datasets alineados para estudios de sincronización letra-audio y evaluación de sistemas de alineación.
- Aplicaciones educativas de idiomas con canciones: resaltado en tiempo real de la línea cantada para prácticas de pronunciación o comprensión auditiva.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de ~87 M de parámetros en ONNX, puede ejecutarse en CPU o GPUs modestas para tareas de alineación por lotes.

## Benchmarks y rendimiento

La model card incluye la salida de `affogato eval` con los siguientes resultados:

| Conjunto | Mediana | Media | pco |
|---|---|---|---|
| jamendolyrics | 28,4 ms | 131,5 ms | 96,30 % |
| jamendolyrics++ | 90,0 ms | 272,6 ms | 95,05 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87 M de parámetros en ONNX, la huella en memoria es reducida (del orden de cientos de MB según precisión y tamaño de entrada).
- GPU recomendadas: no disponibles; el modelo es lo suficientemente pequeño para ejecutarse en CPU y en GPUs consumer.
- Cabe en GPU consumer: sí, por el tamaño del modelo (~87 M de parámetros) y el formato ONNX.
- Opciones de despliegue: runtime ONNX (onnxruntime), con integración en Python; no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: la model card reporta medianas de 28,4 ms y 90,0 ms y medias de 131,5 ms y 272,6 ms en los conjuntos de evaluación; no se especifica el hardware empleado.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas concretas de alineación letra-audio. Los datos disponibles no incluyen modelos comparables con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; al ser un modelo de alineación CTC, el riesgo principal es un desajuste temporal en pasajes con letra ambigua o audio con ruido.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud máxima de audio o texto.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribución y sin garantía.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima; conviene verificar el comportamiento en el dominio objetivo antes de desplegarlo.
- El modelo está orientado a música y alineación de letras; no debe asumirse un rendimiento equivalente al de Whisper estándar en transcripción general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulus/affogato
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
