# Yingbing/FastShortQ-8K-Reuse-v2

## Resumen

FastShortQ-8K-Reuse-v2 es una extensión experimental del modelo base Yingbing/FastShortQ-8K-noise, desarrollada por el usuario Yingbing. Se trata de una cabeza adicional de red neuronal de grafos (GNN) que se acopla al modelo base congelado para predecir, en una sola pasada por petición, qué bloques de KV-cache deben conservarse en cada nivel de la jerarquía de memoria (GPU, CPU, disco o descarte) para las peticiones futuras.

El modelo aborda un problema concreto de infraestructura de inferencia: la gestión eficiente de la caché KV en escenarios de Graph-RAG y atención con prefijos largos, donde la reutilización entre peticiones determina la latencia y el coste de memoria. A diferencia de la variante con historial (Yingbing/FastShortQ-8K-Reuse), esta versión "no-history" no mantiene contadores de uso ni marcas temporales, lo que simplifica la evaluación al hacer que la salida no dependa del orden de llegada de las peticiones.

La relevancia actual reside en su integración prevista con motores de servicio como vLLM y LMCache: la cabeza añade solo 10.086 parámetros y un coste de aproximadamente 2,4 ms de CPU por petición, y supera a LRU en tasa de aciertos en las 18 ejecuciones de replay evaluadas. Es un lanzamiento de investigación, validado en trazas de caché, pero aún no integrado en un motor de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer congelado (FastShortQ-8K-noise) más cabeza GNN relacional de una capa con compuerta por pregunta (10.086 parámetros) |
| Parametros totales | No disponible (solo se indica la cabeza añadida: 10.086 parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el nombre del modelo y la gestión por bloques de 16 tokens sugieren soporte de 8K, pero no se confirma en la documentación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (librería pytorch); tamaño del repositorio 0,0 GB |

## Arquitectura y entrenamiento

El modelo se compone del modelo base Yingbing/FastShortQ-8K-noise, congelado y sin modificaciones, y de una cabeza de reutilización que consiste en una única capa de GNN relacional con compuerta por pregunta sobre las aristas del árbol de prefijos. El flujo es el siguiente: los tokens del prompt pasan por el codificador del modelo base y generan vectores de 256 dimensiones por bloque de 16 tokens; esos vectores alimentan tanto las cabezas originales del modelo base (cuya salida permanece intacta) como la nueva cabeza GNN de reutilización, que además consulta un almacén de bloques (`model.store`) con el vector, el hash padre y la profundidad de cada bloque cacheado.

La cabeza predice para cada bloque cuatro log-probabilidades de nivel (drop, disk, cpu, gpu) referidas a peticiones futuras, con umbrales definidos: gpu si se reutiliza en 4 peticiones, cpu en 64, disk en 256 y drop en caso contrario; también emite una prioridad de conservación de 0 a 100 calculada como 100 × la media de P(reutilización en 1, 4, 16, 64 y 256 peticiones). Por bloque se utilizan el vector del modelo base, el vector de la pregunta, la longitud del prefijo, la pertenencia del bloque a la petición actual, la similitud bloque-pregunta y las aristas del árbol de prefijos; no se usan recuentos de uso, tiempo desde el último uso, tasa de acceso decaída ni tiempo inactivo (fijados a 0).

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del conjunto, uso de RLHF o DPO). La evaluación se realizó mediante replay de caché dirigido por trazas en 18 ejecuciones.

## Capacidades

- Predicción de reutilización de bloques KV entre peticiones: por cada bloque de 16 tokens devuelve el nivel recomendado (GPU, CPU, disco o descarte) para peticiones futuras y una prioridad de conservación de 0 a 100.
- Emisión de probabilidades acumuladas de reutilización en ventanas de 1, 4, 16, 64 y 256 peticiones (`reuse_cumulative_probability`).
- Preservación íntegra de las salidas del modelo base: `tier_logits`, `priority`, `rank_scores`, `representations`, `valid`, `token_ids`, `contextual_representations` y `token_mask` se devuelven sin cambios.
- Compatibilidad con consumidores existentes del modelo base mediante `p.as_base_prediction()`, que expone las salidas de reutilización en los bloques cacheables y las del modelo base en el resto.
- Re-evaluación de bloques cacheados mediante el parámetro `rescore`, usando el almacén de bloques (`model.store`) y su método `forget` para eliminar bloques expulsados.
- Funcionamiento sin historial: la salida no depende del orden ni del momento de llegada de peticiones anteriores.
- Integración prevista con vLLM y LMCache a través de los hashes de prefijo que calculan estos motores.
- Capacidades de generación de texto, código, matemáticas, visión o tool calling: no disponibles (no es un modelo generativo independiente, sino una cabeza auxiliar de gestión de caché).

## Casos de uso

