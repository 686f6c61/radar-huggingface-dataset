# Yingbing/FastShortQ-8K-Reuse

## Resumen

FastShortQ-8K-Reuse es un modelo experimental publicado por Yingbing que extiende el modelo base FastShortQ-8K-noise con una cabeza adicional de red neuronal de grafos (GNN) para predecir la reutilizacion de bloques de KV cache entre peticiones. El modelo base es un codificador condicionado por pregunta que asigna a cada bloque de 16 tokens una importancia y un nivel de cache (drop/disk/cpu/gpu) dentro de la peticion actual; la extension anade una prediccion de que bloques conviene mantener para peticiones futuras, en el mismo formato de cuatro niveles y con una prioridad de retencion de 0 a 100.

La motivacion es el trafico de Graph RAG, donde sesiones multi-salto vuelven a recuperar los mismos pasajes en peticiones sucesivas. Integrado con el prefix cache de vLLM y los niveles CPU/disco de LMCache, el modelo permite decidir que bloques de KV cache conservar en GPU, CPU, disco o descartar en funcion de la probabilidad de reutilizacion futura. La cabeza GNN anadida tiene 10.086 parametros y un coste aproximado de 2 ms de CPU por peticion; el modelo base permanece congelado y sin cambios.

Se trata de un lanzamiento de investigacion validado en una reproduccion de trazas de cache, no integrado todavia en ningun motor de serving. El repositorio de Hugging Face no contiene pesos visibles (tamano 0,0 GB) y la model card no especifica licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer (modelo base FastShortQ-8K-noise) mas cabeza GNN relacional de una capa condicionada por pregunta |
| Parametros totales | No disponible (la cabeza GNN anadida tiene 10.086 parametros; el total del modelo base no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K (segun el nombre del modelo y del base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt` del modelo base; el repo indica libreria pytorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador del base FastShortQ-8K-noise, que procesa tokens de prompt junto con senales de recuperacion (identificadores de nodos recuperados, recencia posicional, identificadores de pasaje, puntuaciones de retrieval y representaciones de nodo del grafo) y produce vectores por bloque de 256 dimensiones. Sobre esos vectores, la cabeza GNN anadida construye un grafo de prefijos (aristas padre-hijo entre bloques) y combina por bloque el vector del bloque, el vector de la pregunta, siete caracteristicas (log del numero de usos, tiempo desde el ultimo uso, log de la longitud del prefijo, tasa de acceso decaida, indicador de bloque en la peticion actual, tiempo inactivo y coseno bloque-pregunta) y las aristas del arbol de prefijos.

La cabeza se entrena especificamente para predecir reutilizacion entre peticiones, con horizontes de 1, 4, 16, 64 y 256 peticiones. El modelo mantiene una tabla `BlockHistory` indexada por los hashes de prefijo de bloques de 16 tokens que calcula el motor de serving (vLLM/LMCache), con contadores de uso, recencia, vector del bloque, padre y profundidad; las entradas se actualizan en cada llamada a `step()` y se pueden purgar con `history.forget(hashes)`. El tiempo se mide en numero de peticiones, no en segundos. El modelo base permanece congelado durante el entrenamiento de la cabeza (checkpoint sha256 `8071dc1e…c032`).

## Capacidades

- Prediccion de nivel de cache (drop/disk/cpu/gpu) por bloque de 16 tokens para la peticion actual (salida heredada del modelo base, sin cambios).
- Prediccion de nivel de cache para peticiones futuras: GPU si se reutiliza en 4 peticiones, CPU en 64, disco en 256, drop si es posterior o nunca.
- Prioridad de retencion de 0 a 100 por bloque, calculada como 100 x media de P(reutilizacion en 1, 4, 16, 64 y 256 peticiones).
- Probabilidad acumulada de reutilizacion en cinco horizontes (1, 4, 16, 64, 256 peticiones).
- Re-puntuacion de bloques ya retenidos en cache mediante el parametro `rescore`.
- Identificacion de bloques cacheables (completos y anteriores a la pregunta) frente a los no cacheables.
- Interfaz compatible con el modelo base: `as_base_prediction()` devuelve una `BlockPrediction` estandar con las salidas de reutilizacion en bloques cacheables.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes: el modelo es un componente de gestion de cache, no un generador.

## Casos de uso

- Gestion de KV cache en serving de Graph RAG: antes del prefill de cada peticion, `step()` devuelve por bloque la probabilidad de reutilizacion futura, lo que permite colocar en GPU los bloques con mayor P(gpu), luego CPU y disco, y expulsar primero los de menor P(retencion). Es adecuado porque el trafico multi-salto re-recupera los mismos pasajes entre peticiones.
- Integracion con vLLM y LMCache: el modelo consume los hashes de prefijo que el motor ya calcula en el lookup y devuelve decisiones de tier alineadas con los niveles GPU/CPU/disco de LMCache, sin requerir cambios en el pipeline de retrieval.
- Re-puntuacion periodica de bloques retenidos: usando `rescore` con una porcion rotatoria de los bloques en cache, se actualiza su prioridad de retencion conforme cambia el patron de acceso, evitando mantener bloques obsoletos.
- Planificacion de capacidad de cache: las probabilidades acumuladas a 1, 4, 16, 64 y 256 peticiones permiten dimensionar cuanta cache GPU/CPU/disco necesita una carga de trabajo concreta.
- Analisis offline de trazas: el modelo puede ejecutarse en una reproduccion de trazas para evaluar politicas de cache (por ejemplo, comparar colocacion por probabilidad frente a argmax por bloque) antes de desplegar.
- Reutilizacion de representaciones ya calculadas: con `step_from_vectors()` se omiten el codificador base y solo se obtienen las salidas de reutilizacion, util si los vectores de bloque ya estan disponibles en otro punto del pipeline.
- Eviction consciente de prefijos: al descartar solo bloques sin descendientes en cache, se preserva la integridad del prefix cache, que solo acierta hasta el primer bloque ausente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo fue validado en una reproduccion de trazas de cache, pero no aporta cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye pesos visibles y no se indica el tamano del modelo base).
- GPU recomendadas: no disponible; el modelo base ejecuta un codificador transformer y la cabeza GNN anade unos 2 ms de CPU por peticion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: pensado para integrarse junto a vLLM (prefix cache) y LMCache (niveles CPU/disco); la model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: la cabeza GNN anade aproximadamente 2 ms de CPU por peticion (bloques actuales mas 256 bloques retenidos re-puntuados); el coste dominante es la pasada del codificador del modelo base, sin cifra publicada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de reutilizacion de KV cache con GNN.

## Limitaciones y advertencias

- Estado experimental: es un lanzamiento de investigacion validado solo en una reproduccion de trazas, no integrado en ningun motor de serving.
- El repositorio de Hugging Face tiene tamano 0,0 GB y no expone pesos; el ejemplo requiere descargar el modelo base `Yingbing/FastShortQ-8K-noise` y que su codigo y `model.pt` sean importables.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Idiomas no especificados.
- El modelo no genera texto ni responde preguntas; es un componente auxiliar de gestion de cache y no debe usarse como modelo de lenguaje.
- Advertencia de la model card: actuar directamente sobre la etiqueta argmax de cada bloque funciona mal, porque la clase mas probable suele ser "drop" incluso con un 30-40 % de probabilidad de reutilizacion; debe colocarse por probabilidad bajo restricciones de capacidad.
- Los bloques solo son cacheables si estan completos y son anteriores a la pregunta; el resto se marca como drop con prioridad 0.
- El tiempo en la tabla de historial se cuenta en peticiones, no en tiempo real, por lo que patrones de acceso irregulares en el tiempo pueden degradar las predicciones.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero las predicciones de reutilizacion son probabilisticas y pueden equivocarse en cargas de trabajo distintas de las trazas de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse
- Modelo base: https://huggingface.co/Yingbing/FastShortQ-8K-noise
