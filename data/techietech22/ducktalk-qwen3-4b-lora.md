# techietech22/ducktalk-qwen3-4b-lora

## Resumen

DuckTalk es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario techietech22, que convierte preguntas de negocio en inglés o roman urdu en consultas SQL válidas para DuckDB. Su propósito es permitir que pequenos comercios y distribuidores consulten sus propios datos de ventas (CSV o SQLite) de forma completamente offline: el modelo solo recibe el esquema de las tablas, nunca las filas.

El adaptador se entrena con unas 2.500 parejas pregunta-SQL, combinando datos sintéticos de retail y distribución pakistaní (FMCG, farmacia, electrónica) con pares validados contra DuckDB procedentes del dataset `b-mc2/sql-create-context` (Spider/WikiSQL). El entrenamiento se realizó con Unsloth sobre una única Tesla T4 de 16 GB durante una época, con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atención y MLP.

Es relevante porque demuestra que un modelo de 4.000 millones de parámetros con un adaptador pequeno puede superar a su base en una tarea vertical concreta: la precisión de ejecución (EX) sube de 63,2 a 73,7 en el conjunto escrito a mano, y de 43,3 a 80,6 en bases de datos no vistas durante el entrenamiento. La licencia Apache-2.0 y la disponibilidad de versiones GGUF cuantizadas facilitan su despliegue en portátiles sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32) sobre proyecciones de atención y MLP |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); el adaptador LoRA anade un numero reducido de parametros entrenables no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | GGUF Q8_0, Q6_K, Q4_K_M publicados en el repo `techietech22/ducktalk-qwen3-4b-GGUF` |
| Idiomas soportados | inglés (en) y roman urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento LoRA usa rango 16, alpha 32 y modifica todas las proyecciones de atención y MLP, con una sola época a una tasa de aprendizaje de 1e-4. La pérdida se calcula únicamente sobre los tokens de la consulta SQL generada, no sobre el prompt, y se desactiva el modo de razonamiento (thinking) del modelo base durante el entrenamiento y la inferencia.

Los datos de entrenamiento combinan aproximadamente 1.300 preguntas sintéticas de retail y distribución pakistaní (esquemas de FMCG, farmacia y electrónica, en inglés y roman urdu con variantes ortográficas) con 1.200 pares validados contra DuckDB extraídos de `b-mc2/sql-create-context` (Spider/WikiSQL). El conjunto de test utiliza una base de datos de mayorista textil y cuatro tipos de pregunta que nunca aparecen en el entrenamiento, lo que permite medir la generalización a esquemas y patrones no vistos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de consultas SQL para DuckDB a partir de preguntas en lenguaje natural en inglés o roman urdu.
- Comprensión de esquemas de tablas suministrados en el prompt (sentencias `CREATE TABLE`).
- Uso opcional de un glosario de términos de negocio para desambiguar conceptos (por ejemplo, "outstanding balance (udhaar)").
- Generación de SQL con CTEs y cálculos derivados, como ratios de recuperación.
- Manejo de variantes ortográficas del roman urdu.
- Funcionamiento completamente offline: solo requiere el esquema, nunca los datos.
- Salida restringida a una única consulta SQL, sin explicaciones.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Consulta de ventas en pequenos comercios: un tendero escribe "¿qué retailer de Karachi tiene un ratio de recuperación por debajo del 80%?" y obtiene una consulta SQL con CTEs que se ejecuta localmente sobre su base DuckDB, sin enviar datos a ningún servicio externo.
- Análisis de cartera de clientes para distribuidores: el modelo traduce preguntas sobre saldos pendientes y pagos a SQL que se ejecuta contra tablas de clientes y facturas, aprovechando el glosario para mapear términos comerciales locales.
- Automatización de informes en farmacia y electrónica: dado un esquema de productos, ventas y stock, el adaptador genera consultas para agregaciones y filtros que alimentan paneles internos.
- Asistente para personal no técnico: empleados sin conocimientos de SQL formulan preguntas en roman urdu y el modelo produce la consulta que un motor DuckDB ejecuta, reduciendo la dependencia de analistas.
- Integración en pipelines de datos locales: el SQL generado puede revisarse y ejecutarse en scripts de validación o ETL sobre ficheros CSV y SQLite convertidos a DuckDB.
- Despliegue en portátiles sin GPU: las versiones GGUF Q6_K (3,31 GB) permiten ejecutar el modelo con llama.cpp en CPU a unas 18,6 tok/s de prompt y 6,1 tok/s de generación, suficiente para consultas interactivas.
- Prototipado de interfaces de business intelligence: el modelo sirve como capa de traducción pregunta-SQL en demos y pruebas de concepto antes de invertir en soluciones comerciales.