- Gestión de caché KV en despliegues Graph-RAG: el modelo se invoca una vez por petición, después de la recuperación y antes del prefill, y sus salidas permiten asignar cada bloque de 16 tokens al nivel de memoria más adecuado según la probabilidad de reutilización en las próximas peticiones.
- Planificación de capacidad en servidores vLLM/LMCache: las probabilidades por bloque (`reuse_tier_logits`, `reuse_cumulative_probability`) permiten llenar la GPU con los bloques de mayor P(gpu), después la CPU y finalmente el disco, y expulsar primero los de menor P(conservación), en lugar de aplicar una política LRU genérica.
- Ajuste de políticas de evicción en cachés de prefijos: el modelo aconseja descartar solo bloques sin descendientes en caché, ya que las cachés de prefijos solo aciertan hasta el primer bloque ausente; esto evita pérdidas de acierto en prefijos compartidos.
- Evaluación reproducible de políticas de caché: al ser la variante sin historial, la salida no depende del orden de llegada, lo que elimina la necesidad de ablaciones sobre el orden de las peticiones en experimentos comparativos.
- Investigación sobre reutilización entre peticiones en atención con contexto largo: la cabeza GNN sobre el árbol de prefijos sirve como banco de pruebas para estudiar la predicción de reutilización de bloques de 16 tokens con umbrales de 4 a 256 peticiones.
- Prototipado de un planificador de memoria para pipelines RAG con preguntas repetidas sobre un mismo corpus: el almacén de bloques (`model.store`) guarda el vector de cada bloque visto, su hash padre y su profundidad, lo que permite re-puntuar una porción rotativa de la caché en cada petición con `rescore`.

## Benchmarks y rendimiento

| Evaluación | Resultado | Comparativa |
|---|---|---|
| Replay de caché (18 ejecuciones) | Supera a LRU en tasa de aciertos en las 18 ejecuciones | +0,9 a +3,2 puntos sobre LRU |
| Tasa de aciertos frente a la variante con historial | Pérdida de 0,6 a 3,3 puntos | Yingbing/FastShortQ-8K-Reuse |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que no se trata de un modelo generativo evaluado con esas métricas. Además, el coste medido de la cabeza es de aproximadamente 2,4 ms de CPU por petición (bloques actuales más 256 bloques retenidos re-puntuados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La cabeza añade 10.086 parámetros, pero el modelo base se ejecuta congelado y no se proporcionan requisitos de memoria del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pesos en PyTorch; integración prevista con vLLM y LMCache. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: la cabeza añade aproximadamente 2,4 ms de CPU por petición; no se dispone de cifras de latencia o throughput del modelo completo.
- Almacén de bloques: cada bloque cacheado guarda un vector de aproximadamente 1 KB del modelo base, el hash padre y la profundidad; es metadato de caché, no historial de uso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros añadidos | Historial de uso | Rendimiento frente a LRU | Licencia |
|---|---|---|---|---|---|
| Yingbing/FastShortQ-8K-Reuse-v2 | Cabeza GNN de reutilización (sin historial) | 10.086 | No | +0,9 a +3,2 puntos en tasa de aciertos (18 ejecuciones) | No disponible |
| Yingbing/FastShortQ-8K-Reuse | Cabeza GNN de reutilización (con historial) | No disponible | Sí (recuentos de uso, último uso, tasa de acceso) | Mejor tasa de aciertos que la variante v2 en 0,6 a 3,3 puntos | No disponible |
| Yingbing/FastShortQ-8K-noise | Modelo base completo | N/A | No | N/A | No disponible |

No se conocen otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento de investigación: validado en un replay de caché dirigido por trazas, pero aún no integrado en ningún motor de servicio.
- La versión sin historial pierde entre 0,6 y 3,3 puntos de tasa de aciertos respecto a la variante con historial (Yingbing/FastShortQ-8K-Reuse).
- Actuar directamente sobre la etiqueta argmax de cada bloque funciona mal: en la mayoría de los bloques la clase más probable es "drop" incluso cuando tienen un 30-40 % de probabilidad de reutilización. La política de caché debe colocarse por probabilidad bajo restricción de capacidad.
- El descarte debe limitarse a bloques sin descendientes en caché, porque las cachés de prefijos solo aciertan hasta el primer bloque ausente.
- Los bloques no cacheables (incompletos o posteriores a la pregunta) se notifican como drop con prioridad 0 mediante `reuse_valid`.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial.
- Idioma y sesgos: no disponibles; no es un modelo generativo que produzca texto sesgado, sino una cabeza de predicción de reutilización.
- Riesgo de alucinación: no aplica en el sentido habitual de generación, pero las probabilidades de reutilización son predicciones con incertidumbre y pueden degradar la tasa de aciertos si la distribución de tráfico real difiere de las trazas usadas en la evaluación.
- El modelo base debe descargarse por separado (variable de entorno `BASE_MODEL_DIR` para usar copia local); el repositorio tiene 0,0 GB de tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse-v2
- Modelo base: https://huggingface.co/Yingbing/FastShortQ-8K-noise
- Versión con historial: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse
- Repositorio de código en el espacio de nombres del autor: no disponible
- Paper, blog o demo: no disponibles
