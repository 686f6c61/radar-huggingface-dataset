# sKT-Ai-Labs/Speed-2-Max

## Resumen

Speed 2 Max es el checkpoint final de la serie Speed 2, un modelo de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para la toma de decisiones tipificadas ("typed decisions"). A diferencia de un modelo generativo convencional, su tarea principal es recibir un estado actual y un conjunto de opciones etiquetadas (`Options:`) y seleccionar la opcion optima junto con probabilidades calibradas sobre cada alternativa. El modelo cuenta con aproximadamente 880 millones de parametros totales segun los metadatos del Hub, se distribuye en formato safetensors con codigo personalizado (`trust_remote_code`) y esta publicado bajo licencia Apache 2.0.

La relevancia de este lanzamiento radica en su enfoque especializado: en lugar de competir como un asistente generalista, se posiciona como un "decision model" ligero que puede integrarse en pipelines de enrutamiento, clasificacion de tickets, sistemas de recomendacion o agentes que necesitan elegir entre acciones discretas con una medida de confianza. La model card indica que la serie Speed 2 termina en este checkpoint y que el siguiente paso del proyecto es Speed X 2.7.

El modelo esta etiquetado con `text-generation` y `conversational`, pero su arquitectura y formato de prompt (`### User:` / `### Assistant:`) estan orientados especificamente a la seleccion entre opciones. El repositorio ocupa 5.3 GB, lo que sugiere pesos en precision alta (probablemente bfloat16 o float32) para sus 880 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de arquitectura personalizada, orientada a decisiones tipificadas |
| Parametros totales | 880.507.392 (aprox. 880 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16 en el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Speed 2 Max emplea una arquitectura Mixture-of-Experts entrenada desde cero, con un diseno personalizado (`custom-architecture`) que expone una interfaz de generacion compatible con `transformers` mediante `AutoModelForCausalLM` y codigo remoto. El modelo no esta pensado para generar texto libre extenso, sino para producir una etiqueta de opcion a partir de un prompt estructurado que incluye instrucciones, estado y una lista de opciones con identificadores y descripciones. La model card proporciona una funcion auxiliar (`decide`) que calcula la probabilidad normalizada de cada opcion mediante log-softmax sobre los logits de los tokens correspondientes a cada identificador, lo que confirma que el modelo puntua cada opcion de forma comparable.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de la propia arquitectura MoE y el enfoque de decisiones tipificadas. Tampoco se detalla el numero de expertos ni la estrategia de enrutamiento. La unica referencia al proceso de entrenamiento es que fue "trained from scratch" para decisiones tipificadas.

## Capacidades

- Seleccion de opciones tipificadas: dado un estado y un conjunto de opciones etiquetadas, devuelve la opcion optima.
- Probabilidades calibradas: la funcion `decide` de la model card normaliza los logits por opcion para obtener una distribucion de probabilidad sobre las alternativas.
- Generacion de texto conversacional: etiquetado como `conversational` y `text-generation`, con formato de prompt `### User:` / `### Assistant:`.
- Integracion con `transformers`: carga mediante `AutoTokenizer` y `AutoModelForCausalLM` con `trust_remote_code=True`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo esta orientado a decisiones de un solo paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y un conjunto de equipos o categorias como opciones, y devuelve la asignacion mas probable junto con la distribucion de confianza. Es adecuado porque su formato de prompt esta disenado exactamente para este patron y las probabilidades permiten aplicar umbrales de escalado.
- Clasificacion de intenciones en asistentes conversacionales: ante una consulta del usuario, se ofrecen las intenciones candidatas como opciones y el modelo selecciona la mas probable. La salida probabilistica permite derivar a un humano cuando la confianza es baja.
- Decisiones binarias en flujos automatizados: preguntas del tipo "should we refund?" con opciones `true`/`false`, tal como aparece en el ejemplo de la model card, para automatizar aprobaciones o rechazos con trazabilidad de la probabilidad.
- Sistemas de recomendacion discreta: seleccionar entre un conjunto finito de acciones (enviar cupon, ofrecer descuento, no hacer nada) a partir del estado del cliente, usando las probabilidades para priorizar o para A/B testing.
- Agentes con accion discreta: como componente de seleccion de herramienta o siguiente accion en un agente, donde el espacio de acciones es pequeno y etiquetado, y se requiere una decision rapida con confianza cuantificada.
- Filtrado y moderacion por categorias: clasificar contenido en un conjunto predefinido de categorias de riesgo o tematicas, aprovechando que el modelo puntua cada opcion de forma independiente y comparable.
- Evaluacion de politicas de negocio: dado un estado y varias politicas candidatas, obtener la probabilidad asignada a cada una para analizar el comportamiento del modelo antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la funcion `decide` "matching the benchmark setup", pero no incluye tablas, metricas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 1.8 GB; en float32, unos 3.5 GB. El repositorio completo ocupa 5.3 GB, lo que incluye posibles ficheros adicionales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; una RTX 4090, A100 o H100 ejecutarian el modelo con holgura.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8-16 GB), RTX 4070 o superiores. Tambien es viable en GPU integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: al requerir `trust_remote_code` y una arquitectura personalizada, la via principal es `transformers` con `AutoModelForCausalLM`. No hay evidencia en la informacion disponible de soporte en vLLM, llama.cpp, Ollama o TGI; la conversion a GGUF no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos MoE ligeros de la misma escala, pero sin datos de rendimiento la comparacion seria especulativa.

| Modelo | Parametros totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Speed 2 Max | 880 M | no disponible | Apache 2.0 | Decisiones tipificadas (MoE) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta la composicion del dataset de entrenamiento ni analisis de sesgos.
- Riesgo de alucinacion: el modelo esta disenado para elegir entre opciones dadas, por lo que el riesgo principal no es inventar contenido sino asignar probabilidades mal calibradas a opciones fuera de distribucion. No hay datos sobre calibracion fuera del ejemplo de la model card.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles; el ejemplo de la model card esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; el uso de `trust_remote_code=True` implica ejecutar codigo del autor, lo que anade un riesgo de seguridad que conviene auditar antes de desplegar en produccion.
- Caveats para produccion: al ser un checkpoint final de una serie que el autor declara terminada ("Speed 2 Series End Here"), no cabe esperar mantenimiento de la serie Speed 2. La arquitectura personalizada limita la portabilidad a otros motores de inferencia. El numero de descargas (223) y likes (3) es bajo, por lo que no hay una comunidad amplia que haya validado el modelo en escenarios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Max
- Web del autor: https://sktailabs.in
- Speed Chat: https://chat.sktailabs.in
- Documentacion de Speed Decider: https://docs.sktailabs.in/docs?doc=Speed+Decider
- Coleccion Speed 2 Decider: https://hf.co/collections/sKT-Ai-Labs/speed-2-decider
- Licencia (referencia en el repo de la coleccion): https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Ensemble/blob/main/LICENSE
