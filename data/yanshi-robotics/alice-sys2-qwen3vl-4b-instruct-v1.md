# yanshi-robotics/alice-sys2-qwen3vl-4b-instruct-v1

## Resumen

Alice System-2 es un modelo vision-lenguaje (VLM) de 4.022 millones de parametros derivado de Qwen/Qwen3-VL-4B-Instruct mediante un fine-tuning LoRA en bf16 nativo. Lo desarrolla Yanshi-Robotics y esta especializado en tareas de robotica encarnada (embodied AI) dentro del simulador Alice Sorting Factory v2.0.0, con soporte declarado para el brazo robotico SO-101. El modelo actua como "sistema 2" del pipeline: recibe observaciones visuales y produce decisiones de alto nivel, complementando el control reactivo de bajo nivel.

El ajuste se realizo sobre un corpus multitarea sin fuga de datos (zero-leakage) que incluye replay de VQA de mundo abierto, y se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (2,33 GiB) junto con un proyector visual mmproj en F16 (797,4 MiB). Esto lo hace desplegable en hardware modesto mediante Ollama (v0.30+), lo que resulta relevante para prototipado rapido de agentes roboticos en entornos con GPU de consumo.

La relevancia actual del modelo radica en su enfoque: en lugar de un VLM generalista, ofrece un especialista pequeno y cuantizado para un dominio concreto de manipulacion y clasificacion de objetos, con licencia Apache 2.0 que permite uso comercial. No obstante, su validacion fisica en hardware real esta pendiente de verificacion humana supervisada, segun indica el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (derivada de Qwen3-VL-4B-Instruct), con vision merger, DeepStack y bloques ViT superiores ajustados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (LLM), F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base; distribucion en GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal con torre visual (ViT) y proyector hacia el espacio del lenguaje. El fine-tuning se realizo mediante LoRA nativo en bf16 con rango r=16 y alpha=32, aplicado no solo al LLM sino tambien al vision merger, a las capas DeepStack y a los bloques superiores del ViT (18-23), lo que permite adaptar la percepcion visual al dominio de la fabrica de clasificacion. Se entrenaron 2 epocas sobre un corpus multitarea sin fuga de datos, con replay de VQA de mundo abierto para mitigar el olvido catastrofico de capacidades generales de vision-lenguaje.

La innovacion principal es el enfoque de "sistema 2": el modelo se entrena para razonar sobre la escena y emitir decisiones de alto nivel (que objeto manipular, en que orden, con que criterio de clasificacion) en lugar de senales de control motor directas. La distribucion en GGUF Q4_K_M con mmproj F16 separado facilita el despliegue en Ollama y en entornos con recursos limitados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento visual sobre escenas de manipulacion robotica: identificacion de objetos, posiciones y estados en imagenes.
- Decision de alto nivel para clasificacion y ordenacion de objetos en el contexto de Alice Sorting Factory.
- VQA (visual question answering) de dominio especifico, con replay de VQA de mundo abierto para mantener capacidades generales.
- Generacion de texto conversacional en formato chat (pipeline conversational).
- Integracion con el brazo robotico SO-101 como componente de planificacion (sistema 2).
- Despliegue via Ollama con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de objetos en linea de produccion simulada: el modelo recibe imagenes de la cinta y decide la categoria de cada pieza, integrandose en el simulador Alice Sorting Factory v2.0.0 como capa de decision.
- Planificacion de agarre con SO-101: dado un frame de la escena, el modelo selecciona el objeto objetivo y comunica la decision al controlador de bajo nivel del brazo.
- Prototipado rapido de agentes roboticos en Ollama: gracias al GGUF Q4_K_M de 2,33 GiB, un desarrollador puede levantar el modelo en un portatil con GPU de consumo y probar bucles percepcion-decision sin infraestructura cloud.
- Replay y evaluacion de VQA de dominio: el modelo sirve para responder preguntas sobre escenas grabadas y comparar respuestas contra el benchmark Alice-Sys2-Bench v1.0/v1.1.
- Educacion e investigacion en embodied AI: al ser un especialista pequeno con licencia Apache 2.0, es util para experimentos academicos de sistemas 1/sistema 2 en robotica.
- Generacion de datos sinteticos de decision: el modelo puede etiquetar escenas del simulador para ampliar corpus de entrenamiento de otros componentes del pipeline.
- Verificacion de consistencia en tareas multitarea: su entrenamiento multitarea permite usarlo como comprobador de decisiones en flujos de clasificacion con multiples criterios.

## Benchmarks y rendimiento

El autor declara evaluacion offline sobre Alice-Sys2-Bench v1.0 y v1.1 con 88 casos reales provenientes de sort_dev reservado y ejecuciones en vivo. No se publican en la informacion disponible las metricas numericas obtenidas (precision, exactitud, F1 u otras), por lo que no es posible presentar una tabla comparativa de resultados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GiB en total (2,33 GiB del LLM Q4_K_M + 797,4 MiB del mmproj F16), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para margen comodo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta claramente orientado a GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien es viable en CPU con llama.cpp aunque con latencia mayor.
- Opciones de despliegue: Ollama v0.30+ (soporte oficial via Modelfile), llama.cpp (formato GGUF nativo), y potencialmente otros runtimes compatibles con GGUF y mmproj.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Alice System-2 (este) | 4.022 M | no disponible | GGUF Q4_K_M + mmproj F16 | Apache 2.0 | VLM especializado en robotica de clasificacion |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4.000 M | no disponible | safetensors, GGUF | Apache 2.0 | VLM generalista |
| Otros VLM de ~4B para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la especializacion de dominio y la distribucion cuantizada lista para Ollama.

## Limitaciones y advertencias

- Validacion fisica pendiente: el autor indica que el rollout cerrado en hardware SO-101 real queda pendiente de verificacion humana supervisada; los resultados son exclusivamente offline.
- Benchmark limitado: la evaluacion se basa en 88 casos, una muestra reducida que limita la confianza estadistica.
- Especializacion estrecha: el fine-tuning esta orientado a Alice Sorting Factory v2.0.0; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo VLM, puede describir objetos o estados inexistentes en la imagen, especialmente con cuantizacion Q4_K_M.
- Perdida de capacidades generales: aunque se aplico replay de VQA de mundo abierto, el ajuste LoRA puede reducir el rendimiento en tareas generales de vision-lenguaje.
- Idiomas soportados no documentados: no se especifica que lenguas mantiene el modelo tras el ajuste.
- Contexto no documentado: se desconoce la ventana de contexto efectiva en la distribucion GGUF.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la responsabilidad sobre seguridad en robots reales recae en el integrador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanshi-robotics/alice-sys2-qwen3vl-4b-instruct-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Proyecto Alice Sorting Factory: https://github.com/Yanshi-Robotics/alice-sorting-factory (referenciado en la model card)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
