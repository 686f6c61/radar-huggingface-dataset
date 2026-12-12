# tablinum/Diamond-Beam-35B-A3B-GGUF

## Resumen

Diamond-Beam-35B-A3B es un modelo de lenguaje especializado en béisbol, desarrollado por tablinum, que combina el modelo base Moon-Beam 3 (a su vez derivado de Expedient CTRL-35B-A3B, construido sobre Qwen4-35B) con una capa de herramientas denominada Terrabeam, orientada a consultas SQL sobre registros estadísticos de las Grandes Ligas. El modelo está diseñado para responder preguntas que requieren una caja de anotación, una tabla de estadísticas o una calculadora de reglas, y se distribuye exclusivamente en formato GGUF cuantizado.

La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, aunque el recuento real de pesos en safetensors asciende a 56.376.690.560 parámetros. El repositorio ocupa 145 GB y contiene múltiples niveles de cuantización generados con imatrix, desde IQ1_S hasta Q4_K_XL, lo que permite desplegar el modelo en hardware muy diverso.

Su relevancia actual radica en que ejemplifica un patrón de especialización vertical: en lugar de competir en capacidades generales, el modelo se entrena y evalua sobre tareas de dominio cerrado (béisbol, Statcast, reglas oficiales de la MLB) donde la verificabilidad de las respuestas contra registros fuente es posible. Los pesos GGUF son byte a byte idénticos a los de Moon-Beam 3, de modo que la diferenciación proviene de las herramientas y del flujo de trabajo asociado, no de un reentrenamiento de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Qwen4-35B via Expedient CTRL-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors); designacion comercial 35B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, Q4_K_XL y otros niveles intermedios en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con enrutamiento disperso, heredado de la familia Qwen4-35B a traves de la variante CTRL-35B-A3B de Expedient y posteriormente de Moon-Beam 3. La designacion 35B-A3B indica que, de los aproximadamente 35 mil millones de parametros nominales, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El recuento real de parametros en safetensors (56,4 mil millones) sugiere que el total incluye componentes adicionales o que la cifra comercial no coincide con el conteo fisico de pesos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo base. La innovacion diferencial de Diamond-Beam no reside en los pesos, que son identicos a los de Moon-Beam 3, sino en la integracion con Terrabeam SQL: el modelo genera consultas que se ejecutan contra registros de la MLB y los resultados se incorporan a la respuesta. La model card menciona que distintas cuantizaciones rinden de forma desigual en tareas de dominio: IQ1_S resolvio correctamente una tarjeta de anotacion bajo la regla 9.16, mientras que Q4_K_XL genero la consulta que conto las oportunidades de out, y las prompts mas amplias produjeron errores de puntuacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre beisbol.
- Razonamiento sobre reglas oficiales de la MLB, incluida la regla 9.04 y la 9.16 sobre carreras limpias y reconstruccion de entradas.
- Tool calling y uso de funciones: integracion con Terrabeam SQL para ejecutar consultas sobre tablas estadisticas.
- Razonamiento multi-paso verificable: descomposicion de una pregunta en identificacion de outs, generacion de consulta y calculo de la anotacion.
- Analisis de tablas estadisticas (Statcast, leaderboards) y comparacion de jugadores.
- Capacidad de responder preguntas multiparte cuyas respuestas pueden contrastarse contra registros fuente.
- Soporte de agentes en flujos de scouting y simulacion de decisiones de front office.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reconstruccion de anotaciones oficiales: dado un play-by-play, el modelo identifica las oportunidades de out bajo la regla 9.16 y calcula carreras limpias frente a sucias, como en el ejemplo de la quinta entrada del Game 5 de la Serie Mundial de 2024.
- Scouting asistido por datos: el modelo genera consultas SQL sobre leaderboards de Statcast para filtrar bateadores por promedio, velocidad de salida o tasa de strikeout, y presenta los resultados ordenados.
- Analisis de decisiones de draft: con los registros disponibles en la fecha del draft, el modelo compara selecciones y evalua resultados posteriores de los 300 jugadores elegidos despues.
- Valoracion de intercambios: el modelo puede estructurar el analisis de un traspaso (por ejemplo, Soto y Grisham en diciembre de 2023) contra los cinco jugadores recibidos, usando estadisticas historicas.
- Planificacion de carga para jugadores de dos vias: estimacion de aperturas y apariciones al bate para un perfil tipo Ohtani a partir de datos historicos.
- Comparacion de muestras pequenas de debut: analisis de las primeras 95 apariciones al bate de dos jugadores (Judge 2016 frente a Jones 2026) con promedio, tasa de strikeout y velocidad de salida.
- Educacion y divulgacion de reglas: explicacion de casos controvertidos de anotacion con referencia a las reglas oficiales y a los registros de la MLB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe evaluaciones cualitativas sobre tareas concretas (la entrada del Game 5 y el leaderboard de 2016), pero no presenta tablas con metricas estandar como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un MoE de 56,4 mil millones de parametros en GGUF ocupa aproximadamente entre 15 y 20 GB en cuantizaciones de 2-3 bits, entre 30 y 35 GB en Q4, y mas de 100 GB en precisiones altas; estas cifras son estimaciones generales, no datos del autor.
- La cuantizacion IQ1_S del repositorio esta pensada para hardware con VRAM muy limitada, a costa de precision en tareas de razonamiento.
- GPU recomendadas: no disponibles en la model card. Por tamano, un Q4_K_XL requeriria una A100 de 40 GB o una H100; las cuantizaciones bajas podrian caber en una RTX 4090 de 24 GB o en una RTX 3090.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Diamond-Beam-35B-A3B | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Especializado en beisbol con Terrabeam SQL |
| Moon-Beam-3-35B-A3B | ~35B (designacion) | no disponible | Apache 2.0 | GGUF | Modelo base; pesos identicos a Diamond-Beam |
| Expedient CTRL-35B-A3B | ~35B | no disponible | no disponible | no disponible | Ancestro del linaje, derivado de Qwen4-35B |
| Qwen4-35B | ~35B | no disponible | no disponible | no disponible | Modelo fundacional del que desciende la familia |

