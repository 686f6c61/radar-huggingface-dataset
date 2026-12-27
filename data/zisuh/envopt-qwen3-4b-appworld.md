# zisuh/EnvOpt-Qwen3-4B-AppWorld

## Resumen

EnvOpt-Qwen3-4B-AppWorld es un checkpoint de Qwen3-4B-Instruct-2507 entrenado mediante EnvOpt, un metodo de aprendizaje por refuerzo que evoluciona los entornos de entrenamiento de un agente. Lo publica el usuario zisuh en Hugging Face y esta orientado a tareas de agente con uso de herramientas sobre el benchmark AppWorld. El modelo resultante es el checkpoint de la decima y ultima iteracion de un proceso que genero 60 versiones de entorno y 800 tareas de entrenamiento.

El interes de esta ficha radica en que documenta un experimento completo de RL para agentes: no solo se libera el peso final (con 4.022.468.096 parametros y formato safetensors), sino tambien el registro de analisis, planes, codigo de entornos, tareas y auditorias de cada iteracion. Es un caso de estudio util para investigadores que quieran replicar o criticar la metodologia EnvOpt, mas que un modelo listo para produccion.

Los resultados no son altos: en el split test_normal de AppWorld el checkpoint obtiene un TGC medio de 25,60 % y un SGC de 9,52 %, frente a un punto de partida de 4,94 % en el conjunto Dev. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros, y se afina mediante EnvOpt. En cada iteracion del bucle, EnvOpt analiza las trayectorias del modelo en un conjunto Dev, planifica que capacidades atacar, construye entornos ejecutables y tareas para ellas, entrena el modelo con aprendizaje por refuerzo sobre esas tareas y evalua el nuevo checkpoint en el Dev. En esta ejecucion se generaron 60 versiones de entorno y 800 tareas de entrenamiento a lo largo de diez iteraciones. El checkpoint liberado corresponde a la iteracion 10.

La curva de Dev (81 tareas del split train de AppWorld, tres evaluaciones por checkpoint) muestra una mejora desde 4,94 % en la iteracion 0 hasta un maximo de 27,16 % en la iteracion 9, con un descenso final a 23,05 % en la iteracion 10. Es decir, el checkpoint publicado no es el mejor de la curva. Los tags del repositorio indican aprendizaje por refuerzo, uso de herramientas y datos de AppWorld, pero no se ha publicado informacion sobre volumen total de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas y function calling con el protocolo oficial de AppWorld (evaluado sobre el split test_normal).
- Ejecucion de tareas de agente multiturno con un maximo de 50 pasos por tarea en la evaluacion.
- Resolucion de objetivos de tarea (task goal completion, TGC) y de escenarios (scenario goal completion, SGC) en el entorno AppWorld.
- Capacidades multilingues: no disponibles (los metadatos del Hub no listan idiomas).
- Modo de razonamiento tipo think: el modelo base lo incluye; la ficha del afinamiento no documenta si se conserva ni como se activa.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion en RL para agentes: el repositorio incluye la carpeta experiment_logs con analisis, planes, codigo de entornos, tareas y auditorias de cada iteracion; sirve para auditar y replicar el bucle EnvOpt sobre AppWorld.
- Evaluacion de protocolos de function calling: permite probar el protocolo oficial de AppWorld y medir TGC y SGC con temperatura 0 y 50 pasos maximos.
- Baseline para tecnicas de auto-evolucion de entornos: comparar nuevos metodos de generacion de entornos contra la curva Dev documentada (de 4,94 % a 27,16 % y cierre en 23,05 %).
- Docencia y formacion en agentes: un ejemplo de 4B parametros ejecutable en una unica GPU consumer para ilustrar ciclos de evaluacion, planificacion y RL.
- Estudio de colapso de rendimiento en iteraciones tardias: la caida de 27,16 % (iteracion 9) a 23,05 % (iteracion 10) es material concreto para analizar sobreajuste a los entornos generados.
- Experimentos de investigacion con respecto a un modelo de referencia abierto: al estar bajo Apache 2.0 y derivar de Qwen3-4B-Instruct-2507, se puede comparar el efecto del entrenamiento RL frente al base en tareas de tool use.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AppWorld test_normal (168 tareas, temperatura 0, maximo de 50 pasos por tarea, protocolo oficial de function calling):

| Metrica | Tareas | Mean | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---|---|---|---|---|
| Overall (TGC) | 168 | 25,60 | 27,98 | 25,00 | 23,81 |
| Scenario goal completion (SGC) | 168 | 9,52 | 12,50 | 10,71 | 5,36 |

Curva Dev (81 tareas de train de AppWorld, tres evaluaciones por checkpoint):

| Iteracion | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dev (%) | 4,94 | 3,70 | 14,40 | 20,16 | 23,05 | 26,75 | 25,93 | 24,69 | 20,58 | 27,16 | 23,05 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: del orden de 8 GB de pesos mas la cache KV; con 4.022.468.096 parametros el peso en 16 bits ronda los 8,0 GB, coherente con un repositorio de 8,1 GB.
- En cuantizacion de 8 bits, unos 4-5 GB de pesos; en 4 bits, unos 2-3 GB. Los tipos de cuantizacion no estan oficialmente publicados.
- GPU recomendadas: cabe en GPUs consumer de gama alta (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en BF16 y con holgura; en GPUs de 12 GB (RTX 3060, RTX 4070) sera necesario cuantizar.
- Para inferencia de mayor rendimiento: A100 40/80 GB o H100 son adecuadas, aunque sobredimensionadas para un 4B.
- Opciones de despliegue: transformers (libreria declarada en el repositorio) y text-generation-inference, ya que el repositorio lleva el tag text-generation-inference y es endpoints_compatible. No se documenta compatibilidad con llama.cpp, Ollama o vLLM, aunque al ser un modelo transformers de arquitectura Qwen3 deberian ser adaptables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AppWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnvOpt-Qwen3-4B-AppWorld | 4,02 B | no disponible | TGC 25,60 %; SGC 9,52 % (test_normal) | Apache 2.0 | Hub, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B aprox. | no disponible | no disponible | Apache 2.0 | Hub |
| Otros checkpoints de agente sobre AppWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de agente: TGC medio de 25,60 % y SGC de 9,52 % sobre 168 tareas, lo que implica que la mayoria de los objetivos no se completan.
- Varianza alta entre repeticiones: el SGC oscila entre 12,50 % y 5,36 % en tres evaluaciones de las mismas 168 tareas.
- El checkpoint publicado no es el mejor de la curva Dev: la iteracion 9 alcanzo 27,16 % y se libera la iteracion 10 con 23,05 %.
- No hay datos de sesgos, idiomas soportados ni comportamiento fuera de AppWorld; el afinamiento se ha realizado exclusivamente con entornos generados para este benchmark.
- Riesgo de sobreajuste a los entornos auto-generados: la degradacion en las ultimas iteraciones sugiere perdida de generalizacion.
- No se documentan datos de entrenamiento (tokens, composicion, mezcla, tecnicas de alineacion), lo que dificulta la trazabilidad en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero el modelo no esta validado para produccion y no hay garantias ni soporte del autor.
- Metadatos pobres en el Hub: 0 descargas y 0 likes, sin idiomas declarados ni informacion de cuantizaciones.
- La model card no aclara si se mantienen las etiquetas think del modelo base ni como se comporta el modelo con razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-AppWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Curva Dev (figura del repositorio): experiment_logs/curve.png
- Registro de experimentos (descripcion): experiment_logs/readme.md
- Benchmark AppWorld: no disponible en la informacion proporcionada
- Paper de EnvOpt: no disponible en la informacion proporcionada
