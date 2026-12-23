# Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF

## Resumen
Qwen-AgentWorld-35B-A3B es un modelo de lenguaje de tipo "world model" (modelo del mundo) desarrollado por Qwen (Alibaba) y entrenado específicamente para simular entornos de agentes: dado un historial de interacción y una acción del agente, predice la respuesta del entorno (una herramienta, terminal, sitio web o aplicación). Es el primer modelo de lenguaje que cubre siete dominios de interacción agéntica en un único modelo: MCP (tool calling), búsqueda, terminal, ingeniería de software (SWE), Android, web y sistema operativo.

Arquitectura MoE híbrida con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivada de Qwen3.5-35B-A3B-Base. Combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica, lo que permite contexto largo con coste de atención reducido. Se entrenó en tres etapas (CPT, SFT y RL con GSPO) donde el modelado del entorno es el objetivo de entrenamiento desde el preentrenamiento continuo, no un añadido posterior.

La ficha corresponde a la cuantización GGUF publicada por Xylolabs para llama.cpp, con múltiples niveles de cuantización (Q8_0 hasta IQ3_XXS) y métricas de divergencia KL frente al modelo BF16. Es relevante ahora porque permite ejecutar un simulador de entornos agénticos de 35B en hardware de consumo o en una sola GPU profesional, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido MoE: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), 40 capas, dimensión oculta 2048 |
| Parametros totales | 35B (34.660.610.688 según metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix) |
| Idiomas soportados | No disponible (la evaluación incluye texto en inglés, coreano y código) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 135,0 GB con todos los niveles); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-35B-A3B-Base y emplea un layout híbrido: por cada bloque de 10 capas hay tres sub-bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidos de uno de Gated Attention clásica, cada uno con su capa MoE. El embedding de tokens es de 248.320 entradas (padded) y la dimensión oculta es 2048. Esta combinación reduce el coste cuadrático de la atención en contextos largos, algo crítico para un simulador que debe mantener historiales extensos de interacción.

El entrenamiento sigue tres etapas: preentrenamiento continuo (CPT) para inyectar conocimiento de entornos, SFT para activar el razonamiento de predicción del siguiente estado y RL con GSPO para afinar la fidelidad de la simulación. El modelado del entorno es el objetivo de entrenamiento desde la etapa CPT, no una adaptación posterior sobre un LLM generalista. El modelo emplea etiquetas think: razona durante varios miles de tokens antes de responder. La cuantización GGUF de Xylolabs usa imatrix y se evaluó con divergencia KL y acuerdo top-1 frente al BF16 en WikiText-2, chat en formato propio y texto coreano y código reservados.

## Capacidades
- Simulación de entornos de agentes en siete dominios: MCP (tool calling), búsqueda, terminal, SWE, Android, web y sistema operativo.
- Predicción del siguiente estado del entorno dado un historial y una acción del agente.
- Razonamiento en cadena largo (etiquetas think) antes de emitir la respuesta.
- Generalización zero-shot a entornos fuera de dominio (por ejemplo, OpenClaw).
- Perturbaciones controlables y construcción de mundos ficticios.
- Capacidades multilingües parciales: la evaluación incluye preguntas y texto en coreano además de inglés.
- Soporte de tool calling implícito en el dominio MCP.
- Fundamento para agentes multi-paso: el RL de warm-up en trayectorias de un turno transfiere a tareas agénticas multi-turno con tool calling en 7 benchmarks, 3 de ellos totalmente fuera de dominio.
- Solo texto (el repo GGUF es text-only, igual que el original).

## Casos de uso
- Simulación de entornos para entrenamiento de agentes: generar trayectorias sintéticas de terminal, web o Android sin necesidad de infraestructura real, usando el modelo para predecir la respuesta del entorno a cada acción del agente.
- Evaluación offline de agentes: ejecutar un agente candidato contra el simulador para medir su tasa de éxito antes de desplegarlo en entornos reales, reduciendo coste y riesgo.
- Desarrollo de herramientas MCP: probar llamadas a herramientas y flujos de function calling contra respuestas simuladas antes de conectar con servicios reales.
- Generación de datos de entrenamiento para agentes: producir trayectorias multi-turno etiquetadas en dominios como SWE o búsqueda, aprovechando la generalización zero-shot a entornos OOD.
- Pruebas de robustez y perturbaciones: introducir cambios controlados en el entorno simulado (fallos, respuestas inesperadas) para evaluar la resiliencia de un agente.
- Prototipado de agentes de sistema operativo o Android en local: con las cuantizaciones Q4_K_M (22,12 GB) o IQ4_XS (19,54 GB) se puede ejecutar en una GPU de consumo de gama alta o en una sola GPU profesional, sin depender de emuladores.
- Investigación en world models: estudiar la transferencia de RL en trayectorias de un turno a tareas agénticas multi-turno, o la construcción de mundos ficticios como alternativa al entrenamiento en entornos reales.

## Benchmarks y rendimiento
La model card de la cuantización GGUF publica métricas de fidelidad frente al modelo BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat en formato propio, coreano y código reservados; llama.cpp b13263 sobre NVIDIA H200, todas las capas en GPU). El BF16 acierta 7/7 preguntas cortas (dos en coreano).

