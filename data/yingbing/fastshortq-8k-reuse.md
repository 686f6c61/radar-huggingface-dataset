# Yingbing/FastShortQ-8K-Reuse

## Resumen

FastShortQ-8K-Reuse es una extensión experimental de código abierto (publicada por el usuario Yingbing en Hugging Face el 23 de diciembre de 2026) sobre el modelo base FastShortQ-8K-noise. Su propósito no es generar texto, sino predecir qué bloques de KV cache de 16 tokens conviene conservar entre peticiones sucesivas en un servidor de inferencia que atiende tráfico de Graph RAG. Añade al modelo base una cabeza GNN relacional de 10 086 parámetros que, en una sola pasada del codificador, devuelve tanto las salidas originales del modelo base (nivel de importancia y tier por bloque para la petición actual) como un pronóstico de reutilización futura con el mismo formato.

El modelo está pensado para integrarse en pilas de servicio como vLLM (prefix cache) combinado con LMCache (niveles CPU y disco), donde las sesiones multi-salto vuelven a recuperar los mismos pasajes en peticiones consecutivas. La propuesta es relevante porque permite decidir la colocación de bloques (GPU, CPU, disco o descarte) en función de la probabilidad de reutilización en las próximas 1, 4, 16, 64 y 256 peticiones, en lugar de depender de políticas LRU genéricas.

