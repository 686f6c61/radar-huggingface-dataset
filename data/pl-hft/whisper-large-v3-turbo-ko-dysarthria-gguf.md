# PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF

## Resumen

Whisper-large-v3-turbo-ko-dysarthria-GGUF es una adaptación del modelo de reconocimiento automático del habla (ASR) Whisper large-v3-turbo de OpenAI, publicada por el usuario PL-HFT en Hugging Face. Por el nombre del repositorio, se trata de un ajuste fino orientado al idioma coreano ("ko") y a la transcripción de habla con disartria, una alteración neurológica del habla que afecta a la articulación y que suele degradar el rendimiento de los sistemas ASR convencionales. El sufijo GGUF indica que los pesos se distribuyen en el formato de llama.cpp, pensado para inferencia eficiente en CPU y GPU de consumo.

La model card publicada por el autor es prácticamente vacía: solo declara la licencia MIT, sin descripción del proceso de entrenamiento, datos utilizados, métricas ni instrucciones de uso. No se especifican parámetros, contexto de audio, idiomas soportados ni resultados de evaluación, por lo que la mayor parte de las especificaciones técnicas de esta ficha deben tratarse como no disponibles.

La relevancia de este modelo radica en su nicho: la transcripción de habla disártrica en coreano es un problema poco cubierto por los modelos ASR generalistas, y la disponibilidad en GGUF facilita su despliegue local en entornos clínicos o de investigación con recursos limitados. No obstante, la ausencia de documentación y de métricas hace imprescindible una validación propia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper large-v3-turbo), segun el nombre del repositorio; detalles no disponibles |
| Parametros totales | no disponible (la variante large-v3-turbo de Whisper tiene 809 M de parametros; el ajuste fino no indica cambios de tamano) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos; no confirmado por el autor) |
| Tipos de cuantizacion | GGUF; niveles concretos no disponibles |
| Idiomas soportados | no disponible (el nombre sugiere coreano; no confirmado) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3-turbo, una variante de la familia Whisper de OpenAI con arquitectura transformer encoder-decoder para ASR multilingue. La variante "turbo" reduce el numero de capas del decoder respecto a large-v3, lo que disminuye la latencia de inferencia a costa de una ligera perdida de precision en algunas tareas. El nombre del repositorio sugiere un ajuste fino supervisado sobre audio coreano con disartria, presumiblemente con pares audio-transcripcion de hablantes con esta condicion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de aumentacion de datos, ni si se aplicaron tecnicas como especificacion, RLHF o decodificacion con prompts de contexto. Tampoco se documenta si el ajuste fino cubre solo el decoder, el encoder completo o ambos. Todos estos detalles deben considerarse no disponibles.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio, presumiblemente en coreano y orientado a habla disartrica.
- Transcripcion de audio a texto en formato GGUF, ejecutable con llama.cpp y derivados.
- Capacidades multilingues: no confirmadas; el nombre del repositorio indica especializacion en coreano.
- Tool calling / function calling: no disponible (no es una capacidad propia de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponibles; el modelo es exclusivamente de audio a texto.

## Casos de uso

- Transcripcion clinica de habla disartrica en coreano: el ajuste fino sobre esta condicion permite generar transcripciones de sesiones con pacientes neurologicos donde los modelos ASR generalistas fallan con frecuencia, siempre que se valide la calidad con el propio corpus.
- Subtitulado accesible para personas con alteraciones del habla: util para generar subtitulos automaticos en contenido grabado por hablantes con disartria, mejorando la accesibilidad de materiales audiovisuales.
- Investigacion en logopedia y neurologia: el modelo puede emplearse como herramienta de analisis para estudiar patrones de habla disartrica y comparar su evolucion, gracias a la posibilidad de ejecutarlo localmente en formato GGUF.
- Despliegue en entornos con recursos limitados: al distribuirse en GGUF, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp u Ollama, lo que facilita su uso en consultas o laboratorios sin infraestructura dedicada.
- Prototipado de asistentes de voz para hablantes con disartria: sirve como componente ASR en pipelines de voz a texto para aplicaciones de comunicacion aumentativa y alternativa, aunque requiere validacion previa.
- Evaluacion comparativa de modelos ASR especializados: util como referencia en estudios que comparen el rendimiento de Whisper estandar frente a ajustes finos en condiciones de habla atipica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de aproximadamente 809 M de parametros en GGUF, una cuantizacion de 8 bits requiere del orden de 1 GB y una de 4 bits alrededor de 0,5-0,6 GB, aunque estas cifras son estimaciones basadas en el tamano de la familia y no en datos del autor.
- GPU recomendadas: no disponibles; por tamano, cabria esperar funcionamiento en GPU de consumo como RTX 3060, RTX 4060 o superiores, asi como en CPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido de la familia Whisper large-v3-turbo, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, servidores compatibles con GGUF); no se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF | no disponible (familia ~809 M) | no disponible (Whisper: ventanas de 30 s) | no disponible (coreano presumible) | MIT | GGUF |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | safetensors, transformers |
| openai/whisper-large-v3 | 1550 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | safetensors, transformers |

La comparativa se limita a la familia de origen, ya que no se dispone de datos sobre otros ajustes finos para disartria en coreano. No hay metricas publicadas de este modelo que permitan comparar rendimiento con las variantes base.

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, los datos ni las metricas, por lo que no es posible verificar la calidad del ajuste fino.
- Riesgo de alucinacion y de transcripciones incorrectas, especialmente en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus de ajuste.
- El modelo parece especializado en coreano y en habla disartrica; su rendimiento en otros idiomas o en habla tipica puede degradarse respecto al modelo base.
- No se confirma la cobertura de variantes de disartria (espastica, ataxica, flacida, etc.) ni la diversidad de hablantes del corpus.
- Licencia MIT: permite uso comercial y modificacion, pero al derivar de Whisper conviene revisar las condiciones de la licencia original de OpenAI y las de cualquier dataset de ajuste no documentado.
- Al ser un repositorio sin descargas ni likes y con documentacion minima, no existe evidencia de comunidad ni de mantenimiento; tratar como experimental.
- Para uso clinico o diagnostico, el modelo no debe emplearse como sustituto de evaluacion profesional sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF
- Repositorio de Whisper de OpenAI (modelo base): https://github.com/openai/whisper
- Modelo base en Hugging Face: https://huggingface.co/openai/whisper-large-v3-turbo
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
