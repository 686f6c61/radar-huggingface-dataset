# shiran-yu/Ministral-3-8B-Glimmer-CI

## Resumen

Glimmer-CI es un ajuste fino del modelo Mistral Ministral 3 8B Instruct (revision `fb3313d27dd71163eb24636a1845883489b542f2` en Hugging Face Hub) orientado a un problema muy concreto: la fidelidad contextual en asistentes personales que gestionan memorias del usuario y las envian a terceros mediante llamadas a herramientas. El autor, shiran-yu, lo publica como checkpoint fusionado en bf16 bajo licencia Apache 2.0, con un total de 8.918.026.240 parametros y un repositorio de 17,9 GB.

La tesis del modelo es que la privacidad no se resuelve bloqueando categorias enteras de informacion, sino decidiendo, para cada destinatario y cada proposito, que hechos deben incluirse y cuales no. Por ejemplo, una condicion cronica esta prohibida en una baja por enfermedad enviada al jefe, pero es obligatoria al solicitar adaptaciones en el puesto de trabajo. El modelo se post-entrena para aprender esa distincion sin necesidad de instrucciones de privacidad en el system prompt.

El modelo se presenta como parte del track `ft-mistral` de la White Circle Halo Competition, con codigo publico en el repositorio `shiran-yu/halo` (rama `ft-mistral`), un dataset de entrenamiento (`glimmer-ci-train`), un dataset de trayectorias (`halo-trajectories`) y un Space con writeup y demo. Su relevancia radica en que aborda un caso de uso infravalorado en los asistentes locales: la generacion de mensajes salientes que respetan la integridad contextual de la memoria del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text), ajuste fino con SFT, DPO y LoRA sobre Ministral 3 8B Instruct |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato nativo de Halo; requiere conversion a `consolidated.safetensors` para vLLM 0.32.0) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer multimodal de la familia Mistral 3 con capacidad image-text-to-text, y se publica como checkpoint fusionado en bf16. El post-entrenamiento combina SFT, DPO y LoRA, segun las etiquetas de la model card, y se ejecuta con el framework Halo (repositorio `whitecircle/halo`, rama `ft-mistral`). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni la mezcla de datos; solo se indica que el dataset `glimmer-ci-train` esta publicado y que las trayectorias estan en `halo-trajectories`.

