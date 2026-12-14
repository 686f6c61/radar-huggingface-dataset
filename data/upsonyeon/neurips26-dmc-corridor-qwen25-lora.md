# upsonyeon/neurips26-dmc-corridor-qwen25-lora

## Resumen

`upsonyeon/neurips26-dmc-corridor-qwen25-lora` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` (revision `2e1fd397ee46e1388853d2af2c993145b0f1098a`). Lo desarrolla el usuario upsonyeon como artefacto de investigacion para NeurIPS 2026, y su proposito es muy concreto: dado un enunciado de tarea del entorno DMC (reproduccion del experimento de clasificacion de Stanford Cars), el adaptador genera codigo NumPy que implementa dos vectores de prompt y un peso de interpolacion. Un verificador externo ejecuta ese codigo y puntua la media armonica de la precision de clasificacion base y novel.

No es un modelo de proposito general ni un asistente conversacional: es una politica de codigo post-entrenada mediante RL (OpenEnv) sobre una familia de tareas sinteticas muy estrecha. El interes tecnico esta en que documenta un salto de rendimiento extremo (de 0/64 programas validos en el modelo base a 64/64 en el adaptador) dentro de esa familia, con controles que descartan atajos triviales. El tamano del repositorio es de 0,1 GB, coherente con un adaptador LoRA sobre un modelo de 1,5B parametros.

La relevancia actual es metodologica: sirve como ejemplo reproducible de como un adaptador pequeno puede especializarse en una tarea de generacion de codigo verificable, y de como se reportan los resultados (intervalos bootstrap, controles negativos, seeds disjuntos). Para uso general en produccion no aporta capacidades nuevas sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct (revision 2e1fd397ee46e1388853d2af2c993145b0f1098a) |
| Dataset de entrenamiento | upsonyeon/neurips26-dmc-corridor-env (OpenEnv) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre `Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5B parametros orientado a codigo. El entrenamiento se realizo sobre el entorno OpenEnv `neurips26-dmc-corridor-env`, construido a partir de la reproduccion del experimento DMC (Stanford Cars) alojada en el Space `upsonyeon/neurips26-dmc-stanfordcars`. Para cada una de 256 tareas sinteticas de entrenamiento, se tomo como objetivo supervisado la implementacion DMC de mayor recompensa entre dos proporcionadas. El entrenamiento duro dos epochs y la seleccion de seeds favorecio instancias en las que la referencia DMC mejora sobre MergeTune.

La evaluacion usa 64 seeds disjuntos de los de entrenamiento, con prompts identicos entre politica base y ajustada, decodificacion greedy y un limite de salida de 2.560 tokens. Un programa invalido recibe recompensa cero y permanece en la media. El verificador ejecuta el codigo generado y puntua la media armonica de precision base y novel. Como controles, la implementacion CoOp sin cambios en zero-shot y la interpolacion fija obtuvieron cero en las 64 tareas, mientras que la implementacion de referencia obtuvo uno en todas. La innovacion destacable no es arquitectonica sino de metodologia: verificacion ejecutable del codigo generado y evaluacion con intervalos bootstrap pareados.

## Capacidades

- Generacion de codigo NumPy para una familia concreta de tareas DMC: dos vectores de prompt y un peso de interpolacion.
- Razonamiento de un solo paso sobre un template de instruccion fijo; no se documenta razonamiento multi-step general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes mas alla del bucle entorno-verificador del propio experimento.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a un unico template de instruccion.
- No se documentan modos especiales (thinking, vision, audio).
- Salida de codigo Python parseable y ejecutable, validada por el verificador del entorno.

## Casos de uso

