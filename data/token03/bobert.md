# token03/bobert

## Resumen

BoBERT es un codificador de secuencias de objetos de tipo "hit" disenado especificamente para el videojuego de ritmo osu!. Lo desarrolla el usuario token03 y su proposito no es la generacion de texto, sino el aprendizaje de representaciones (representation learning) y la busqueda por similitud entre mapas (beatmaps) de los cuatro modos de juego: std, taiko, catch y mania.

El modelo es en realidad un conjunto de cuatro codificadores independientes, uno por modo, cada uno con su propio tokenizador, estadisticas de centrado por capa y un adaptador lineal entrenado sobre colecciones. Cada codificador tiene 256 dimensiones y 6 capas, lo que da un total de 16.148.864 parametros en el repositorio. El modelo convierte la secuencia de objetos de un mapa en un vector denso que puede compararse mediante busqueda por similitud.

Su relevancia es de nicho pero clara: permite construir sistemas de recomendacion de mapas, busqueda semantica dentro del catalogo de osu! y analisis de similitud estructural entre beatmaps. El repositorio incluye ademas los indices de recuperacion (embeddings en Parquet con densidades CSLS y un catalogo de busqueda binario), lo que lo convierte en un artefacto listo para desplegar un motor de busqueda, no solo en un modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (6 capas, 256 dimensiones) por modo de juego |
| Parametros totales | 16.148.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo transformer con 6 capas y 256 dimensiones de representacion, instanciado cuatro veces, una por cada modo de osu! (std, taiko, catch y mania). Cada instancia tiene su propio tokenizador de secuencias de objetos ("hit-object sequence"), lo que refleja que la estructura temporal y los tipos de objeto difieren sustancialmente entre modos. El modelo incorpora estadisticas de centrado por capa y un adaptador lineal entrenado sobre colecciones, lo que sugiere una etapa de ajuste especifica por modo sobre las representaciones base.

El entrenamiento se realizo sobre un corpus muy amplio de mapas: 746.511 para std, 96.471 para taiko, 24.935 para catch y 315.643 para mania. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, algo esperable dado que no es un modelo generativo. La innovacion tecnica destacable es la combinacion de embeddings con densidades CSLS (Cross-domain Similarity Local Scaling) para la busqueda por similitud, una tecnica habitual en recuperacion de vecinos mas cercanos que corrige el sesgo de concentracion de los espacios vectoriales.

## Capacidades

- Codificacion de secuencias de objetos de osu! en vectores densos de 256 dimensiones.
- Busqueda por similitud entre mapas mediante indices precalculados y CSLS.
- Representaciones especificas por modo (std, taiko, catch, mania), sin mezcla entre ellos.
- Recuperacion de vecinos mas cercanos sobre catalogos de gran tamano (hasta 746.511 mapas en std).
- Adaptacion lineal entrenada sobre colecciones para ajustar las representaciones a la tarea de recuperacion.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Recomendacion de mapas: dado un mapa que le gusta a un jugador, recuperar los vectores mas cercanos del indice para sugerir mapas estructuralmente similares, usando las densidades CSLS para evitar que la recomendacion se concentre en unos pocos mapas populares.
- Busqueda semantica en el catalogo: indexar el catalogo de osu! y permitir consultas por similitud a partir de un mapa de referencia, con el `search.bin` como catalogo cliente listo para consultas de baja latencia.
- Deteccion de mapas duplicados o remixes: comparar embeddings para identificar versiones, remixes o copias de un mismo mapa con independencia de metadatos como titulo o artista.
- Analisis de dificultad y progresion: usar las representaciones para agrupar mapas por perfil estructural y construir curvas de progresion para jugadores, cruzando similitud con dificultad.
- Filtrado de contenido en comunidades: clasificar y agrupar mapas por similitud para moderacion o curaduria de listas de mapas destacados.
- Investigacion en representacion de secuencias temporales: el modelo sirve como banco de pruebas para tecnicas de embedding y recuperacion aplicadas a secuencias discretas de eventos, con un dataset de cientos de miles de ejemplos por modo.
- Motor de busqueda interno para herramientas de terceros: integrar el encoder y los indices en aplicaciones de la comunidad que necesiten busqueda por similitud sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 16,1 millones de parametros en precision completa el modelo ocupa del orden de decenas de MB, aunque el repositorio completo pesa 6,6 GB por los indices y catalogos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para la inferencia del encoder; el ejemplo de la model card usa `torch.device("cpu")`, lo que indica que la codificacion funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con suficiente memoria para el indice; el cuello de botella es el almacenamiento y la memoria para los indices de busqueda, no el encoder.
- Opciones de despliegue: el codigo fuente esta en el repositorio de GitHub del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de representaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoBERT (token03) | 16,1 M | no disponible | Embeddings de mapas de osu! | MIT | Hugging Face |
| Sentence-transformers (genericos) | variable | variable | Embeddings de texto | Apache-2.0 / MIT | Hugging Face |
| CLAP / encoders audio-texto | variable | variable | Embeddings audio-texto | variable | Hugging Face |

No se conocen modelos publicos comparables especificamente entrenados para representaciones de mapas de osu!; la comparativa con encoders genericos solo es valida como referencia metodologica, no de rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en osu!; no es util para texto, codigo ni otras modalidades.
- No se documentan sesgos conocidos, pero el entrenamiento sobre colecciones de mapas puede heredar sesgos de popularidad y de composicion del catalogo.
- Riesgo de alucinacion no aplica en sentido generativo, pero la similitud puede producir falsos positivos si los indices no se actualizan con mapas nuevos.
- La longitud de contexto y los idiomas no estan documentados; la tokenizacion es especifica de secuencias de objetos del juego.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de mapas de osu! subyacentes.
- El repositorio pesa 6,6 GB por los indices y catalogos, lo que puede complicar el despliegue en entornos con almacenamiento limitado.
- No hay pipeline declarado en Hugging Face ni resultados de benchmarks publicados, por lo que la evaluacion de calidad queda en manos del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/token03/bobert
- Codigo fuente, entrenamiento y evaluacion: https://github.com/token03/bobert
