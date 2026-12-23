# token03/bobert

## Resumen

BoBERT v18-mini es un conjunto de codificadores de secuencias de objetos de golpeo (hit objects) y indices de recuperacion para los cuatro modos del juego de ritmo osu!: std, taiko, catch y mania. Lo desarrolla el usuario token03 y se publica en Hugging Face con licencia MIT. Cada modo dispone de su propio tokenizador, codificador, estadisticas de centrado por capa y adaptador lineal entrenado sobre la coleccion, todo empaquetado en un unico `model.safetensors`.

El modelo resuelve un problema de representacion y busqueda por similitud: transformar beatmaps de osu! en embeddings comparables para recuperar mapas parecidos mediante un indice de vecinos. El repositorio incluye, ademas de los pesos, los embeddings de beatmaps en Parquet con densidades CSLS y un catalogo de busqueda del cliente (`search.bin`), lo que lo convierte en un artefacto de recuperacion completo mas que en un modelo generativo.

La arquitectura es un transformer encoder de 256 dimensiones y 6 capas por modo, entrenado sobre cientos de miles de mapas (746.511 en std, 96.471 en taiko, 24.935 en catch y 315.643 en mania). No es un modelo de lenguaje: no genera texto ni soporta conversacion, tool calling o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder por modo (6 capas, 256 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de embeddings de beatmaps, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`); embeddings en Parquet; catalogo en `search.bin` |
| Tamano del repo | 7,0 GB |
| Modos cubiertos | std, taiko, catch, mania |
| Mapas por modo | std: 746.511; taiko: 96.471; catch: 24.935; mania: 315.643 |

## Arquitectura y entrenamiento

Cada modo de osu! tiene su propio pipeline de representacion: tokenizador especifico, encoder transformer de 6 capas con dimension 256, estadisticas de centrado por capa (layer-centering statistics) y un adaptador lineal entrenado sobre la coleccion. Los cuatro encoders y adaptadores se almacenan conjuntamente en `model.safetensors`, y el codigo de inferencia se expone en el repositorio fuente mediante la clase `BobertEncoder` (`core.model.BobertEncoder.from_pretrained`).

El entrenamiento se apoya en los catalogos de beatmaps de cada modo, con volumenes que van de 24.935 mapas en catch a 746.511 en std. El repositorio publica tambien los embeddings resultantes (`<mode>/embeddings.parquet`) junto con densidades CSLS (Cross-domain Similarity Local Scaling), tecnica habitual para corregir el sesgo de los vecinos mas cercanos en espacios de alta dimension, y el catalogo de busqueda del cliente en `search.bin`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El workspace de exportacion queda fijado en el commit `5907b795a919027505044b25840794eb9cd791c2`.

## Capacidades

- Codificacion de beatmaps de osu! en vectores de 256 dimensiones para los modos std, taiko, catch y mania.
- Busqueda por similitud entre mapas mediante el indice de recuperacion incluido (`search.bin` y densidades CSLS).
- Tokenizacion especifica por modo, adaptada a la estructura de hit objects de cada variante del juego.
- Adaptadores lineales entrenados sobre la coleccion para ajustar el espacio de representacion.
- Inferencia en CPU mediante `torch.device("cpu")` segun el ejemplo de la model card.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Recomendacion de beatmaps: dado un mapa que le gusta a un jugador, codificarlo con el encoder de su modo y recuperar los vecinos mas cercanos del indice CSLS para sugerir mapas con dificultad y patrones similares.
- Busqueda dentro del cliente de osu!: el catalogo `search.bin` permite integrar una busqueda por similitud en el cliente sin recalcular embeddings en tiempo real.
- Deteccion de duplicados y mapas clonados: comparar embeddings de beatmaps candidatos para identificar copias o versiones casi identicas antes de publicarlas.
- Analisis de dificultad y agrupacion de mapas: usar los embeddings como caracteristicas para clustering y estudio de la distribucion de patrones por modo.
- Filtrado de mapas en torneos: recuperar rapidamente pools de mapas con caracteristicas homogeneas a partir de un mapa de referencia.
- Sistemas de descubrimiento en herramientas de terceros: exponer una API de similitud sobre los embeddings Parquet para explorar colecciones de beatmaps.
- Investigacion sobre representacion de secuencias de juego: reutilizar los encoders como linea base en estudios de representation learning aplicados a ritmo y patrones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 7,0 GB, pero la informacion disponible no permite inferir el tamano de los pesos ni la VRAM necesaria a partir del recuento de parametros.
- La model card muestra inferencia en CPU con `torch.device("cpu")`, lo que sugiere que el encoder por modo es ligero y no requiere GPU.
- No se especifican GPU recomendadas ni si el modelo cabe en tarjetas consumer.
- Opciones de despliegue: carga directa con PyTorch desde un checkout del repositorio fuente; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible. BoBERT v18-mini es un encoder de dominio especifico para osu! y no tiene equivalentes publicados identificados en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La cobertura de mapas es desigual entre modos: catch tiene 24.935 mapas frente a 746.511 en std, por lo que la calidad de recuperacion puede variar entre modos.
- Los embeddings y el indice estan ligados a la coleccion y al commit de exportacion indicados; cambios en el catalogo de mapas requeriran regenerar los artefactos.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad de recuperacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de beatmaps subyacentes.
- El modelo no incluye idiomas ni procesamiento de texto; cualquier uso fuera de osu! queda fuera de su ambito documentado.

## Enlaces

- Hugging Face: https://huggingface.co/token03/bobert
- Repositorio fuente, entrenamiento y evaluacion: https://github.com/token03/bobert
