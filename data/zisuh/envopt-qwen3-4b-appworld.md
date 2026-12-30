# zisuh/EnvOpt-Qwen3-4B-AppWorld

## Resumen

EnvOpt-Qwen3-4B-AppWorld es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario zisuh, entrenado mediante EnvOpt, un metodo de aprendizaje por refuerzo que co-evoluciona el agente y sus entornos de entrenamiento. El modelo esta especializado en tareas de agente con uso de herramientas (function calling) dentro del benchmark AppWorld, un conjunto de tareas de interaccion con APIs simuladas.

La iteracion publicada en la raiz del repositorio corresponde a la decima y ultima iteracion del proceso, que genero 60 versiones de entorno y 800 tareas de entrenamiento a lo largo de diez ciclos. En la evaluacion oficial sobre el split test_normal de AppWorld obtiene un TGC medio del 25,60 % (27,98 / 25,00 / 23,81 en tres repeticiones) y un SGC medio del 9,52 %.

Con 4.022.468.096 parametros y licencia Apache 2.0, el modelo es relevante para quienes investigan agentes de pequeno tamano con RL sobre entornos ejecutables: el repositorio incluye los checkpoints intermedios (iteraciones 1 a 9) y los registros completos del experimento, lo que permite reproducir y analizar la curva de mejora (del 4,94 % de Dev en la iteracion 0 al 27,16 % en la iteracion 9).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.022.468.096 parametros, y no modifica su arquitectura: el entrenamiento es un ajuste fino por refuerzo (RL) sobre tareas de agente. El metodo EnvOpt opera por iteraciones: en cada una se analizan las trayectorias del modelo sobre un conjunto Dev, se planifican las capacidades a mejorar, se construyen entornos y tareas ejecutables, se entrena con RL sobre esas tareas y se evalua el nuevo checkpoint en Dev.

En esta ejecucion se construyeron 60 versiones de entorno y 800 tareas de entrenamiento a lo largo de diez iteraciones. La curva de Dev (81 tareas del split train de AppWorld, tres evaluaciones por checkpoint) evoluciona del 4,94 % en la iteracion 0 al 27,16 % en la iteracion 9, con altibajos (20,16 % en la iteracion 3, 25,93 % en la 6, 27,16 % en la 9) y cae a 23,05 % en la iteracion 10, que es el checkpoint publicado. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni del uso de RLHF/DPO, solo del procedimiento de RL sobre entornos y tareas generados por iteracion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, con soporte de TGI y endpoints compatibles).
- Uso de herramientas y function calling segun el protocolo oficial de AppWorld, evaluado con temperatura 0 y un maximo de 50 pasos por tarea.
- Ejecucion de tareas de agente multi-paso: la evaluacion del benchmark se realiza con hasta 50 pasos, lo que indica capacidad de planificacion iterativa con llamadas a APIs.
- Razonamiento orientado a la finalizacion de objetivos (TGC) y a la finalizacion de metas de escenario (SGC) en entornos AppWorld.
- Habilidades heredadas del modelo base Qwen3-4B-Instruct-2507: no se documentan de forma especifica en la model card.
- Capacidades multilingues: no documentadas en la model card; la lista de idiomas es "no disponible".

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el repositorio incluye los checkpoints de las iteraciones 1 a 9 y los logs completos (analisis Dev, planes, codigo fuente de entornos, tareas, auditorias y evaluaciones), lo que permite analizar la relacion entre entornos generados y mejoras del modelo.
- Evaluacion de function calling en entornos simulados: puede usarse como referencia para comparar agentes de ~4B parametros sobre AppWorld test_normal con el protocolo oficial y temperatura 0.
- Automatizacion de tareas con APIs simuladas: el ajuste sobre AppWorld le permite planificar secuencias de llamadas a endpoints simulados para completar objetivos de escenario.
- Punto de partida para ajustes RL adicionales: al ser un checkpoint de iteracion 10 con licencia Apache 2.0, puede servir de inicializacion para nuevos ciclos de EnvOpt u otros metodos de RL sobre tareas de agente.
- Experimentacion local con agentes pequenos: 4B parametros permite ejecutar pruebas de agente en una GPU de consumo, util para depurar prompts y protocolos de tool calling antes de escalar a modelos mayores.
- Analisis de la caida de rendimiento entre iteraciones: los checkpoints intermedios permiten estudiar por que la Dev baja de 27,16 % en la iteracion 9 a 23,05 % en la 10, un caso practico para investigar inestabilidad en RL.

