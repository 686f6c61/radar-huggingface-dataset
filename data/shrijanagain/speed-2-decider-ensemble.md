# Shrijanagain/Speed-2-Decider-Ensemble

## Resumen

Speed 2 Max es el checkpoint final de la serie Speed 2, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT Ai Labs (Shrijanagain) para la toma de decisiones tipadas. Su tarea principal no es la generacion de texto abierta, sino seleccionar la opcion optima de un conjunto de alternativas etiquetadas (`Options:`) a partir de un estado o contexto dado, devolviendo ademas probabilidades calibradas sobre cada opcion.

El modelo cuenta con 880 millones de parametros totales en pesos safetensors y un tamano de repositorio de 5,3 GB, con licencia Apache 2.0 y arquitectura personalizada que requiere `trust_remote_code=True` para cargarse con `transformers`. Aunque la model card lo describe como un modelo conversacional, su uso previsto es el de un "decider" especializado en decisiones estructuradas (rutado, clasificacion con etiquetas tipadas, seleccion entre opciones), no un asistente generalista.

La relevancia de este modelo radica en su enfoque: en lugar de forzar a un LLM generalista a devolver una salida JSON o una etiqueta, Speed 2 Max esta entrenado especificamente para puntuar opciones y normalizarlas en probabilidades. El propio autor indica que la serie Speed 2 termina aqui y que el desarrollo continua en Speed X 2.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de arquitectura personalizada, entrenada desde cero |
| Parametros totales | 880.507.392 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; la carga de referencia usa `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe Speed 2 Max como un modelo Mixture-of-Experts (MoE) "ligero" entrenado desde cero especificamente para decisiones tipadas. La arquitectura es personalizada (`custom-architecture`), por lo que la carga requiere `trust_remote_code=True` y el codigo del modelo se distribuye junto a los pesos en el repositorio. No se especifican en la informacion disponible el numero de expertos, el ratio de activacion, la dimension del modelo ni la longitud de contexto.

Tampoco hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El unico detalle funcional relevante es que el modelo esta disenado para emitir una opcion tipada (por ejemplo `true`/`false`, o etiquetas como `billing`, `shipping`, `technical`) y que la probabilidad calibrada se obtiene agregando los log-probabilidades de los tokens de cada opcion candidata mediante una funcion auxiliar incluida en la model card, no mediante una capa de clasificacion explicita.

## Capacidades

- Seleccion de opciones tipadas: dado un estado y una lista de `Options:`, elige la opcion optima y devuelve probabilidades normalizadas sobre todas las alternativas.
- Decisiones binarias y multiclase: la model card muestra ejemplos con opciones booleanas (`true`/`false`) y con etiquetas categoricas (`billing`, `shipping`, `technical`).
- Probabilidades calibradas: la funcion `decide()` de la model card calcula log-probabilidades por opcion y las normaliza con softmax, permitiendo umbrales de confianza.
- Generacion de texto conversacional: el pipeline declarado es `text-generation` y la etiqueta incluye `conversational`, con un formato de prompt tipo `### User:` / `### Assistant:`.
- Idiomas: no disponible.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje del cliente como estado y una lista de equipos como opciones (`billing`, `shipping`, `technical`), y devuelve la etiqueta con mayor probabilidad junto con la distribucion completa; el ejemplo de la model card reproduce exactamente este escenario.
- Clasificacion con umbral de confianza: al devolver probabilidades normalizadas, se puede derivar a revision humana cualquier caso cuya opcion top tenga una probabilidad por debajo de un umbral configurable, algo util en flujos de moderacion o triaje.
- Decisiones booleanas en pipelines: con opciones `true`/`false`, el modelo puede actuar como un clasificador de politicas (por ejemplo, "should we refund?") integrado en un sistema de reglas o en un workflow de atencion al cliente.
- Seleccion de herramientas o acciones en agentes: dado el estado de una conversacion y un conjunto finito de acciones disponibles, el modelo puntua cada accion y permite elegir la siguiente llamada de un agente sin necesidad de un LLM generalista.
- Filtrado previo en pipelines de generacion: como modelo de 880 millones de parametros, puede usarse como primera etapa para decidir si una consulta requiere un modelo mayor o puede resolverse con una respuesta simple, reduciendo coste computacional.
- Investigacion sobre decisiones calibradas: el modelo es un punto de partida para estudiar la calibracion de probabilidades en modelos MoE entrenados especificamente para seleccion entre opciones, con una funcion de evaluacion ya provista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la funcion `decide()` "matches the benchmark setup", pero no incluye tablas de resultados ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880 millones de parametros en `bfloat16`, el peso del modelo ocupa aproximadamente 1,8 GB; sumando el codigo personalizado y las activaciones, se estima un consumo de entre 2 y 4 GB de VRAM. No hay datos oficiales de VRAM publicados.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 4 GB de VRAM deberia poder cargar el modelo en `bfloat16`.
- GPU de consumo: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs de portatil con VRAM suficiente.
- Opciones de despliegue: la carga de referencia es con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`) usando `trust_remote_code=True` y `device_map="cuda"`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura personalizada, el soporte en esos motores no esta garantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con modelos de la misma categoria. La tabla siguiente recoge unicamente los datos verificables de este modelo frente a alternativas genericas de tamano comparable, marcando como "no disponible" los campos sin informacion.

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed 2 Max | 880 M (MoE) | no disponible | Decisiones tipadas con probabilidades | Apache 2.0 | Hugging Face (`Shrijanagain/Speed-2-Decider-Ensemble`) |
| Alternativa generalista de ~1 B | no disponible | no disponible | Generacion de texto | no disponible | no disponible |
| Alternativa especializada en clasificacion | no disponible | no disponible | Clasificacion de texto | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables directos con la misma tarea de decision tipada y probabilidades calibradas.

## Limitaciones y advertencias

- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; conviene auditar dicho codigo antes de usarlo en produccion.
- Alcance restringido: el modelo esta entrenado para seleccionar entre opciones dadas, no para generacion abierta de texto; usarlo como asistente conversacional generalista probablemente produzca resultados pobres.
- Idiomas: no se especifica que idiomas soporta; no hay garantia de comportamiento correcto en castellano.
- Contexto: no se publica la longitud maxima de contexto, por lo que no se puede garantizar el manejo de estados o conversaciones largas.
- Calibracion: las probabilidades se obtienen agregando log-probabilidades de tokens de las opciones; su fiabilidad depende de la tokenizacion de cada etiqueta y no hay metricas publicadas de calibracion (ECE, Brier) que lo respalden.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni sobre tasas de error; al ser un modelo de seleccion, el riesgo principal es elegir una opcion incorrecta con alta confianza.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni terminos de uso aceptable.
- Estado del proyecto: el autor indica que la serie Speed 2 finaliza en este checkpoint y que el desarrollo continua en Speed X 2.7, por lo que no cabe esperar mantenimiento de esta version.
- Repositorio: el ID de la ficha (`Shrijanagain/Speed-2-Decider-Ensemble`) no coincide con el repositorio citado en la model card (`sKT-Ai-Labs/Speed-2-Decider`); conviene verificar cual es el repositorio canonico antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-Decider-Ensemble
- Repositorio citado en la model card: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Coleccion Speed 2 Decider: https://hf.co/collections/sKT-Ai-Labs/speed-2-decider
- Web del autor: https://sktailabs.in
- Demo de chat: https://chat.sktailabs.in
- Documentacion: https://docs.sktailabs.in/docs?doc=Speed+Decider
- Licencia: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Ensemble/blob/main/LICENSE