- Reproduccion de investigacion en RL con entornos verificables: cargar el adaptador con `PeftModel.from_pretrained` sobre el checkpoint base en la revision indicada y replicar la tabla de resultados con los 64 seeds de evaluacion.
- Estudio de especializacion via LoRA: comparar el comportamiento del modelo base (0/64 programas validos) frente al adaptador (64/64) para analizar como un adaptador pequeno aprende una implementacion reutilizable.
- Generacion de lineas base en experimentos de clasificacion few-shot: usar el codigo generado como implementacion DMC de referencia en pipelines de evaluacion propios.
- Docencia sobre evaluacion de codigo generado: el par generacion-verificador sirve como ejemplo de evaluacion ejecutable con controles negativos y seeds disjuntos.
- Pruebas de infraestructura de adaptadores PEFT: el repositorio de 0,1 GB es un caso ligero para validar cargas de adaptadores, revisiones fijadas y compatibilidad con la libreria `peft`.
- Analisis de transferencia dentro de una familia de tareas: el propio autor acota el alcance a nuevos seeds sinteticos de la misma familia, por lo que es adecuado para medir esa transferencia, no para tareas fuera de ella.

## Benchmarks y rendimiento

Datos publicados en la model card (64 tareas de evaluacion, seeds disjuntos de entrenamiento):

| Politica | Validos / 64 | Recompensa media | Coincidencias exactas con el codigo de entrenamiento |
|---|---:|---:|---:|
| base | 0 | 0,0000 | 0 |
| trained (adaptador) | 64 | 1,0000 | 64 |

Cambio pareado medio: +1,0000 (intervalo bootstrap del 95 % sobre seeds: +1,0000 a +1,0000). Las coincidencias comparan Python parseado tras eliminar comentarios, strings usadas como docstrings y formato. Controles: CoOp sin cambios en zero-shot y interpolacion fija obtuvieron cero en las 64 tareas; la implementacion de referencia obtuvo uno en todas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1,5B en fp16 requiere del orden de 3-4 GB, y el adaptador anade una fraccion minima al no modificar los pesos base.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo base es apto para GPU consumer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base (1,5B), aunque el autor no lo documenta.
- Opciones de despliegue: carga via `peft` con `PeftModel.from_pretrained(base_model, adapter_dir)`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion uso decodificacion greedy con limite de 2.560 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea DMC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| upsonyeon/neurips26-dmc-corridor-qwen25-lora | 1,5B base + LoRA | no disponible | 64/64 validos, recompensa 1,0000 | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 0/64 validos, recompensa 0,0000 | no disponible | Hugging Face |
| Implementacion de referencia DMC (no es un modelo) | no aplica | no aplica | 64/64, recompensa 1,0000 | no disponible | Entorno del experimento |
| CoOp sin cambios en zero-shot (control) | no aplica | no aplica | 0/64, recompensa 0,0000 | no disponible | Entorno del experimento |

No se dispone de comparacion con otros adaptadores LoRA de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el autor indica que la familia de tareas usa un unico template de instruccion y que aprender una implementacion de entrenamiento reutilizable basta para obtener recompensa alta; el experimento mide transferencia a nuevos seeds sinteticos dentro de esa familia, no a tareas distintas.
- Riesgo de sobreajuste a la familia: las 64 coincidencias exactas con el codigo de entrenamiento sugieren memorizacion de la implementacion de referencia mas que generalizacion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion; hay que verificar la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct por separado.
- Idiomas no disponibles: no se documenta comportamiento multilingue.
- Sin datos de sesgos ni de alucinacion: no se han publicado evaluaciones de seguridad, sesgo o robustez.
- Uso en produccion no recomendado fuera del experimento: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni documentacion de despliegue.
- El codigo generado debe ejecutarse en un entorno aislado: el flujo del experimento ejecuta programas generados por el modelo, con el riesgo de ejecucion que ello implica.
- Los pesos del adaptador requieren el checkpoint base en la revision exacta indicada; usar otra revision puede invalidar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/upsonyeon/neurips26-dmc-corridor-qwen25-lora
- Dataset del entorno: https://huggingface.co/datasets/upsonyeon/neurips26-dmc-corridor-env
- Space de la reproduccion DMC (Stanford Cars): https://huggingface.co/spaces/upsonyeon/neurips26-dmc-stanfordcars
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper referenciado (arXiv 2611.09655): https://arxiv.org/abs/2611.09655
