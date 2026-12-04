# Papajams/liarsdice-openenv-linear-policy

## Resumen

`Papajams/liarsdice-openenv-linear-policy` es un artefacto de aprendizaje por refuerzo de muy pequeno tamano publicado por el usuario Papajams en Hugging Face. No es un modelo de lenguaje: se trata de una politica lineal softmax de 13 caracteristicas que opera sobre las acciones legales del entorno de Liar's Dice (dados mentirosos) implementado en OpenEnv. El modelo resuelve el problema de seleccion de accion en un juego de informacion imperfecta, eligiendo entre las acciones legales disponibles a partir de dados privados, historial publico de apuestas y la lista de acciones legales.

El artefacto se creo en el contexto del hackathon de reproduccion de NeurIPS 2026 organizado por Hugging Face, como una pieza compacta y auditable que demuestra el post-entrenamiento especifico de entorno sobre el dataset `Papajams/liarsdice-openenv`. El autor declara explicitamente que no es el checkpoint MARVEL/VRPO de los autores originales del paper, sino una reproduccion ligera y transparente.

Su relevancia es metodologica: entrena en CPU en unos 4,4 segundos sobre un MacBook con Apple Silicon, partiendo de una politica cero (softmax uniforme sobre acciones legales) y alcanzando una recompensa media de 0,965 en tareas held-out frente a 0,335 de la politica base. Es util como referencia reproducible de post-entrenamiento con REINFORCE en un entorno adversarial de informacion imperfecta, no como sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica lineal softmax sobre 13 caracteristicas, con seleccion de accion restringida a acciones legales |
| Parametros totales | No disponible (vector de pesos lineal; el autor no publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; consume una observacion por turno) |
| Tipos de cuantizacion | No disponible (pesos en JSON de precision nativa, sin cuantizacion) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`linear_policy.json`) con esquema de caracteristicas |

## Arquitectura y entrenamiento

La politica es un clasificador lineal softmax que puntua cada accion legal y normaliza las probabilidades sobre el conjunto de acciones legales del turno. Las 13 caracteristicas de entrada cubren, segun la model card, unicamente informacion visible para el agente: dados privados propios, historial publico de apuestas y acciones legales. El autor verifica explicitamente que la politica no consume la semilla del episodio, el identificador de tarea, los dados privados del oponente ni internals del servidor, y que el esquema de observacion se endurecio el 2026-12-04 para no exponer `episode_seed`.

El entrenamiento usa REINFORCE con baseline de recompensa media de lote, sobre las primeras 100 filas de `tasks/train.jsonl` del entorno en modo adversarial contra el oponente scriptado `random`. Hiperparametros: 400 iteraciones, tamano de lote 64, tasa de aprendizaje 0,5, politica inicial de vector cero (softmax uniforme). Todo el computo es en CPU local, con un tiempo de pared medido de aproximadamente 4,4 segundos. La recompensa media de entrenamiento paso de 0,260 a 0,967.

## Capacidades

- Seleccion de accion en Liar's Dice restringida al conjunto de acciones legales devuelto por el entorno OpenEnv.
- Consumo de observaciones estructuradas con dados privados, historial de apuestas y acciones legales.
- Inferencia determinista dado un generador aleatorio con semilla fija, con regla de seleccion softmax.
- Entrenamiento y evaluacion reproducibles en CPU sin GPU.
- Verificacion de integridad mediante replay determinista (`example_verdict.json` con `valid=true`).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de RL en entornos de informacion imperfecta: sirve como linea base ligera y auditable para comparar algoritmos de policy gradient sobre el mismo entorno OpenEnv.
- Docencia y formacion en aprendizaje por refuerzo: el artefacto completo (politica, script de entrenamiento y evaluacion) se ejecuta en segundos en un portatil, lo que permite mostrar el ciclo completo de post-entrenamiento en clase.
- Pruebas de integracion de entornos OpenEnv: al ser una politica minima con esquema de caracteristicas documentado, se usa para validar que un entorno expone observaciones y acciones legales correctamente.
- Auditoria de reward hacking: el autor incluye comprobaciones explicitas de que la politica no consume informacion privilegiada, util como plantilla para verificar otros agentes.
- Generacion de trazas de referencia: produce episodios terminales que se pueden revalidar con el verificador determinista del dataset para comprobar consistencia de recompensas.
- Comparacion base frente a entrenado: permite medir la mejora atribuible al entrenamiento (0,335 a 0,965 en held-out) en un entorno controlado antes de escalar a politicas profundas.

