# PantagrueLLM/panta-gen-sft

## Resumen

panta-gen-sft es un modelo multimodal de lenguaje de gran tamano desarrollado por PantagrueLLM (autores del articulo FRAAC: Audibert, Portet, Favre y Hjuler) orientado a Comunicacion Aumentativa y Alternativa (CAA/AAC) basada en pictogramas en frances. El modelo acepta como entrada texto, pictogramas del sistema ARASAAC o voz, y genera en una sola pasada texto, pictogramas y voz sintetizada con una voz fija. Esta disenado para tareas de transcripcion multimodal y respuesta a preguntas sencillas en frances de lectura facil (FALC).

Se trata de la version SFT (ajuste supervisado multitarea) previa a la fase de refinamiento con GRPO; el modelo final es `PantagrueLLM/panta-gen-grpo`. La arquitectura es de tipo thinker/talker: un LLM compartido (Ministral-3 8B Instruct) con un codificador de pictogramas (torre de vision Pixtral con perceiver pooling) y un codificador de voz (Whisper large-v3 con adaptador), mas dos decodificadores autorregresivos pequenos acoplados a los estados ocultos del LLM para generar codigos de voz (BiCodec) y secuencias de pictogramas.

El modelo tiene aproximadamente 12.000 millones de parametros en pesos bfloat16 (tamano del repo: 25,9 GB), lo que lo situa en la categoria de modelos multimodales de ~12B. Es relevante como prototipo de investigacion para explorar la generacion conjunta de texto, pictogramas y voz en el ambito de la accesibilidad comunicativa, aunque el propio autor advierte explicitamente que no esta validado para uso real en CAA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker/talker: LLM Ministral-3 8B Instruct + codificador de pictogramas (Pixtral + perceiver pooling) + codificador de voz (Whisper large-v3 + adaptador) + dos decodificadores autorregresivos (voz BiCodec y pictogramas) |
| Parametros totales | 11.997.812.736 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura thinker/talker con un LLM compartido basado en Ministral-3 8B Instruct. Sobre ese LLM se conectan dos codificadores: uno de pictogramas, que combina la torre de vision de Pixtral con perceiver pooling para procesar imagenes de pictogramas ARASAAC, y otro de voz, que usa Whisper large-v3 con un adaptador para procesar audio de entrada. A partir de los estados ocultos del LLM, dos decodificadores autorregresivos pequenos generan de forma paralela las secuencias de pictogramas y los codigos de voz BiCodec, que se decodifican a audio mediante el tokenizador de voz BiCodec incluido en el repositorio (`audio_tokenizer/`).

El entrenamiento corresponde a una fase de SFT multitarea (ajuste supervisado multitarea) antes del refinamiento con GRPO. Las tareas cubiertas son transcripcion multimodal (texto, pictogramas o voz como entrada, con salida de texto, pictogramas y voz) y respuesta a preguntas sencillas en frances de lectura facil (FALC). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta fase. El modelo final con decodificadores refinados mediante GRPO es `PantagrueLLM/panta-gen-grpo`, que comparte LLM, codificadores y procesador con esta version.

## Capacidades

