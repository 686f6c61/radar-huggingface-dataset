# nyamkhuu/K2-Horizon-3.7B-MLE-grep-lora64

## Resumen

K2-Horizon-3.7B-MLE-grep-lora64 es un adaptador LoRA desarrollado por el usuario nyamkhuu sobre el modelo base IFM/K2-Horizon-3.7B. Su proposito es convertir un modelo de lenguaje generalista de 3.700 millones de parametros en un subagente especializado en busqueda de codigo dentro de repositorios. Dado un enunciado sobre un repositorio, el modelo ejecuta herramientas de solo lectura (grep, glob, read, ls) durante varios turnos y finalmente entrega los ficheros y rangos de lineas que responden a la pregunta, o bien se abstiene cuando el codigo solicitado no existe.

El adaptador se entrena mediante aprendizaje por refuerzo, concretamente con el algoritmo DAPO y un curriculo de dificultad en tres fases, sobre el conjunto de datos nyamkhuu/MLE-grep. El checkpoint publicado corresponde al paso 90 de ese entrenamiento. Se trata de un adaptador de rango 64 y alpha 128 aplicado a todas las proyecciones de atencion y MLP, con un peso de 271 MB y un repositorio total de 0,3 GB.

Su relevancia actual reside en que aborda una tarea concreta y medible (localizacion de codigo con abstención calibrada) sobre un modelo pequeno de 3.7B, lo que permite desplegarlo en hardware modesto. El adaptador mejora de forma estadisticamente significativa las metricas de recompensa, F1 de fichero y F1 de linea respecto al modelo base, sin degradar el rendimiento en tareas generales de razonamiento y generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, alpha=128) sobre transformer IFM/K2-Horizon-3.7B |
| Parametros totales | 3.700 millones en el modelo base; adaptador de 271 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio indicada) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); fusionable a BF16 completo (~10 GB) |

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-3.7B es un transformer denso de 3.700 millones de parametros con codigo personalizado (requiere trust_remote_code). Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128 en todas las proyecciones de atencion y MLP, entrenado sobre la revision 364e884e27fad049a325b9246902a28d25f2da11 del modelo base. El adaptador se entrena con aprendizaje por refuerzo mediante DAPO y un curriculo de dificultad en tres fases, sobre el conjunto nyamkhuu/MLE-grep.

La tarea de entrenamiento simula un bucle de agente: el modelo recibe una pregunta sobre un repositorio, emite llamadas a herramientas de solo lectura (grep, glob, read, ls) y, tras varios turnos, presenta los ficheros y rangos de lineas candidatos o se abstiene. La funcion de recompensa empleada en la evaluacion es stage3_dense, que combina la correccion de la localizacion con la calidad de la abtencion. El checkpoint publicado corresponde al paso 90 del entrenamiento. El modelo emplea etiquetas think para el razonamiento y un formato de llamada a herramientas XML, con un parametro reasoning_effort configurable (bajo, medio, alto).

## Capacidades

- Busqueda de codigo en repositorios mediante herramientas de solo lectura: grep, glob, read y ls.
- Razonamiento multi-turno con bucle de agente (hasta 15 turnos en la evaluacion).
- Localizacion de ficheros y rangos de lineas que responden a una pregunta sobre el codigo.
- Abstención calibrada cuando el codigo solicitado no existe en el repositorio.
- Soporte de tool calling / function calling con esquemas JSON y formato XML.
- Modo de razonamiento con etiquetas think y esfuerzo configurable (reasoning_effort).
- Generacion de texto general y razonamiento: mantiene el rendimiento del modelo base en GSM8K, MMLU, IFEval y HumanEval.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Localizacion de codigo en bases grandes: dado un repositorio de cientos de miles de lineas, el modelo busca con grep y read hasta identificar los ficheros y lineas relevantes para una pregunta funcional, reduciendo el tiempo de navegacion manual.
- Asistente de revision de codigo: integrado en un pipeline de CI, puede responder preguntas sobre donde se implementa una logica concreta y senalar los rangos de lineas a revisar antes de un merge.
- Agente de documentacion tecnica: genera referencias precisas (fichero y linea) para enlazar desde la documentacion al codigo fuente, con abstención cuando el simbolo no existe.
- Automatizacion de triaje de incidencias: a partir de una descripcion de bug, localiza los puntos del repositorio donde probablemente reside el fallo para priorizar la asignacion.
- Analisis de dependencias y llamadas: responde preguntas sobre donde se invoca una funcion o se define un tipo, usando grep y read de forma iterativa.
- Subagente dentro de un sistema mayor: se puede orquestar como herramienta de busqueda de codigo para un agente de nivel superior que planifica y redacta cambios, aprovechando su ventana de 65.536 tokens y su formato de tool calling.
- Evaluacion de calidad de repositorios: comprobar si una funcionalidad documentada existe realmente en el codigo, con abstención fiable en caso negativo.