## Benchmarks y rendimiento

Resultados en AppWorld test_normal (protocolo oficial de function calling, temperatura 0, maximo 50 pasos por tarea). TGC = task goal completion; SGC = scenario goal completion.

| Metrica | Tareas | Media | Repeticion 1 | Repeticion 2 | Repeticion 3 |
|---|---|---|---|---|---|
| Overall (TGC) | 168 | 25,60 | 27,98 | 25,00 | 23,81 |
| Scenario goal completion (SGC) | 168 | 9,52 | 12,50 | 10,71 | 5,36 |

Curva de Dev (% sobre 81 tareas del split train de AppWorld, tres evaluaciones por checkpoint):

| Iteracion | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dev (%) | 4,94 | 3,70 | 14,40 | 20,16 | 23,05 | 26,75 | 25,93 | 24,69 | 20,58 | 27,16 | 23,05 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Con 4.022.468.096 parametros, el peso en precision completa (por ejemplo, bf16 a 2 bytes por parametro) ronda los 8 GB, mas el margen para KV cache y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por el tamano de pesos (4B) es plausible en GPU de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag TGI) y endpoints compatibles. vLLM, llama.cpp, Ollama y otros no estan confirmados; el repo solo contiene safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota sobre el repositorio: el tamano del repo es de 80,5 GB porque incluye los checkpoints intermedios y los logs del experimento, muy por encima de los ~8 GB de un unico checkpoint de 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AppWorld test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnvOpt-Qwen3-4B-AppWorld | 4.022.468.096 | no disponible | TGC 25,60 (media de 3 repeticiones) | apache-2.0 | Hugging Face (zisuh) |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros agentes ajustados para AppWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Rendimiento modesto en la tarea objetivo: TGC medio del 25,60 % y SGC del 9,52 %, con alta variabilidad entre repeticiones (SGC entre 5,36 % y 12,50 %).
- Caida respecto al mejor checkpoint: la iteracion 10 publicada (Dev 23,05 %) rinde por debajo de la iteracion 9 (27,16 %); para uso practico puede ser preferible el checkpoint checkpoints/iter_09.
- Especializacion estrecha: el ajuste se hizo sobre entornos y tareas de AppWorld; no hay datos de generalizacion a otras tareas de agente o de function calling fuera de ese benchmark.
- Protocolo de evaluacion concreto: los resultados son con temperatura 0 y un maximo de 50 pasos; el comportamiento con muestreo, ventanas mas largas o distinto formato de llamadas no esta documentado.
- Sesgos: no documentados por el autor.
- Riesgo de alucinacion: no documentado; al ser un agente que invoca funciones, conviene validar las llamadas generadas en produccion.
- Idiomas: no disponibles; la model card no especifica la cobertura linguistica.
- Licencia: Apache 2.0, permisiva para uso comercial con atribucion y con la obligacion de conservar avisos; no obstante, los terminos del modelo base Qwen3-4B-Instruct-2507 deben verificarse en su propia model card.
- Metadatos incompletos: no se indica longitud de contexto, cuantizaciones, numero de tokens de entrenamiento ni composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-AppWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Registros del experimento: carpeta experiment_logs del repositorio (descripcion en experiment_logs/readme.md)
- Curva de Dev: experiment_logs/curve.png
- Checkpoints intermedios: checkpoints/iter_01 a checkpoints/iter_09
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
