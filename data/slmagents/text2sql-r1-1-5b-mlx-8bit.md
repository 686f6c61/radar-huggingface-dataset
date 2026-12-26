# slmagents/Text2SQL-R1-1.5B-MLX-8bit

## Resumen

SLMAgents Text2SQL-R1-1.5B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por el equipo slmagents y orientado especificamente a la generacion de consultas SQL a partir de lenguaje natural (text-to-SQL o nl2sql). Esta construido sobre Qwen2.5-Coder-1.5B y ajustado para tareas de razonamiento sobre esquemas de bases de datos, con capacidad de autocorreccion y soporte para motores como SQLite, PostgreSQL, MySQL y DuckDB.

El modelo resuelve un problema concreto: traducir preguntas en lengua natural a SQL ejecutable sobre esquemas desconocidos y de produccion, con especial enfasis en la validez sintactica de la consulta resultante. Su relevancia actual radica en que ofrece resultados competitivos frente a modelos de mayor tamano y frente a APIs en la nube, pero puede ejecutarse en local sobre hardware Apple Silicon mediante `mlx-lm` y LM Studio, lo que permite despliegues privados de bajo coste.

El modelo base esta entrenado a partir de los datasets `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`, y esta distribuido bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 3,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (familia Qwen2.5-Coder), transformer causal de solo decodificador |
| Parametros totales | 1,5 mil millones (segun nombre del modelo y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye tambien versiones GGUF Q8_0 y ONNX INT4 |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca mlx, orientado a Apple Silicon) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 de tipo transformer con atencion causal, partiendo del checkpoint Qwen2.5-Coder-1.5B-Instruct (tag `qwen2.5-coder`). Esta especializado mediante tecnicas de ajuste con datos de text-to-SQL y etiquetas de razonamiento al estilo R1 (razonamiento step-by-step con autocorreccion). Entre las tecnicas citadas por el autor figuran "weight-space programming", "self-correction" y "exec-vote" (votacion sobre ejecuciones SQL), orientadas a maximizar tanto la exactitud de ejecucion como la validez sintactica de las consultas generadas.

