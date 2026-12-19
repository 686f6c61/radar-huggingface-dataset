# sKT-Ai-Labs/Speed-2-Decider-Pro

## Resumen

Speed 2 Decider Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por sKT-Ai-Labs y entrenado desde cero para una tarea muy concreta: la toma de decisiones tipadas (typed decisions). Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa. No es un asistente conversacional general, sino un decisor especializado que combina la generacion de texto con una salida estructurada por opciones.

El modelo cuenta con 880.507.392 parametros totales segun los metadatos del Hub y se distribuye en formato safetensors con codigo personalizado (custom_code), lo que exige `trust_remote_code=True` para su carga en transformers. Su licencia es Apache 2.0 y el tamano del repositorio es de 3,5 GB. La longitud de contexto, los idiomas soportados y la composicion exacta de parametros activos no estan disponibles en la informacion proporcionada.

La relevancia actual de este modelo radica en su enfoque: en lugar de competir como LLM generalista, se posiciona como un modulo de decision determinista y probabilistica, adecuado para enrutamiento, clasificacion con incertidumbre cuantificada y automatizacion de flujos donde se requiere elegir entre opciones discretas. El modelo incluye una funcion auxiliar de referencia (`decide`) que normaliza las probabilidades entre todas las opciones candidatas, lo que facilita su integracion en pipelines de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), arquitectura personalizada (custom-architecture) |
| Parametros totales | 880.507.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

Speed 2 Decider Pro emplea una arquitectura Mixture-of-Experts entrenada desde cero especificamente para decisiones tipadas. El modelo recibe como entrada un prompt estructurado con instrucciones, un estado y una lista de opciones con etiquetas, y produce como salida la opcion seleccionada junto con probabilidades calibradas. La arquitectura es personalizada (etiquetada como custom-architecture en el Hub), lo que implica que su implementacion depende de codigo remoto y no de una configuracion estandar de transformers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card unicamente indica que el modelo fue entrenado desde cero para la tarea de typed decisions y que la funcion `decide` reproduce el esquema de evaluacion de los benchmarks del autor.

## Capacidades

- Generacion de texto condicionada a un formato de prompt especifico con secciones `### User:` y `### Assistant:`.
- Toma de decisiones tipadas: selecciona la opcion optima de un conjunto de opciones etiquetadas.
- Salida de probabilidades calibradas y normalizadas sobre todas las opciones candidatas mediante la funcion auxiliar `decide`.
- Clasificacion con incertidumbre cuantificada (por ejemplo, enrutamiento entre equipos o categorias).
- Capacidad de seguir instrucciones de formato estricto (lista `Options:` con pares etiqueta-descripcion).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y una lista de equipos (billing, shipping, technical) como opciones, y devuelve la etiqueta del equipo con probabilidades calibradas. Es adecuado porque su salida es directamente accionable y cuantifica la incertidumbre.
- Clasificacion de correos o formularios: dado un texto y un conjunto de categorias predefinidas, el modelo asigna la categoria mas probable. La funcion `decide` permite fijar umbrales de confianza para derivar casos ambiguos a revision humana.
- Automatizacion de aprobaciones y refunds: el modelo puede decidir entre `true`/`false` segun el estado de la solicitud, tal como muestra el ejemplo de la model card ("Should we refund?").
- Sistemas de recomendacion discreta: seleccionar entre un conjunto finito de acciones o productos etiquetados, con probabilidades que permiten rankear alternativas.
- Filtrado y moderacion: decidir si un contenido cumple o no una politica, usando opciones booleanas o categoricas con umbral de confianza.
- Orquestacion de flujos de trabajo: como nodo de decision en pipelines donde cada rama corresponde a una opcion etiquetada, aprovechando la salida probabilistica para registrar la confianza de cada decision.
- Evaluacion de modelos decisores: la funcion `decide` reproduce el esquema de benchmark del autor, lo que permite usarla como referencia en comparativas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la funcion `decide` coincide con el esquema de evaluacion de los benchmarks del autor, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: con 880,5 M de parametros totales, en bfloat16 el peso ocupa aproximadamente 1,76 GB; en float32, unos 3,5 GB. La VRAM total dependera de la longitud de secuencia y del overhead de activaciones, no disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 en inferencia; GPU de datacenter como A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; tambien en GPUs integradas con suficiente memoria compartida, aunque no se documenta.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede limitar su soporte en esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se posiciona como un decisor MoE especializado de ~880 M de parametros, una categoria poco cubierta por los LLM generalistas habituales, por lo que no se ofrecen alternativas concretas sin datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speed 2 Decider Pro | 880.507.392 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para decisiones tipadas con un formato de prompt concreto; fuera de ese esquema su comportamiento no esta documentado.
- Requiere `trust_remote_code=True` y arquitectura personalizada, lo que implica revisar el codigo remoto antes de ejecutarlo en produccion.
- No se documentan sesgos conocidos, pero al ser entrenado desde cero sin datos publicos de composicion, no es posible evaluar sesgos de forma independiente.
- Riesgo de alucinacion en la seleccion de opciones: el modelo siempre elige una opcion del conjunto, por lo que no puede abstenerse; conviene usar umbrales de confianza sobre las probabilidades devueltas.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana maxima ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de informacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- Caveat para produccion: el modelo tiene 364 descargas y 4 likes en el Hub, con una unica version publicada; no hay evidencia de mantenimiento continuado ni de evaluaciones externas.
- La funcion `decide` de la model card asume opciones con etiquetas tokenizables y longitudes variables; en produccion habria que validar el manejo de opciones con caracteres especiales o tokens fuera del vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Imagen de banner: https://cdn-uploads.huggingface.co/production/uploads/6970b3cd48a639796bf613ac/ZpfUFLChp7grUM07AUuro.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
