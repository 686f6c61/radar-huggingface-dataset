# Sokserey/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno Taxi-v3 de Gymnasium, publicado en Hugging Face por el usuario Sokserey. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q que asigna valores de accion a pares estado-accion en un espacio de estados discreto y pequeno, resultado del ejercicio practico de la Unidad 2 del curso de Deep RL de Hugging Face.

El modelo resuelve el problema clasico del taxi: recoger un pasajero en una de las cuatro localizaciones posibles y dejarlo en su destino, con 500 estados discretos y 6 acciones posibles. Su relevancia es exclusivamente didactica y de referencia: sirve como ejemplo minimo de un agente entrenado y empaquetado con la libreria de Hugging Face y el formato de model-index, no como componente para produccion.

No se dispone de informacion sobre arquitectura neuronal, parametros, contexto, cuantizacion ni idiomas, ya que el artefacto no es un modelo de lenguaje. El rendimiento declarado por el autor es una recompensa media de 7.63 +/- 2.94 en el entorno Taxi-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning clasico, un metodo de diferencias temporales off-policy que actualiza iterativamente una tabla Q mediante la regla de actualizacion basada en la recompensa inmediata y el maximo valor Q del estado siguiente, con una tasa de aprendizaje y un factor de descuento. El entorno Taxi-v3 tiene 500 estados discretos y 6 acciones (mover en cuatro direcciones, recoger y dejar pasajero), por lo que la tabla Q es pequena y cabe en memoria sin problemas.

El entrenamiento se realizo en el marco de la Unidad 2 del curso de Deep RL de Hugging Face, que propone implementar el agente desde cero y subirlo al Hub con el formato de model-index. No consta informacion sobre hiperparametros concretos, numero de episodios, politica de exploracion (epsilon-greedy u otra) ni semillas utilizadas. No hay RLHF, DPO ni innovaciones tecnicas destacables; es una implementacion de referencia.

## Capacidades

- Resolucion del entorno Taxi-v3: recoger y dejar pasajeros en las cuatro localizaciones del mapa.
- Politica greedy derivada de la tabla Q aprendida.
- Integracion con el ecosistema de Hugging Face mediante el pipeline de reinforcement-learning.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso fuera del bucle de decision del entorno.
- No tiene capacidades multilingues.
- No dispone de modo thinking ni capacidades especiales.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo resuelto de Q-Learning tabular para comparar con implementaciones propias en cursos y talleres.
- Verificacion de pipelines de evaluacion: permite probar herramientas que cargan agentes desde el Hub y ejecutan episodios en Gymnasium sin necesidad de recursos de computo.
- Referencia de empaquetado: ilustra como estructurar un model-index y subir un agente de RL al Hub con metadatos correctos.
- Baseline en experimentos con Taxi-v3: ofrece un punto de partida con recompensa media conocida (7.63) para comparar variantes como SARSA o Q-Learning con redes neuronales.
- Pruebas de integracion de entornos: util para validar wrappers, callbacks y utilidades de evaluacion sobre un entorno discreto y barato de ejecutar.
- Demostraciones educativas: permite mostrar en clase el comportamiento de una politica aprendida en un entorno con espacio de estados pequeno y visualizable.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.63 +/- 2.94 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la tabla Q es de 500 x 6 valores y cabe en cualquier CPU.
- GPU recomendadas: ninguna; el agente se ejecuta en CPU sin penalizacion.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga mediante la libreria de Hugging Face y ejecucion en Gymnasium; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (Sokserey) | Q-Learning tabular | Taxi-v3 | 7.63 +/- 2.94 | no disponible | Hugging Face |
| Agentes de referencia del curso Deep RL de Hugging Face | Q-Learning tabular | Taxi-v3 | no disponible | no disponible | Hugging Face |
| Implementaciones de SARSA en Taxi-v3 | SARSA tabular | Taxi-v3 | no disponible | variable | Repositorios comunitarios |

La comparativa se limita a alternativas de la misma categoria (agentes tabulares sobre Taxi-v3); no existen datos publicados de rendimiento de las alternativas en la informacion disponible.

## Limitaciones y advertencias

- El agente solo es valido para el entorno Taxi-v3; no generaliza a otros entornos ni tareas.
- La recompensa media de 7.63 +/- 2.94 no esta verificada y presenta una desviacion tipica alta, lo que sugiere una politica con varianza considerable entre episodios.
- No es un modelo de lenguaje: no procesa texto, imagenes ni audio.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El repositorio tiene un tamano de 0.0 GB, lo que puede indicar que los pesos no estan incluidos o que el contenido es minimo; conviene verificar la integridad antes de usarlo.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto.
- Para produccion real en entornos de decision, se recomienda reentrenar con hiperparametros documentados y semillas controladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokserey/q-Taxi-v3
- Curso de Deep RL de Hugging Face (Unidad 2): https://huggingface.co/learn/deep-rl-course/unit2/introduction
- Entorno Taxi-v3 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