## Benchmarks y rendimiento

Precisión de ejecución (EX, %): el SQL generado y el SQL de referencia se ejecutan ambos en DuckDB y las filas devueltas deben coincidir.

| Modelo | Escritas a mano (38) | Escritas a mano, roman urdu | Base de datos no vista | Tipos de pregunta no vistos |
|---|---|---|---|---|
| Qwen3-4B (base, fp16) | 63,2 | 45,0 | 43,3 | 25,0 |
| DuckTalk v2 (fp16) | 73,7 | 60,0 | 80,6 | 30,0 |

Rendimiento de las versiones cuantizadas GGUF en CPU (llama.cpp `llama-bench`, 4 hilos, sin GPU, sobre Kaggle CPU):

| GGUF | Tamano | EX escritas a mano | tok/s de prompt en CPU | tok/s de generación en CPU |
|---|---|---|---|---|
| Q8_0 | 4,28 GB | 71,1 | 12,7 | 4,9 |
| Q6_K (recomendado) | 3,31 GB | 73,7 | 18,6 | 6,1 |
| Q4_K_M | 2,50 GB | 63,2 | 24,9 | 7,0 |

La diferencia entre Q8_0 y Q6_K equivale a una pregunta de 38 y el autor la atribuye a ruido.

## Requisitos de hardware

- Entrenamiento: 1× Tesla T4 de 16 GB (Kaggle) con Unsloth, una época.
- Inferencia en fp16: requiere cargar Qwen3-4B completo, aproximadamente 8 GB de VRAM para los pesos más overhead; cabe en GPUs consumer de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Inferencia cuantizada GGUF: Q6_K ocupa 3,31 GB y Q4_K_M 2,50 GB, por lo que caben en CPU y en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: T4, A100, H100 para fp16; RTX 4090 y RTX 3060 12 GB para fp16 en consumer; cualquier GPU con 6 GB o más para GGUF.
- Despliegue: transformers + PEFT para el adaptador; llama.cpp para los GGUF; Ollama y vLLM no están documentados en la información disponible.
- Rendimiento medido en CPU (4 hilos): 18,6 tok/s de prompt y 6,1 tok/s de generación con Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckTalk (Qwen3-4B LoRA) | 4.000 M + LoRA | no disponible | Text-to-SQL para DuckDB, inglés y roman urdu | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3-4B base | 4.000 M | no disponible en la informacion | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos text-to-SQL genericos (Spider/WikiSQL) | variable | variable | Text-to-SQL en inglés sobre esquemas genericos | variable | Hugging Face |

La comparación directa con alternativas especializadas en text-to-SQL no está disponible en la información proporcionada; el único punto de referencia publicado es el propio modelo base Qwen3-4B, sobre el que DuckTalk mejora entre 10,5 y 37,3 puntos de EX según el conjunto de evaluación.

## Limitaciones y advertencias

- Entrenado con esquemas sintéticos de retail; funciona mejor con tablas de ventas, pagos, clientes y productos, y es más débil en tipos de pregunta alejados del entrenamiento (30% de EX en tipos no vistos).
- Solo cubre inglés y roman urdu; no se ha evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación en la generación de SQL: puede inventar columnas o tablas que no existen en el esquema; el autor recomienda revisar siempre la consulta antes de ejecutarla.
- El modo de razonamiento (thinking) debe estar desactivado; el modelo no está entrenado para producir cadenas de razonamiento antes del SQL.
- La salida se limita a una única consulta SQL sin explicaciones; no es un asistente conversacional.
- No se han publicado datos sobre sesgos demográficos o lingüísticos del adaptador.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B, también Apache-2.0.
- El repositorio tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techietech22/ducktalk-qwen3-4b-lora
- Versiones GGUF: https://huggingface.co/techietech22/ducktalk-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, generador de datos y demo: https://github.com/techieworld2/DuckTalk
- Dataset de referencia: `b-mc2/sql-create-context` (Spider/WikiSQL)
