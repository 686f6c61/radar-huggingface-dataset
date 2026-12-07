# Priyanka221105/text2sql-qwen2.5-duckdb

## Resumen

text2sql-qwen2.5-duckdb es un ajuste fino por QLoRA del modelo Qwen/Qwen2.5-Coder-7B-Instruct, especializado en la traduccion de preguntas de analitica de negocio en lenguaje natural a consultas SQL analiticas ejecutables sobre DuckDB. Lo desarrolla Priyanka221105 y se publica como adaptador PEFT con licencia Apache 2.0. El modelo resuelve un problema muy acotado: generar sentencias SELECT de solo lectura con JOINs multi-tabla, CTEs, funciones de ventana y aritmetica de fechas propia de DuckDB, a partir de un esquema de base de datos proporcionado en el prompt.

El ajuste se realizo con QLoRA en precision 4-bit NF4 sobre una unica GPU T4 de 16 GB, empleando Unsloth y SFTTrainer de TRL. El conjunto de entrenamiento consta de solo 847 pares pregunta-SQL del dominio de comercio electronico, con una longitud maxima de secuencia de 2048 tokens. El adaptador tiene rango 16 y alpha 32, y se aplica sobre todas las proyecciones lineales del transformer base.

Es relevante ahora porque demuestra que un ajuste fino pequeno y barato sobre un modelo de codigo de 7B puede alcanzar una validez sintactica y de ejecucion del 100% en el dominio objetivo, con una exactitud de ejecucion del 80%, suficiente para prototipos de agentes de datos y pipelines de analitica interna. No obstante, su alcance es estrecho: dialecto DuckDB, dominio de e-commerce e idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre el modelo base Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 (pesos safetensors reportados; el adaptador LoRA es de rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; el modelo base Qwen2.5-Coder-7B-Instruct soporta hasta 32.768 tokens, pero no se valido en este ajuste |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantizacion (bitsandbytes); los pesos publicados son el adaptador PEFT en safetensors; se puede cuantizar a GGUF/AWQ/GPTQ a partir del modelo base fusionado, aunque no se distribuyen esas variantes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 con 7.615 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 (ratio 2.0), sin dropout, sobre todas las proyecciones lineales: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo en 4-bit NF4 con doble cuantizacion de bitsandbytes y computo en bfloat16, usando el optimizador adamw_8bit, learning rate de 2e-4 con decaimiento lineal y warmup, batch efectivo de 8 (2 por dispositivo con 4 pasos de acumulacion) y longitud maxima de 2048 tokens. La perdida es entropia cruzada enmascarada: solo se calcula sobre la respuesta SQL del asistente, no sobre el prompt del usuario.

El dataset contiene 847 pares en formato ChatML, centrados en esquemas en estrella de e-commerce (ventas, transacciones de clientes, inventario, devoluciones y analitica temporal). Cubre condiciones de frontera como rankings ordinales (por ejemplo, "segundo mas alto"), limites relativos de mes y ano (por ejemplo, "ultimo dia de julio") y calculos porcentuales. No se documenta el uso de RLHF ni DPO; es un ajuste supervisado puro (SFT). La innovacion principal es el sesgo explicito hacia SQL de solo lectura y hacia funciones temporales nativas de DuckDB (LAST_DAY, DATE_TRUNC, DATEDIFF), que no suelen aparecer en datasets genericos de text-to-SQL.

## Capacidades

- Generacion de SQL analitico para DuckDB: agregaciones simples y multi-columna (SUM, AVG, COUNT DISTINCT).
- JOINs relacionales sobre esquemas en estrella con clausulas ON explicitas (INNER JOIN, LEFT JOIN).
- Funciones de ventana con particionado y ranking (RANK() OVER (PARTITION BY ... ORDER BY ...)).
- Common Table Expressions (CTEs) multi-etapa para logica de negocio compleja.
- Aritmetica temporal especifica de DuckDB: LAST_DAY, DATE_TRUNC, DATEDIFF y comparaciones por ano/mes.
- Restriccion a sentencias SELECT de solo lectura; el prompt de sistema prohibe DDL y DML destructivos.
- Formato de salida controlado: la consulta se devuelve dentro de un bloque de codigo sql.
- No dispone de tool calling nativo, modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; no se ha validado en castellano.

## Casos de uso

- Agente de analitica de datos sobre DuckDB: el modelo recibe el esquema de las tablas y la pregunta del analista, y devuelve una consulta lista para ejecutar en un sandbox de solo lectura. Es adecuado porque su tasa de ejecucion valida es del 100% en el dominio evaluado.
- Generacion de consultas en pipelines de BI internos: se puede integrar en una herramienta que traduzca preguntas de negocio a SQL sobre un almacen DuckDB, reduciendo el tiempo de escritura manual de consultas repetitivas de ventas e inventario.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: gracias a su sesgo hacia SELECT de solo lectura, es apropiado para demos donde el riesgo de mutacion de datos debe ser minimo.
- Automatizacion de informes temporales: las funciones LAST_DAY, DATE_TRUNC y DATEDIFF permiten generar consultas de cierres mensuales, comparativas interanuales y ventanas moviles sin intervencion manual.
- Educacion y formacion en SQL analitico: el modelo sirve como generador de ejemplos de CTEs y funciones de ventana sobre esquemas de e-commerce para materiales docentes.
- Evaluacion de pipelines text-to-SQL: al estar entrenado sobre un dataset pequeno y conocido, es util como baseline controlado para comparar tecnicas de prompting, esquemas y ejecucion.
- Integracion en un agente MCP: el autor publica una demo en Streamlit de un agente text2sql sobre MCP, lo que facilita conectarlo a servidores de datos y orquestar la consulta con validacion posterior.

## Benchmarks y rendimiento

Evaluacion empirica publicada por el autor sobre 10 niveles de complejidad SQL (JOINs multi-tabla, funciones de ventana, CTEs, aritmetica temporal y agregaciones) contra consultas de referencia ejecutadas en DuckDB:

| Metrica | Resultado | Definicion |
|---|---|---|
| Validez sintactica AST | 100,0% | Consultas parseables como SQL DuckDB de solo lectura sin errores de sintaxis |
| Tasa de ejecucion valida | 100,0% | Consultas que se ejecutan en el sandbox DuckDB sin excepciones en tiempo de ejecucion |
| Exactitud de ejecucion contra ground truth (EX %) | 80,0% | Equivalencia exacta del conjunto de resultados tabular y numerico |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. Los datos anteriores proceden de la evaluacion propia del autor y no son directamente comparables con suites publicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero, pero requiere cargar el modelo base de 7B. En bfloat16, aproximadamente 15-16 GB de VRAM; en 4-bit NF4, aproximadamente 5-6 GB; en 8-bit, aproximadamente 8-9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bfloat16 con mayor throughput; RTX 4090 (24 GB) para bfloat16 en una sola GPU; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en 4-bit, y en tarjetas de 8 GB con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), vLLM tras fusionar el adaptador con el modelo base, llama.cpp/Ollama convirtiendo previamente a GGUF, y TGI con el modelo fusionado.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en una T4 de 16 GB, lo que indica que la inferencia en 4-bit es viable en hardware modesto, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text2sql-qwen2.5-duckdb | 7,6B (base) + LoRA r=16 | 2048 en entrenamiento | Text-to-SQL DuckDB, dominio e-commerce | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens | Codigo generalista, sin especializacion SQL | Apache 2.0 | Hugging Face |
| Defog SQLCoder-7B-2 | 7B | no disponible | Text-to-SQL generalista (PostgreSQL/ANSI) | no disponible | Hugging Face |
| Picard/otros ajustes text2sql sobre Llama | variable | variable | Text-to-SQL generico | variable | Hugging Face |

