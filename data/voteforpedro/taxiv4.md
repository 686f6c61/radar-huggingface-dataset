# VoteForPedro/Taxiv4

## Resumen

Taxiv4 es un agente de aprendizaje por refuerzo entrenado con Q-learning sobre el entorno Taxi-v4 de Gymnasium, publicado por el usuario VoteForPedro en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada en un fichero `q-learning.pkl` que encapsula la politica aprendida para el problema clasico de recogida y reparto de pasajeros.

El entorno Taxi-v4 es un escenario discreto de 500 estados (25 posiciones de taxi, 5 localizaciones de pasajero y 4 destinos), con 6 acciones posibles por estado. El interes de la publicacion es practico: sirve como referencia reproducible de un pipeline de RL tabular, integrable en entornos Gymnasium, y como ejemplo minimo de publicacion de artefactos en el Hub.

La relevancia es limitada fuera del ambito docente o de prototipado de RL. El propio autor declara un `mean_reward` de 7.50 +/- 2.72, sin verificacion, y el repositorio ocupa 0.0 GB con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Q (Q-learning tabular, implementacion propia) |
| Parametros totales | No aplica (tabla discreta; no disponible el numero de entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal) |
| Idiomas soportados | No disponible |
| Licencia | no disponible |
| Formato de pesos | Pickle de Python (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El modelo es un agente de Q-learning tabular, sin red neuronal, sin normalizacion ni generalizacion entre estados. La politica se almacena como una tabla indexada por el estado discreto observado y la accion tomada, y se actualiza mediante la regla clasica de Q-learning con la tasa de aprendizaje, el factor de descuento y la politica epsilon-greedy que el autor haya configurado. No se especifican en la informacion disponible los hiperparametros empleados (alpha, gamma, epsilon inicial y decaimiento), el numero de episodios ni el criterio de parada.

El entrenamiento se realizo sobre el entorno Taxon-v4 de Gymnasium. La model card advierte que, al cargar el modelo, el usuario debe comprobar si necesita anadir atributos adicionales al entorno, como `is_slippery=False`, lo que sugiere que la configuracion exacta del entorno no queda fijada dentro del artefacto serializado. No se dispone de informacion sobre si se aplico algun tipo de variacion del entorno, semilla fija o evaluacion separada.

## Capacidades

- Control discreto en el entorno Taxi-v4: seleccion de una de las 6 acciones disponibles (norte, sur, este, oeste, recoger, dejar).
- Politica greedy derivable directamente de la tabla Q.
- Integracion con Gymnasium mediante `gym.make(model["env_id"])`.
- Ejecucion sin GPU y sin dependencias de frameworks de deep learning.
- Capacidad de evaluacion reproducible con `mean_reward` como metrica principal.
- No soporta generacion de texto, razonamiento simbolico general, codigo, matematica, vision, audio, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente permite mostrar en clase un Q-learning tabular funcional de forma inmediata, cargando el pickle y lanzando episodios sobre Taxi-v4 sin necesidad de entrenar.
- Prototipado de pipelines de RL: sirve como esqueleto de referencia para la publicacion y carga de agentes con `load_from_hub` y `gym.make`, util para validar el flujo antes de escalar a entornos mayores.
- Pruebas de integracion de Gymnasium: util para verificar que una instalacion de Gymnasium y las dependencias del Hub cargan y ejecutan correctamente un entorno discreto.
- Comparacion con implementaciones propias: el `mean_reward` de 7.50 +/- 2.72 puede usarse como linea base frente a nuevas implementaciones de Q-learning sobre el mismo entorno.
- Generacion de datos sinteticos de trayectorias: ejecutar la politica y registrar transiciones para analisis de convergencia, politicas epsilon-greedy o estudios de recompensa.
- Ejercicios de depuracion: la advertencia sobre `is_slippery=False` y los atributos del entorno convierte al artefacto en un caso realista para practicar aislamiento de configuracion entre entrenamiento e inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Taxiv4 | reinforcement-learning | Taxi-v4 | mean_reward | 7.50 +/- 2.72 | false |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; es una tabla discreta en memoria RAM, sin operaciones tensoriales.
- GPU recomendadas: ninguna; ejecuta en CPU.
- Cabria en cualquier CPU consumer o incluso en Raspberry Pi. El coste depende de la latencia del bucle del entorno, no del modelo.
- Opciones de despliegue: carga directa con `pickle` / `load_from_hub`; no aplican vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del propio entorno Taxi-v4 y de si la inferencia es por consulta a la tabla o por bucle completo de episodios.

## Comparativa con modelos similares

No se dispone de informacion sobre agentes Q-learning tabulares comparables publicados por el mismo autor. Como referencia generica de la categoria, cualquier implementacion tabular de Q-learning sobre Taxi-v4 tendria caracteristicas equivalentes (entorno discreto, tabla Q, sin pesos tensoriales), pero no se dispone de datos de otros modelos concretos para comparar metricas, licencia ni disponibilidad. No disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento general; evaluarlo como alternativa a LLM carece de sentido.
- La metrica `mean_reward` de 7.50 +/- 2.72 no esta verificada (`verified: false`). En Taxi-v4, un episodio optimo suele alcanzar recompensas positivas altas; el valor declarado con desviacion de 2.72 indica alta variabilidad entre episodios y una politica lejos de la optima.
- La tabla Q no generaliza a entornos nuevos ni a variantes con atributos distintos; si el entorno cambia (`is_slippery`, mapa, semilla), la politica puede degradarse.
- La licencia no esta declarada: no se puede asumir uso comercial libre sin consultar al autor.
- Los idiomas no estan declarados; el artefacto no consume ni produce texto.
- El formato de pesos es un `pickle` de Python, con el riesgo de seguridad habitual de deserializar ficheros pickle de origen no verificado.
- Repositorio con 0.0 GB de tamano reportado, 0 descargas y 0 likes: no hay evidencia de uso ni de soporte por parte del autor.
- La advertencia de la model card sobre atributos del entorno indica que el artefacto no fija tutorialmente la configuracion de evaluacion, lo que puede producir resultados no comparables si el usuario no reproduce el entorno exacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VoteForPedro/Taxiv4
