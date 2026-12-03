# XiaomiMiMo/MiMo-V2.6-Flash-MOPD

## Resumen

MiMo-V2.6-Flash-MOPD es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) disperso desarrollado por XiaomiMiMo, el laboratorio de IA de Xiaomi. Con 309.000 millones de parametros totales y solo 15.000 millones activados por token, esta pensado para cargas de trabajo agenticas de largo horizonte que combinan texto, imagen, video y audio. Es la version MOPD (Multi-Teacher On-Policy Distillation) del checkpoint MiMo-V2.6-Flash-RL, lo que significa que se ha destilado el comportamiento de varios profesores especializados por dominio sobre el modelo base ya entrenado con RL.

La relevancia de esta version concreta esta en dos frentes. Por un lado, MOPD2 permite incorporar dominios donde la verificacion automatica es dificil (desarrollo de videojuegos de largo horizonte, investigacion cientifica, inteligencia encarnada) mediante profesores SFT con demostraciones sinteticas. Por otro, el checkpoint corrige de forma explicita el fallo de repeticion de llamadas a herramientas (tool-call repetition), un modo de fallo en el que el modelo reitera la misma llamada sin avanzar, algo especialmente problematico en entornos agenticos.

El modelo soporta una ventana de contexto de 1 millon de tokens, cuatro modalidades de entrada y decodificacion especulativa mediante Multi-Token Prediction (MTP) con un decodificador de 5 capas. Se distribuye bajo licencia MIT, lo que facilita su uso comercial, y esta disponible en formato safetensors con cuantizacion de 8 bits y FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con backbone hibrido SWA/GA, codificadores omni (vision y audio) y bloques MTP |
| Parametros totales | 309B (310.756.322.688 segun safetensors) |
| Parametros activos | 15B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits, FP8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien disponible en ModelScope) |
| Capas (total / SWA / GA) | 48 / 39 / 9 |
| Tamano oculto | 4096 |
| Cabeceras SWA (Q/KV) | 64 / 8 |
| Codificador de vision | MiMo ViT de 681M parametros (28 capas: 24 SWA + 4 Full) |
| Codificador de audio | AudioTokenizer de 308M + patch encoder de audio de 127M |
| Decodificador especulativo | MTP de 5 capas |
| Tamano del repositorio | 177,8 GB |
| Descargas | 41.769 |
| Likes | 85 |

## Arquitectura y entrenamiento

El backbone es un transformer MoE disperso de 48 capas, de las cuales 39 usan atencion de ventana deslizante (SWA) y 9 usan atencion global (GA), con un tamano oculto de 4096 y una configuracion de cabeceras SWA de 64 para query y 8 para clave/valor. Esta combinacion hibrida permite sostener el contexto de 1M tokens sin que el coste de atencion crezca de forma cuadratica en todas las capas. Sobre el backbone se montan codificadores especificos por modalidad: un ViT de 681M parametros para vision (28 capas, 24 SWA y 4 full) y un par audio formado por un AudioTokenizer de 308M y un patch encoder de 127M. La generacion se acelera con un decodificador especulativo MTP de 5 capas.

El entrenamiento parte del checkpoint MiMo-V2.6-Flash-RL y aplica una etapa MOPD2 que destila varios profesores especializados sobre el estudiante de forma on-policy. Los profesores se dividen en dos familias: profesores mixRL, entrenados sobre tareas verificables, y profesores SFT, entrenados con demostraciones sinteticas para tareas abiertas donde disenar una recompensa fiable es complicado. La actualizacion combina tres flujos: MOPD estandar (los profesores mixRL supervisan rollouts autonomos completos), Teacher-Prefix OPD (cada trayectoria con k turnos del asistente genera k prefijos de historial y el modelo produce un turno nuevo por prefijo que el profesor puntua contra ese mismo historial) y SFT-Prefix OPD (el prefijo proviene de una demostracion SFT y el modelo escribe su propia continuacion). Ademas, se incorpora un entrenamiento corto con un profesor especializado que reduce la tasa de repeticion de llamadas a herramientas, convergiendo rapidamente segun el blog tecnico.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprension de imagen mediante el codificador ViT de 681M parametros.
- Comprension de video, etiquetada explicitamente como capacidad del modelo.
- Comprension de audio mediante AudioTokenizer y patch encoder dedicados.
- Razonamiento agentico multi-paso con soporte de tool calling y function calling.
- Mitigacion especifica de la repeticion de llamadas a herramientas, con mejora medida a nivel de respuesta en distintos contextos y harnesses agenticos.
- Capacidades de desarrollo de videojuegos de largo horizonte, investigacion cientifica e inteligencia encarnada, incorporadas via profesores SFT en la etapa MOPD2.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa integrada (MTP de 5 capas) para reducir latencia de generacion.