## Benchmarks y rendimiento

Evaluacion sobre `tasks/heldout.jsonl`: 20 tareas adversariales disjuntas, semillas 1000-1019, 20 rollouts estocasticos por tarea (400 episodios por politica), con la misma regla de seleccion softmax y semillas fijas.

| Politica | Recompensa media | Episodios |
|---|---:|---:|
| Base: politica lineal cero (probabilidades uniformes) | 0,335 | 400 |
| Politica lineal post-entrenada | 0,965 | 400 |
| Mejora | +0,630 | — |

Recompensa media de entrenamiento sobre 100 tareas adversariales (3 rollouts por tarea): de 0,260 a 0,967. La recompensa es la recompensa terminal del jugador 0 en el rango [-1, 1] contra el oponente scriptado `random`. El autor advierte que esto demuestra post-entrenamiento especifico de entorno, no explotabilidad, y no reproduce por si mismo el resultado de RL profundo del paper VRPO. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia y el entrenamiento son exclusivamente en CPU.
- GPU recomendadas: ninguna necesaria; el autor midio unos 4,4 segundos de entrenamiento y evaluacion en un MacBook con Apple Silicon.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; no requiere acelerador.
- Opciones de despliegue: carga directa del JSON con `policy.py` (dependencia ligera, requiere NumPy); no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma desagregada; el tiempo de pared agregado de entrenamiento y evaluacion es de aproximadamente 4,4 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Papajams/liarsdice-openenv-linear-policy | Politica lineal softmax | No disponible | No aplica | 0,965 recompensa media en held-out | Apache 2.0 | Hugging Face |
| Papajams/vrpo-liarsdice2d5f-checkpoint | Checkpoint MARVEL/VRPO de los autores | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| Politica base cero (uniforme) | Politica lineal trivial | No disponible | No aplica | 0,335 recompensa media en held-out | No aplica | Incluida en el artefacto |

La comparacion con modelos de lenguaje no procede: el artefacto resuelve una tarea de seleccion de accion en un juego concreto y no comparte categoria con LLM de proposito general.

## Limitaciones y advertencias

- El oponente scriptado `random` es deliberadamente debil y a menudo sobreapuesta; una recompensa alta no debe interpretarse como juego fuerte. Para una evaluacion mas solida debe usarse el evaluador de explotabilidad exacto incluido en el dataset.
- El autor indica que el resultado no constituye evidencia de explotabilidad ni reproduce el resultado de RL profundo del paper VRPO.
- La politica esta especializada en un unico entorno y un unico conjunto de tareas; no generaliza a otros juegos ni a variantes del reglamento.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta herramientas ni agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de accion ilegal si el llamante fabrica acciones legales en lugar de usar las devueltas por el entorno; el autor insiste en que el entorno es la autoridad sobre legalidad.
- La licencia Apache 2.0 permite uso comercial, pero el valor practico del artefacto fuera de investigacion y docencia es limitado.
- El esquema de observacion se modifico el 2026-12-04 para no exponer `episode_seed`; artefactos o scripts anteriores a esa fecha pueden no ser compatibles con el entorno actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/liarsdice-openenv-linear-policy
- Dataset del entorno: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Checkpoint MARVEL/VRPO de los autores: https://huggingface.co/Papajams/vrpo-liarsdice2d5f-checkpoint