- Generacion de texto en frances, incluyendo respuestas a preguntas sencillas en formato de lectura facil (FALC).
- Generacion de secuencias de pictogramas ARASAAC a partir de texto, pictogramas o voz.
- Generacion de voz sintetizada con una voz fija mediante codigos BiCodec.
- Transcripcion multimodal: entrada de texto, pictogramas o voz, con salida combinada de texto, pictogramas y voz en una sola pasada.
- Procesamiento de imagenes de pictogramas mediante torre de vision Pixtral.
- Reconocimiento de voz mediante Whisper large-v3 con adaptador.
- Generacion conjunta y alineada (en principio) de las tres modalidades de salida.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Investigacion en CAA basada en pictogramas: el modelo permite experimentar con la generacion automatica de secuencias de pictogramas ARASAAC a partir de texto o voz, como base para estudiar la viabilidad de sistemas de comunicacion aumentativa en frances.
- Transcripcion multimodal para accesibilidad: convertir una frase hablada o escrita en una representacion con pictogramas y voz sintetizada, util en prototipos de herramientas de apoyo a la comunicacion en entornos de investigacion.
- Generacion de material en lectura facil (FALC): producir respuestas sencillas en frances acompanadas de pictogramas, como paso previo a la validacion por profesionales en proyectos de investigacion sobre accesibilidad cognitiva.
- Evaluacion de arquitecturas thinker/talker: el modelo sirve como referencia para estudiar el acoplamiento de decodificadores autorregresivos de voz y pictogramas sobre un LLM compartido.
- Prototipado de interfaces de comunicacion aumentativa: integrar el modelo en demos de investigacion que reciban texto o voz y devuelvan pictogramas y audio para evaluar su comportamiento.
- Estudio de coherencia multimodal: analizar hasta que punto las salidas de texto, pictogramas y voz generadas en una sola pasada son consistentes entre si, como linea de investigacion en generacion multimodal.
- Base para el modelo final: servir como punto de partida para comparar con `panta-gen-grpo` el efecto del refinamiento con GRPO en los decodificadores de voz y pictogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~12B parametros en bfloat16, los pesos ocupan aproximadamente 24 GB, por lo que se necesita una GPU con al menos ~24-28 GB de VRAM para inferencia en bfloat16 sin cuantizar (estimacion basada en el tamano de pesos, no en datos del autor).
- GPU recomendadas: no disponible. Por tamano, encajaria en GPUs de 24 GB o mas (por ejemplo, A10G, L4 de 24 GB, RTX 4090 de 24 GB con margen ajustado, A100 40/80 GB, H100).
- Cabe en consumer GPU: posiblemente en RTX 4090 (24 GB) en bfloat16 con margen muy ajustado; no se dispone de datos de cuantizacion para reducir requisitos.
- Opciones de despliegue: la inferencia requiere el paquete `panta_gen` del repositorio GitHub `audibert-alexandre-fra/panta_gen` (con su backend `panta-common`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico modelo relacionado explicitamente mencionado es `PantagrueLLM/panta-gen-grpo`, que comparte LLM, codificadores y procesador con panta-gen-sft y solo difiere en los decodificadores de voz y pictogramas refinados con GRPO.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| panta-gen-sft | ~12B | no disponible | no disponible | Version SFT previa a GRPO |
| panta-gen-grpo | ~12B (comparte LLM y codificadores) | no disponible | no disponible | Modelo final con decodificadores refinados por GRPO |

## Limitaciones y advertencias

- Prototipo de investigacion: el autor indica explicitamente que el modelo no ha sido probado en entornos reales de CAA y no debe usarse con ese proposito.
- No validado para CAA: no ha sido evaluado con usuarios de CAA, cuidadores ni clinicos; no debe emplearse como ayuda a la comunicacion ni en entornos medicos, educativos o asistenciales.
- Pruebas de seguridad limitadas: como cualquier LLM, puede producir contenido incorrecto, sesgado, inapropiado o danino; no ha pasado evaluaciones exhaustivas de seguridad ni red teaming.
- Consistencia de salida no garantizada: el texto, los pictogramas y la voz generados pueden contener errores o contradecirse entre si, y las secuencias de pictogramas pueden resultar enganosas o alterar el significado pretendido.
- Uso responsable: el autor pide usarlo solo con fines de investigacion, con revision humana de las salidas y sin confiar en ellas para asesoramiento o toma de decisiones.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar las condiciones de uso comercial.
- Cobertura linguistica limitada al frances.
- Longitud de contexto no disponible, lo que dificulta planificar escenarios de conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/PantagrueLLM/panta-gen-sft
- Modelo final (GRPO): https://huggingface.co/PantagrueLLM/panta-gen-grpo
- Articulo FRAAC (arXiv): https://arxiv.org/abs/2611.20094
- Repositorio GitHub de inferencia: https://github.com/audibert-alexandre-fra/panta_gen
