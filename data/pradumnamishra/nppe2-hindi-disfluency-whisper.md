# pradumnamishra/nppe2-hindi-disfluency-whisper

## Resumen

NPPE-2 Hindi Disfluency Restoration Whisper es un modelo de reconocimiento automatico del habla (ASR) en hindi, obtenido mediante un ajuste fino con LoRA sobre el checkpoint base `vasista22/whisper-hindi-small`, que a su vez deriva de Whisper Small de OpenAI. Lo desarrolla el usuario de Hugging Face pradumnamishra y su tarea especifica no es solo transcribir audio, sino restaurar la fluidez del habla eliminando disfluencias (repeticiones, falsos arranques, muletillas) del texto reconocido, una tarea conocida como disfluency restoration.

El modelo se enmarca en el conjunto de datos NPPE-2, un split de entrenamiento orientado a la restauracion de disfluencias en hindi, y se publica bajo licencia Apache-2.0. Con 241.734.912 parametros (aproximadamente 242 millones, coherente con la arquitectura Whisper Small) y un repositorio de 0,5 GB, es un modelo ligero pensado para despliegue en entornos con recursos limitados, no para competicion de gran escala.

Su relevancia actual radica en que aborda un problema poco cubierto: la mayoria de los sistemas ASR transcriben literalmente las disfluencias del habla espontanea, lo que degrada la calidad del texto para tareas posteriores como traduccion, resumen o subtitulado. Este modelo combina reconocimiento y restauracion en un solo paso, con un WER de restauracion de 0,08066 en validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con ajuste fino LoRA |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s tipica de Whisper, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `vasista22/whisper-hindi-small`, un ajuste del Whisper Small original de OpenAI al hindi. Sobre ese checkpoint se aplico un ajuste fino con LoRA (Low-Rank Adaptation) usando el split de entrenamiento de NPPE-2 orientado a restauracion de disfluencias. Segun la model card, la mejor epoca de validacion fue la 1, lo que sugiere un ajuste fino corto y un riesgo de sobreajuste bajo pero tambien un margen de mejora limitado.

La entrada es audio mono remuestreado a 16 kHz, conservando la forma de onda completa; la inferencia se realiza con tamano de lote 1 y decodificacion greedy. El modo de restauracion seleccionado en validacion fue `clean_only`. El repositorio incluye pesos, ficheros de procesador y tokenizador de Whisper, configuracion de generacion, el diccionario de disfluencias y la configuracion de restauracion necesaria para el cuaderno de inferencia que acompana al modelo. No se detalla en la informacion disponible el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en hindi a partir de audio mono a 16 kHz.
- Restauracion de disfluencias: eliminacion de repeticiones, falsos arranques y muletillas del texto transcrito, con modo `clean_only`.
- Generacion de transcripciones limpias orientadas a tareas posteriores (traduccion, resumen, subtitulado).
- Decodificacion greedy con lote de tamano 1, adecuada para inferencia secuencial de baja latencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio adicional ni modo de razonamiento extendido.
- Capacidad multilingue limitada al hindi; no se reportan capacidades en otras lenguas.

## Casos de uso

- Subtitulado de contenido audiovisual en hindi: el modelo transcribe y limpia disfluencias en un solo paso, lo que reduce el trabajo de post-edicion manual de subtitulos para plataformas de video.
- Transcripcion de entrevistas y podcasts: al eliminar repeticiones y muletillas, el texto resultante es mas legible y apto para publicacion o analisis posterior.
- Generacion de actas de reuniones: la salida limpia facilita el resumen automatico y la extraccion de acciones sin necesidad de un paso adicional de normalizacion.
- Preprocesado para traduccion automatica hindi a otras lenguas: reducir disfluencias mejora la calidad de los sistemas de traduccion que consumen la transcripcion.
- Atencion al cliente con voz en hindi: el modelo puede transcribir llamadas y entregar texto limpio a un sistema de analisis de sentimiento o de enrutamiento.
- Investigacion linguistica y de ASR: sirve como linea base para estudiar el impacto de la restauracion de disfluencias en el WER y en metricas de calidad textual en hindi.
- Despliegue en entornos con recursos limitados: sus 242 millones de parametros permiten ejecucion en CPU o GPU de gama baja para prototipos y validaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WER de restauracion (validacion) | 0,08066 | Split interno reservado; no garantiza rendimiento en test de competicion |
| Mejor epoca de validacion | 1 | Ajuste fino corto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (242 M de parametros), mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16: aproximadamente 0,5 GB para los pesos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion: A100, H100 o L4 para alto throughput; RTX 4090 para prototipado.
- Opciones de despliegue: transformers con el procesador de Whisper, vLLM (soporte de modelos Whisper limitado, verificar), llama.cpp no aplica a Whisper de forma estandar, TGI con soporte ASR segun version, o el cuaderno de inferencia incluido en el repositorio.
- Latencia y throughput estimados: no disponibles; la model card solo indica lote de tamano 1 y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NPPE-2 Hindi Disfluency Whisper | 241,7 M | no disponible | hi | Apache-2.0 | Restauracion de disfluencias integrada |
| vasista22/whisper-hindi-small | ~242 M | no disponible | hi | Apache-2.0 | Checkpoint base sin restauracion |
| Whisper Small (OpenAI) | 244 M | 30 s de audio | multilingue | MIT | Referencia general, sin ajuste al hindi |
| Whisper Medium (OpenAI) | 769 M | 30 s de audio | multilingue | MIT | Mayor precision, mayor coste computacional |

La comparativa se limita a los modelos de la familia Whisper; no se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias cuantitativas con alternativas especificas de restauracion de disfluencias en hindi.

## Limitaciones y advertencias

- El WER de validacion se midio en un split interno reservado y no garantiza el rendimiento en el test de la competicion ni en dominios distintos.
- El ajuste fino se detuvo en la epoca 1, lo que puede indicar un entrenamiento insuficiente o un dataset pequeno; conviene validar en datos propios antes de produccion.
- Solo soporta hindi; no se ha evaluado su comportamiento en otras lenguas ni en code-switching hindi-ingles.
- Riesgo de alucinacion tipico de Whisper en segmentos de silencio o audio de baja calidad, agravado por la decodificacion greedy.
- La restauracion de disfluencias puede eliminar informacion que en algunos contextos (analisis linguistico, forense) seria relevante.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda consultar la model card del checkpoint base para atribuciones adicionales.
- No se documentan sesgos especificos; al entrenarse sobre un split concreto de NPPE-2, puede heredar sesgos de dominio y de hablantes de ese corpus.
- No se publican cuantizaciones GGUF/ONNX, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradumnamishra/nppe2-hindi-disfluency-whisper
- Checkpoint base: https://huggingface.co/vasista22/whisper-hindi-small
- Whisper Small de OpenAI (referencia): https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper: https://github.com/openai/whisper
