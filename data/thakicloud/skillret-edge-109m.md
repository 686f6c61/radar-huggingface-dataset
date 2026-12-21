# ThakiCloud/SKILLRET-Edge-109M

## Resumen

SKILLRET-Edge-109M es un modelo de embeddings bi-encoder de 109,5 millones de parametros desarrollado por ThakiCloud, afinado a partir de `Snowflake/snowflake-arctic-embed-m`. Su proposito concreto es la recuperacion de habilidades ("skill retrieval") para agentes: dado un catalogo de skills al estilo SKILL.md y una peticion en lenguaje natural, seleccionar la skill adecuada. Esta disenado para ejecutarse en CPU junto al propio agente, con un peso en disco de 219 MB en fp16 y 68,4 MB en cuantizacion int3.

El modelo se obtuvo por destilacion de conocimiento desde el teacher `ThakiCloud/SKILLRET-Embedding-0.6B` (1191,6 MB), y en el split de test publico `ThakiCloud/SKILLRET` (4.392 consultas / 6.006 skills) alcanza un NDCG@10 de 79,18 ± 0,42, frente a los 78,48 del teacher medidos bajo el mismo contrato de evaluacion. La cuantizacion a int8 e int4 es practicamente gratuita en calidad; int3 cuesta 1,14 puntos porcentuales.

