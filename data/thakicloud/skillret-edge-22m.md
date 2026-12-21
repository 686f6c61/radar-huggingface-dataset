# ThakiCloud/SKILLRET-Edge-22M

## Resumen

SKILLRET-Edge-22M es un modelo bi-encoder de 22,7 millones de parametros desarrollado por ThakiCloud, especializado en la recuperacion de habilidades ("skill retrieval") para agentes de IA. Su funcion es, dada una peticion en lenguaje natural, seleccionar la habilidad o herramienta correcta dentro de un catalogo de skills al estilo de SKILL.md. Deriva por destilacion de conocimiento del modelo profesor `ThakiCloud/SKILLRET-Embedding-0.6B` y se basa en la arquitectura de `Snowflake/snowflake-arctic-embed-xs` (familia BERT), con 22.713.216 parametros totales.

Su relevancia actual radica en que demuestra que la recuperacion de skills puede ejecutarse en CPU junto al propio agente, con un coste de almacenamiento de entre 17 y 45 MB segun la cuantizacion y latencias de milisegundos. Sobre el split de test publico de `ThakiCloud/SKILLRET` (4.392 consultas y 6.006 skills) alcanza un NDCG@10 de 75,26 en fp16, un 95,9 % del rendimiento del profesor, y mantiene 75,14 en int4 con un coste de 0,12 puntos porcentuales no significativo estadisticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (base: Snowflake/snowflake-arctic-embed-xs) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en la evaluacion (tokenizer_config.json declara 512) |
| Tipos de cuantizacion | fp16, int8/g16, int4/g16, int3/g16; export ONNX disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso de la familia BERT, derivado de `Snowflake/snowflake-arctic-embed-xs`, que codifica consultas y descripciones de skills en un espacio vectorial comun para recuperacion por similitud coseno. Se entreno mediante destilacion de conocimiento desde `ThakiCloud/SKILLRET-Embedding-0.6B` (NDCG@10 78,48 bajo el contrato de evaluacion canonico), con un peso de destilacion `kd_weight=0.7`, perdida multi-positive InfoNCE sobre 1 a 3 positivos por consulta, 12 epocas y programacion coseno. La epoca se selecciono sobre un holdout disjunto por skill, sin usar el split de test para la seleccion.

Una innovacion practica destacable es el contrato explicito de prefijo de consulta: el repositorio incluye `query_prefix.json` que documenta que las consultas se codifican sin prefijo de instruccion (`resolved: ""`). El autor advierte que mantener la consistencia del prefijo entre entrenamiento y evaluacion produce una diferencia medida de 8,84 puntos porcentuales, mientras que la eleccion concreta de prefijo tras el fine-tuning apenas vario los resultados (79,18 sin prefijo frente a 78,50 con prefijo de instruccion en el estudiante de 109M, diferencia no sometida a test de significancia).

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (pipeline `feature-extraction`).
- Recuperacion de habilidades para agentes: seleccion de la skill adecuada dentro de un catalogo a partir de una peticion en lenguaje natural.
- Codificacion de consultas y documentos (skills) en un espacio vectorial compartido con similitud coseno.
- Ejecucion en dispositivo ("on-device") y en CPU, con latencias de milisegundos.
- Compatibilidad con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Exportacion a ONNX para inferencia con ONNX Runtime.
- Uso en ingles unicamente.
- No es un modelo generativo: no dispone de tool calling, razonamiento multi-paso ni modo thinking propios; su papel es el de componente de recuperacion dentro de un agente.

## Casos de uso

- Seleccion de skills en agentes LLM: antes de ejecutar una tarea, el agente codifica la peticion del usuario y recupera las skills mas relevantes del catalogo mediante similitud coseno; el modelo es adecuado porque su tamano de 22,7M permite mantenerlo cargado en memoria junto al agente sin competir por VRAM.
- Despliegue en portatiles y estaciones de trabajo sin GPU: con latencias p50 de 6,5 ms en Apple M4 Pro y 3,1 ms en AMD EPYC 9355 (4 hilos, fp32, consulta corta), puede integrarse en herramientas de linea de comandos o asistentes locales.
- Servidor MCP de descubrimiento de skills: integrado en "Thaki Skill Discovery" (CLI + servidor MCP, Apache-2.0), permite que agentes conectados por MCP descubran que skill invocar para cada solicitud.
- Enrutado de herramientas en entornos con catalogo grande: con 6.006 skills evaluadas y NDCG@10 de 75,26, sirve para prefiltrar candidatos antes de una etapa mas costosa de re-ranking.
- Aplicaciones web con inferencia en el navegador: la demo publica en Hugging Face Spaces ejecuta el modelo de 22M localmente en la pagina, lo que lo hace apto para escenarios donde no se pueden subir datos a un servidor.
- Sistemas con restricciones de almacenamiento: la variante int4/g16 ocupa 17,0 MB con un NDCG@10 de 75,14, adecuada para distribuir el modelo embebido en aplicaciones de escritorio o moviles.
- Recuperacion documental en ingles de dominio especifico: al ser un bi-encoder entrenado sobre descripciones de skills, puede reutilizarse para emparejar peticiones con descripciones cortas de funcionalidades o documentacion tecnica en ingles.

