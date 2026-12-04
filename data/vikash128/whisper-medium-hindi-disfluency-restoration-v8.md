# vikash128/whisper-medium-hindi-disfluency-restoration-v8

## Resumen

El modelo `vikash128/whisper-medium-hindi-disfluency-restoration-v8` es un ajuste fino de `openai/whisper-medium` orientado a una tarea inversa a la habitual en ASR: en lugar de limpiar el habla, reconstruye la transcripcion literal (verbatim) a partir de una transcripcion limpia y del audio original. Lo desarrolla el usuario vikash128 y esta pensado para el contexto del dataset DLP 26T3 NPPE-2, un conjunto de evaluacion de habla en hindi.

Con 763.857.920 parametros, hereda la arquitectura encoder-decoder transformer de Whisper medium, con 24 capas de encoder y 24 de decoder, atencion multi-cabeza y una ventana de audio fija de 30 segundos por segmento. El modelo trabaja exclusivamente en hindi (`hi`) y se distribuye con licencia Apache 2.0 en formato safetensors, con un repositorio de 4.0 GB.

Su relevancia es acotada pero especifica: cubre la restauracion de disfluencias (muletillas, repeticiones, falsos arranques) en transcripciones de hindi, un paso util para construir corpus de habla espontanea, evaluar sistemas de limpieza de ASR o generar datos de entrenamiento para modelos que deban producir texto verbatim. No es un modelo de ASR general, sino una herramienta de post-procesado guiada por audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana fija de Whisper); contexto textual limitado a la secuencia de prompt del decoder |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/fp16) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Tarea | Restauracion de disfluencias (texto limpio + audio -> texto verbatim) |
| Descargas | 25 |
| Tamano del repositorio | 4.0 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder con 24 capas en cada bloque, atencion multi-cabeza estandar y embeddings de audio calculados sobre espectrogramas Mel de 80 canales con ventana de 30 segundos. Whisper no usa atencion lineal ni mecanismos hibridos: es un transformer clasico con atencion completa, lo que limita el coste cuadratico al numero de frames de audio procesados.

El ajuste fino se realiza para la tarea DLP 26T3 NPPE-2. La innovacion tecnica esta en la formulacion del prompt: el decoder recibe la transcripcion limpia como contexto previo mediante las etiquetas especiales `startofprev`, seguidas del texto limpio, y despues las etiquetas de inicio de transcripcion, idioma (`hi`), tarea (`transcribe`) y `notimestamps`. Con ese condicionamiento y el audio como entrada del encoder, el modelo genera la transcripcion verbatim, incluyendo muletillas y disfluencias. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Restauracion de disfluencias en hindi: dado un texto limpio y el audio correspondiente, genera la version verbatim con muletillas y repeticiones.
- Transcripcion guiada por contexto: el decoder acepta la transcripcion limpia como prefijo, lo que permite controlar la salida.
- Procesamiento de audio de 30 segundos por segmento, con la logica de ventaneo propia de Whisper.
- Soporte limitado al hindi; no se documenta capacidad multilingue mas alla del token de idioma heredado del modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada de voz estandar de Whisper.

## Casos de uso

- Construccion de corpus de habla espontanea: a partir de transcripciones limpias y sus audios, el modelo regenera el texto verbatim para entrenar o evaluar sistemas de ASR que deban preservar disfluencias.
- Evaluacion de pipelines de limpieza de ASR: se compara la salida verbatim generada con la transcripcion original para medir cuanto elimina cada sistema de limpieza.
- Generacion de datos sinteticos de entrenamiento: se parte de texto limpio y audio real para producir pares verbatim-limpio que alimenten modelos de restauracion de disfluencias.
- Investigacion en linguistica computacional del hindi: analisis de frecuencia y tipos de muletillas en habla espontanea a partir de transcripciones restauradas.
- Post-procesado en pipelines de subtitulado: dado un subtitulo limpio y el audio, se recupera la forma hablada para tareas de sincronizacion o verificacion.
- Benchmarking de modelos ASR en hindi: sirve como referencia de la tarea NPPE-2 del dataset DLP 26T3 para comparar sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5-2 GB para los pesos (763 M de parametros) mas el coste de activaciones y del espectrograma de audio, en torno a 3-4 GB en total.
- En fp32, los pesos ocupan unos 3 GB y el consumo total ronda los 5-6 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: transformers con el pipeline de Whisper, vLLM no aplica directamente por ser encoder-decoder de audio, llama.cpp no soporta Whisper de forma nativa; se puede usar faster-whisper o WhisperX para inferencia optimizada, aunque requieren conversion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vikash128/whisper-medium-hindi-disfluency-restoration-v8 | 763.857.920 | 30 s de audio | Restauracion de disfluencias en hindi | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s de audio | ASR multilingue | MIT | Hugging Face, OpenAI |
| openai/whisper-small | 244 M | 30 s de audio | ASR multilingue | MIT | Hugging Face, OpenAI |
| Modelos de restauracion de disfluencias en hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especializadas en restauracion de disfluencias para hindi no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la formulacion de la tarea (texto limpio + audio como entrada) y el ajuste especifico al dataset DLP 26T3 NPPE-2.

## Limitaciones y advertencias

- Solo soporta hindi; no se ha validado en otros idiomas aunque el modelo base sea multilingue.
- La tarea es inversa a la habitual: requiere una transcripcion limpia como entrada, por lo que no sirve como ASR autonomo.
- Ventana de audio fija de 30 segundos por segmento, con las limitaciones de Whisper para audio largo.
- Riesgo de alucinacion inherente a los modelos generativos de Whisper, especialmente en segmentos con ruido o silencio.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset concreto (DLP 26T3 NPPE-2) puede reflejar los sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene licencia MIT; conviene revisar ambas.
- Solo 25 descargas y 0 likes: modelo de investigacion con validacion externa limitada.
- No se publican metricas de calidad ni comparaciones con lineas base, lo que dificulta evaluar su rendimiento real en produccion.
- El repositorio no incluye el notebook de inferencia referenciado en la model card en la informacion disponible; conviene verificar su presencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/whisper-medium-hindi-disfluency-restoration-v8
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