Los datos de entrenamiento proceden de `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. La evaluacion se realiza en modo zero-shot sobre Spider 1.0 Dev y sobre un benchmark propio de comercio electronico con 15 tablas. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL a partir de esquemas y preguntas en lenguaje natural.
- Razonamiento multi-paso con etiquetas think (modo de razonamiento interno, visible en la model card como salida a filtrar).
- Autocorreccion de consultas SQL generadas.
- Soporte para esquemas de SQLite, PostgreSQL, MySQL y DuckDB.
- Capacidad de "exec-vote": generacion de varias candidatas y seleccion por ejecucion para mejorar la exactitud.
- Generacion de texto y codigo en ingles.
- Integracion con `mlx-lm` y LM Studio (Apple Silicon).
- Pipeline de text-generation orientado a conversaciones (chat template).

## Casos de uso

- Analitica self-service en Mac: un analista consulta una base de datos SQLite o DuckDB en local usando preguntas en ingles; el modelo traduce a SQL ejecutable sobre el esquema dado, con 100% de validez sintactica segun los benchmarks del autor.
- Asistentes de BI embebidos en aplicaciones internas: integracion del modelo via `mlx-lm` para generar consultas sobre esquemas de produccion de hasta 15 tablas, con autocorreccion para reducir errores de ejecucion.
- Generacion de SQL en pipelines de migracion: el modelo puede convertir preguntas de negocio en consultas verificables antes de aplicarlas sobre PostgreSQL o MySQL.
- Prototipado de agentes de bases de datos en local: el modo de razonamiento con etiquetas think y la autocorreccion permiten construir flujos agente-paso-a-paso que validan SQL antes de ejecutarlo.
- Educacion y formacion en SQL: al devolver consultas razonadas, el modelo sirve para explicar paso a paso como construir una consulta sobre un esquema.
- Desarrollos en Apple Silicon sin conexion: su despliegue en `mlx-lm` permite ejecutar text-to-SQL en portatiles Mac sin enviar datos a APIs externas, util en entornos con requisitos de privacidad.
- Analisis de datos ad hoc sobre comercio electronico: el modelo esta especificamente evaluado en un esquema de 15 tablas con claves foraneas no coincidentes y trampas de `NULL`, lo que lo hace adecuado para consultas complejas con agregaciones multi-tabla.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce valid SQL | Spider Dev 100 EX | Spider valid SQL | Spider norm. exact match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (self-correct + exec-vote) | 1,5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 self-correct) | 1,5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-pass greedy) | 1,5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (CPU INT4 1-pass) | 1,5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0% | 100,0% | 87,0% | 100,0% | 20,0% | 1452 ms |
| OpenAI gpt-4o-mini | API en la nube | 70,0% | 100,0% | 84,0% | 100,0% | 17,0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0% | 90,0% | 58,0% | 78,0% | 0,0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4 bits) | 3,8B (2,2 GB) | 70,0% | 95,0% | 51,0% | 71,0% | 4,0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4 bits) | 3,2B (1,8 GB) | 45,0% | 80,0% | 61,0% | 85,0% | 14,0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4 bits) | 3,1B (1,7 GB) | 70,0% | 95,0% | 69,0% | 89,0% | 17,0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0% | 85,0% | 86,0% | 96,0% | 44,0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B (868 MB) | 55,0% | 80,0% | 60,0% | 80,0% | 19,0% | 912 ms |

En la model card tambien se declara, para la variante MLX-8bit en modo 1-pass greedy, un 80,0% de exactitud en Spider con 520 ms por consulta.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB, pero la model card indica un peso aproximado de 1,65 GB para la variante MLX 8-bit.
- Requiere hardware Apple Silicon (M1, M2, M3, M4 y superiores) para ejecucion nativa via MLX.
- Cabe holgadamente en memoria unificada de Mac con 8 GB o mas; con 16 GB se recomienda para ejecucion paralela con otras aplicaciones.
- No esta pensado para GPUs CUDA: para ese entorno existen las variantes GGUF (Q8_0) y ONNX INT4 de la misma familia.
- Opciones de despliegue: `mlx-lm` (biblioteca oficial), LM Studio en modo MLX. No se menciona soporte de vLLM, TGI o llama.cpp en esta variante.
- Latencia declarada por el autor: aproximadamente 520-602 ms por consulta en modo 1-pass greedy (MLX-8bit) y 6624 ms en modo self-correct + exec-vote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit | 1,5B | no disponible | 80-85% segun modo | Apache 2.0 | Hugging Face, ejecucion local en Apple Silicon |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B | no disponible | 58% | no disponible en la informacion | Hugging Face |
| Prem-1B-SQL (Q4_K_M) | 1,3B | no disponible | 86% | no disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 60% | Apache 2.0 | Hugging Face |
| OpenAI gpt-4o-mini | no aplica (API) | no disponible | 84% | comercial (terminos de la API) | API en la nube |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles: no se declara soporte multilingue.
- Todos los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); conviene reproducirlos antes de tomar decisiones de produccion.
- Las cifras de rendimiento dependen del modo de inferencia: 1-pass greedy obtiene 80% en Spider Dev frente al 85% del modo self-correct + exec-vote, con una latencia casi diez veces mayor.
- Riesgo de alucinacion en esquemas no vistos, especialmente en bases de datos con nombres de columnas o relaciones poco convencionales.
- La salida puede incluir etiquetas think que deben filtrarse con una expresion regular antes de enviar la consulta a un motor SQL (la model card muestra un ejemplo con `re.sub`).
- Restriccion de licencia: Apache 2.0 permite uso comercial con atribucion, pero conviene revisar las obligaciones derivadas del modelo base Qwen2.5-Coder.
- La longitud de contexto no esta declarada en la informacion disponible, lo que limita la planificacion de esquemas muy extensos.
- Es una variante especifica para MLX/Apple Silicon; no es directamente portable a CUDA sin usar otra variante de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion de la familia Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del proyecto: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
