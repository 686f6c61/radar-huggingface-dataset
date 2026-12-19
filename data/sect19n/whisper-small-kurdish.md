# SECT19N/whisper-small-kurdish

## Resumen

SECT19N/whisper-small-kurdish es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla openai/whisper-small, publicado por el usuario SECT19N en Hugging Face. Su objetivo es la transcripción de audio en kurdo, cubriendo los codigos de idioma ckb (kurdo sorani) y kmr (kurdo kurmanji), dos variantes que el Whisper original de OpenAI no contempla de forma especifica. El modelo se distribuye en formato safetensors con un tamano de repositorio de 1.0 GB y licencia MIT.

El modelo hereda la arquitectura encoder-decoder de tipo transformer de Whisper small, con aproximadamente 244 millones de parametros y una ventana de contexto de audio de 30 segundos, que es la entrada estandar de la familia Whisper. Al tratarse de un fine-tuning sobre una base ya entrenada, el modelo reutiliza las representaciones acusticas y linguisticas aprendidas por Whisper y las adapta al kurdo mediante entrenamiento supervisado adicional.

Su relevancia radica en que el kurdo es un idioma de bajos recursos con escasa cobertura en los sistemas ASR comerciales y en los modelos multilingues generalistas. Un fine-tuning especifico como este permite obtener transcripciones utilizables en aplicaciones de subtitulado, archivo de audio o accesibilidad para comunidades kurdoparlantes, aunque el modelo es muy reciente (creado en diciembre de 2026), tiene cero descargas y requiere acceso restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | ~244 millones (heredados de openai/whisper-small) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (estandar Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | ckb (kurdo sorani), kmr (kurdo kurmanji) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas Mel de 80 canales extraidos de ventanas de audio de 30 segundos, y el decoder genera tokens de texto autoregresivamente. Whisper small cuenta con 12 capas en encoder y 12 en decoder, con una dimension de modelo de 768 y 12 cabezas de atencion.

El entrenamiento especifico de este fine-tuning no esta documentado en la informacion disponible: no se indica el numero de horas de audio kurdo utilizadas, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se especifica si hubo etapas de ajuste con datos etiquetados manualmente o pseudo-etiquetados. El repositorio incluye registros de TensorBoard (tag tensorboard), lo que sugiere que el autor realizo un seguimiento del entrenamiento, pero las curvas y metricas no son accesibles desde la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en kurdo sorani (ckb) y kurmanji (kmr).
- Transcripcion de audio de hasta 30 segundos por segmento, con la posibilidad de encadenar segmentos para audios mas largos mediante procesamiento por ventanas.
- Generacion de texto a partir de audio, incluyendo potencialmente traduccion implicita si el modelo base conserva esa capacidad (no confirmado para este fine-tuning).
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado modo de razonamiento (thinking mode), vision ni audio de salida.
- Capacidades multilingues limitadas a los dos codigos de kurdo indicados; el comportamiento en otros idiomas no esta verificado.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en kurdo: el modelo puede procesar segmentos de 30 segundos y generar transcripciones que, encadenadas, cubren entrevistas, videos o programas de radio en sorani o kurmanji.
- Archivo y digitalizacion de grabaciones historicas en kurdo: permite convertir cintas o archivos de audio en texto indexable para bibliotecas y archivos etnograficos.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos automaticos en emisiones o clases en kurdo, con la ventaja de un modelo ligero (244 millones de parametros) desplegable en hardware modesto.
- Sistemas de atencion al ciudadano en regiones kurdoparlantes: transcripcion de llamadas o mensajes de voz para su posterior clasificacion o enrutamiento.
- Investigacion linguistica y creacion de corpus: generacion masiva de transcripciones para estudios de dialectologia o para entrenar otros modelos de procesamiento del lenguaje natural en kurdo.
- Integracion en pipelines de transcripcion con Whisper: al compartir arquitectura y formato con openai/whisper-small, puede sustituir al modelo base en herramientas existentes (faster-whisper, whisper.cpp, transformers) sin cambios estructurales en el codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision fp16 para los pesos (244 millones de parametros), mas el espacio para activaciones y buffers de audio; en la practica, entre 1.5 y 2.5 GB en fp16 y menos de 1 GB con cuantizacion a 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en GPUs de datacenter como A100 o H100, aunque el modelo no las aprovecha por su reducido tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU con latencia mayor.
- Opciones de despliegue: transformers (Pipeline de automatic-speech-recognition), faster-whisper, whisper.cpp, Ollama (mediante conversion a GGUF), y servidores como vLLM o TGI no estan orientados a Whisper pero pueden adaptarse.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio. Para un modelo de 244 millones de parametros en GPU consumer se espera una transcripcion cercana a tiempo real o mas rapida, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SECT19N/whisper-small-kurdish | ~244 M | 30 s por ventana | ckb, kmr | MIT | Gated en Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | 99 idiomas (kurdo no incluido de forma especifica) | MIT | Abierto |
| openai/whisper-medium | ~769 M | 30 s por ventana | 99 idiomas | MIT | Abierto |
| Modelos ASR especificos para kurdo (p. ej. fine-tunings de wav2vec2 o Whisper) | Variable | Variable | ckb/kmr | Variable | No disponible en la informacion proporcionada |

La principal ventaja frente a openai/whisper-small es la especializacion en kurdo; la desventaja es la falta de validacion publica y el acceso restringido. Frente a whisper-medium, este modelo es mas ligero pero tambien menos capaz en terminos generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning sobre Whisper, hereda los sesgos del modelo base y los del dataset de ajuste, que no se describe.
- Riesgo de alucinacion: Whisper es propenso a generar texto plausible en segmentos con silencio o ruido; este comportamiento puede persistir o acentuarse en un fine-tuning con datos limitados.
- Limitaciones de contexto o idioma: ventana de 30 segundos por segmento; el rendimiento en variantes dialectales no cubiertas por ckb/kmr no esta verificado. No hay datos sobre precision en acentos o habla coloquial.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo tiene cero descargas y cero likes, no hay benchmarks publicados ni documentacion de entrenamiento; se recomienda validarlo con un conjunto de evaluacion propio antes de desplegarlo. El tamano del repositorio (1.0 GB) es mayor que el de los pesos solos, probablemente por incluir checkpoints o registros de TensorBoard.

## Enlaces

- Hugging Face: https://huggingface.co/SECT19N/whisper-small-kurdish
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (referencia del modelo base): https://arxiv.org/abs/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
