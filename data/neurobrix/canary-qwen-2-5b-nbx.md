# Neurobrix/canary-qwen-2.5b-nbx

## Resumen

Neurobrix/canary-qwen-2.5b-nbx es una variante del modelo NVIDIA Canary-Qwen 2.5B publicada por Neurobrix, orientada a reconocimiento automatico del habla (ASR) y ejecucion en inferencia local mediante su runtime propio basado en Triton. El modelo deriva del checkpoint nvidia/canary-qwen-2.5b y se distribuye bajo licencia CC-BY-4.0, con acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargarlo.

La propuesta de valor es doble: por un lado, un modelo de audio de 2.500 millones de parametros que combina un encoder de audio con un backbone de la familia Qwen 2.5 para transcripcion y tareas de understanding de audio; por otro, el empaquetado "nbx", que en lugar de distribuir pesos en safetensors o GGUF estandar lo hace en el formato y runtime propios de Neurobrix sobre Triton, buscando despliegue local sin depender de los ecosistemas convencionales de inferencia.

Es relevante ahora porque el repositorio ocupa 20,5 GB y registra 698 descargas y 0 likes desde su creacion el 13 de noviembre de 2026 (ultima actualizacion el 23 de diciembre de 2026), lo que indica un proyecto reciente y de adopcion incipiente. La informacion publicada no detalla la longitud de contexto, los idiomas soportados ni el esquema de cuantizacion, por lo que varios parametros de esta ficha figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible; modelo de audio-LLM derivado de nvidia/canary-qwen-2.5b (backbone Qwen 2.5 de 2,5B) |
| Parametros totales | aproximadamente 2.500 millones (segun el nombre del checkpoint y la referencia al modelo base) |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo ocupa 20,5 GB, coherente con pesos sin cuantizar o con vocabulario de audio embebido, pero no se especifica |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato propietario del runtime Neurobrix ("nbx"), cargado con la libreria neurobrix sobre Triton; no se indica distribucion en safetensors ni GGUF |
| Tarea principal (pipeline) | automatic-speech-recognition |
| Modelo base | nvidia/canary-qwen-2.5b |
| Acceso | restringido (gated) en Hugging Face |
| Libreria | neurobrix |
| Fecha de creacion / actualizacion | 2026-11-13 / 2026-12-23 |

## Arquitectura y entrenamiento

El checkpoint es un finetune o adaptacion de nvidia/canary-qwen-2.5b, un modelo de NVIDIA de reconocimiento automatico del habla que acopla un encoder de audio a un modelo de lenguaje Qwen 2.5 de 2.500 millones de parametros. La ficha del modelo no documenta cambios en la arquitectura respecto al checkpoint base, ni detalles sobre congelacion de capas, adaptadores o estrategia de ajuste. Tampoco se publica informacion sobre el numero de tokens de audio empleados, la composicion del dataset, el uso de RLHF o DPO, o cualesquiera innovaciones tecnicas propias de Neurobrix mas alla del formato de empaquetado.

La aportacion diferenciada de Neurobrix parece residir en el runtime: la libreria neurobrix ejecuta el modelo sobre Triton, lo que en principio permite inferencia local con kernels escritos en Triton y portabilidad entre GPUs sin depender de vLLM, llama.cpp o TGI. No obstante, la informacion disponible no detalla que blastos de la arquitectura estan implementados en Triton, ni el rendimiento conseguido frente al checkpoint original de NVIDIA.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio de entrada, tarea declarada en el pipeline del repositorio.
- Transcripcion de audio a texto mediante el backbone Qwen 2.5 integrado en el modelo base.
- Tareas derivadas de audio-LLM (understanding de audio, p. ej., responder preguntas sobre contenido hablado), siempre segun las capacidades heredadas de nvidia/canary-qwen-2.5b; la ficha de Neurobrix no las enumera explicitamente.
- Ejecucion local mediante el runtime Neurobrix sobre Triton.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio en streaming: no disponible.

## Casos de uso

- Transcripcion de reuniones y podcast en local: el modelo ASR de 2,5B basado en Qwen 2.5 permite procesar audio en maquinas propias con el runtime Triton de Neurobrix, evitando el envio de grabaciones a servicios en la nube.
- Subtitulado y generacion de actas: transliterar audio a texto y posteriormente aprovechar las capacidades del backbone Qwen 2.5 para resumir o estructurar el contenido transcrito en un unico pipeline.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones almacenadas, seguida de extraccion de informacion, con despliegue on-premise para cumplir requisitos de proteccion de datos.
- Investigacion en ASR: evaluacion y comparacion del checkpoint nbx frente al original de NVIDIA para medir el impacto del empaquetado Triton en precision y latencia.
- Prototipado con audio en entornos con GPU NVIDIA consumer: al tratarse de un modelo de 2,5B, es candidato para pruebas locales en tarjetas de gama alta, siempre que el runtime Neurobrix soporte esas GPUs (no verificado en la informacion disponible).
- Reproduccion de experimentos sobre Qwen 2.5 multimodal: servir como punto de partida para finetunes adicionales de audio-LLM partiendo de la licencia permisiva CC-BY-4.0 (con atribucion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 2,5B parametros y el repo de 20,5 GB, la inferencia en precision completa requiere del orden de 5-10 GB de VRAM mas el estado del encoder de audio; en BREN/FP16 se reduciria a la mitad, pero no hay datos de cuantizacion confirmados.
- GPU recomendadas: no disponibles; el runtime se basa en Triton, pero la ficha no enumera GPUs soportadas (A100, H100, RTX 4090, etc.).
- Cabe en consumer GPU: probablemente si en tarjetas con 12-16 GB o mas, pero no confirmado por el autor.
- Opciones de despliegue: libreria neurobrix (formato nbx) como unica via documentada; no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/canary-qwen-2.5b-nbx | ~2,5B | no disponible | CC-BY-4.0 | Hugging Face, gated |
| nvidia/canary-qwen-2.5b (modelo base) | ~2,5B | no disponible | no disponible en la informacion | Hugging Face |
| Otras alternativas de ASR de ~2-3B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint base de NVIDIA, del que este modelo deriva y del que hereda arquitectura y, presumiblemente, rendimiento ASR; no se dispone de datos para contrastarlo con otras familias de ASR.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un finetune del checkpoint de NVIDIA, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en todo modelo generativo; en ASR puede manifestarse como transcripciones inventadas en audio de baja calidad o silencios (no cuantificado).
- Idioma y contexto: la lista de idiomas soportados y la longitud de contexto no estan publicadas; no asumir cobertura multilingue.
- Licencia: CC-BY-4.0 permite uso comercial con atribucion, pero al ser un modelo derivado conviene revisar tambien las condiciones del base nvidia/canary-qwen-2.5b, no incluidas aqui.
- Acceso restringido: el repositorio exige aceptar condiciones en Hugging Face antes de descargar, lo que afecta a la automatizacion de pipelines de descarga.
- Dependencia del runtime: los pesos en formato nbx no son cargables por toolchains estandar; si la libreria neurobrix no es compatible con la plataforma o version de Triton disponible, el modelo resulta inutilizable. Su mantenimiento depende de un unico proyecto con 0 likes y 698 descargas, sin senales de soporte comunitario.
- Falta de transparencia: no hay model card detallada, benchmarks ni especificaciones de cuantizacion, lo que impide evaluar su calidad frente al checkpoint original de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/canary-qwen-2.5b-nbx
- Modelo base referenciado: https://huggingface.co/nvidia/canary-qwen-2.5b
