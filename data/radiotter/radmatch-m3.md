# RadiOtter/RadMatch-M3

## Resumen

RadMatch-M3 (publicado en el repositorio como Radmatch-M3-V1) es un modelo de embeddings de texto especializado en radiología en inglés, desarrollado por el usuario RadiOtter. Se trata de un ajuste fino completo del encoder BAAI/bge-m3, y su tarea concreta es ordenar por relevancia impresiones diagnósticas candidatas para una sección de hallazgos (findings) de un informe radiológico. No genera texto: produce representaciones vectoriales densas de 1.024 dimensiones para búsqueda semántica y recuperación.

El modelo parte de la arquitectura XLM-RoBERTa del BGE-M3 original, con unos 568 millones de parámetros (567.754.752 según los pesos en safetensors) y un repositorio de 2,3 GB. El ajuste fino activó las tres representaciones de BGE-M3 (densa, dispersa y ColBERT), aunque la evaluación publicada solo cubre la recuperación densa.

Su relevancia actual es acotada pero específica: en la comparación interna preliminar del autor, supera de forma notable a embeddings generalistas como Qwen3-Embedding-0.6B, EmbeddingGemma 2, BGE-M3 original y all-MiniLM-L6-v2 en la tarea de emparejar hallazgos con impresiones dentro del dominio radiológico. Es un checkpoint intermedio (paso 5.954, época 2 de 3 previstas) y no ha sido validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder XLM-RoBERTa (BGE-M3) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens en consultas y 256 en pasajes según la configuración de ajuste fino; entradas más largas pueden truncarse |
| Tipos de cuantizacion | no disponible (el autor menciona uso de GGUF en los modelos comparados, no en este) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible para el checkpoint ajustado; el modelo base BGE-M3 es MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del encoder BGE-M3, basado en XLM-RoBERTa. Produce embeddings densos de 1.024 dimensiones y la configuración de ajuste fino habilitó las representaciones densa, dispersa y ColBERT de BGE-M3, con ajuste fino unificado y autodestilación (self-distillation) activados. El checkpoint publicado corresponde al paso 5.954, al final de la segunda época de un entrenamiento planificado para tres épocas, por lo que no es la versión final del run.

El ajuste se orientó a una tarea de recuperación concreta: dada una sección de hallazgos, ordenar impresiones candidatas emparejadas. La cobertura de evaluación interna abarca radiología abdominal, mamaria, torácica, musculoesquelética, neurológica, medicina nuclear, obstetricia y ginecología, columna y vascular. No se detallan en la información disponible el volumen de datos de entrenamiento, su composición exacta ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de embeddings).

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación densa (dense retrieval).
- Representaciones dispersas (sparse) y ColBERT habilitadas en el ajuste fino, aunque sin evaluación publicada.
- Ordenación por relevancia de impresiones radiológicas candidatas para una sección de hallazgos dada.
- Soporte de filtrado por metadatos en el pipeline de recuperación (subespecialidad, modalidad, procedimiento), según la evaluación del autor.
- Capacidades multilingües: limitadas al inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características (feature-extraction), no generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Recuperación de impresiones en sistemas de dictado radiológico: dado un borrador de hallazgos, el modelo ordena impresiones candidatas de una base de informes previos para que el radiólogo seleccione o edite, reduciendo tiempo de redacción.
- Búsqueda semántica sobre corpus de informes: indexar previamente los embeddings de impresiones y consultar con nuevas secciones de hallazgos para localizar casos similares.
- Sistemas de control de calidad de informes: comparar la impresión redactada con impresiones recuperadas para detectar inconsistencias entre hallazgos e impresión.
- Construcción de bases de conocimiento radiológicas: agrupar y deduplicar impresiones por similitud semántica usando los embeddings densos.
- Asistencia a la codificación y clasificación: usar las representaciones como entrada para modelos posteriores de clasificación de subespecialidad o gravedad.
- Investigación en recuperación de información biomédica: banco de pruebas para estudiar recuperación densa frente a dispersa y ColBERT en dominio clínico.
- Filtrado con metadatos en pipelines de recuperación: combinar el filtro por subespecialidad, modalidad y procedimiento (hasta 91,7% de Hit@1 en la evaluación interna) para acotar el conjunto de candidatos antes de la búsqueda vectorial.

## Benchmarks y rendimiento

