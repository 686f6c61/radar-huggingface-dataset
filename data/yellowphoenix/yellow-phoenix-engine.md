# YellowPhoenix/yellow-phoenix-engine

## Resumen

Yellow Phoenix Engine (también referenciado como YellowPhoenixOne) es una familia de motores de búsqueda vectorial basada en grafos ANN (Approximate Nearest Neighbors), no un modelo de lenguaje. Lo desarrolla el autor identificado como Marc John Sawyer bajo el identificador YellowPhoenix, y se distribuye como código fuente compilable con `cargo build --release`, no como pesos de un modelo neuronal. Su propuesta central es un recorrido de tipo Vamana con cuantización de 2 bits y reordenación final en f32 exacta, orientado a servir y evaluar índices de vecinos más cercanos sobre datos que se cargan en tiempo de ejecución.

El repositorio incluye tres binarios: `glove_engine` (motor general de servicio y benchmark), `pq_vamana` (constructor de grafos Vamana con una "receta campeona" configurable por variables de entorno) y `coloc/coloc_build` (constructor de un brazo de colocación por arista, descrito por el autor como el layout que aporta un +47%). La model card menciona además una frase génesis opcional que actúa como marca de agua en compilaciones propias, sin ser necesaria para compilaciones comunitarias.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el artefacto no contiene pesos, no declara pipeline de Hugging Face, no tiene descargas ni likes, y la información pública disponible es una model card muy breve. No hay datos verificables sobre arquitectura de red neuronal, parámetros, contexto ni benchmarks, por lo que la mayor parte de las especificaciones habituales de un modelo de lenguaje se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de búsqueda vectorial ANN basado en grafos, clase Vamana, con cuantización de 2 bits y reordenación exacta en f32 |
| Parametros totales | no disponible (no es un modelo neuronal con pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un motor ANN) |
| Tipos de cuantizacion | Cuantización de 2 bits en el recorrido del grafo; reordenación final en f32 exacta |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según la model card); la ficha de Hugging Face no declara licencia |
| Formato de pesos | no disponible; se distribuye como código fuente Rust compilable (`cargo build --release`) |

## Arquitectura y entrenamiento

La model card describe una familia de motores de un solo núcleo ("single-core") para búsqueda aproximada de vecinos más cercanos sobre grafos. El recorrido es de clase Vamana, un tipo de grafo ANN ampliamente usado en índices de recuperación vectorial, combinado con cuantización de 2 bits durante la navegación del grafo y una reordenación final en coma flotante de 32 bits exacta. Esta combinación busca reducir el coste de memoria y de cómputo del recorrido sin sacrificar precisión en la fase de reordenación.

El repositorio incluye un constructor de grafos Vamana (`pq_vamana`) con una "receta campeona" ajustable mediante variables de entorno, documentada en un fichero `CHAMPION_RECIPE.md` que no se ha podido consultar. También incluye un constructor de colocación por arista (`coloc/coloc_build`) que el autor asocia a un layout con una mejora del +47%, sin que se especifique la métrica base ni el conjunto de evaluación. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de ajuste tipo RLHF o DPO, porque el artefacto no es un modelo entrenado con esos procedimientos.

## Capacidades

- Servicio y benchmark de índices de vecinos más cercanos sobre datos cargados en tiempo de ejecución (`glove_engine`).
- Construcción de grafos ANN de clase Vamana con parámetros configurables por variables de entorno (`pq_vamana`).
- Construcción de un layout de colocación por arista descrito como el que aporta el +47% (`coloc_build`).
- Recorrido con cuantización de 2 bits y reordenación exacta en f32.
- Compilación desde fuente con Cargo; la frase génesis es opcional y las compilaciones comunitarias no requieren passphrase.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Búsqueda semántica sobre colecciones de embeddings: el motor puede servir consultas de vecinos más cercanos sobre vectores precalculados, con la ventaja de que la cuantización de 2 bits reduce el coste de memoria del recorrido y la reordenación en f32 recupera precisión.
- Benchmarking de índices ANN: `glove_engine` está pensado explícitamente para servir y evaluar, lo que permite comparar recetas de construcción de grafos y layouts de colocación en un mismo entorno.
- Construcción de índices Vamana reproducibles: `pq_vamana` con su receta campeona y variables de entorno permite generar grafos con parámetros documentados y repetibles.
- Investigación sobre layouts de memoria: `coloc_build` permite experimentar con la colocación por arista y medir su efecto en el rendimiento del recorrido.
- Despliegue en entornos con restricciones de memoria: la cuantización de 2 bits durante la navegación hace plausible ejecutar el motor en máquinas con poca RAM frente a índices en f32 completos, aunque no se han publicado cifras concretas.
- Integración en pipelines de recuperación aumentada (RAG): un motor ANN de bajo coste puede actuar como primera etapa de recuperación antes de un reordenador neuronal, siempre que se validen latencia y recall en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una mejora del +47% asociada al layout de colocación por arista, pero no especifica la métrica, el conjunto de datos ni la línea base, por lo que no puede presentarse como resultado verificable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el motor opera sobre datos cargados en tiempo de ejecución y no publica cifras de memoria.
- GPU recomendadas: no disponible; la model card no menciona requisitos de GPU ni aceleración por hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compilación desde fuente con `cargo build --release`; los binarios resultantes son `glove_engine`, `pq_vamana` y `coloc/coloc_build`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Motor | Tipo | Cuantización | Reordenación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yellow Phoenix Engine | ANN de grafos, clase Vamana | 2 bits | f32 exacta | Apache-2.0 (según model card) | Código fuente en Hugging Face, 0 descargas |
| FAISS | Librería ANN (IVF, HNSW, PQ) | Múltiples (PQ, SQ, binaria) | Configurable | MIT | Ampliamente adoptado, mantenido por Meta |
| hnswlib | ANN de grafos HNSW | No nativa | No aplica | Apache-2.0 | Muy extendido, cabecera C++ |
| DiskANN / Vamana | ANN de grafos en disco | PQ y otras | Configurable | MIT | Referencia académica y de Microsoft Research |

La comparación se limita a la categoría funcional, porque no hay datos públicos de recall, latencia ni memoria para Yellow Phoenix Engine que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos escenarios requiere otro artefacto.
- La model card es muy breve y no documenta recall, latencia, memoria ni conjuntos de evaluación, por lo que el rendimiento real es desconocido.
- La mejora del +47% no especifica métrica ni línea base y no debe citarse como resultado validado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado con dos segundos de diferencia, lo que sugiere una publicación sin validación comunitaria.
- La licencia Apache-2.0 solo aparece en la model card; la ficha de Hugging Face no la declara, lo que conviene verificar antes de un uso comercial.
- La marca Yellow Phoenix(TM) pertenece a Marc John Sawyer; el uso del nombre puede estar restringido aunque el código sea Apache-2.0.
- La frase génesis opcional actúa como marca de agua en compilaciones propias; conviene revisar su implicación antes de distribuir binarios.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque el artefacto no es un modelo generativo.
- No se documentan dependencias, versiones de Rust ni plataformas soportadas, lo que añade riesgo de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/YellowPhoenix/yellow-phoenix-engine
- Repositorio "crown" con la receta de contenedor VIBE (`vibe/image.def`) y `CHAMPION_RECIPE.md`: no disponible (mencionados en la model card sin URL)
- Paper o blog técnico: no disponible
- Demo: no disponible