## Benchmarks y rendimiento

Evaluacion sobre las 2.530 tareas del split de test de MLE-grep (6 repositorios no vistos en entrenamiento), harness pi, 15 turnos, reasoning_effort medio, T=0.6, top_p=0.95:

| Modelo | Reward (stage3_dense) | F1 fichero | F1 linea | Entregas |
|---|---:|---:|---:|---:|
| K2-Horizon-3.7B (base) | 0.343 | 0.411 | 0.186 | 82,1% |
| + este adaptador | 0.407 | 0.480 | 0.238 | 96,1% |

La diferencia pareada en recompensa es de +0,065 (IC 95% [+0,053, +0,076]). Sobre 1.164 prompts generales (GSM8K, MMLU, IFEval, HumanEval, T=0) la precision es del 88,7% frente al 88,3% del modelo base (McNemar exacto p = 0,73), es decir, sin degradacion significativa. Como referencia, gpt-6-luna obtiene 0,510 de recompensa en las mismas tareas a 15 turnos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en BF16 para el modelo fusionado; el adaptador LoRA anade unos 0,3 GB sobre el modelo base.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; una RTX 4090 (24 GB) es suficiente para el modelo fusionado en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 12-16 GB si se aplica cuantizacion (no documentada por el autor).
- Opciones de despliegue: transformers 5.19.0 + peft >= 0.22 (requerido para el adaptador), SGLang 0.5.23 con los parsers k2_horizon (recomendado para servicio con tool calling), y vLLM sobre el modelo fusionado. Ollama y llama.cpp no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica de version: con transformers 5.25 el codigo personalizado del modelo genero salida basura en las pruebas del autor; debe fijarse transformers 5.19.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reward en MLE-grep | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| K2-Horizon-3.7B-MLE-grep-lora64 | 3,7B (+ LoRA) | 65.536 | 0,407 | Apache-2.0 | Hugging Face |
| K2-Horizon-3.7B (base) | 3,7B | 65.536 | 0,343 | Apache-2.0 | Hugging Face |
| gpt-6-luna | no disponible | no disponible | 0,510 | propietaria | API |

No se dispone de datos de otros adaptadores o modelos abiertos comparables en la misma tarea de busqueda de codigo dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en repositorios de machine learning e inferencia de LLM; el rendimiento en otros dominios (frontend, sistemas, movil) no esta validado.
- Sigue por detras de modelos frontera en la misma tarea: 0,407 frente a 0,510 de gpt-6-luna a 15 turnos.
- El 11% de los episodios contiene al menos una llamada a herramienta mal formada.
- La abstención correcta en tareas sin respuesta alcanza solo el 44%, por lo que puede inventar localizaciones cuando el codigo no existe.
- Requiere trust_remote_code y una version concreta de transformers (5.19.0); otras versiones pueden producir salidas incorrectas.
- El adaptador se entreno sobre una revision concreta del modelo base; actualizaciones posteriores del base pueden alterar los resultados.
- Riesgo de alucinacion inherente a la generacion: puede citar ficheros o lineas inexistentes si el bucle de agente no valida las rutas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y el codigo personalizado deben cumplir sus propias condiciones.
- Idiomas soportados no especificados; la evaluacion se realizo en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyamkhuu/K2-Horizon-3.7B-MLE-grep-lora64
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/nyamkhuu/MLE-grep
- Repositorio de codigo, configuracion y resultados: https://github.com/d-nyamkhuu/MLE-grep