Su relevancia actual reside en que permite integrar recuperacion semantica de herramientas en agentes que corren en entornos sin GPU, con licencia Apache-2.0 y artefactos ligeros, aunque su ambito declarado se limita a catalogos de skills: en recuperacion general de herramientas (como ToolRet) no supera a BM25 ni a embedders de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (base: `Snowflake/snowflake-arctic-embed-m`) |
| Parametros totales | 109.482.240 (109,5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens en evaluacion (truncation=True, max_length=256); el tokenizer declara 512 |
| Tipos de cuantizacion | fp16, int8/g16, int4/g16, int3/g16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Tamano en disco por variante:

| Variante | Tamano en disco | NDCG@10 |
|---|---|---|
| fp16 | 219,0 MB | 79,18 ± 0,42 |
| int8 / g16 | 136,9 MB | 79,18 ± 0,42 |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 |

## Arquitectura y entrenamiento

Se trata de un bi-encoder basado en BERT, derivado por fine-tuning de `Snowflake/snowflake-arctic-embed-m`, que codifica de forma independiente consultas y documentos (skills) en un espacio vectorial comun para similitud por producto escalar tras normalizacion. El entrenamiento consistio en destilacion de conocimiento desde `ThakiCloud/SKILLRET-Embedding-0.6B` con `kd_weight=0.7`, objetivo multi-positive InfoNCE con 1 a 3 positivos por consulta, 12 epocas y schedule coseno. La epoca se selecciono sobre un holdout disjunto por skill, sin usar el split de test para la seleccion.

Un detalle tecnico critico es el contrato de prefijo de consulta: el repositorio incluye `query_prefix.json` con `resolved: ""`, es decir, las consultas se codifican sin prefijo de instruccion. Mantener la coherencia entre entrenamiento y evaluacion es determinante: el autor midio una oscilacion de +8,84 puntos porcentuales en un mismo checkpoint por desajuste de prefijo, y ese desajuste genero ademas un falso resultado en el que la cuantizacion parecia superar a fp16.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica (feature-extraction) en ingles.
- Recuperacion de skills en catalogos al estilo SKILL.md: emparejar una peticion en lenguaje natural con la skill adecuada.
- Similitud coseno entre consultas y descripciones de skills tras normalizacion de embeddings.
- Ejecucion en dispositivo ("on-device") y en CPU, sin requerir GPU.
- Compatible con `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso; es exclusivamente un modelo de representacion.

## Casos de uso

- Seleccion de skills en agentes locales: el agente codifica la peticion del usuario y las descripciones de su catalogo de skills, y elige la de mayor similitud. Al ocupar 68-219 MB, convive con el agente en la misma maquina sin GPU.
- Enrutamiento de herramientas en entornos de borde: en dispositivos con recursos limitados, el modelo decide que skill invocar antes de delegar la ejecucion a un LLM remoto, reduciendo latencia y coste.
- Servidores MCP y CLIs de descubrimiento: integrable en el servidor MCP de Thaki Skill Discovery para exponer busqueda de skills a clientes de agentes.
- Recuperacion en pipelines de RAG especializados: indexar un catalogo interno de procedimientos o skills documentadas y recuperar las relevantes para cada consulta.
- Filtrado previo en sistemas multi-agente: reducir un catalogo grande de skills a un subconjunto candidato antes de un paso de razonamiento mas costoso.
- Despliegue con cuantizacion agresiva: en entornos con restricciones de memoria, la variante int3 (68,4 MB) mantiene 78,04 NDCG@10, adecuada para dispositivos embebidos.
- Evaluacion y benchmarking de recuperacion: como referencia ligera para comparar estrategias de recuperacion de skills en CPU.

## Benchmarks y rendimiento

Evaluacion sobre el split de test publico `ThakiCloud/SKILLRET` (revision `a050ad2`, 4.392 consultas / 6.006 skills), metrica NDCG@10:

| Modelo / variante | Tamano en disco | NDCG@10 | vs teacher |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (teacher) | 1191,6 MB | 78,48 | — |
| SKILLRET-Edge-109M fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| SKILLRET-Edge-109M int8/g16 | 136,9 MB | 79,18 ± 0,42 | 100,9% |
| SKILLRET-Edge-109M int4/g16 | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| SKILLRET-Edge-109M int3/g16 | 68,4 MB | 78,04 ± 0,44 | 99,4% |

Notas del autor sobre estos numeros: el error estandar de ±0,42 es el del propio modelo sobre consultas, no el de la diferencia frente al teacher; no se ejecuto un test pareado, por lo que la ventaja de 0,70 puntos sobre el teacher no esta establecida como significativa. La columna "vs teacher" es una ratio simple, no una afirmacion de significancia. Los resultados se midieron cada uno con el formato de consulta de su entrenamiento (el teacher con su prompt de instruccion, este modelo sin prefijo).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el artefacto ocupa entre 68,4 MB (int3) y 219,0 MB (fp16) en disco, mas el overhead de runtime.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Puede ejecutarse en cualquier GPU consumer (por ejemplo, RTX 4090) sin problema de memoria.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints compatibles, ONNX Runtime, y el servidor MCP de Thaki Skill Discovery.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible; el autor menciona que el modelo esta disenado para correr en CPU junto al agente, pero no aporta mediciones numericas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (SkillRet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M | 109,5M | 256 (evaluacion) | 79,18 (fp16) | Apache-2.0 | Hugging Face, ONNX |
| SKILLRET-Embedding-0.6B (teacher) | no disponible | no disponible | 78,48 | no disponible | Hugging Face |
| Snowflake/snowflake-arctic-embed-m (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| BM25 / embedders mayores en ToolRet | no aplica | no aplica | no disponible (el autor indica que este modelo no los supera en recuperacion general de herramientas) | no aplica | no aplica |

## Limitaciones y advertencias

- Ambito restringido: el modelo esta especializado en catalogos de skills al estilo SKILL.md. En recuperacion general de herramientas (por ejemplo, ToolRet) no supera a BM25 ni a embedders de mayor tamano, segun el propio autor.
- Solo ingles: el modelo no declara soporte para otros idiomas.
- Contrato de prefijo de consulta: las consultas deben codificarse sin prefijo de instruccion (`query_prefix.json`, `resolved: ""`). Un desajuste entre entrenamiento y evaluacion produjo una oscilacion de +8,84 puntos porcentuales y un falso resultado sobre cuantizacion.
- Truncado: hay que usar `truncation=True` y `max_length=256` al tokenizar; el `tokenizer_config.json` declara 512, y confiar en ese valor por defecto altera los embeddings en entradas largas.
- Discrepancia de splits: la model card de los modelos de referencia de SkillRet reporta un split de 4.997 consultas / 6.660 skills que no existe en el dataset publicado; los ficheros publicos son identicos a 4.392 / 6.006. No deben convertirse cifras entre ambos.
- Significancia estadistica: el error estandar en este split es de aproximadamente ±0,45; las diferencias por debajo de ese margen no deben interpretarse como mejoras reales. No se ejecuto test pareado frente al teacher.
- Cuantizacion: int8 e int4 no degradan la calidad observada; int3 cuesta 1,14 puntos porcentuales y es el punto donde la cuantizacion empieza a ser un compromiso real.
- Riesgo de alucinacion: al ser un modelo de embeddings, no genera texto; el riesgo se traslada a la seleccion incorrecta de skills cuando el catalogo contiene descripciones ambiguas o solapadas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los modelos base y del dataset empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Blog de ingenieria (ingles): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingenieria (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Repositorio Thaki Skill Discovery: https://github.com/ThakiCloud/thaki-skill-discovery
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ThakiCloud/skill-discovery-demo
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m
- Teacher: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Papers referenciados en los tags: arXiv 2605.05726 y arXiv 2609.16391 (no se dispone de enlace directo en la informacion proporcionada)
