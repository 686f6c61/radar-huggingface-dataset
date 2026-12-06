# Rzoro/pocket-counsel-gemma-3-4b-it-lora

## Resumen

Pocket Counsel es un conjunto de adaptadores LoRA que convierten el modelo multimodal google/gemma-3-4b-it en un agente de recuperacion aumentada (RAG) especializado en citar estatutos del Codigo de los Estados Unidos. Lo desarrolla Rzoro como artefacto de investigacion dentro del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo de 4.000 millones de parametros puede ejecutar un bucle agentico de busqueda, lectura de secciones y respuesta con citas verificables, o abstenerse cuando no encuentra respaldo normativo.

El adaptador no anade conocimiento juridico en los pesos: entrena el comportamiento del bucle agentico sobre cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`) y una tabla de secciones indexada. Se publican tres adaptadores, uno por semilla de entrenamiento (s0, s1, s2), con rango LoRA 16 y alpha 32 sobre las proyecciones de atencion y MLP. El repositorio ocupa 0,4 GB y solo contiene los pesos del adaptador en safetensors, no el modelo base.

Es relevante ahora porque cuantifica el rendimiento de un agente juridico pequeno con metricas deterministas (sin juez LLM) y porque su punto debil es explicito: el 0,41 de exito en la tarea de excepciones (T4) frente al 0,99 en multi-hop (T3) muestra donde falla un modelo de este tamano. La licencia es la Gemma Terms of Use y el idioma de trabajo es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder multimodal google/gemma-3-4b-it |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use, con Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |
| Rango LoRA / alpha | 16 / 32 |
| Modulos adaptados | Proyecciones de atencion y MLP (detalle en cada `adapter_config.json`) |
| Revision del modelo base | `093f9f388b31de276ce2de164bdc2081324b9767` |
| Semillas publicadas | 0, 1, 2 (carpetas `s0/`, `s1/`, `s2/`) |
| Learning rate | 2e-04 en las tres semillas |
| Mejor epoca | 1 |
| Dataset de entrenamiento | Rzoro/legal-rag-suite |
| Corpus de evaluacion | US Code, titulos 15, 18 y 29 (release point OLRC 119-136) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gemma-3-4b-it, un transformer decoder multimodal de Google con 4.000 millones de parametros. La contribucion del entrenamiento no es arquitectonica sino de comportamiento: se ensena al modelo a operar un entorno agentico con un system prompt fijo, cuatro herramientas y una tabla de secciones del US Code junto con un indice de busqueda. El ajuste se realiza exclusivamente sobre trayectorias doradas generadas de forma programatica, sin usar salidas de modelos propietarios, lo que elimina la dependencia de destilacion de terceros.

La receta es LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y MLP, con learning rate de 2e-04 seleccionado por modelo sobre el conjunto de desarrollo y parada temprana por perdida de validacion; la mejor epoca resulto ser la 1 en las tres semillas. Se publican tres adaptadores que comparten datos, receta y learning rate y difieren solo en la semilla aleatoria, lo que permite estimar la varianza del entrenamiento. No se reporta en la informacion disponible el numero de tokens de entrenamiento ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con respuestas ancladas a secciones concretas del US Code.
- Bucle agentico de recuperacion: busqueda en el indice, lectura de secciones y respuesta con citas a las secciones efectivamente leidas.
- Uso de herramientas (tool calling) restringido a las cuatro definidas por el entorno del estudio: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Abstención explicita cuando no hay respaldo normativo suficiente (tarea T5, con 0,91 de exito).
- Razonamiento multi-hop sobre estatutos (tarea T3, con 0,99 de exito).
- Enrutamiento y formato de llamadas a herramientas (tarea T1, con 0,88 de exito).
- Manejo de excepciones normativas, capacidad limitada (tarea T4, con 0,41 de exito).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito, pese a que el modelo base es multimodal.

## Casos de uso

- Asistente de consulta normativa interna: el adaptador permite que un equipo juridico formule preguntas sobre titulos concretos del US Code y reciba respuestas con la seccion citada, de modo que un revisor humano pueda verificar la fuente en lugar de confiar en texto generado libremente.
- Prototipado de pipelines RAG juridicos: sirve como referencia para comparar el coste y la calidad de un agente de 4.000 millones de parametros frente a alternativas mayores, usando las metricas deterministas del estudio como linea base.
- Investigacion sobre abstención en dominios regulados: la tarea T5 y la metrica de soporte de citas (0,98) permiten estudiar como un modelo pequeno decide no responder, un comportamiento critico en derecho y en cumplimiento normativo.
- Evaluacion de robustez de agentes con herramientas: al publicarse tres semillas con la misma receta, se puede medir la varianza entre ejecuciones y detectar si una mejora observada es real o ruido de entrenamiento.
- Formacion y divulgacion tecnica: el entorno reproducible (`scripts/eval_lora.py`) y el conjunto de datos permiten que investigadores noveles experimenten con bucles agenticos sin infraestructura propietaria.
- Filtrado y triaje de consultas legales: el modelo puede clasificar y enrutar preguntas hacia la seccion pertinente (T1, 0,88) antes de derivarlas a un especialista, reduciendo el tiempo de busqueda manual en corpus extensos.
- Analisis de sensibilidad al tamano: el estudio permite replicar el barrido de tamanos y determinar, para un presupuesto de GPU dado, si merece la pena subir de escala o mantener un modelo de 4.000 millones.

## Benchmarks y rendimiento

Metrica principal: `success_recovered`, proporcion de items resueltos con comprobaciones deterministas (sin juez LLM). Media sobre las tres semillas, con intervalo de confianza del 95 % por bootstrap agrupado.

| Metrica | Valor |
|---|---|
| Puntuacion global (media T2-T5) | 0,801 [0,735; 0,865] |
| T1: formato y enrutamiento | 0,88 |
| T2: single-hop | 0,89 |
| T3: multi-hop | 0,99 |
| T4: excepciones | 0,41 |
| T5: abstención | 0,91 |
| Soporte de citas | 0,98 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador LoRA ocupa 0,4 GB y se suma a los pesos del modelo base gemma-3-4b-it, que en precision de 16 bits requiere aproximadamente 8 GB de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, una GPU con al menos 16 GB (por ejemplo, RTX 4090, A100 40 GB, H100) permite cargar el modelo en 16 bits sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en 16 bits; con cuantizacion de 8 o 4 bits del modelo base cabria en GPUs de 8-12 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: la model card solo documenta transformers con peft (`AutoModelForCausalLM` + `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el adaptador depende de un entorno agentico propio (system prompt, tabla de secciones e indice de busqueda) que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones numericas publicadas en la informacion proporcionada. Como referencia estructural, se puede contrastar con el modelo base y con la familia de tamanos del estudio:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Pocket Counsel (este adaptador) | 4.000 M (base) + LoRA r16 | No disponible | Gemma Terms of Use | Agente RAG juridico con citas y abstención |
| google/gemma-3-4b-it | 4.000 M | No disponible | Gemma Terms of Use | Modelo generalista multimodal, sin entrenamiento agentico |
| Alternativas de mayor tamano del estudio | No disponible | No disponible | No disponible | Mismo entorno y receta, distinto tamano |

