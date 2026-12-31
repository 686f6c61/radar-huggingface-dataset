# VoteForPedro/Taxiv4

## Resumen

Taxiv4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning para el entorno Taxi-v4 de Gymnasium, publicado por el usuario VoteForPedro en Hugging Face. No se trata de una red neuronal ni de un modelo de lenguaje: es una tabla Q serializada en un fichero `q-learning.pkl`, con una implementacion personalizada (tag `custom-implementation`) y un pipeline declarado de `reinforcement-learning`.

El modelo resuelve la tarea de recoger y dejar pasajeros en un tablero de 5x5 con cuatro ubicaciones de destino, un problema clasico de control discreto con un espacio de estados pequeno (500 estados en la version determinista). Su relevancia es educativa y de referencia: sirve como ejemplo minimo y reproducible de un agente Q-Learning subido al Hub con metadatos `model-index`.

El autor reporta una recompensa media de 7,48 +/- 2,78 en Taxi-v4 sin verificar. El repositorio ocupa 0.0 GB, no declara licencia ni idiomas, y no incluye informacion sobre arquitectura neuronal, parametros o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de dimensiones no especificadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | fichero pickle (`q-learning.pkl`) |
| Entorno | Gymnasium Taxi-v4 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El agente emplea Q-Learning tabular, un algoritmo de diferencias temporales off-policy que estima el valor de pares estado-accion y actualiza la tabla Q mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El tag `custom-implementation` indica que la implementacion no procede de una libreria estandar como Stable-Baselines3, sino de codigo propio del autor.

No se dispone de informacion sobre hiperparametros (alpha, gamma, epsilon y su decaimiento), numero de episodios de entrenamiento, politica de exploracion ni inicializacion de la tabla. Tampoco se indica si el entorno se instancio con `is_slippery=True` o `False`, un detalle que la propia model card advierte que hay que comprobar al cargar el modelo. No hay datos de entrenamiento supervisado, RLHF ni DPO, por tratarse de un entorno de refuerzo puramente discreto.

## Capacidades

- Control discreto de un agente en el entorno Taxi-v4: seleccionar entre las seis acciones del entorno (norte, sur, este, oeste, recoger, dejar).
- Politica aprendida de forma tabular: para cada estado observado devuelve la accion de mayor valor Q.
- Uso como referencia didactica de un flujo completo de entrenamiento, guardado y publicacion de un agente de RL.
- Integracion con Gymnasium mediante `load_from_hub` y `gym.make(model["env_id"])`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento ni de ninguna capacidad especial fuera del entorno Taxi-v4.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el fichero `q-learning.pkl` como ejemplo funcional para explicar Q-Learning tabular, la actualizacion de Bellman y la evaluacion por recompensa media en un entorno de 500 estados.
- Verificacion de pipelines de carga desde el Hub: probar el flujo `load_from_hub` de Hugging Face en un caso minimo, sin dependencias de GPU ni de pesos de gran tamano.
- Linea base en experimentos de RL: emplear la recompensa reportada (7,48 +/- 2,78) como referencia para comparar implementaciones propias de Q-Learning o de metodos como SARSA o DQN en Taxi-v4.
- Test de integracion de entornos Gymnasium: validar que la version instalada de Gymnasium expone `Taxi-v4` y que los identificadores de accion y observacion coinciden con los usados en el entrenamiento.
- Prototipado de agentes de planificacion discreta: adaptar la logica de la tabla Q a problemas con espacio de estados pequeno, como gestion de inventario o encaminamiento simple, antes de escalar a metodos con funcion de aproximacion.
- Reproducibilidad de articulos o practicas: incluir el agente en un cuaderno de practicas para que el alumnado evalue la politica entrenada y discuta la varianza de la recompensa media.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Taxiv4 | reinforcement-learning | Taxi-v4 | mean_reward | 7,48 +/- 2,78 | No |

No hay comparaciones con otros agentes en la informacion proporcionada. Como referencia contextual, el maximo teorico de recompensa por episodio en Taxi-v4 es 20 y una politica aleatoria suele obtener valores negativos proximos a -200, pero estos datos no proceden de la ficha del modelo y no deben atribuirse al autor.

## Requisitos de hardware

- VRAM: no se requiere GPU. La inferencia consiste en consultas a una tabla Q en memoria.
- GPU recomendadas: ninguna; el modelo funciona en CPU.
- Cabe en cualquier equipo, incluidos portatiles basicos y entornos contenedorizados sin acelerador.
- Despliegue: carga directa en Python con `load_from_hub` y Gymnasium. No aplican vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica estan dominados por el bucle del entorno Gymnasium, no por el modelo.

## Comparativa con modelos similares

| Modelo | Metodo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoteForPedro/Taxiv4 | Q-Learning tabular, implementacion propia | Taxi-v4 | no disponible (tabla Q) | no disponible | Hugging Face, 0 descargas, 1 like |
| Otros agentes Q-Learning publicados en el Hub | Q-Learning tabular | Taxi-v4 u otros entornos Toy Text | no disponible | variable | no disponible en la informacion proporcionada |
| Stable-Baselines3 (DQN/A2C sobre Taxi-v4) | Red neuronal / actor-critico | Taxi-v4 | orden de 10^4 a 10^5, segun configuracion | MIT (libreria) | no disponible en la informacion proporcionada |

No se han identificado en la informacion proporcionada modelos comparables concretos con metricas publicadas; la comparativa anterior es cualitativa y no debe interpretarse como una evaluacion de rendimiento relativo.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica permiso de uso comercial ni condiciones de redistribucion, por lo que no deberia reutilizarse en produccion sin aclarar la licencia con el autor.
- Metrica no verificada: la recompensa media de 7,48 +/- 2,78 esta marcada como `verified: false` en el `model-index` y no se indica el numero de episodios de evaluacion ni la semilla, por lo que la incertidumbre real puede ser mayor que la desviacion reportada.
- Dependencia del entorno: la model card advierte que hay que comprobar atributos como `is_slippery` al instanciar el entorno; una configuracion distinta a la del entrenamiento invalida la politica aprendida.
- Sobrescritura silenciosa de la tabla Q: si se carga el pickle sobre una implementacion propia con distinto mapeo de acciones u observaciones, la politica devolvera acciones incorrectas sin lanzar errores.
- Riesgo de deserializacion: el formato pickle puede ejecutar codigo arbitrario al cargarse; solo debe cargarse desde fuentes de confianza.
- Alcance minimo: el modelo no generaliza fuera de Taxi-v4, no procesa lenguaje ni imagenes, y no ofrece capacidades de agente, tool calling ni razonamiento multi-paso.
- Idiomas: no aplica ni se declara soporte linguistico alguno.
- Sesgos: no hay informacion sobre sesgos; al ser una tabla Q determinista, los sesgos relevantes serian los del diseno de la funcion de recompensa del entorno, no los del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VoteForPedro/Taxiv4
- Documentacion de Gymnasium Taxi-v4: https://gymnasium.farama.org/environments/toy_text/taxi/ (no enlazado en la informacion proporcionada)
- No se recogen otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
