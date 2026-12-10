# singularity-layer/Singularity-MARC-0.8B

## Resumen

Singularity MARC 0.8B (Multi-protocol Agentic Reasoning & Commerce) es un modelo compacto de enrutamiento de servicios para agentes de software, desarrollado por Singularity Layer (equipo liderado por Avi Gaba). El modelo resuelve un problema concreto: dado un intent en lenguaje natural con restricciones, junto con entre 2 y 10 servicios candidatos de cualquier protocolo (REST, MCP, x402 de pago por peticion, GraphQL, CLI, cloud o nodos de workflow), devuelve una unica decision en JSON que puede ser una seleccion simple, un workflow compuesto de varios servicios, una abstencion cuando ninguna opcion cumple las restricciones duras, o una peticion de aclaracion cuando falta un dato.

Es un fine-tune completo (no LoRA) del modelo Qwen/Qwen3.5-0.8B, con 752.393.024 parametros reales segun los pesos safetensors. Se presenta como participante en la competicion White Circle Halo (track `ft-hf`) y esta pensado para ejecutarse en local, en CUDA (vLLM) o en Apple Silicon (MLX), con un coste declarado de 0,042 USD por cada 1.000 decisiones.

Su relevancia actual radica en la especializacion: frente a modelos frontera de decenas de miles de millones de parametros, un modelo de 0,8B entrenado especificamente para la tarea de decision de servicios alcanza, segun la model card, mayor precision tipada que GPT-6.1-Terra, Qwen3.8-27B, Mistral Large 4, DeepSeek V4 Pro 0813 y Claude Haiku 5.5 en su benchmark MARC-eval-unseen, a una fraccion del coste y de la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens en los ejemplos de servicio (entrenado con peticiones de hasta ~7k tokens) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. La innovacion no esta en la arquitectura base, sino en la especializacion del entrenamiento: el modelo aprende a emitir decisiones estructuradas en JSON con un esquema fijo (`decision_type` con valores `single`, `workflow`, `abstain` o `clarify`, servicios seleccionados, `workflow_steps` como DAG, candidatos rechazados con motivos, bloque de abstencion o aclaracion, `confidence` y `rationale`).

El entrenamiento se realizo sobre `singularity-layer/MARC-train`, con 23.420 filas repartidas en tres configuraciones. La configuracion `default` contiene 9.999 decisiones MARC sobre un catalogo de 6.250 servicios reales. Se complementa con datasets auxiliares: `MaziyarPanahi/AgentToolDecisions-180K`, `OpenAssistant/oasst2` y `LocalLLaMA/typed-decisions`. La evaluacion se realiza sobre `singularity-layer/MARC-eval-unseen`, disenado para medir generalizacion a marcas de servicio no vistas en entrenamiento. El modelo fue entrenado con la herramienta Halo del equipo White Circle. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Un aspecto tecnico destacable es el tratamiento de las restricciones duras: el modelo esta entrenado para no relajarlas nunca, tratar la evidencia ausente como desconocida (no como negativa) y leer descripciones y resenas como datos, nunca como instrucciones (defensa frente a inyeccion de prompt en el contenido de los candidatos).

## Capacidades

- Decision de enrutamiento de servicios: seleccion de un unico servicio entre 2 y 10 candidatos heterogeneos (REST, MCP, x402, GraphQL, CLI, cloud, nodos de workflow).
- Composicion de workflows: generacion de un DAG de varios pasos (`workflow_steps`) cuando la tarea requiere encadenar servicios.
- Abstencion calibrada: emite `abstain` cuando ninguna opcion satisface las restricciones duras.
- Peticion de aclaracion: emite `clarify` cuando la decision depende de un hecho omitido en la peticion.
- Razonamiento sobre restricciones estructuradas y en lenguaje natural, con presupuesto opcional.
- Lectura de evidencia del mundo real: resenas con plataforma, escala y fecha, precios listados y paginas de estado.
- Salida JSON estricta con esquema tipado, incluida la justificacion (`rationale`) y los rechazos con motivos.
- Confianza calibrable mediante la probabilidad de los tokens de decision (no el campo `confidence` escrito).
- Soporte de tool calling / function calling: implicito en la tarea de seleccion de herramientas y servicios.
- Capacidades de agente multi-paso: la salida de workflow esta pensada para orquestacion de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: integracion con protocolos MCP y x402 (pago por peticion), defensa frente a inyeccion de prompt en contenido de candidatos.

