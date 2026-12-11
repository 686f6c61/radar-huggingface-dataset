# YellowPhoenix/yellow-phoenix-engine

## Resumen

Yellow Phoenix Engine (también referido en la model card como YellowPhoenixOne) es una familia de motores de búsqueda vectorial aproximada (ANN, approximate nearest neighbor) basada en grafos, desarrollada por el autor independiente YellowPhoenix. No se trata de un modelo de lenguaje, sino de un motor de inferencia/recuperación especializado en búsqueda de vecinos más cercanos sobre vectores de alta dimensionalidad, implementado en Rust y diseñado para ejecutarse en un solo núcleo.

El motor combina un recorrido sobre un grafo de tipo Vamana con cuantización a 2 bits y una fase de reordenación (re-rank) exacta en f32, lo que permite reducir el consumo de memoria del índice manteniendo la precisión del resultado final. Se distribuye como código fuente que se compila con `cargo build --release`, generando varios binarios: `glove_engine` (servido y benchmark general), `pq_vamana` (constructor del grafo Vamana) y `coloc/coloc_build` (constructor de una variante con colocación por aristas, referida como "the +47% layout").

Es relevante para desarrolladores que necesitan desplegar búsqueda vectorial de baja latencia en entornos con recursos limitados, donde un único núcleo y un índice cuantizado agresivamente a 2 bits pueden ser suficientes. La información pública disponible es escasa: no hay datos de benchmarks, idiomas, ni pipeline declarados, y el número de descargas es de 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ANN de tipo Vamana con recorrido cuantizado a 2 bits y re-rank exacto en f32 |
| Parametros totales | no disponible (no es un modelo neuronal con parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits para el recorrido del grafo; re-rank en f32 (exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | código fuente en Rust (compilación con `cargo build --release`); índices generados a partir de ficheros de datos en tiempo de ejecución |

## Arquitectura y entrenamiento

El motor implementa una búsqueda por grafo de proximidad de clase Vamana: el índice se organiza como un grafo navegable donde cada consulta recorre aristas hacia vecinos progresivamente más cercanos. La innovación declarada es el uso de cuantización a 2 bits durante el recorrido del grafo, lo que reduce drásticamente el ancho de banda de memoria por nodo visitado, seguida de una reordenación exacta en f32 sobre los candidatos recuperados para preservar la precisión final. El binario `coloc/coloc_build` construye una variante con colocación por aristas que la model card describe como "the +47% layout", presumiblemente una mejora de localidad de memoria del orden del 47 % (el dato concreto no se detalla).

No se especifica en la información disponible el conjunto de datos de entrenamiento ni el proceso de construcción del índice más allá de la mención a los binarios `pq_vamana` (constructor del grafo con "champion recipe" configurable mediante variables de entorno, documentada en `CHAMPION_RECIPE.md`) y `glove_engine`. No hay información sobre RLHF, DPO ni ajuste alguno, al no tratarse de un modelo generativo. La compilación se realiza mediante la receta de contenedor VIBE (`vibe/image.def` en el repositorio crown), y existe una frase de génesis opcional (`YP_GENESIS_PHRASE`) que marca las compilaciones propias, sin ser necesaria para las compilaciones comunitarias.

## Capacidades

- Búsqueda de vecinos más cercanos aproximada (ANN) sobre vectores de alta dimensionalidad mediante recorrido de grafo Vamana.
- Cuantización a 2 bits del índice para reducir el uso de memoria durante el recorrido.
- Reordenación exacta en f32 de los candidatos recuperados para mejorar la precisión del top-k.
- Ejecución en un solo núcleo (single-core), orientada a entornos con recursos restringidos.
- Construcción de índices mediante `pq_vamana`, con receta configurable por variables de entorno.
- Variante de colocación por aristas (`coloc_build`) para mejorar la localidad de memoria.
- Servido y benchmark mediante `glove_engine`, con datos cargados en tiempo de ejecución desde ficheros.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Búsqueda semántica en producción con presupuesto de memoria ajustado: el índice cuantizado a 2 bits permite mantener colecciones grandes en memoria reduciendo el espacio por vector, con re-rank en f32 para conservar la calidad del top-k.
- Recuperación aumentada (RAG) en entornos de un solo núcleo o contenedores pequeños: `glove_engine` puede servir consultas de recuperación de fragmentos donde no hay GPU ni varios núcleos disponibles.
- Despliegue en dispositivos de borde o entornos embebidos: la naturaleza single-core y la compilación en Rust sin dependencias de runtime pesado facilitan su integración en sistemas con recursos limitados.
- Deduplicación y agrupamiento de vectores a gran escala: la búsqueda ANN permite identificar vecinos cercanos para eliminar duplicados o agrupar embeddings antes de un procesamiento posterior.
- Sistemas de recomendación basados en similitud de embeddings: el motor puede recuperar los ítems más similares a un vector de usuario o ítem con latencia baja, usando el re-rank exacto para el ranking final.
- Benchmarking y evaluación de índices ANN: los binarios `pq_vamana` y `glove_engine` permiten construir y comparar configuraciones de grafo (receta "champion" vía variables de entorno) para seleccionar la mejor relación precisión/memoria.
- Filtrado previo en pipelines de búsqueda multimodal: como motor de recuperación de candidatos sobre embeddings de imagen o texto, dejando el re-rank fino a un modelo posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (motor de CPU, sin requisitos de GPU declarados).
- GPU recomendadas: no disponible; el diseño es single-core y no menciona aceleración por GPU.
- Cabe en consumer GPU: no aplica.
- CPU: el motor está diseñado explícitamente para ejecutarse en un solo núcleo, por lo que cualquier CPU moderna es suficiente; el cuello de botella será la memoria RAM disponible para el índice.
- Memoria RAM: no disponible; depende del tamaño del conjunto de datos y de la configuración del índice, que se carga en tiempo de ejecución desde ficheros.
- Opciones de despliegue: compilación desde fuente con `cargo build --release`; binarios `glove_engine`, `pq_vamana` y `coloc/coloc_build`; receta de contenedor VIBE (`vibe/image.def`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Motor | Tipo | Cuantizacion | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yellow Phoenix Engine | Grafo Vamana + re-rank f32 | 2 bits | Single-core, Rust | Apache-2.0 | Código fuente en HF |
| FAISS (Meta) | Índices IVF, HNSW, PQ | PQ, SQ, binaria | CPU/GPU, C++ | MIT | Librería ampliamente adoptada |
| hnswlib | Grafo HNSW | f32 (sin cuantización nativa) | CPU, C++ | Apache-2.0 | Librería ampliamente adoptada |
| Qdrant | HNSW + cuantización | Scalar, binary, product | Servicio Rust | Apache-2.0 | Servidor y cliente |

La comparación es orientativa: no se dispone de datos de rendimiento del motor Yellow Phoenix que permitan contrastar precisión, latencia o throughput frente a estas alternativas.

## Limitaciones y advertencias

- Información pública muy escasa: sin benchmarks, sin documentación de parámetros del índice y sin especificación de los formatos de datos de entrada.
- Proyecto con muy baja adopción (8 descargas, 0 likes), lo que implica ausencia de validación comunitaria y mayor riesgo de errores no documentados.
- La cuantización a 2 bits puede degradar la precisión del recorrido; el re-rank en f32 mitiga el problema solo sobre los candidatos recuperados, no sobre el grafo completo.
- El rendimiento single-core limita el throughput en cargas concurrentes; no está pensado para servir muchas consultas en paralelo sin desplegar varias instancias.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento; no debe evaluarse con métricas tipo MMLU o HumanEval.
- La licencia Apache-2.0 permite uso comercial, pero la marca "Yellow Phoenix" es una marca registrada de Marc John Sawyer, lo que puede restringir el uso del nombre en productos derivados.
- La frase de génesis opcional (`YP_GENESIS_PHRASE`) permite marcar compilaciones propias; conviene revisar su implicación antes de redistribuir binarios.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas, al no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/YellowPhoenix/yellow-phoenix-engine
- Repositorio crown y receta VIBE (`vibe/image.def`): no disponible como URL pública en la información proporcionada
- Documento `CHAMPION_RECIPE.md`: no disponible como URL pública en la información proporcionada
- Paper o blog del proyecto: no disponible