Comparación interna preliminar del autor (no validación clínica independiente) sobre 3.004 consultas de hallazgos contra un corpus de 3.004 impresiones emparejadas. Hit@1 = porcentaje de consultas cuyo emparejamiento exacto queda en primera posición.

| Modelo | Sin filtro | Filtro subespecialidad | Subespecialidad + modalidad + procedimiento |
|---|---:|---:|---:|
| Radmatch-M3-V1 | 77,3% | 78,5% | 91,7% |
| Qwen3-Embedding-0.6B | 38,1% | 40,3% | 70,1% |
| EmbeddingGemma 2 | 33,4% | 35,0% | 64,2% |
| BGE-M3 original | 30,5% | 32,6% | 63,8% |
| all-MiniLM-L6-v2 | 29,1% | 31,0% | 61,6% |

Con filtro de subespecialidad (conjunto medio de unos 409 candidatos):

| Modelo | Hit@5 | Hit@10 | MRR@10 |
|---|---:|---:|---:|
| Radmatch-M3-V1 | 90,7% | 94,9% | 0,838 |
| Qwen3-Embedding-0.6B | 58,1% | 66,4% | 0,480 |
| EmbeddingGemma 2 | 51,7% | 59,6% | 0,422 |
| BGE-M3 original | 46,5% | 54,1% | 0,388 |
| all-MiniLM-L6-v2 | 46,9% | 55,2% | 0,380 |

Caveat del propio autor: Radmatch-M3-V1 se evaluó con FlagEmbedding y los demás modelos con archivos GGUF vía LM Studio, por lo que los entornos de ejecución, la precisión y el tratamiento de entradas pueden afectar la comparación. Los filtros asumen que los metadatos de los registros de prueba están disponibles y son correctos en el momento de la recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1-1,2 GB solo para pesos (568 M de parámetros); en fp32, unos 2,3 GB. El repositorio completo ocupa 2,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con lotes pequeños; A100, H100 o RTX 4090 sobran para esta carga y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, entre otras, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: FlagEmbedding (BGEM3FlagModel, el método usado por el autor), Transformers con sentence-transformers, y exportación a GGUF para llama.cpp u Ollama si se convierte el checkpoint (no se distribuye GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada. En GPU moderna se espera un throughput alto por el tamaño reducido del encoder, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hit@1 (sin filtro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadMatch-M3 | 568 M | 512/256 tokens (config. de ajuste) | 77,3% | no disponible (base MIT) | Hugging Face, 52 descargas |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible en esta ficha | 38,1% | no disponible en esta ficha | Hugging Face |
| EmbeddingGemma 2 | no disponible | no disponible | 33,4% | no disponible en esta ficha | Hugging Face |
| BGE-M3 original | ~568 M | hasta 8.192 tokens (modelo base) | 30,5% | MIT | Hugging Face |

La comparación de rendimiento procede exclusivamente de la evaluación interna del autor y no es una validación independiente; los entornos de ejecución difieren entre modelos.

## Limitaciones y advertencias

- No validado clínicamente: el propio autor indica que no es una herramienta diagnóstica y que requiere revisión por un profesional cualificado antes de usarse en un flujo clínico.
- Checkpoint intermedio: corresponde al paso 5.954, época 2 de 3 planificadas; puede no representar el rendimiento final del entrenamiento.
- Solo inglés: no soporta otros idiomas.
- Dominio restringido: entrenado y evaluado para hallazgos e impresiones radiológicas; su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de recuperación incorrecta o incompleta: las impresiones recuperadas pueden ser erróneas o parciales.
- Generalización no demostrada: el rendimiento entre instituciones, modalidades, subespecialidades, estilos de informe y poblaciones de pacientes requiere validación adicional.
- Dependencia de metadatos: los mejores resultados (91,7% Hit@1) asumen metadatos correctos de subespecialidad, modalidad y procedimiento en tiempo de recuperación.
- Licencia del checkpoint no especificada: aunque el modelo base es MIT, el repositorio no declara licencia para el ajuste fino, lo que genera incertidumbre para uso comercial.
- Evaluación solo densa: las representaciones dispersa y ColBERT están habilitadas pero no evaluadas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de recuperar impresiones semánticamente próximas pero clínicamente inadecuadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RadiOtter/RadMatch-M3
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Librería FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
