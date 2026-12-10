# nyamkhuu/K2-Horizon-3.7B-MLE-grep-lora64

## Resumen

K2-Horizon-3.7B-MLE-grep-lora64 es un adaptador LoRA de rango 64 y alpha 128 publicado por el usuario nyamkhuu sobre el modelo base IFM/K2-Horizon-3.7B. Su proposito no es la generacion de texto general, sino convertir al modelo base en un subagente especializado en busqueda de codigo dentro de repositorios: recibe una pregunta sobre un codigo, ejecuta busquedas con herramientas de solo lectura (grep, glob, read, ls) durante varios turnos y finalmente entrega los ficheros y rangos de lineas que responden a la consulta, o se abstiene cuando la respuesta no existe en el codigo.

El adaptador se ha entrenado mediante aprendizaje por refuerzo (DAPO con un curriculo de dificultad en tres fases) sobre el dataset nyamkhuu/MLE-grep, y corresponde al paso 90 de esa ejecucion. Ocupa 271 MB y se distribuye en formato safetensors bajo licencia Apache-2.0, la misma del modelo base. Es relevante porque demuestra que un ajuste LoRA relativamente pequeno puede especializar un modelo de 3.700 millones de parametros en una tarea agentica acotada, mejorando de forma medible la calidad de las respuestas y, sobre todo, la tasa de envio final (del 82,1% al 96,1%) sin degradar el rendimiento general del modelo base.

La ficha se centra en el adaptador y en sus condiciones de uso, ya que la informacion disponible sobre el modelo base es limitada; los datos de arquitectura, entrenamiento y contexto que no aparecen en la documentacion se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=64, alpha=128) sobre transformer IFM/K2-Horizon-3.7B; proyecciones de atencion y MLP |
| Parametros totales | 3.700 millones en el modelo base; el adaptador pesa 271 MB |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (valor usado en el servidor SGLang de evaluacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el merge se hace en BF16, unos 10 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); se puede fusionar en un modelo BF16 standalone |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a todas las proyecciones de atencion y MLP del modelo base IFM/K2-Horizon-3.7B, un transformer de 3.700 millones de parametros. El entrenamiento se realizo con aprendizaje por refuerzo, concretamente DAPO con un curriculo de dificultad en tres fases, sobre el dataset nyamkhuu/MLE-grep. El adaptador publicado corresponde al paso 90 de esa ejecucion. El modelo base emplea codigo personalizado, por lo que requiere trust_remote_code=True, y fue entrenado sobre la revision 364e884e27fad049a325b9246902a28d25f2da11, que conviene fijar para evitar que actualizaciones posteriores del base alteren el comportamiento.

La tarea de entrenamiento es un bucle agentico de busqueda de codigo: el modelo dispone de herramientas de solo lectura (grep, glob, read, ls), las invoca durante un maximo de 15 turnos y finalmente envia los ficheros y rangos de lineas relevantes o se abstiene. La recompensa utilizada es stage3_dense. Los esquemas de herramientas con los que se entreno estan en configs/train/tools.yaml del repositorio de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su orientacion a repositorios de ML e inferencia de LLM.

## Capacidades

- Busqueda de codigo agentica: localiza ficheros y rangos de lineas que responden a una pregunta sobre un repositorio mediante multiples turnos de grep, glob, read y ls.
- Uso de herramientas (tool calling): invoca funciones con esquemas JSON definidos y formato XML en las llamadas, segun la configuracion del parser k2_horizon.
- Razonamiento multi-paso: encadena varias busquedas antes de emitir la respuesta final dentro de un limite de 15 turnos.
- Abstencion: es capaz de indicar que la respuesta no existe en el codigo, con una tasa de acierto del 44% en tareas no respondibles del conjunto de test.
- Razonamiento con esfuerzo configurable: el chat template admite el parametro reasoning_effort (medium en la evaluacion, high por defecto en la plantilla).
- Capacidades generales heredadas del modelo base: en 1.164 prompts generales (GSM8K, MMLU, IFEval, HumanEval) mantiene una precision del 88,7% frente al 88,3% del base, es decir, no se degrada de forma significativa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Navegacion de repositorios desconocidos: dado un repositorio nuevo, el agente responde preguntas del tipo "donde se decide adelantar una peticion en ejecucion" localizando el fichero y las lineas exactas, lo que acelera la incorporacion de nuevos desarrolladores.
- Asistente de revision de codigo en CI/CD: integrado como paso previo a la revision humana, puede localizar los puntos de un cambio que afectan a una funcionalidad concreta y adjuntar referencias de lineas para el revisor.
- Generacion de contexto para herramientas de documentacion: alimenta pipelines que necesitan saber que ficheros implementan una caracteristica para generar o actualizar documentacion tecnica.
- Soporte a tareas de refactorizacion: identifica todas las ubicaciones donde se usa un patron concreto antes de que un ingeniero o un agente de codigo aplique cambios, reduciendo el riesgo de omitir llamadas.
- Analisis de dependencias internas en monorepos: con 65.536 tokens de contexto y herramientas de busqueda, puede rastrear relaciones entre modulos de repositorios grandes sin cargar todo el codigo en el prompt.
- Evaluacion automatizada de agentes de codigo: sirve como subagente de referencia en experimentos de investigacion sobre busqueda de codigo, ya que el repositorio incluye el harness y el script de evaluacion completos.
- Deteccion de codigo inexistente: en tareas de auditoria, el modelo se abstiene cuando la funcionalidad consultada no esta implementada, lo que permite generar informes de cobertura funcional.

