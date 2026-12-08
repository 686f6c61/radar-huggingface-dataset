# Shaleen123/Qwen-3.5-9B-text2sql-4500-GGUF

## Resumen

Qwen-3.5-9B-text2sql-4500-GGUF es un ajuste fino (fine-tune) de dominio del modelo base Qwen/Qwen3.5-9B, publicado por el usuario Shaleen123 en Hugging Face. El modelo está especializado en la tarea de traducción de lenguaje natural a SQL (text-to-SQL): recibe una pregunta en inglés junto con un esquema de base de datos expresado en DDL (`CREATE TABLE`) y genera una consulta SQL ejecutable. El nombre del repositorio sugiere que el ajuste se realizó sobre un conjunto de aproximadamente 4.500 ejemplos, aunque el autor no detalla la composición del dataset en la model card.

El modelo hereda la arquitectura híbrida y la ventana de contexto extendida de Qwen3.5, con 8.953.803.264 parámetros totales según los pesos en safetensors. Su propuesta de valor es reducir las alucinaciones de identificadores (tablas y columnas inexistentes) anclando la generación al esquema proporcionado, y producir SQL limpio y determinista apto para pipelines automatizados. Está pensado para interfaces de base de datos en lenguaje natural, flujos de business intelligence y agentes locales de generación de SQL con baja latencia.

La relevancia actual del modelo es limitada pero concreta: se trata de un fine-tune de nicho, con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026 y con licencia Apache 2.0. No se han publicado resultados de benchmarks ni una descripción detallada del proceso de entrenamiento, por lo que debe evaluarse empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrida (heredada de Qwen3.5); detalles no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "extended context window" sin cifra) |
| Tipos de cuantizacion | GGUF (el repositorio se distribuye en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,5 GB); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-9B, que según la model card emplea una "arquitectura híbrida" de 9 mil millones de parámetros. No se especifica en la información disponible qué componentes híbridos incluye (atención lineal, capas SSM, mezcla de expertos u otros), ni la distribución exacta de capas. Tampoco se detalla el número de tokens de entrenamiento del modelo base ni su composición de dataset.

Respecto al ajuste fino, el autor indica que el modelo fue "domain-adapted" para text-to-SQL, con énfasis en el respeto estricto a sentencias DDL, claves foráneas y tipos de datos de columna. El nombre del repositorio sugiere un conjunto de entrenamiento de unos 4.500 ejemplos, pero no se documentan la fuente de los datos, el método de ajuste (SFT, LoRA, QLoRA, DPO) ni hiperparámetros. No hay información sobre RLHF ni sobre innovaciones técnicas específicas del fine-tune más allá del anclaje al esquema.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural y un esquema DDL proporcionado.
- Generación anclada al esquema: entrena para respetar tablas, columnas, claves foráneas y tipos de datos, reduciendo identificadores alucinados.
- Consultas complejas: JOINs multi-tabla, subconsultas anidadas, CTEs (`WITH`), funciones de ventana (`ROW_NUMBER`, `RANK`, `OVER`) y agregaciones anidadas.
- Soporte de esquemas grandes: capaz de ingerir esquemas empresariales con docenas de tablas en un solo prompt, según la model card.
- Salida limpia y determinista: formateada para ejecución directa en pipelines automatizados (temperatura 0, sin muestreo).
- Conversacional: soporta plantilla de chat con roles system/user mediante `apply_chat_template`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue en Hugging Face Inference Endpoints.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Interfaces de base de datos en lenguaje natural: el modelo recibe la pregunta del usuario y el DDL del esquema, y devuelve una consulta SQL ejecutable; es adecuado para asistentes internos de consulta sobre bases relacionales sin que el usuario escriba SQL.
- Business intelligence automatizado: integrado en un pipeline que traduce preguntas de negocio ("top 3 clientes de India por gasto en 2026") a SQL para alimentar dashboards o informes periódicos, aprovechando la salida determinista con temperatura 0.
- Generación de SQL en agentes locales o edge: al distribuirse en GGUF y tener ~9B parámetros, puede ejecutarse en hardware de consumo con llama.cpp u Ollama, lo que permite desplegar asistentes de SQL sin enviar esquemas sensibles a la nube.
- Aceleración de analistas de datos: el modelo genera borradores de consultas complejas con JOINs y CTEs que el analista revisa y ejecuta, reduciendo el tiempo de escritura manual de SQL sobre esquemas extensos.
- Enriquecimiento de herramientas de BI y notebooks: como plugin de generación de SQL en entornos como Jupyter o herramientas de BI, traduciendo preguntas ad-hoc a consultas sobre el esquema cargado.
- Pruebas y documentación de esquemas: generar consultas de ejemplo contra un DDL para validar relaciones, claves foráneas y tipos de datos antes de desplegar cambios de esquema.
- Migración entre dialectos SQL: con el prompt adecuado, puede adaptar consultas a la sintaxis de un dialecto concreto, aunque el autor no documenta entrenamiento específico por dialecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ejecución exacta (execution accuracy), comparaciones con otros modelos text-to-SQL ni evaluaciones sobre conjuntos como Spider o BIRD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9B parámetros en GGUF: aproximadamente 5-6 GB en cuantización Q4_K_M, 7-8 GB en Q5/Q6 y 18-19 GB en FP16 (sin contar overhead de contexto).
- GPU recomendadas: no especificadas por el autor. Para FP16 se requiere una GPU con al menos 20-24 GB (RTX 3090/4090, A10G, L4, A100); para cuantizaciones Q4/Q5 cabe en GPUs de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-6 bits y GPUs con 8 GB o más de VRAM, siempre que el contexto del esquema no sea excesivamente largo.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para pesos no GGUF del modelo base ajustado), TGI y Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`); también transformers con `AutoModelForCausalLM` si se dispone de los pesos completos.
- Latencia y throughput: no disponibles. La generación con `max_new_tokens=512`, temperatura 0 y sin muestreo sugiere un uso orientado a baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shaleen123/Qwen-3.5-9B-text2sql-4500-GGUF | ~8,95B | no disponible | text-to-SQL (fine-tune) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | propósito general | Apache 2.0 (según repo derivado) | Hugging Face |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | text-to-SQL | no disponible | no disponible |

No se dispone de datos de rendimiento del fine-tune ni de modelos comparables evaluados sobre el mismo conjunto, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia objetiva de precisión de ejecución (execution accuracy) ni de robustez frente a esquemas reales.
- Riesgo de alucinación: aunque el ajuste busca anclar la generación al DDL, no se garantiza que el modelo no invente columnas o tablas en esquemas muy grandes o ambiguos.
- Idioma: soporte limitado al inglés según la etiqueta de idioma; el rendimiento en castellano no está documentado.
- Contexto: la longitud exacta de la ventana de contexto no se especifica; esquemas muy extensos pueden exceder la ventana y perder relaciones.
- Dialectos SQL: no se documenta entrenamiento específico por dialecto (PostgreSQL, MySQL, BigQuery, etc.); la sintaxis generada puede requerir ajuste.
- Madurez: repositorio con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026; no hay evidencia de uso comunitario ni mantenimiento.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base Qwen3.5-9B de forma independiente.
- Producción: no se recomienda su uso en producción sin una evaluación propia sobre el esquema y el dialecto objetivo, y sin validación de las consultas generadas antes de ejecutarlas.

## Enlaces

- Hugging Face: https://huggingface.co/Shaleen123/Qwen-3.5-9B-text2sql-4500-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
