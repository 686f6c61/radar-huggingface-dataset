# theLastEpoch/qwen2.5-Coder-7B-text2SQL-gguf

## Resumen

Qwen2.5-Coder-7B-text2SQL-gguf es un ajuste fino (LoRA) del modelo Qwen/Qwen2.5-Coder-7B-Instruct de Alibaba, especializado en la generacion de consultas SQL a partir de lenguaje natural y de un esquema de base de datos expresado como sentencias `CREATE TABLE`. El autor del ajuste es el usuario theLastEpoch, que lo publica como demostracion de portafolio bajo licencia MIT y en formato GGUF para su uso con llama.cpp.

El modelo resuelve el problema clasico de text-to-SQL: dado un enunciado en ingles y la definicion DDL de las tablas, produce una consulta SQL ejecutable. Se apoya en la base del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con una ventana de contexto de 32.768 tokens en su version original.

La relevancia actual reside en que ofrece una via ligera y desplegable en local (4,7 GB de repositorio en GGUF) para prototipar asistentes de consulta sobre bases de datos sin depender de APIs externas. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, orientado a demostracion y no a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal estandar, y sobre el se aplica un ajuste fino mediante LoRA orientado a text-to-SQL. El resultado se cuantiza a GGUF para inferencia con llama.cpp. La model card no detalla hiperparametros de entrenamiento, rango del adaptador ni numero de epocas.

Los datos de entrenamiento combinan dos fuentes. De `b-mc2/sql-create-context` se retuvieron aproximadamente 7.500 ejemplos multi-tabla y 10.000 ejemplos de tabla unica limpios, filtrando artefactos corruptos de WikiSQL como `OFFSET` y ruido del tipo `COUNT(3 AS ...)`. De `gretelai/synthetic_text_to_sql` se filtraron patrones de consulta complejos (join, subquery, window, set, cte, aggregation), se eliminaron sentencias `INSERT INTO` para conservar solo DDL `CREATE TABLE` y se muestrearon hasta 25.000 ejemplos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un esquema DDL (`CREATE TABLE`).
- Manejo de consultas complejas: joins, subconsultas, funciones de ventana, CTEs, operaciones de conjuntos y agregaciones.
- Razonamiento sobre esquemas multi-tabla.
- Generacion de texto conversacional heredada de la base instruct.
- Soporte de tool calling y function calling heredado de Qwen2.5-Coder-7B-Instruct (no validado especificamente tras el ajuste).
- Capacidades de codigo general heredadas de la base Qwen2.5-Coder.
- Capacidades multilingues limitadas: el ajuste esta orientado a ingles.

## Casos de uso

- Borrador interactivo de consultas SQL: el usuario pega el DDL de sus tablas y formula una pregunta en ingles; el modelo devuelve la consulta para revision manual, adecuado por su tamano contenido y despliegue local.
- Prototipado de asistentes de analitica: integracion en notebooks o herramientas internas para acelerar la escritura de consultas sobre esquemas conocidos.
- Demostraciones y portafolios: su licencia MIT y formato GGUF permiten incluirlo en demos sin coste de API.
- Generacion de consultas analiticas complejas: gracias al entrenamiento con patrones de window functions y CTEs, sirve para borradores de informes con agregaciones.
- Educacion y formacion: util para mostrar como se traduce una pregunta de negocio a SQL sobre un esquema dado.
- Preprocesado en pipelines de datos: generar candidatos de consulta que luego se validan con un linter o un motor SQL antes de ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio GGUF ocupa 4,7 GB, por lo que cuantizaciones de 4-5 bits caben en GPUs de 8 GB.
- GPU recomendadas: RTX 3060/4060 de 8-12 GB para cuantizaciones bajas; RTX 4090, A100 o H100 para mayor precision y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-text2SQL-gguf | 7,6 B | no disponible (base: 32.768) | Text-to-SQL (LoRA) | MIT | GGUF en HF |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Codigo general | Apache 2.0 (base) | safetensors y GGUF en HF |
| Modelos text-to-SQL especializados de 7B | no disponible | no disponible | Text-to-SQL | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo orientado a demostracion de portafolio; no validado para produccion.
- El SQL generado debe revisarse y validarse antes de ejecutarse contra bases de datos reales, especialmente en dialectos desconocidos o esquemas muy anidados.
- Entrenado principalmente en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en nombres de columnas o tablas no presentes en el DDL.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria.
- La model card no detalla cuantizaciones GGUF concretas ni hiperparametros de entrenamiento.
- Licencia MIT permite uso comercial, pero la calidad y seguridad del SQL generado no estan garantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/theLastEpoch/qwen2.5-Coder-7B-text2SQL-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- Dataset synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