## Benchmarks y rendimiento

Resultados sobre el split de test publico de `ThakiCloud/SKILLRET` (4.392 consultas / 6.006 skills), metrica NDCG@10:

| Variante | Tamano en disco | NDCG@10 | Respecto al profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 | 45,4 MB | 75,26 ± 0,45 | 95,9 % |
| int8 / g16 | 28,4 MB | 75,27 ± 0,45 | 95,9 % |
| int4 / g16 | 17,0 MB | 75,14 ± 0,45 | 95,7 % |
| int3 / g16 | 14,2 MB | 73,82 ± 0,46 | 94,1 % |
| Base sin entrenar | 90,9 MB | 50,07 ± 0,58 | 63,8 % |

La diferencia entre fp16 e int4 (0,12 puntos porcentuales) corresponde a un t pareado de 1,15, es decir, no estadisticamente significativa, con una reduccion de tamano de 2,7x.

Latencia en CPU (PyTorch, aritmetica fp32, 4 hilos, cuantizacion solo de pesos):

| Maquina | Consulta individual p50 | Lote de 32 por elemento |
|---|---|---|
| Apple M4 Pro, 4 hilos | 6,5 ms | 5,11 ms |
| AMD EPYC 9355, 4 hilos | 3,1 ms | 1,25 ms |

El autor advierte que se trata de dos maquinas distintas, por lo que no constituye una comparacion aislada de ISA. Como referencia separada y no comparable, el profesor de 0.6B exportado a ONNX con pesos INT8 en Apple M4 Pro (ONNX Runtime, hilos por defecto, longitud 512, 60 ejecuciones tras 5 de calentamiento) obtiene p50 de 517,6 ms, p95 de 598,8 ms y p99 de 649,6 ms.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta disenado para CPU. En fp16 ocupa 45,4 MB en disco y el checkpoint en memoria es del orden de decenas de MB.
- GPU recomendadas: no aplica; cualquier GPU consumer puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer y en CPU de escritorio o portatil; el modelo corre incluso en el navegador (demo en Hugging Face Spaces).
- Opciones de despliegue: `sentence-transformers`, ONNX Runtime, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; el autor distribuye ademas "Thaki Skill Discovery" (CLI + servidor MCP).
- Latencia y throughput: p50 de 6,5 ms (consulta individual) y 5,11 ms por elemento en lote de 32 en Apple M4 Pro con 4 hilos; p50 de 3,1 ms y 1,25 ms por elemento en AMD EPYC 9355 con 4 hilos (fp32, pesos cuantizados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (SKILLRET test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-22M | 22,7M | 256 (evaluado) | 75,26 (fp16) | Apache-2.0 | Hugging Face, ONNX |
| SKILLRET-Embedding-0.6B (profesor) | ~0,6B | no disponible | 78,48 | no disponible en la informacion | Hugging Face |
| Snowflake/snowflake-arctic-embed-xs (base) | ~22M | no disponible | 50,07 (base sin entrenar) | no disponible en la informacion | Hugging Face |
| BM25 | no aplica | no aplica | el autor indica que en recuperacion general de herramientas (p. ej. ToolRet) el modelo no supera a BM25; cifras no disponibles | no aplica | estandar |

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero una recuperacion incorrecta puede llevar al agente a invocar una skill equivocada; el NDCG@10 de 75,26 implica que una parte de las consultas no recupera la skill correcta en el top 10.
- Limitaciones de idioma: solo ingles (`language: en`).
- Limitacion de contexto: el modelo se evaluo con `max_length=256` y `truncation=True`; el `tokenizer_config.json` declara 512, por lo que usar el valor por defecto puede alterar los embeddings de entradas largas.
- Contrato de prefijo de consulta: las consultas deben codificarse sin prefijo de instruccion segun `query_prefix.json`; un cambio de prefijo entre entrenamiento y evaluacion produjo una variacion medida de 8,84 puntos porcentuales.
- Ambito de aplicacion: el autor indica explicitamente que el modelo esta pensado para catalogos de skills al estilo SKILL.md y que en recuperacion general de herramientas (por ejemplo ToolRet) no es mejor que BM25 ni que embedders mas grandes.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones de la licencia (atribucion y conservacion del aviso).
- Caveats para produccion: el checkpoint distribuido en BF16 del profesor ocupa 1191,6 MB (el dato anterior de 605 MB era incorrecto segun la correccion de la model card); las cifras de latencia del estudiante y del profesor se midieron en condiciones distintas y no deben dividirse para estimar una aceleracion.
- Nota de correccion: la model card incluye correcciones de septiembre y noviembre de 2026 sobre evaluaciones previas; las cifras citadas de versiones anteriores de la ficha no son comparables con las actuales.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-22M
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/ThakiCloud/skill-discovery-demo
- Repositorio Thaki Skill Discovery: https://github.com/ThakiCloud/thaki-skill-discovery
- Blog de ingenieria (ingles): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingenieria (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Referencias arXiv citadas en los tags: arxiv:2605.05726 y arxiv:2609.16391 (URLs no proporcionadas en la informacion disponible)