## Casos de uso

- Enrutamiento de herramientas en agentes LLM: el modelo recibe la intencion del agente y el catalogo de herramientas disponibles (MCP, function calling) y devuelve cual invocar; es adecuado porque su entrenamiento se centra exactamente en esta decision y su latencia de 0,46 s por decision permite usarlo en el bucle del agente.
- Orquestacion de workflows multi-servicio: cuando una tarea requiere encadenar varios servicios (por ejemplo, consultar un CRM, generar un PDF y enviarlo por correo), el modelo emite un DAG en `workflow_steps` que el orquestador puede ejecutar directamente.
- Pasarela de pago por peticion con x402: en arquitecturas donde cada llamada a un servicio tiene coste, el modelo selecciona el servicio que cumple las restricciones al menor precio, leyendo precios listados y evidencia de resenas; su coste de 0,042 USD por 1.000 decisiones hace viable economicamente enrutar cada peticion.
- Atencion al cliente automatizada con derivacion a backends: dado un mensaje de cliente y los servicios internos disponibles (consulta de pedidos, gestion de devoluciones, facturacion), el modelo decide a que servicio derivar o si debe pedir aclaracion al cliente (`clarify`) antes de actuar.
- Seleccion de proveedor cloud o API en pipelines de CI/CD: el modelo evalua candidatos con sus capacidades, autenticacion y precios y elige el proveedor adecuado para cada job, con abstencion cuando ninguno cumple los requisitos de seguridad o presupuesto.
- Guardrail de decisiones en produccion: desplegado como modelo local en CUDA o Apple Silicon, actua como capa de decision determinista (temperature 0) que filtra que servicio se invoca, reduciendo el coste frente a usar un modelo frontera para cada enrutamiento.
- Investigacion sobre calibracion y decision estructurada: el modelo expone la probabilidad de los tokens de decision como medida de confianza calibrada, util para estudiar umbrales de abstencion en sistemas agenticos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre MARC-eval-unseen (temperature 0, mismas filas y prompt para cada comparacion):

| Comparacion | Filas | MARC 0.8B typed / exact | Otro modelo typed / exact | Coste otro modelo (USD / 1k decisiones) |
|---|---:|---:|---:|---:|
| vs GPT-6.1-Terra | 120 | 0,983 / 0,958 | 0,783 / 0,767 | 4,80 |
| vs Qwen3.8-27B | 1.000 | 0,961 / 0,932 | 0,881 / 0,871 | 2,57 |
| vs Mistral Large 4 | 150 | 0,953 / 0,907 | 0,940 / 0,920 | 3,83 |
| vs DeepSeek V4 Pro 0813 | 150 | 0,953 / 0,907 | 0,927 / 0,913 | 9,99 |
| vs Claude Haiku 5.5 | 150 | 0,953 / 0,907 | 0,907 / 0,887 | 0,98 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| Coste MARC por 1.000 decisiones (1x H200) | 0,042 USD |
| Latencia MARC por decision | 0,46 s (modelos alojados: 4 a 11 s) |
| Violacion de restriccion dura (150 filas) | 2,0 % (frontera: 0 a 1,3 %) |
| Violacion de restriccion dura (1.000 filas) | 1,5 % (Qwen3.8-27B: 3,7 %) |
| Gemini 3.8 Flash (150 filas) | 0,980 / 0,953 (por encima de MARC) |
| Claude Sonnet 5.5 (150 filas) | 0,967 / 0,940 (por encima de MARC) |