El estudio compara tamanos dentro de su propio barrido, pero los resultados de esos otros tamanos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: no es asesoramiento legal y no debe usarse para ninguna cuestion juridica real.
- Cobertura limitada: entrenado y evaluado solo sobre los titulos 15, 18 y 29 del US Code (release point OLRC 119-136); fuera de ese corpus el comportamiento no esta validado.
- Solo ingles: no hay soporte multilingue declarado.
- Items construidos a partir de plantillas: los resultados pueden no generalizar a preguntas reales parafraseadas, que el propio autor senala como dificiles en todos los tamanos.
- Punto debil medido: la tarea de excepciones (T4) cae a 0,41, por lo que el modelo falla con frecuencia ante reglas con salvedades o excepciones.
- Dependencia del entorno: requiere el system prompt, las cuatro herramientas, la tabla de secciones y el indice de busqueda del estudio; sin ellos el adaptador no funciona como se espera.
- Revision fija del modelo base (`093f9f388b31...`): cargar otra revision puede degradar el comportamiento.
- Riesgo de alucinacion: aunque la metrica de soporte de citas es 0,98, el 2 % restante implica respuestas con citas no respaldadas por las secciones leidas.
- Licencia: derivado de gemma-3-4b-it, sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy, con las restricciones de uso comercial que estas imponen.
- Sin datos de sesgo: la model card no documenta evaluaciones de sesgo ni de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-gemma-3-4b-it-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Script de evaluacion: `scripts/eval_lora.py` en el repositorio anterior
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion segun la model card)
