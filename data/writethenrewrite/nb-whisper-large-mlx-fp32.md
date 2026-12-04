# writethenrewrite/nb-whisper-large-mlx-fp32

## Resumen

nb-whisper-large-mlx-fp32 es una conversión del modelo Whisper large de OpenAI al formato MLX, empaquetada en precisión fp32 por el usuario writethenrewrite. Whisper es un modelo de reconocimiento automático del habla (ASR) entrenado por OpenAI sobre 680.000 horas de audio supervisado multilingüe, y esta variante concreta está pensada para su ejecución en hardware Apple Silicon mediante el framework MLX de Apple. El repositorio, de 6,2 GB, contiene los pesos en fp32 y se publica bajo licencia MIT.

La relevancia de esta ficha es limitada: se trata de una conversión de pesos de un modelo ya existente, no de un modelo nuevo con arquitectura o entrenamiento propios. La model card del autor es prácticamente vacía (solo declara la licencia MIT), por lo que la mayor parte de los datos técnicos procede de las especificaciones conocidas de Whisper large y no de información publicada en este repositorio concreto. Cualquier dato no verificable en la información disponible se marca como tal.

A fecha de la consulta, el repositorio no registra descargas ni interacciones, y no se ha publicado información sobre idiomas soportados, pipeline ni detalles de la conversión. Quien necesite una ficha completa de Whisper large debería consultar los repositorios oficiales de OpenAI, referenciados en la sección de enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large, OpenAI) |
| Parametros totales | no disponible en la informacion proporcionada (Whisper large canonical: ~1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper large procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp32 (esta variante); el ecosistema Whisper admite otras (fp16, int8) no confirmadas aqui |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | MLX (fp32); tamano del repo 6,2 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura ni el proceso de entrenamiento de esta conversión. Por conocimiento del modelo base, Whisper large es un transformer encoder-decoder que procesa espectrogramas de audio de 30 segundos y genera transcripciones token a token, entrenado por OpenAI con supervisión débil sobre un corpus multilingüe de gran escala. Esta variante concreta no aporta detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo ajuste fino adicional: la model card solo declara la licencia MIT.

La única innovación atribuible a este repositorio es el formato de pesos MLX en fp32, orientado a inferencia nativa en Apple Silicon. No se documenta en la información proporcionada ninguna técnica adicional (decodificación especulativa, atención lineal u otras).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), capacidad heredada del modelo Whisper large base.
- Traducción de voz a texto entre idiomas, según las capacidades del modelo base; no confirmado en la información de este repositorio.
- Detección de idioma y marcas temporales, según el modelo base; no confirmado aquí.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio nativo más allá de ASR): no disponible.

## Casos de uso

- Transcripción local en Mac: ejecutar el modelo con MLX en un equipo Apple Silicon para transcribir reuniones o entrevistas sin enviar audio a servicios externos, aprovechando el formato nativo del framework.
- Subtitulado de vídeo: generar transcripciones con marcas temporales (si el modelo base las conserva en esta conversión) para alimentar pipelines de subtitulado; requiere validar el comportamiento concreto de esta variante.
- Prototipado de ASR en investigación: usar los pesos fp32 como referencia de precisión frente a variantes cuantizadas, en experimentos que necesiten comparar degradación.
- Archivado y búsqueda de audio: transcribir grabaciones históricas para indexarlas y permitir búsqueda textual, siempre que se valide la calidad de la conversión.
- Evaluación de MLX frente a otros runtimes: comparar latencia y calidad de esta conversión con implementaciones en PyTorch o llama.cpp sobre el mismo audio.
- Docencia y experimentación: disponer de un Whisper large listo para cargar en MLX sin convertir pesos manualmente, útil en entornos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar en fp32 y pesar 6,2 GB, se requiere memoria unificada suficiente para cargar los pesos completos más las activaciones; en Apple Silicon, un equipo con al menos 16 GB de memoria unificada es el mínimo razonable, y 32 GB ofrece margen.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA en esta variante.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con memoria unificada suficiente; en GPU NVIDIA no aplica sin conversión previa.
- Opciones de despliegue: MLX (framework nativo de esta conversión); otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nb-whisper-large-mlx-fp32 | no disponible (base ~1.550 M) | no disponible (ventanas de 30 s en el base) | MIT | Hugging Face, formato MLX fp32 |
| Whisper large (OpenAI, original) | ~1.550 M | ventanas de 30 s | MIT | Repositorios oficiales de OpenAI |
| Whisper large en otros formatos (GGUF, etc.) | ~1.550 M | ventanas de 30 s | MIT | Distribuciones de la comunidad |

La comparación se limita al modelo base y sus conversiones, ya que la información proporcionada no permite contrastar con alternativas ASR de otros autores sin inventar datos.

## Limitaciones y advertencias

- La model card del autor no documenta el proceso de conversión; no es posible verificar que los pesos sean idénticos al modelo base ni que la calidad se preserve.
- Sin descargas ni validación comunitaria: el repositorio no tiene historial de uso que respalde su fiabilidad.
- Riesgo de alucinación inherente a Whisper en segmentos de audio con ruido o silencio, según el comportamiento conocido del modelo base; no verificado en esta conversión.
- Sesgos del modelo base (variación de calidad entre idiomas y acentos) que esta conversión no corrige ni documenta.
- Licencia MIT declarada, que en principio permite uso comercial; conviene verificar que la conversión respete la licencia del modelo original de OpenAI.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a otros entornos sin conversión.
- No se dispone de información sobre idiomas soportados ni sobre el pipeline de la tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/writethenrewrite/nb-whisper-large-mlx-fp32
- Modelo base Whisper (OpenAI): https://github.com/openai/whisper
- Framework MLX (Apple): https://github.com/ml-explore/mlx