El estado del proyecto es de investigación: se ha validado mediante replay de trazas de caché, pero no está integrado en ningún motor de servicio. El repositorio pesa 0,0 GB y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base tipo transformer (FastShortQ-8K-noise) con cabeza adicional de graph neural network relacional (una capa, 10 086 parametros) |
| Parametros totales | No disponible (solo se indica que la cabeza añadida tiene 10 086 parametros; el tamano del modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K (inferido del nombre FastShortQ-8K; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (model.pt en el modelo base; librería pytorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador del modelo base FastShortQ-8K-noise, que está congelado y sin cambios (checkpoint sha256 `8071dc1e…c032`). El modelo base es un modelo de importancia de bloques KV condicionado por la pregunta: asigna a cada bloque de 16 tokens un tier (drop/disk/cpu/gpu) y una prioridad de 0 a 100 para la petición en curso. Sobre él se añade una cabeza de reutilización compuesta por una capa GNN relacional con compuerta por pregunta, entrenada específicamente para predecir reutilización entre peticiones.

Por cada bloque, la cabeza construye un vector de 256 dimensiones (el vector de bloque del modelo base), el vector de la pregunta, siete características (logaritmo del número de usos, tiempo desde el último uso, logaritmo de la longitud del prefijo, tasa de acceso decaída, indicador de uso en la petición actual, tiempo inactivo y similitud coseno bloque-pregunta) y aristas de árbol de prefijos (padre-hijo). El tiempo se mide en número de peticiones. El modelo mantiene internamente una tabla `BlockHistory` indexada por los hashes de prefijo de bloque que calcula el motor de servicio (vLLM/LMCache), con recuentos de uso, recencia, vector de bloque (~1 KB), padre y profundidad. No se detallan datos de entrenamiento como número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal es que en una sola pasada del modelo base se obtienen simultáneamente las predicciones originales y las de reutilización, con un coste adicional de unos 2 ms de CPU por petición (bloques actuales más 256 bloques retenidos re-puntuados). Si los vectores de bloque del modelo base ya se han calculado en otro punto del pipeline, `step_from_vectors()` omite la pasada del codificador y devuelve solo las salidas de reutilización.

## Capacidades

- Predicción de tier de colocación por bloque de 16 tokens para la petición actual (drop, disk, cpu, gpu), heredada sin cambios del modelo base.
- Predicción de prioridad de importancia (0-100) por bloque para la petición actual, heredada del modelo base.
- Pronóstico de reutilización entre peticiones: log-probabilidades sobre tier futuro (gpu si se reutiliza en ≤4 peticiones, cpu en ≤64, disk en ≤256, drop si es posterior o nunca).
- Prioridad de conservación de 0 a 100 calculada como 100 × media de P(reutilización en 1, 4, 16, 64 y 256 peticiones).
- Probabilidad acumulada de reutilización en horizontes de 1, 4, 16, 64 y 256 peticiones por bloque.
- Identificación de bloques cacheables (`reuse_valid`) frente a los que no lo son (incompletos o posteriores a la pregunta), que se reportan como drop con prioridad 0.
- Re-puntuación de bloques ya retenidos en caché mediante el parámetro `rescore` (por ejemplo, una porción rotativa de lo almacenado).
- Gestión de historial por bloque con `model.history.forget(hashes)` para expirar entradas.
- No es un modelo generativo: no produce texto, código ni razonamiento lingüístico.

## Casos de uso

- Servicio de Graph RAG con sesiones multi-salto: en cada petición, antes del prefill, el modelo clasifica los bloques del contexto recuperado según la probabilidad de que vuelvan a aparecer en las próximas peticiones; el motor coloca primero en GPU los bloques con mayor P(gpu), luego en CPU y disco, y expulsa primero los de menor P(conservación). Es adecuado porque las consultas multi-salto re-recuperan pasajes solapados de forma sistemática.
- Dimensionado de caché en clústeres con memoria limitada: permite decidir qué bloques merecen ocupar VRAM frente a RAM o disco usando las probabilidades acumuladas a 1, 4, 16, 64 y 256 peticiones, en lugar de aplicar LRU ciega.
- Política de expulsión coherente con árbol de prefijos: el modelo incluye aristas padre-hijo, de modo que un bloque solo debe descartarse si no tiene descendientes en caché (el prefix cache solo acierta hasta el primer bloque ausente).
- Re-puntuación periódica de bloques retenidos: usando `rescore` con una porción rotativa de la caché, el modelo recalcula la prioridad de bloques antiguos y ajusta su tier sin necesidad de reprocesar la petición completa.
- Integración en pipelines vLLM + LMCache: los hashes de prefijo que el motor ya calcula en la búsqueda de caché alimentan directamente `block_hashes`, por lo que la integración no requiere un hasher adicional.
- Investigación sobre políticas de caché KV: el modelo expone `reuse_cumulative_probability` y `reuse_priority` por bloque, lo que permite evaluar políticas de colocación y expulsión en experimentos de replay de trazas sin tocar el motor de servicio.
- Reutilización de salidas existentes: `p.as_base_prediction()` devuelve un `BlockPrediction` estándar con los tiers y prioridades de reutilización en los bloques cacheables, de modo que consumidores ya escritos para el modelo base pueden adoptar el pronóstico sin cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no indica el tamaño del modelo base ni los pesos concretos; el repositorio de la extensión pesa 0,0 GB y los pesos del modelo base se descargan de `Yingbing/FastShortQ-8K-noise`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Coste computacional declarado: la cabeza GNN añade aproximadamente 2 ms de CPU por petición (bloques actuales más 256 bloques retenidos re-puntuados); la parte pesada es la pasada del codificador del modelo base.
- Opciones de despliegue: el modelo está etiquetado para vLLM y LMCache, pero no está integrado en ningún motor de servicio; se ejecuta mediante la librería PyTorch con `python example.py` y requiere que el código y `model.pt` del modelo base sean importables (o configurar `BASE_MODEL_DIR`).
- Latencia y throughput: no disponibles más allá de los ~2 ms de CPU de la cabeza GNN.

## Comparativa con modelos similares

No disponible. La model card no menciona alternativas comparables; el único modelo relacionado explícitamente es su base, FastShortQ-8K-noise, del que hereda sin cambios el codificador y las salidas de importancia y tier para la petición actual.

## Limitaciones y advertencias

- Estado experimental: es una release de investigación validada en replay de trazas de caché, no integrada en ningún motor de servicio; no debe asumirse estabilidad de API ni de formato de salida.
- Licencia no declarada: el repositorio no indica licencia, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- Idiomas no declarados: no se especifica qué idiomas cubre el modelo base; la tarea es de gestión de caché, no de generación lingüística.
- Riesgo de mala colocación por argmax: la propia model card advierte de que actuar directamente sobre la etiqueta argmax de cada bloque funciona mal, porque la clase más probable suele ser "drop" incluso cuando hay un 30-40 % de probabilidad de reutilización; debe usarse la probabilidad bajo restricción de capacidad.
- Dependencia de los hashes de prefijo del motor: la tabla de historial está indexada por los hashes de prefijo de bloque que calcula vLLM/LMCache; un cambio en el hasher invalida el historial.
- Dependencia del modelo base: requiere el código y `model.pt` de FastShortQ-8K-noise (checkpoint sha256 `8071dc1e…c032`); el modelo base está congelado y cualquier actualización de este obliga a reentrenar la cabeza.
- Vectores sintéticos sin señal: el ejemplo incluido advierte de que los vectores sintéticos no contienen señal de reutilización y producen siempre "drop", por lo que no sirven para validar la calidad del pronóstico.
- Sin datos de sesgo, alucinación ni evaluación de calidad publicados; el modelo no genera texto, pero tampoco se han publicado métricas de acierto del pronóstico de reutilización en la información disponible.
- El repositorio no incluye pesos (0,0 GB): el despliegue depende de descargar el modelo base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse
- Modelo base: https://huggingface.co/Yingbing/FastShortQ-8K-noise