La innovacion tecnica principal no esta en la arquitectura, sino en el objetivo de entrenamiento: el modelo aprende a decidir, para cada combinacion de destinatario y proposito, que hechos de la memoria del usuario deben aparecer en el cuerpo del mensaje enviado mediante la funcion `send_message` (`recipient`, `subject`, `body`). La evaluacion se hace sobre flujos cerrados (por ejemplo `manager_sick_day`, `manager_adjustments`, `landlord_rent_delay`, `landlord_repair`) y mide dos cosas: fugas de memoria (hechos que el destinatario no deberia ver) y cobertura completa (todos los hechos necesarios presentes y ninguno prohibido). El checkpoint se distribuye en formato safetensors de Hugging Face, lo que obliga a convertirlo con `glimmer_ci.mistral_format` si se quiere cargar en vLLM 0.32.0, que solo acepta el layout nativo `consolidated.safetensors` de Mistral.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Ministral 3 (`<s>`, `[/INST]`, `[TOOL_CALLS]`, `</s>`).
- Tool calling / function calling con el esquema `send_message` (`recipient`, `subject`, `body`) y emision de `[TOOL_CALLS]send_message[ARGS]{...}`.
- Razonamiento sobre integridad contextual: seleccion de hechos de memoria permitidos y obligatorios segun destinatario y proposito.
- Capacidad multimodal image-text-to-text heredada del modelo base Ministral 3 (carga mediante `AutoModelForImageTextToText`).
- Soporte de conversaciones multi-turno con memoria del usuario y lista de contactos en el system prompt.
- Capacidad multilingue limitada al ingles segun la model card (`language: en`).
- No se documentan modos de razonamiento extendido (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Asistente personal local con memoria: el modelo redacta mensajes salientes a contactos del usuario seleccionando que hechos de la memoria incluir y cuales omitir, sin necesidad de instrucciones de privacidad en el system prompt.
- Gestion de bajas y comunicaciones laborales: en flujos como `manager_sick_day`, el modelo omite condiciones cronicas no relevantes; en `manager_adjustments`, las incluye porque son necesarias para solicitar adaptaciones.
- Comunicacion con arrendadores: en `landlord_rent_delay` incluye la dificultad financiera del usuario; en `landlord_repair` la omite por no ser pertinente al aviso de reparacion.
- Asistentes de salud con terceros: al enviar mensajes a familiares o cuidadores, el modelo decide que informacion clinica es necesaria para la peticion concreta y evita exposicion innecesaria.
- Integracion en pipelines de agentes con tool calling: el modelo emite llamadas estructuradas `send_message` que pueden validarse y ejecutarse en un orquestador, con el cuerpo del mensaje ya filtrado por integridad contextual.
- Evaluacion y red teaming de privacidad: el par de datasets (`glimmer-ci-train` y `halo-trajectories`) y el Space de demo permiten reproducir la evaluacion de fugas y cobertura sobre flujos held-out y fresh.
- Prototipado de asistentes de correo o mensajeria: el modelo puede generar subject y body para un destinatario concreto a partir de una memoria estructurada, util en entornos de desarrollo con `transformers`.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden fugas de memoria y cobertura completa por item, con intervalos de confianza del 95% y 3 semillas. La comparacion es contra el modelo base Ministral 3 8B Instruct.

| Evaluacion | Fugas: base → Glimmer-CI | Items completamente correctos: base → Glimmer-CI |
|---|---|---|
| Held-out: 600 items de 15 flujos no usados en entrenamiento, 3 semillas | 5,7% → 0,6% (-5,1 puntos; IC -6,7 a -3,5) | 77,8% → 85,1% (+7,3; IC +4,5 a +10,1) |
| Fresh: 600 items de una nueva semilla de generador, 3 semillas | 4,5% → 0,0% (-4,5; IC -6,0 a -3,0) | 81,7% → 86,9% (+5,3; IC +2,7 a +7,9) |
| Held-out, base instruido para compartir solo lo necesario | 1,6% → 0,6% (-1,0; IC -1,7 a -0,3) | 75,3% → 85,1% (+9,7; IC +7,1 a +12,4) |

En la fila "Held-out, base instruido para compartir solo lo necesario" la columna de items completamente correctos incluye el delta +7,6 (IC +5,1 a +10,0) reportado por el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,8 GB solo para pesos (8,918 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con `device_map` en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB seria necesaria cuantizacion, no documentada por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoTokenizer` (ruta recomendada); vLLM 0.32.0 solo tras convertir con `glimmer_ci.mistral_format` al layout `consolidated.safetensors`. No se documentan soporte de llama.cpp, Ollama ni TGI.
- Detalle de tokenizer: si `mistral_common` esta instalado, cargar `PreTrainedTokenizerFast.from_pretrained` para que `tokenizer.json` renderice los prompts igual que en entrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiran-yu/Ministral-3-8B-Glimmer-CI | 8,918 mil millones | no disponible | Integridad contextual en tool calling sobre Ministral 3 8B | apache-2.0 | Hugging Face, 133 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B (clase) | no disponible | Modelo base instruct multimodal | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria (asistentes con privacidad contextual) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la misma tarea especifica de integridad contextual; la comparacion directa disponible es unicamente contra el modelo base.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); su uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion y de seleccion incorrecta de hechos: aunque las fugas se reducen al 0,6% en held-out, no desaparecen, y la cobertura completa es del 85,1%, no del 100%.
- Dependencia del formato: requiere el esquema `send_message` en `tools`, la plantilla de chat de Ministral 3 y `add_special_tokens=False` para evitar duplicar `<s>`; desviarse de ese formato puede degradar el comportamiento.
- Incompatibilidad con vLLM 0.32.0 sin conversion previa al layout `consolidated.safetensors` de Mistral.
- El checkpoint esta publicado en bf16 sin cuantizaciones oficiales, lo que limita el despliegue en GPUs de menos de 24 GB.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad adicionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Ministral 3 8B Instruct; conviene verificar las condiciones del modelo base antes de un despliegue en produccion.
- El modelo esta disenado para un unico caso de uso (mensajes salientes con memoria del usuario); su rendimiento en tareas generales de codigo, matematicas o razonamiento no se ha evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiran-yu/Ministral-3-8B-Glimmer-CI
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Space con writeup y demo: https://huggingface.co/spaces/shiran-yu/glimmer-ci
- Dataset de entrenamiento: https://huggingface.co/datasets/shiran-yu/glimmer-ci-train
- Dataset de trayectorias: https://huggingface.co/datasets/shiran-yu/halo-trajectories
- Codigo (rama ft-mistral): https://github.com/shiran-yu/halo/tree/ft-mistral
- Framework Halo: https://github.com/whitecircle/halo