## Casos de uso

- Agentes autonomos de larga duracion: el modelo puede mantener una sesion agentica de muchos turnos sin agotar el contexto gracias a la ventana de 1M tokens, y la correccion de tool-call repetition evita bucles improductivos en pipelines de automatizacion.
- Analisis de video para monitorizacion: al aceptar video como entrada, puede procesar grabaciones extensas y responder preguntas sobre eventos, util en vigilancia, analisis deportivo o revision de material audiovisual.
- Transcripcion y analisis de reuniones: el codificador de audio permite ingerir directamente el audio de una reunion y generar actas, resumenes y tareas de seguimiento sin un pipeline ASR separado.
- Asistencia al desarrollo de videojuegos: es uno de los dominios cubiertos por los profesores SFT de MOPD2, por lo que resulta adecuado para generar logica de juego, dialogos de NPC y scripts de comportamiento en sesiones largas.
- Automatizacion de investigacion cientifica: el modelo puede encadenar busquedas, lectura de documentos y sintesis en flujos multi-paso, con soporte de tool calling para consultar bases de datos o repositorios.
- Robotica e inteligencia encarnada: al ser un dominio objetivo de MOPD2 y aceptar imagen y video, encaja como planificador de alto nivel que interpreta observaciones visuales y emite comandos estructurados.
- Atencion al cliente multimodal en ingles y chino: puede gestionar conversaciones con adjuntos de imagen (capturas de error, fotos de producto) manteniendo el historial completo en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una figura con la tasa de repeticion de llamadas a herramientas antes y despues de la etapa MOPD, desglosada por longitud de contexto y harness agentico, pero no se proporcionan los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 309B parametros totales, en FP8 o 8 bits el peso ocupa aproximadamente 310 GB, por lo que se necesita un nodo multi-GPU con al menos 320-384 GB de memoria agregada solo para los pesos, mas margen para KV cache y activaciones.
- En precision completa (BF16) los pesos rondarian los 620 GB, lo que exige al menos 8 GPU de 80 GB.
- GPU recomendadas: H100 80GB, H200, A100 80GB o MI300X en configuraciones multi-GPU. No cabe en GPU de consumo.
- No es desplegable en una RTX 4090 (24 GB) ni en ninguna GPU consumer individual, ni siquiera con cuantizacion agresiva, dado el tamano del checkpoint.
- Opciones de despliegue: la model card declara `transformers` como libreria, con `custom_code`; tambien esta disponible en ModelScope. No se documentan en la informacion proporcionada integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El decodificador especulativo MTP de 5 capas esta disenado para reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD | 309B / 15B | 1M | Texto, imagen, video, audio | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Flash-RL | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, ModelScope |
| MiMo-V2.6-Pro-MOPD | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, ModelScope |
| MiMo-V2.6-Pro-RL | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face, ModelScope |

Las variantes Pro y Flash del mismo linaje son los unicos modelos comparables documentados en la informacion disponible; no se aportan datos de parametros, contexto ni rendimiento de las otras variantes. No se dispone de informacion sobre modelos de otros fabricantes con los que comparar de forma fiable.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Alucinacion: no se documentan evaluaciones de veracidad ni tasas de alucinacion; como modelo generativo de gran escala, el riesgo persiste.
- Repeticion de llamadas a herramientas: aunque esta version la mitiga, el fallo no se elimina por completo; conviene monitorizar bucles en produccion con limites de iteraciones y deteccion de llamadas duplicadas.
- Sesgos: no se publica ninguna evaluacion de sesgos ni de seguridad.
- Coste de despliegue: 309B parametros implican infraestructura multi-GPU; no es viable en entornos con GPU unica.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las dependencias de codigo personalizado (`custom_code`) que el checkpoint requiere para cargarse en transformers.
- Contexto largo: aunque se declara 1M tokens, no se aportan resultados de rendimiento en recuperacion de informacion a esa longitud; la calidad puede degradarse en los extremos de la ventana.
- Idiomas de la comunidad: la mayor parte de la documentacion y del soporte comunitario esta en ingles y chino.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- ModelScope: https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Blog del modelo: https://mimo.xiaomi.com/mimo-v2-6
- Blog tecnico sobre repeticion de tool calls: https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
- Informe tecnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Checkpoint base MiMo-V2.6-Flash-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Checkpoint MiMo-V2.6-Pro-MOPD: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- Checkpoint MiMo-V2.6-Pro-RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Plataforma API: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Repositorio GitHub: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
