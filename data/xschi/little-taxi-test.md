# xschi/little-taxi-test

## Resumen

`xschi/little-taxi-test` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno `FrozenLake-v1` de Gymnasium. Lo publica el usuario xschi en Hugging Face como artefacto de experimentacion, no como un modelo de lenguaje: no contiene pesos neuronales ni parametros entrenables en el sentido habitual, sino una tabla Q serializada en formato pickle (`q-learning.pkl`).

El modelo resuelve la tarea de navegacion sobre una cuadricula resbaladiza de 4x4 (FrozenLake), donde el agente debe aprender una politica que le permita alcanzar la meta evitando agujeros. Segun la model card, el autor declara una recompensa media de 8.07 +/- 2.79, un valor que resulta llamativo porque el retorno maximo teorico de FrozenLake-v1 con recompensa unitaria es 1.0 por episodio; esto sugiere que el entorno se ha configurado con recompensas personalizadas o que la metrica se ha calculado de forma no estandar. El dato figura como `verified: false`.

Su relevancia es limitada fuera del ambito educativo y de reproduccion de experimentos: sirve como ejemplo minimo de como empaquetar y publicar un agente de RL tabular en el Hub, y como referencia para entender el flujo `load_from_hub` de la libreria de integracion de Stable-Baselines3 con Hugging Face. No es un modelo de proposito general ni compite con LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q discreta, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de dimensiones estado x accion; el numero exacto depende de la configuracion del entorno) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (no aplica a una tabla Q) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning clasico, un metodo de control off-policy y model-free que actualiza iterativamente una tabla de valores Q(s, a) mediante la regla de actualizacion de Bellman con tasa de aprendizaje y factor de descuento. No hay funcion de aproximacion, ni red neuronal, ni mecanismo de atencion: el estado se representa de forma discreta (en FrozenLake-v1, 16 estados posibles en la variante 4x4) y el espacio de acciones es tambien discreto (4 acciones: izquierda, abajo, derecha, arriba).

El entrenamiento se ha realizado sobre `FrozenLake-v1`, cuyo dinamica incluye resbalones estocasticos que dificultan la convergencia de la politica optima. La model card no detalla hiperparametros (alpha, gamma, epsilon, numero de episodios ni politica de exploracion), composicion del dataset ni si se aplicaron tecnicas de exploracion como epsilon-greedy con decaimiento. Tampoco se documenta el proceso de evaluacion que produce la metrica declarada de 8.07 +/- 2.79, lo que impide reproducir el resultado con exactitud.

## Capacidades

- Resolucion del entorno `FrozenLake-v1` mediante politica greedy derivada de la tabla Q aprendida.
- Toma de decisiones discreta en espacios de estados y acciones finitos.
- Serializacion y carga via `load_from_hub` con el identificador de repositorio y el fichero `q-learning.pkl`.
- Integracion con Gymnasium para recrear el entorno (`gym.make(model["env_id"])`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes LLM.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo y reproducible de un agente Q-Learning publicado en el Hub, util para explicar el ciclo entrenamiento-serializacion-carga en cursos introductorios.
- Pruebas de integracion de pipelines de RL: permite verificar que el flujo `load_from_hub` + `gym.make` funciona correctamente en un entorno de CI antes de desplegar agentes mas complejos.
- Baseline de referencia en FrozenLake: util como punto de comparacion para agentes con aproximacion funcional (DQN, tablas Q con distintos hiperparametros) sobre el mismo entorno.
- Reproduccion de experimentos academicos: sirve para replicar el setup declarado y contrastar la metrica de recompensa media reportada.
- Demostracion de empaquetado de artefactos RL: ejemplo de como estructurar una model card con `model-index` y metadatos de evaluacion.
- Prototipado rapido de entornos gridworld: la tabla Q puede inspeccionarse para entender la politica aprendida estado a estado en un entorno de juguete.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | FrozenLake-v1 | mean_reward | 8.07 +/- 2.79 |

No se han publicado otros resultados de benchmarks en la informacion disponible. La metrica figura con `verified: false`, por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q es un objeto Python de tamano despreciable (kilobytes).
- GPU recomendadas: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en cualquier maquina con Python y las dependencias de Gymnasium instaladas.
- Opciones de despliegue: script Python con `gymnasium` y la utilidad `load_from_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes Q-Learning tabulares sobre FrozenLake) con los que establecer una comparacion rigurosa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide conocer las condiciones de uso comercial o redistribucion.
- El modelo esta especializado exclusivamente en `FrozenLake-v1`; no generaliza a otros entornos ni tareas.
- La metrica declarada (8.07 +/- 2.79) es inconsistente con el retorno maximo estandar de FrozenLake-v1 (1.0 por episodio), lo que sugiere una configuracion no estandar del entorno o un calculo particular de la recompensa; no debe tomarse como referencia absoluta.
- El resultado no esta verificado (`verified: false`).
- No hay informacion sobre hiperparametros, semillas ni protocolo de evaluacion, lo que dificulta la reproducibilidad.
- El formato pickle puede presentar riesgos de seguridad al cargar ficheros de origen no confiable; conviene auditar el contenido antes de deserializarlo.
- No apto para produccion en tareas de lenguaje, vision, codigo ni atencion al cliente.
- No se documentan sesgos, pero al ser un agente tabular sobre un entorno sintetico, la nocion de sesgo no aplica en el sentido habitual de los LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xschi/little-taxi-test
- Entorno FrozenLake-v1 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/frozen_lake/
- Documentacion de integracion de Stable-Baselines3 con Hugging Face: https://huggingface.co/docs/hub/stable-baselines3
