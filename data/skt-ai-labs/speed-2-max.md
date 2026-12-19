# sKT-Ai-Labs/Speed-2-Max

## Resumen

Speed 2 Max es el checkpoint final de Speed 2, un modelo de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para la toma de decisiones tipadas (typed decisions). A diferencia de un modelo generativo generalista, su tarea principal es recibir un estado actual y un conjunto de opciones etiquetadas y seleccionar la opcion optima junto con probabilidades calibradas sobre cada alternativa.

El modelo emplea una arquitectura personalizada (custom-architecture) con pesos en formato safetensors y requiere trust_remote_code para su carga en transformers. Cuenta con 880.507.392 parametros totales segun los metadatos del Hub y un tamano de repositorio de 5,3 GB. La licencia es Apache 2.0.

Su relevancia radica en que propone un enfoque especializado para tareas de clasificacion y enrutamiento con salida probabilistica calibrada, orientado a escenarios de agentes y sistemas de decision automatizada, en lugar de competir como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de arquitectura personalizada |
| Parametros totales | 880.507.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Speed 2 Max es un modelo MoE disenado especificamente para decisiones tipadas. La model card indica que fue entrenado desde cero y que su arquitectura es personalizada (custom-architecture), lo que implica que no se apoya en una configuracion estandar de transformers y exige trust_remote_code=True para cargar el modelo. El modelo recibe un prompt con instrucciones, un estado y una lista de opciones con identificadores tipados, y devuelve la opcion seleccionada junto con probabilidades normalizadas calculadas mediante log-softmax sobre las opciones candidatas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El numero de parametros activos del MoE no esta disponible en la informacion proporcionada.

## Capacidades

- Seleccion de decisiones tipadas: dado un estado y un conjunto de opciones, el modelo elige la opcion optima y devuelve probabilidades calibradas sobre cada candidata.
- Generacion de texto conversacional: la model card lo etiqueta como conversational y text-generation, con un formato de prompt basado en turnos de usuario y asistente.
- Salida probabilistica: permite obtener distribuciones de probabilidad normalizadas sobre las opciones, util para umbrales de confianza y enrutamiento.
- Integracion con transformers: se carga mediante AutoModelForCausalLM y AutoTokenizer con trust_remote_code.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y un conjunto de equipos o categorias como opciones, y devuelve la opcion mas probable con su probabilidad. Es adecuado porque su tarea nativa es exactamente la seleccion entre alternativas tipadas, como muestra el ejemplo de la model card con equipos de billing, shipping y technical.
- Clasificacion con umbral de confianza: en pipelines de moderacion o triaje, las probabilidades calibradas permiten derivar a revision humana cuando la probabilidad maxima es baja, reduciendo errores en produccion.
- Decisiones booleanas automatizadas: preguntas del tipo "should we refund?" con opciones true/false, utiles en flujos de negocio donde se requiere una respuesta binaria con confianza asociada.
- Agentes de seleccion de herramientas: si se dispone de un catalogo de acciones, el modelo puede elegir cual ejecutar a partir del estado actual, aunque el soporte de tool calling no esta documentado.
- Sistemas de recomendacion de siguiente paso: en asistentes conversacionales, seleccionar entre opciones de respuesta o accion predefinidas para mantener el dialogo controlado.
- Evaluacion de politicas y reglas: dado un estado y un conjunto de acciones permitidas, el modelo puede servir como componente de decision en sistemas de gestion de flujos con reglas tipadas.
- Clasificacion de intenciones en chatbots: mapear la entrada del usuario a una intencion predefinida con distribucion de probabilidad sobre las candidatas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880.507.392 parametros en bfloat16, el peso del modelo ocupa aproximadamente 1,8 GB, por lo que la inferencia cabe en GPUs de consumo con 4 GB o mas de VRAM, asumiendo overhead adicional de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; para mayor throughput se recomiendan GPUs de datacenter como A100 o H100, aunque el modelo es pequeno para ese hardware.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers con trust_remote_code; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede limitar su compatibilidad con esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Speed 2 Max se posiciona como un modelo especializado en decisiones tipadas con arquitectura MoE personalizada, categoria para la que no se ofrecen alternativas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: al ser un modelo de decision sobre opciones predefinidas, el riesgo principal es la seleccion incorrecta de opcion o una calibracion deficiente de las probabilidades, no la generacion de texto libre.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento fuera del ingles o en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- Caveats para produccion: requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor; la arquitectura custom puede no ser compatible con motores de inferencia estandar; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia publica de validacion externa; el checkpoint se publico en diciembre de 2026 segun los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Max
- Website: https://sktailabs.in
- Speed Chat: https://chat.sktailabs.in
- Documentacion: https://docs.sktailabs.in/docs?doc=Speed+Decider
- Coleccion Speed 2 Decider: https://hf.co/collections/sKT-Ai-Labs/speed-2-decider
- Licencia: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Ensemble/blob/main/LICENSE