La comparacion con SQLCoder y otros ajustes text2sql no puede hacerse en terminos de rendimiento porque no hay benchmarks comunes publicados en la informacion disponible. Frente al modelo base, la ventaja es la consistencia en dialecto DuckDB y la restriccion a solo lectura; la desventaja es el contexto efectivo mucho menor (2048 frente a 32.768 tokens) y el dominio mucho mas estrecho.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado con solo 847 pares de e-commerce; el rendimiento fuera de ese dominio (finanzas, sanidad, logistica) no esta validado y probablemente degrade.
- Dialecto especifico: las funciones temporales generadas son de DuckDB; su uso en PostgreSQL, MySQL o BigQuery puede requerir reescritura.
- Idioma: solo se declara ingles; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Contexto limitado: la longitud maxima de entrenamiento es de 2048 tokens, insuficiente para esquemas de base de datos grandes o muchas tablas de ejemplo.
- Riesgo de alucinacion de columnas o tablas: aunque el prompt obliga a usar solo el esquema proporcionado, el modelo puede inventar identificadores no presentes; se recomienda validacion contra el catalogo real antes de ejecutar.
- Exactitud de ejecucion del 80%: una de cada cinco consultas puede ejecutarse sin error pero devolver resultados incorrectos; no es apto para decisiones automaticas sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia Apache 2.0, que debe respetarse igualmente.
- El repositorio pesa 15,2 GB y contiene el adaptador; es necesario descargar el modelo base por separado, lo que aumenta los requisitos de almacenamiento.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web puede heredar sesgos del modelo base.
- La fecha de creacion indicada (2026) y el bajo numero de descargas (52) sugieren un proyecto reciente y poco validado por la comunidad; conviene tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Priyanka221105/text2sql-qwen2.5-duckdb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Demo del agente en Streamlit: https://text2sql-mcp-agent-jxzsy3qnkeqmyfeas6ekkz.streamlit.app
- Repositorio GitHub del agente: https://github.com/PriyankaHichkad/Text2SQL-MCP-Agent