## Benchmarks y rendimiento

Resultados sobre las 2.530 tareas del split de test de MLE-grep (6 repositorios no vistos en entrenamiento), harness pi, 15 turnos, reasoning effort medium, T=0,6, top_p=0,95:

| Modelo | Reward (stage3_dense) | File F1 | Line F1 | Submits |
|---|---:|---:|---:|---:|
| K2-Horizon-3.7B | 0,343 | 0,411 | 0,186 | 82,1% |
| + este adaptador | 0,407 | 0,480 | 0,238 | 96,1% |

La diferencia emparejada en recompensa es de +0,065 con un intervalo de confianza del 95% de [+0,053, +0,076]. En 1.164 prompts generales (GSM8K, MMLU, IFEval, HumanEval, T=0) la precision es del 88,7% frente al 88,3% del modelo base, con un p-valor de McNemar exacto de 0,73, lo que indica que la especializacion no degrada el rendimiento general. Como referencia externa, el autor senala que gpt-6-luna obtiene un reward de 0,510 en las mismas tareas a 15 turnos.

## Requisitos de hardware

- VRAM estimada: el adaptador fusionado en BF16 ocupa unos 10 GB de pesos, por lo que la inferencia requiere al menos 12-16 GB de VRAM para contexto corto y mas para contextos largos (hasta 65.536 tokens).
- El adaptador sin fusionar anade 271 MB sobre el modelo base cargado en BF16.
- GPU recomendadas: A100 o H100 para produccion con contexto largo y concurrencia; RTX 4090 (24 GB) es suficiente para el modelo fusionado en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas con 16 GB o mas si se reduce la longitud de contexto; en GPUs de 12 GB puede requerir cuantizacion, aunque no se documentan pesos cuantizados del adaptador.
- Opciones de despliegue: transformers 5.19.0 con PEFT >= 0.22 y accelerate para uso directo; SGLang 0.5.23 con los parsers k2_horizon para servir el modelo fusionado con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion, aunque el autor indica que el modelo fusionado sirve para SGLang o vLLM.
- Version critica: con transformers 5.25 el codigo personalizado del modelo genera salidas incoherentes segun las pruebas del autor; debe fijarse transformers 5.19.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reward en MLE-grep | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| K2-Horizon-3.7B-MLE-grep-lora64 | 3,7B (base) + LoRA | 65.536 | 0,407 | Apache-2.0 | Hugging Face |
| K2-Horizon-3.7B (base) | 3,7B | 65.536 | 0,343 | Apache-2.0 | Hugging Face |
| gpt-6-luna | no disponible | no disponible | 0,510 | propietaria | API |

No se dispone de informacion sobre otros adaptadores o modelos abiertos especializados en busqueda de codigo con los que comparar directamente; la unica comparacion publicada es con el modelo base y con gpt-6-luna.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en repositorios de ML e inferencia de LLM; el rendimiento en otros dominios de codigo no esta validado.
- Sigue por detras de los modelos frontera en la misma tarea: 0,407 de reward frente a 0,510 de gpt-6-luna a 15 turnos.
- El 11% de los episodios contiene al menos una llamada a herramienta mal formada.
- La abtencion correcta en tareas no respondibles es del 44%, por lo que en mas de la mitad de esos casos el modelo puede dar una respuesta incorrecta en lugar de abstenerse.
- Requiere versiones concretas de dependencias (transformers 5.19.0, SGLang 0.5.23) y codigo personalizado con trust_remote_code=True; versiones mas recientes de transformers producen salidas incorrectas.
- Conviene fijar la revision del modelo base para evitar que actualizaciones posteriores cambien el comportamiento del adaptador.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- Sesgos conocidos y comportamiento multilingue: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado de forma especifica, aunque la tasa de abtencion incompleta y las llamadas mal formadas son indicadores de fiabilidad limitada en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyamkhuu/K2-Horizon-3.7B-MLE-grep-lora64
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/nyamkhuu/MLE-grep
- Repositorio de codigo, configuracion y resultados: https://github.com/d-nyamkhuu/MLE-grep
