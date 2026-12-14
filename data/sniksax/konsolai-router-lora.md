# Sniksax/konsolai-router-lora

## Resumen

Konsolai router LoRA es un adaptador de bajo rango (LoRA) construido sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512. Lo desarrolla el usuario Sniksax como componente de enrutamiento de intenciones del agente de terminal Konsolai, escrito en Go. El adaptador resuelve un problema muy concreto: clasificar cada peticion entrante del agente en una de cuatro intenciones (answer, lookup, act, build), ademas de estimar el esfuerzo requerido y el idioma de la peticion, devolviendo todo ello como JSON estructurado.

La relevancia del modelo reside en su enfoque de eficiencia: en lugar de invocar un LLM grande para cada decision de enrutamiento, utiliza un modelo de 3B parametros afinado con LoRA que cabe en el repositorio con solo 0,1 GB de pesos. El autor reporta una precision de intencion del 81,9% con un 100% de JSON valido, frente al 58,5% de reglas por palabras clave y el 68,1% del modelo base sin afinar (que solo generaba JSON valido en el 4,3% de los casos).

Se trata, por tanto, de un artefacto especializado y no de un modelo de proposito general. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion. La licencia es Apache 2.0 y el formato de pesos es safetensors en formato PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Ministral-3-3B-Instruct-2512) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el adaptador devuelve el idioma detectado en la salida JSON) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre mistralai/Ministral-3-3B-Instruct-2512, un transformer decoder-only de 3.000 millones de parametros. El adaptador se distribuye como repositorio PEFT de aproximadamente 0,1 GB, lo que implica que solo se almacenan las matrices de bajo rango y no los pesos completos del modelo base. La carga se realiza con transformers aplicando el adaptador mediante PEFT y prompteando con el contrato de enrutamiento definido en el repositorio de codigo del autor, con temperatura 0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas mas alla del propio ajuste LoRA. El autor menciona una "significance gate" fijada antes de obtener los resultados, lo que sugiere un protocolo de evaluacion predefinido, pero no se detalla la metodologia estadistica. La tarea de entrenamiento es clasificacion de intenciones con salida JSON estructurada (intent, effort, language) y el adaptador logra un 100% de JSON valido sin decodificacion restringida, lo que indica que el formato de salida fue aprendido durante el ajuste.

## Capacidades

- Clasificacion de intenciones en cuatro categorias: answer, lookup, act y build.
- Estimacion del esfuerzo requerido por la peticion (campo effort en la salida JSON).
- Deteccion del idioma de la peticion (campo language en la salida JSON).
- Generacion de salida JSON estructurada con un 100% de validez reportada.
- Enrutamiento de bajo coste para agentes: permite decidir cuanto esfuerzo computacional dedicar a cada peticion.
- Generacion de texto heredada del modelo base Ministral-3-3B-Instruct, aunque el adaptador esta especializado en la tarea de enrutamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en un agente de terminal: el adaptador clasifica cada entrada del usuario en answer, lookup, act o build para que el agente Konsolai asigne el nivel de esfuerzo adecuado; es adecuado porque sustituye reglas heuristicas por un clasificador afinado con un 81,9% de precision.
- Reduccion de coste computacional en pipelines de agentes: al decidir la intencion y el esfuerzo antes de invocar un LLM mayor, se evitan llamadas costosas en peticiones simples; el adaptador de 0,1 GB se ejecuta con un modelo de 3B, mucho mas barato que un modelo grande.
- Clasificacion de intenciones en asistentes conversacionales: el modelo devuelve JSON con intencion, esfuerzo e idioma, lo que permite integrar la clasificacion en un backend sin necesidad de decodificacion restringida.
- Deteccion de idioma en tiempo de inferencia: el campo language de la salida JSON puede usarse para enrutar peticiones a modelos o recursos especificos por idioma.
- Orquestacion de herramientas en agentes autonomos: la distincion entre lookup (consulta de informacion) y act (ejecucion de acciones) permite decidir si el agente debe consultar una fuente o ejecutar una herramienta, reduciendo acciones erroneas.
- Prototipado de routers especializados: al ser un LoRA sobre un modelo de 3B con licencia Apache 2.0, sirve como base para afinar routers en dominios concretos con coste de entrenamiento bajo.
- Investigacion sobre clasificacion estructurada: el contraste entre el modelo base sin afinar (4,3% de JSON valido) y el adaptador (100%) es un caso de estudio util para evaluar el efecto del ajuste LoRA en el cumplimiento de formato.

## Benchmarks y rendimiento

| Router | Precision de intencion | JSON valido |
|---|---|---|
| Reglas por palabras clave | 58,5% | 100% |
| Modelo base sin afinar | 68,1% | 4,3% |
| Este adaptador | 81,9% | 100% |

El autor reporta una reduccion del 56% en errores de enrutamiento respecto a las reglas por palabras clave y una mejora de 13,8 puntos sobre el modelo base sin afinar, confirmada por una prueba de significancia fijada antes de los resultados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo de 3B, la VRAM depende del modelo base y de la cuantizacion empleada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, dado que el modelo base es de 3B parametros, pero no se confirma en la informacion disponible.
- Opciones de despliegue: transformers con PEFT (metodo indicado por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de intencion | JSON valido | Licencia |
|---|---|---|---|---|---|
| Konsolai router LoRA (este) | Adaptador sobre 3B | no disponible | 81,9% | 100% | apache-2.0 |
| Modelo base Ministral-3-3B-Instruct-2512 | 3B | no disponible | 68,1% | 4,3% | no disponible |
| Reglas por palabras clave | no aplica | no aplica | 58,5% | 100% | no aplica |

No se dispone de datos de otros adaptadores de enrutamiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo esta entrenado para la tarea de enrutamiento con cuatro intenciones; no debe usarse como modelo de proposito general.
- Dependencia del contrato de prompt: el autor indica que debe promptearse con el contrato de enrutamiento del repositorio de codigo; desviarse de el puede degradar el rendimiento.
- Precision no perfecta: un 81,9% de precision implica que aproximadamente una de cada cinco peticiones se clasifica de forma incorrecta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base puede generar contenido no fiable fuera de la tarea de enrutamiento.
- Limitaciones de idioma: no se documentan los idiomas cubiertos por el adaptador, aunque la salida incluye un campo de idioma detectado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ministral-3-3B-Instruct-2512, no indicada en la informacion disponible.
- Madurez: el repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Sniksax/konsolai-router-lora
- Repositorio del router: https://github.com/SniksaX/konsolai-router
- Repositorio del agente Konsolai: https://github.com/SniksaX/Konsolai
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