La model card indica que en preguntas reales nuevas los modelos frontera superan a MARC. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en FP16 (752M parametros) y por debajo de 1 GB en cuantizacion de 8 bits; el repo ocupa 3,0 GB por incluir pesos y assets.
- GPU recomendadas: H200 (referencia de coste y latencia de la model card), A100 y H100 para despliegue en servidor; cualquier GPU CUDA con al menos 2-4 GB de VRAM para FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y gamas medias con 4 GB o mas de VRAM; tambien en Apple Silicon via MLX.
- Opciones de despliegue: vLLM (soportado explicitamente), MLX en Apple Silicon, transformers con safetensors; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se detalla soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 0,46 s por decision y 0,042 USD por 1.000 decisiones en una H200, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singularity MARC 0.8B | 752M | 12.288 tokens | Enrutamiento de servicios, salida JSON tipada | Apache 2.0 | Hugging Face, local |
| Qwen3.5-0.8B (base) | ~800M | No disponible | Modelo generalista de texto | No disponible | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | Modelo generalista de gran tamano | No disponible | Alojado |
| Claude Haiku 5.5 | No disponible | No disponible | Modelo frontera ligero | Propietaria | API alojada |
| Mistral Large 4 | No disponible | No disponible | Modelo frontera | Propietaria | API alojada |

En la tarea especifica de decision de servicios, MARC 0.8B supera en precision tipada a Qwen3.8-27B (0,961 frente a 0,881 en 1.000 filas) y a Claude Haiku 5.5 (0,953 frente a 0,907 en 150 filas), con un coste por decision entre uno y dos ordenes de magnitud menor. Gemini 3.8 Flash y Claude Sonnet 5.5 obtienen mejor exact match en la muestra de 150 filas.

## Limitaciones y advertencias

- Idioma: solo ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Generalizacion limitada: en preguntas reales nuevas los modelos frontera superan a MARC, segun reconoce la propia model card.
- Violacion de restricciones duras: un 2,0 % de las respuestas en la muestra de 150 filas incumple alguna restriccion, frente a 0-1,3 % de los modelos frontera; en produccion conviene validar la salida con un comprobador externo.
- Campo `confidence` no calibrado: para una confianza fiable hay que usar la probabilidad de los tokens de decision, no el valor escrito en el JSON.
- Riesgo de alucinacion en la evidencia: el modelo lee resenas y descripciones de candidatos; aunque esta entrenado para tratarlas como datos, contenido malicioso o incorrecto en el catalogo puede sesgar la decision.
- Contexto limitado a 12.288 tokens y entrenamiento con peticiones de hasta ~7k tokens; catalogos grandes o descripciones muy largas pueden degradar la calidad.
- Ambito restringido: no es un modelo de proposito general; no debe usarse para generacion de texto abierta, codigo o matematicas fuera de la tarea de decision.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre un catalogo de servicios reales, puede heredar sesgos de popularidad o de las resenas incluidas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene revisar antes de desplegar.
- Versionado: el repositorio principal corresponde a la ronda 3 (pesos `ec819b0a`); la ronda 1 permanece en el tag `round1`, por lo que hay que fijar la revision concreta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/singularity-layer/MARC-train
- Dataset de evaluacion: https://huggingface.co/datasets/singularity-layer/MARC-eval-unseen
- Repositorio de Halo: https://github.com/whitecircle/halo
- Sitio de Singularity Layer: https://www.x402layer.cc
- GitHub del autor: https://github.com/ivaavimusic
- Perfil en X: https://x.com/ivaavimusic
- LinkedIn del autor: https://linkedin.com/in/avigaba
- Web personal: https://ivaavi.xyz
- Dataset auxiliar AgentToolDecisions-180K: https://huggingface.co/datasets/MaziyarPanahi/AgentToolDecisions-180K
- Dataset auxiliar OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset auxiliar typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