| Cuantizacion | Tamano | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 36,85 GB | 0,0020 | 98,40% | 7/7 |
| Xylolabs Q5_K_M | 26,46 GB | 0,0046 | 97,53% | 7/7 |
| Xylolabs Q4_K_M | 22,12 GB | 0,0088 | 96,37% | 7/7 |
| Xylolabs IQ4_XS | 19,54 GB | 0,0126 | 95,69% | 7/7 |
| Xylolabs Q3_K_M | 16,84 GB | 0,0278 | 93,64% | 7/7 |
| Xylolabs IQ3_XXS | 13,21 GB | 0,0684 | 90,20% | 7/7 |

Nota del autor: un cambio de batch size por sí solo produce en BF16 una KL media de ~0,001, por lo que los ficheros con una brecha menor están al mismo nivel. Q3_K_M e IQ3_XXS están por debajo de 4,5 bpw y se orientan a configuraciones con memoria limitada. No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware
- VRAM estimada según el tamaño de fichero GGUF más overhead de contexto KV: IQ3_XXS ~13,2 GB; Q3_K_M ~16,8 GB; IQ4_XS ~19,5 GB; Q4_K_M ~22,1 GB; Q5_K_M ~26,5 GB; Q8_0 ~36,9 GB. Con contexto de 32.768 tokens hay que añadir la caché KV correspondiente.
- GPU recomendadas: el autor evaluó en NVIDIA H200 con todas las capas en GPU. Para Q8_0 y Q5_K_M conviene una GPU profesional de 40-80 GB (A100, H100, H200). Q4_K_M e IQ4_XS caben en GPUs de 24 GB (RTX 4090, RTX 3090) si se deja margen para contexto; con contexto largo puede requerir offload parcial.
- En GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores en GPUs de 24 GB; IQ3_XXS y Q3_K_M permiten incluso GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server, b13263 o superior), Ollama y cualquier runtime compatible con GGUF. El modelo base admite Transformers, vLLM y SGLang.
- Comando de referencia: `llama-server -hf Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF:Q4_K_M -c 32768 --temp 0.6 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con 3B activos, el coste por token es bajo en comparación con un denso de 35B, pero el modo think puede generar varios miles de tokens antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B (este) | 35B totales / 3B activos | No disponible (ejemplo con 32K) | World model para 7 dominios agénticos | Apache-2.0 | GGUF (Xylolabs), base en HF/ModelScope |
| Qwen3.5-35B-A3B-Base | 35B / 3B activos | No disponible | LLM generalista base | Apache-2.0 (según repo base) | HF |
| LLMs generalistas de ~30-35B | ~30-35B | Variable | Generación de texto y agentes post-hoc | Variable | Variable |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (world models de lenguaje para simulación de entornos) con los que establecer una comparativa numérica. Frente a un LLM generalista del mismo tamaño, la diferencia clave es que el modelado del entorno es el objetivo de entrenamiento desde CPT, y que cubre siete dominios en un solo modelo.

## Limitaciones y advertencias
- Alucinación: como simulador, puede predecir respuestas de entorno plausibles pero incorrectas; la fidelidad depende de la cuantización (KL media de 0,0684 en IQ3_XXS frente a 0,0020 en Q8_0).
- Modo think: el modelo puede razonar durante varios miles de tokens antes de responder; hay que reservar contexto suficiente o la respuesta puede truncarse.
- Idiomas: los idiomas soportados no están documentados; la evaluación cubre inglés, coreano y código, pero no hay lista oficial de idiomas.
- Cuantizaciones bajas (Q3_K_M, IQ3_XXS, por debajo de 4,5 bpw) degradan notablemente el acuerdo top-1 (93,64% y 90,20%) y se recomiendan solo para entornos con memoria limitada.
- Solo texto: el repo GGUF no incluye capacidades de visión, aunque algunos dominios simulados (Android, web, OS) sean de tipo GUI.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero NOTICE del repo para avisos adicionales.
- Requiere llama.cpp b13263 o superior; versiones anteriores pueden no cargar correctamente los ficheros.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una cuantización reciente sin validación comunitaria extensa.
- Los ajustes de muestreo recomendados son los de Qwen (temp 0,6, top-p 0,95, top-k 20); desviarse de ellos puede afectar a la calidad de la simulación.

## Enlaces
- Repo GGUF: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Informe técnico: http://arxiv.org/abs/2606.24597
- Blog de Qwen: https://qwen.ai/blog?id=qwen-agentworld
- Colección en Hugging Face: https://huggingface.co/collections/Qwen/qwen-agentworld
- ModelScope: https://modelscope.cn/collections/Qwen/Qwen-AgentWorld
- GitHub: https://github.com/QwenLM/Qwen-AgentWorld
- Prompts por dominio: https://github.com/QwenLM/Qwen-AgentWorld/tree/master/prompts
- Demo interactiva: https://qwen.ai/blog?id=qwen-agentworld#interactive-demo-interactive-demo
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
