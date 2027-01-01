# token03/bobert

## Resumen

BoBERT es un conjunto de encoders de secuencias de objetos de osu! y artefactos de recuperación (embeddings, catálogos de búsqueda e índices de dificultad) desarrollado por el usuario token03. El modelo se orienta a aprendizaje de representaciones y búsqueda por similitud para los cuatro modos del juego (std, taiko, catch y mania), no a la generación de texto.

Cada modo dispone de su propio tokenizador, encoder de 6 capas con dimensión de 256, estadísticas de centrado por capa y un adaptador lineal entrenado sobre la colección de mapas. Los pesos se distribuyen en un único fichero `model.safetensors`, junto con ficheros auxiliares (`embeddings.parquet`, `difficulties.safetensors`, `search.bin`) que habilitan recuperación de mapas similares y estimación de estrellas y PP.

Su relevancia es concreta para la comunidad de herramientas de osu!: permite construir sistemas de recomendación de mapas, búsqueda por vecinos cercanos y predicción de dificultad de forma autocontenida, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 capas por modo (no se detalla configuracion; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision completa; no se publican versiones GGUF) |
| Idiomas soportados | no disponible (modelo especifico de dominio: secuencias de osu!) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

Datos adicionales por modo recogidos en la model card:

| Modo | Mapas | Dimensiones | Capas |
|---|---:|---:|---:|
| std | 723.572 | 256 | 6 |
| taiko | 93.999 | 256 | 6 |
| catch | 24.258 | 256 | 6 |
| mania | 300.166 | 256 | 6 |

Tamaño del repositorio: 7,6 GB.

## Arquitectura y entrenamiento

BoBERT es un encoder de secuencias de objetos ("hit-object sequences") con 6 capas transformadoras y dimensión oculta de 256 por cada uno de los cuatro modos de osu!. Cada modo tiene su propio tokenizador, estadísticas de centrado por capa y un adaptador lineal entrenado sobre la colección de beatmaps, lo que permite representar una secuencia de mapa en un vector de dimensión común para búsqueda por similitud.

Los artefactos auxiliares complementan el encoder: `embeddings.parquet` contiene las embeddings de los beatmaps y las densidades CSLS (un método de recuperación de vecinos cercanos que mitiga sesgos de hubness), `difficulties.safetensors` contiene las estrellas y el PP de SS para cada combinación de mods en el mismo orden de filas, y `search.bin` contiene el catálogo de búsqueda del cliente. El catálogo de metadatos está en `data/`.

No se proporciona información sobre número de tokens de entrenamiento, composición exacta del dataset, ni sobre uso de RLHF/DPO. Se indica un "export workspace" concreto (`b0463c37215787a590c28a166781db6297342c55`) y que existen instrucciones de carga desde un checkout del código fuente (`BobertEncoder.from_pretrained`), pero el código no se distribuye por defecto en el repositorio de Hugging Face.

## Capacidades

- Aprendizaje de representaciones de beatmaps de osu!: genera embeddings vectoriales por secuencia de objetos, separadas por modo (std, taiko, catch, mania).
- Búsqueda por similitud: recuperación de mapas similares mediante índices y densidades CSLS incluidas en `embeddings.parquet`.
- Predicción de dificultad: estrellas y PP de SS por combinación de mods en `difficulties.safetensors`.
- Tokenización de secuencias de objetos: tokenizador propio por modo, integrado en `model.safetensors`.
- Recuperación desde cliente: catálogo de búsqueda precomputado en `search.bin`.
- No ha demostrado capacidades de generación de texto, razonamiento conversacional, código, matemáticas, visión, tool calling ni agentes; es un modelo de dominio cerrado.

## Casos de uso

- Recomendación de mapas en comunidad: usar las embeddings de `embeddings.parquet` y CSLS para devolver los k mapas más cercanos a uno dado, con lo que un jugador o un mapa nuevo recibe recomendaciones basadas en similitud estructural en lugar de metadatos.
- Búsqueda por similitud en un cliente de osu!: integrar `search.bin` y el encoder en una aplicación de escritorio o web para búsqueda de mapas "parecidos a este" sin llamar a servicios externos.
- Estimación de dificultad y PP en tiempo real: consultar `difficulties.safetensors` por fila y mod para mostrar estrellas y PP de SS en una interfaz de búsqueda sin ejecutar el cliente del juego.
- Filtrado y descubrimiento de mapas infravalorados: ordenar colecciones por distancia a mapas bien valorados de un modo concreto (rey, más recientes, etc.) usando el índice vectorial.
- Análisis de distribución de la colección por modo: agrupar las embeddings (clustering) para identificar nichos de patrones rítmicos en std, taiko, catch o mania.
- Herramientas para mappers: buscar mapas estructuralmente cercanos al borrador en construcción para comparar estrellas y ajustar patrones.
- Pipeline de estudios de dificultad: cruzar `difficulties.safetensors` con las embeddings para analizar la relación entre similitud de secuencia y estrellas/PP por mod.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 7,6 GB y los pesos son safetensors en precisión completa; la model card no detalla tamaño de parámetros ni VRAM, y el recuento de parámetros está sin verificar, por lo que no se puede inferir VRAM a partir de él.
- GPU recomendadas: no disponibles.
- GPU de consumo: no se puede confirmar; la carga de referencia de la model card se realiza en CPU (`torch.device("cpu")`), lo que sugiere que la inferencia en CPU es viable para el encoder.
- Opciones de despliegue: carga directa con PyTorch (`BobertEncoder.from_pretrained`) desde el código fuente del repositorio GitHub del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada; se trata de un encoder de dominio vertical (osu!) sin alternativas documentadas.

| Modelo | Tarea | Parametrica | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoBERT (token03) | Embeddings de beatmaps + recuperación de similitud | no disponible | no disponible | MIT | Hugging Face (token03/bobert) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio restringido: solo codifica secuencias de objetos de osu!; no sirve para generación de texto ni tareas generales.
- No se ha verificado el recuento de parámetros ni se han publicado evaluaciones de rendimiento; las métricas de calidad de las embeddings no están disponibles.
- Tamaño de contexto no documentado; se desconoce si las secuencias muy largas se truncan o se dividen.
- Ausencia de licencia de datos y de documentación sobre el origen y composición de la colección de beatmaps; el autor no confirma permisos de los datos subyacentes.
- Riesgo de sesgo hacia la colección de mapas usada para entrenar (p. ej. mapas más populares o recientes), que puede trasladarse a las recomendaciones.
- Riesgo de errores en la estimación de estrellas y PP, pues los valores en `difficulties.safetensors` pueden no coincidir con las versiones actuales del cliente del juego.
- El código de inferencia no se incluye en el repositorio de Hugging Face: requiere clonar el repositorio de GitHub.
- El campo "pipeline" de Hugging Face está sin asignar, lo que puede dificultar el descubrimiento y la integración en herramientas estándar.
- Repositorio con 0 descargas y recién actualizado: no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/token03/bobert
- Repositorio de código, entrenamiento y evaluación: https://github.com/token03/bobert
