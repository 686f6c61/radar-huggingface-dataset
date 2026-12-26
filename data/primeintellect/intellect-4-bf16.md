# PrimeIntellect/INTELLECT-4-BF16

## Resumen

INTELLECT-4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por PrimeIntellect, con 284B parametros totales y 13B activos, obtenido mediante post-entrenamiento de DeepSeek-V4-Flash-Base. Su diseno gira en torno a una idea poco habitual: es un modelo de lenguaje recursivo (RLM) entrenado de forma nativa para operar escribiendo codigo Python en un kernel persistente, invocar herramientas desde ese codigo, compactar su propio contexto cuando se agota la ventana y delegar subtareas a subagentes.

El modelo se presenta como orientado al trabajo agentico de largo horizonte, con una longitud de contexto de 1M tokens y tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`). Se distribuye en BF16 con licencia MIT, acompanado de su arnes nativo Prime Agent, y su entrenamiento se ha apoyado en el stack propio de la organizacion (prime-rl, verifiers, renderers).

Su relevancia actual radica en que propone un cambio de paradigma frente al agentico convencional basado en JSON y turnos de conversacion: el modelo actua mediante codigo ejecutado, lo que segun la model card le permite superar la ventana de contexto y compararse con modelos de mayor coste de inferencia en benchmarks de codigo y trabajo de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia DeepSeek-V4-Flash) |
| Parametros totales | 284B (284.334.567.511 segun metadatos del Hub) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (version publicada); existe una variante MXFP8 publicada aparte |
| Idiomas soportados | Ingles (`en`); la propia model card marca la confirmacion de idiomas como pendiente |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria declarada: vLLM) |

## Arquitectura y entrenamiento

La arquitectura es una Mixture-of-Experts derivada de DeepSeek-V4-Flash, con 284B parametros totales de los que 13B estan activos por token. El punto diferencial no esta en el backbone, sino en el post-entrenamiento: INTELLECT-4 se entrena de forma nativa como recursive language model (RLM) para actuar a traves de un kernel Python persistente. En ese kernel el modelo escribe codigo, llama a herramientas desde el codigo, compacta su propio contexto para operar mas alla de la ventana disponible y delega subtareas a subagentes. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens empleados.

El post-entrenamiento se ha realizado con la infraestructura de refuerzo de PrimeIntellect: el repositorio prime-rl como framework de RL y verifiers para definir y puntuar entornos o tareas. El modelo expone tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y utiliza un renderer propio del proyecto renderers, sin plantilla Jinja de chat, lo que implica que la integracion debe hacerse mediante ese renderer especifico. El arnes recomendado es Prime Agent, disponible en GitHub.

## Capacidades

- Generacion de texto y razonamiento en tres niveles de esfuerzo configurable (`low`, `high`, `max`).
- Ejecucion de codigo Python en un kernel persistente como mecanismo principal de accion: el modelo escribe codigo para interactuar con el entorno.
- Llamada a herramientas desde el codigo resultante, con soporte de agentes y razonamiento multi-paso.
- Compactacion autonomа de contexto para seguir trabajando mas alla de la ventana de 1M tokens.
- Delegacion de subtareas a subagentes dentro del arnes RLM.
- Capacidad de trabajo de largo horizonte en tareas agenticas, con 1M tokens de ventana.
- Modelo multimodal: no. La model card indica explicitamente que la modalidad es solo texto.
- Soporte multilingue: no confirmado; los idiomas declarados se limitan a ingles.

## Casos de uso

- Automatizacion de tareas de ingenieria de software: el modelo puede operar sobre un repositorio escribiendo codigo en el kernel, ejecutandolo, observando el resultado e iterando, lo que encaja con el objetivo de SWE (resolucion de issues, refactors y parches) para el que se ha entrenado.
- Pipelines de investigacion de largo horizonte: gracias a la compactacion de contexto puede mantener una sesion extensa de exploracion, lectura de documentos y generacion de sintesis sin agotar la ventana de 1M tokens.
- Orquestacion de subagentes: un entorno de produccion puede usarlo como planificador que descompone una tarea y delega subtareas a subagentes, aprovechando el entrenamiento nativo en RLM en lugar de emularlo con prompts.
- Analisis de datos con ejecucion de codigo: el modelo puede escribir scripts de pandas/NumPy, ejecutarlos en el kernel persistente y reutilizar variables entre pasos, reduciendo la rehidratacion de estado.
- Evaluacion y entrenamiento con RL: los equipos que usen prime-rl y verifiers pueden reutilizar este modelo o su receta como punto de partida para entornos verificables propios.
- Integracion en agentes de produccion compatibles con vLLM: al publicarse pesos safetensors con libreria vLLM declarada, puede servirse tras una API OpenAI-compatible para agentes que necesiten tool calling y contexto muy largo.
- Tareas de conocimiento con razonamiento intensivo: el nivel de esfuerzo `max` permite usarlo en problemas donde se prioriza profundidad de razonamiento sobre latencia, por ejemplo analisis tecnicos o revisiones de especificaciones.

## Benchmarks y rendimiento

Los datos publicados en la model card se obtuvieron ejecutando INTELLECT-4 en su arnes nativo (Prime Agent) y los modelos comparados en sus arneses habituales, todos con su nivel de razonamiento mas alto y sus parametros de muestreo recomendados. Las puntuaciones son porcentajes salvo indicacion contraria.

| Benchmark | INTELLECT-4 | GLM-5.3 Flash | DS-V4 Flash-0731 | Inkling 2 Small | Inkling 2 Mini | Beam 1.0 |
|---|---|---|---|---|---|---|
| Activos / totales | 13B / 284B | 18B / 320B | 13B / 284B | 17B / 594B | 3,4B / 26,4B | 23,4B / 501B |
| DeepSWE 1.1 | 58,0 | 63,7 | 54,4 | 72,1 | 48,2 | 44,4 |
| SWE-sweep | 2,35 | 0,76 | 0,47 | no disponible | no disponible | no disponible |
| Conjunto global (segun grafico) | 54,3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Codigo (segun grafico) | 43,2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Trabajo de conocimiento (segun grafico) | 62,0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas: la model card solo muestra dos filas completas de benchmark en la tabla proporcionada; el resto de resultados por tarea no esta disponible en la informacion suministrada. La comparativa del grafico de Pareto de coste de inferencia indica 54,3% global, 43,2% en codigo y 62,0% en trabajo de conocimiento para INTELLECT-4.

## Requisitos de hardware

- VRAM para inferencia en BF16: del orden de 2 bytes por parametro, es decir, aproximadamente 570 GB de memoria solo para los pesos de los 284B parametros, sin contar cache KV ni overhead de runtime.
- GPU recomendadas: despliegue multi-GPU de nodo completo con GPUs de centro de datos (H100, A100 y similares). Los 13B parametros activos reducen el coste de computo por token, pero no el de memoria.
- GPU de consumo: no cabe en una RTX 4090 ni en ninguna consumer GPU actual con los pesos en BF16. La version MXFP8 reduce el espacio de pesos frente a BF16, pero sigue lejos de una unica tarjeta de consumo.
- Opciones de despliegue: la libreria declarada es vLLM, que es la via esperada para servirlos. Otras opciones como llama.cpp, Ollama o TGI no aparecen mencionadas en la informacion disponible; para formatos GGUF habria que convertir y cuantizar, y no hay datos publicados.
- Renderer: es necesario usar el renderer propio del proyecto renderers, ya que la model card indica que no hay plantilla Jinja de chat; esto afecta a la configuracion del servidor de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Activos / totales | Contexto | DeepSWE 1.1 | SWE-sweep | Licencia |
|---|---|---|---|---|---|
| INTELLECT-4 | 13B / 284B | 1M | 58,0 | 2,35 | MIT |
| DeepSeek-V4-Flash-0731 | 13B / 284B | no disponible | 54,4 | 0,47 | no disponible |
| GLM-5.3 Flash | 18B / 320B | no disponible | 63,7 | 0,76 | no disponible |
| Inkling 2 Small | 17B / 594B | no disponible | 72,1 | no disponible | no disponible |

DeepSeek-V4-Flash-0731 es la comparacion mas directa porque comparte base con INTELLECT-4: mismos parametros activos y totales, pero INTELLECT-4 le supera en DeepSWE 1.1 y de forma muy marcada en SWE-sweep. Frente a GLM-5.3 Flash e Inkling 2 Small, modelos mas grandes y potentes en DeepSWE 1.1, INTELLECT-4 compensa con un coste de inferencia menor (13B activos) y con la licencia MIT.

## Limitaciones y advertencias

- Idioma: la model card solo declara ingles y marca explicitamente como pendiente confirmar los idiomas, por lo que no hay garantias de calidad en castellano u otros idiomas.
- Modalidad: solo texto; no hay vision ni audio.
- Plantilla de chat: requiere el renderer propio del proyecto renderers. Una integracion con una plantilla Jinja generica o con un cliente que asuma formato chat estandar puede funcionar mal.
- Arnes: los resultados publicados se han medido en Prime Agent con el modelo ejecutando codigo en un kernel persistente. Fuera de ese arnes, o sin permitir la ejecucion de codigo, el rendimiento puede alejarse de las cifras reportadas.
- Alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion en la documentacion suministrada; deben asumirse los riesgos habituales de un modelo de su escala y hacerse validacion propia en produccion.
- Ejecucion de codigo: el modo de operacion nativo implica que el modelo genera codigo que se ejecuta. En produccion es imprescindible sandboxing, limites de recursos y control de red.
- Requisitos de memoria: 284B parametros en BF16 exigen hardware de centro de datos; no es desplegable en estaciones de trabajo con una sola GPU de consumo.
- Licencia MIT: permite uso comercial y derivados, pero conviene revisar las condiciones heredadas del modelo base DeepSeek-V4-Flash-Base, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- [Hugging Face: PrimeIntellect/INTELLECT-4-BF16](https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16)
- [Variante MXFP8: PrimeIntellect/INTELLECT-4](https://huggingface.co/PrimeIntellect/INTELLECT-4)
- [Modelo base: deepseek-ai/DeepSeek-V4-Flash-Base](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base)
- [Informe tecnico (PDF)](https://www.primeintellect.ai/papers/intellect-4.pdf)
- [Blog de INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4)
- [Repositorio prime-rl](https://github.com/PrimeIntellect-ai/prime-rl)
- [Repositorio verifiers](https://github.com/PrimeIntellect-ai/verifiers)
- [Repositorio prime-agent](https://github.com/PrimeIntellect-ai/prime-agent)
- [Repositorio renderers](https://github.com/PrimeIntellect-ai/renderers)
- [Licencia del modelo (archivo LICENSE)](https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16/blob/main/LICENSE)
- arXiv:2612.35428 (referencia citada en los metadatos del Hub)
