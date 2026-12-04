# Theosphil/rl-recsys

## Resumen

RL-RecSys es un repositorio de artefactos de aprendizaje por refuerzo aplicado a sistemas de recomendación, publicado por el usuario Theosphil en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal preentrenada en el sentido habitual, sino de un conjunto de checkpoints entrenados, datasets de interacción registrados (logged sessions), una base de datos SQLite de producción con datos "sucios" y registros de entrenamiento, todos ellos procedentes del proyecto de código abierto TomiwaPhilip/rl-recsys alojado en GitHub.

El repositorio incluye cuatro tipos de agentes entrenados para dos dominios distintos (feed y ecommerce): LinUCB (contextual bandit lineal), Neural Thompson Sampling, PPO para sesiones y CQL para aprendizaje por refuerzo offline. Acompañados de datasets con propensity logging, permiten reproducir experimentos de evaluación off-policy (OPE) y comparar siete algoritmos de recomendación bajo un mismo protocolo.

Su relevancia es acotada pero específica: sirve como material de referencia reproducible para investigadores y equipos que quieran validar pipelines de RL para recomendación, incluyendo el paso a producción con datos ruidosos. El tamaño del repositorio es de 0,0 GB según los metadatos, lo que sugiere que los artefactos pueden ser ligeros o que el repositorio aún no ha cargado los binarios. No se dispone de información sobre arquitectura de red, número de parámetros ni longitud de contexto, ya que no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer; agentes de RL: LinUCB, Neural Thompson Sampling, PPO, CQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos generativos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.npz` (LinUCB), `.pt` (PyTorch: Neural TS, PPO, CQL) |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de cuatro familias de algoritmos. LinUCB es un método de bandit contextual lineal que mantiene una matriz de covarianza por brazo y resuelve un problema de regresión ridge para estimar la recompensa esperada; se guarda en formato NumPy `.npz`. Neural Thompson Sampling emplea una red neuronal para modelar la incertidumbre y se serializa en PyTorch `.pt`. PPO session model es un agente de policy gradient entrenado sobre sesiones de interacción, y offline CQL es un método de RL offline que penaliza las acciones fuera de distribución para evitar sobreestimar el valor de políticas no observadas en los datos.

Los datos de entrenamiento son sesiones registradas con propensity logging (`logged_sessions_feed.jsonl` y `logged_sessions_ecommerce.jsonl`), lo que habilita la evaluación off-policy con estimadores como Doubly Robust, tal como se refleja en los gráficos del repositorio. También se incluyen curvas de aprendizaje por paso y un `benchmark_summary.json` con métricas de siete algoritmos. No se especifican en la información disponible el número de sesiones, la dimensionalidad de las features, la composición exacta de los datasets ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Recomendación contextual mediante bandits lineales (LinUCB) con exploración controlada por el parámetro alpha.
- Modelado de incertidumbre con Neural Thompson Sampling para selección de ítems.
- Optimización de políticas de sesión con PPO sobre interacciones multi-paso.
- Aprendizaje por refuerzo offline con CQL para entrenar sin interacción en línea.
- Evaluación off-policy con estimadores tipo Doubly Robust sobre logs con propensión.
- Comparación de siete algoritmos bajo un protocolo común de benchmarking.
- Ingesta y limpieza de datos de producción desde una base SQLite con tablas crudas (`raw_users`, `raw_impressions`, `raw_clicks`, `raw_orders`, `raw_returns`).
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de sistemas de recomendación con bandits: usar el checkpoint `linucb.npz` como línea base ligera para un feed de contenidos, aprovechando que LinUCB no requiere GPU y permite actualizaciones incrementales en línea.
- Investigación en RL offline: emplear `offline_cql.pt` junto con `logged_sessions_ecommerce.jsonl` para reproducir experimentos de CQL y medir el sesgo de las políticas aprendidas frente a la política de registro.
- Evaluación off-policy: utilizar los logs con propensión para validar estimadores Doubly Robust antes de desplegar una nueva política, reduciendo el riesgo de elegir un modelo sobrevalorado por el estimador.
- Benchmarking interno: tomar `benchmark_summary.json` y las curvas de aprendizaje como referencia para comparar implementaciones propias de PPO, Neural TS o LinUCB sobre el mismo dataset.
- Simulación de pipeline de producción: usar `messy_prod.db` para entrenar y probar rutinas de limpieza, deduplicación y feature engineering sobre datos realistas con nulos, duplicados y valores atípicos.
- Docencia y formación: emplear los cuatro checkpoints y los dos datasets como material didáctico para explicar la diferencia entre bandits, policy gradient y RL offline en un curso de sistemas de recomendación.
- Validación de infraestructura de serving: cargar los `.pt` en un servicio de inferencia ligero para medir latencia y throughput de un recomendador basado en red pequeña antes de invertir en un sistema mayor.

## Benchmarks y rendimiento

El repositorio incluye un `benchmark_summary.json` con métricas de siete algoritmos y gráficos de comparación, pero los valores numéricos concretos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- LinUCB (`.npz`): inferencia en CPU; el coste depende de la dimensionalidad del contexto y del número de brazos, no del tamaño de un modelo neuronal.
- Neural TS, PPO y CQL (`.pt`): requieren PyTorch; al no conocerse el número de parámetros, no es posible estimar VRAM con precisión.
- GPU recomendadas: no disponible; para redes pequeñas de recomendación suele bastar una GPU consumer (RTX 3060 o superior) o incluso CPU.
- Cabe en GPU consumer: probablemente sí para los checkpoints neuronales, aunque no se dispone de datos que lo confirmen.
- Opciones de despliegue: inferencia directa con PyTorch para los `.pt`, NumPy para LinUCB, y serving vía FastAPI o TorchServe; no aplican vLLM, llama.cpp ni Ollama al no ser modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theosphil/rl-recsys | Suite de agentes RL para recomendación | no disponible | no aplica | MIT | Hugging Face (repo vacío en tamaño) |
| Vowpal Wabbit | Librería de bandits contextuales | no aplica | no aplica | BSD-3 | Código abierto |
| RecBole | Framework de recomendación | no aplica | no aplica | MIT | Código abierto |
| TensorFlow Recommenders | Framework de recomendación | no aplica | no aplica | Apache 2.0 | Código abierto |

La comparación es aproximada porque RL-RecSys es una colección de artefactos y no un modelo único; los frameworks citados ofrecen implementaciones de algoritmos equivalentes pero no checkpoints preentrenados sobre estos datasets.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es de 0,0 GB, lo que sugiere que los binarios podrían no estar efectivamente alojados o que el proyecto es muy reciente y sin validación comunitaria.
- No hay información sobre sesgos de los datasets; los logs de interacción pueden reflejar sesgos de exposición y de selección de la política de registro original.
- Los estimadores off-policy son sensibles al soporte común: si la nueva política recomienda ítems con propensión muy baja en los logs, las estimaciones serán poco fiables.
- La base de datos `messy_prod.db` contiene datos crudos con ruido; no debe usarse como fuente de verdad sin un proceso de limpieza documentado.
- No se especifican los idiomas ni la procedencia geográfica de los datos, lo que limita la generalización a otros mercados.
- La licencia MIT permite uso comercial, pero el usuario debe verificar la licencia de los datos subyacentes y el cumplimiento de normativas de privacidad (RGPD) si los logs contienen datos personales.
- Al no ser un modelo de lenguaje, no ofrece garantías de robustez lingüística ni de razonamiento; su ámbito es estrictamente la recomendación y la evaluación de políticas.
- No se han publicado resultados de benchmarks verificables en la información disponible, por lo que no debe asumirse un rendimiento superior al de implementaciones estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Theosphil/rl-recsys
- Repositorio de código en GitHub: https://github.com/TomiwaPhilip/rl-recsys