La comparativa se limita a la propia genealogia del modelo porque la informacion disponible no incluye alternativas externas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en preguntas de beisbol formuladas de forma amplia: la propia model card reconoce que las prompts generales produjeron errores de puntuacion, y que solo las consultas acotadas y verificables contra registros dieron resultados correctos.
- El rendimiento depende criticamente del nivel de cuantizacion: IQ1_S acerto en la tarjeta de anotacion mientras que otras variantes fallaron en tareas distintas, lo que hace arriesgado usar una sola cuantizacion para todas las tareas.
- La especializacion es estrecha: fuera del dominio del beisbol y de las consultas SQL sobre Statcast, el modelo no ofrece ventajas frente a su base Moon-Beam 3.
- Los pesos son identicos a los de Moon-Beam 3; cualquier mejora proviene del entorno de herramientas, no del modelo en si, lo que implica que un despliegue sin Terrabeam no reproduce los resultados descritos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias sobre la exactitud de los datos de la MLB ni sobre el cumplimiento de los terminos de uso de las fuentes estadisticas.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- El repositorio pesa 145 GB, lo que complica su descarga y almacenamiento en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF
- Modelo base Moon-Beam 3: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Modelo ancestro Expedient CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Demo de scouting y replay: https://huggingface.co/spaces/tablinum/Diamond-Beam-Scouting-Replay
- Archivo de scouting de Judge: https://tablinum-diamond-beam-scouting-replay.static.hf.space/replay.html
- Prompts, salidas y hoja de puntuacion: https://tablinum-diamond-beam-scouting-replay.static.hf.space/inning-model-run.json
- Replay en video: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF/resolve/main/assets/inning-replay.mp4
- Play-by-play del partido: https://www.mlb.com/gameday/dodgers-vs-yankees/2024/10/30/775296/live/summary
- Reglas oficiales de la MLB 2024 (reglas 9.04 y 9.16): https://mktg.mlbstatic.com/mlb/official-information/2024-official-baseball-rules.pdf
- Leaderboard Statcast 2016: https://baseballsavant.mlb.com/leaderboard/statcast?type=batter&year=2016&min=40
- Registro Statcast de Aaron Judge: https://baseballsavant.mlb.com/savant-player/aaron-judge-592450
- Registro Statcast de Spencer Jones: https://baseballsavant.mlb.com/savant-player/spencer-jones-682987
- Noticia sobre la temporada 2026 de Jones: https://www.mlb.com/news/yankees-spencer-jones-has-extreme-swing
- Cobertura del fichaje de Ohtani: https://www.mlb.com/angels/news/angels-officially-introduce-shohei-ohtani-c263185848
- Registro del traspaso de Soto: https://www.mlb.com/press-release/press-release-yankees-acquire-of-juan-soto-and-trent-grisham
