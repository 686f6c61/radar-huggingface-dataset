# slmagents/slm-agents-text-2-sql-1.5b-GGUF

## Resumen

SLMAgents Text-to-SQL 1.5B GGUF es la distribucion cuantizada en formato GGUF de un modelo especializado en traduccion de lenguaje natural a SQL (NL2SQL) desarrollado por slmagents. Se trata de un fine-tune de Qwen2.5-Coder-1.5B-Instruct entrenado con QLoRA sobre el dataset SQaLe-text-to-SQL, orientado a generar consultas SQL validas para SQLite, PostgreSQL y MySQL a partir de un esquema DDL y una pregunta en lenguaje natural.

La relevancia de este modelo radica en su enfoque: un modelo de lenguaje pequeno (SLM) de 1.5B parametros disenado para ejecutarse en local, en CPU o en GPUs de consumo, con cuantizaciones que van desde 986 MB (Q4_K_M) hasta 3.09 GB (F16). Esto lo hace adecuado para entornos de borde, agentes autonomos y pipelines donde no es viable depender de APIs externas por motivos de latencia, coste o privacidad de datos.

La ficha cubre la variante GGUF, que incluye la plantilla de chat ChatML de Qwen embebida para su uso directo con Ollama, LM Studio y llama.cpp, y que forma parte de una familia de formatos alternativos (MLX 4/8 bits y ONNX INT4) publicada en la misma coleccion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles MLX 4/8-bit y ONNX Runtime GenAI INT4 en la familia) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1.5B parametros. El ajuste se realizo mediante QLoRA sobre el dataset trl-lab/SQaLe-text-to-SQL, un corpus orientado a la generacion de consultas SQL a partir de esquemas y preguntas en lenguaje natural. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion practica del artefacto no esta en la arquitectura sino en el empaquetado: la plantilla ChatML de Qwen (`<|im_start|>` / `<|im_end|>`) va embebida en los GGUF, lo que permite desplegarlo directamente en Ollama, LM Studio y llama.cpp sin configuracion adicional. El prompt de sistema recomendado por el autor impone reglas estrictas (solo usar tablas y columnas del esquema, usar JOINs o subconsultas correlacionadas, IS NULL en lugar de comparaciones con cadenas vacias, sintaxis SQLite valida y devolver unicamente la consulta sin markdown).

## Capacidades

- Generacion de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural.
- Soporte de dialectos SQLite, PostgreSQL y MySQL (segun los tags del modelo y el prompt del sistema, que fija SQLite como dialecto por defecto).
- Generacion de texto conversacional con formato ChatML (el modelo es "conversational" segun los tags).
- Ejecucion local en CPU, Metal (Apple Silicon) y GPU mediante llama.cpp, Ollama y LM Studio.
- Capacidad de seguir instrucciones de sistema complejas (reglas de generacion SQL en el prompt de sistema).
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de consultas ad-hoc en bases de datos internas: el modelo recibe el DDL del esquema y una pregunta del usuario y devuelve la consulta SQL, ejecutable contra SQLite, PostgreSQL o MySQL, sin salida a servicios externos.
- Integracion en agentes de datos autonomos: al ser un SLM de 1.5B con cuantizacion de 986 MB, puede incrustarse en pipelines de agentes que generan y ejecutan consultas de forma iterativa en entornos con recursos limitados.
- Analitica conversacional en aplicaciones de escritorio o de borde: aplicaciones locales que permiten a usuarios no tecnicos preguntar en lenguaje natural sobre una base de datos embebida (por ejemplo, SQLite en una app de escritorio) sin conexion.
- Generacion de consultas en herramientas de BI y ETL: el modelo puede actuar como capa de traduccion NL2SQL en pipelines de transformacion de datos donde se requiere baja latencia y control de costes frente a APIs de modelos grandes.
- Prototipado de interfaces de consulta para desarrolladores: util para generar consultas de referencia durante el desarrollo de paneles, dashboards o APIs de reporting, con temperatura 0 para maximizar la determinacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, permite procesar esquemas y preguntas sobre datos sensibles sin enviar informacion a terceros, cumpliendo restricciones de confidencialidad.
- Educacion y formacion en SQL: el modelo puede mostrar la traduccion de una pregunta a SQL como apoyo docente, siempre que se valide la consulta generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos): Q4_K_M ~986 MB, Q5_K_M ~1.13 GB, Q6_K ~1.27 GB, Q8_0 ~1.65 GB, F16 ~3.09 GB. A esto hay que sumar la memoria del contexto (4096 tokens) y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4/Q8; el modelo esta disenado para ejecutarse tambien en CPU pura (n_gpu_layers=0) y en Apple Silicon via Metal.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 6 GB o superior, con margen amplio; incluso integradas con 4 GB para Q4_K_M).
- Opciones de despliegue: Ollama (`ollama run hf.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF:Q4_K_M`), llama.cpp (CLI y servidor), llama-cpp-python, LM Studio; en Apple Silicon tambien las variantes MLX 4/8-bit.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte base con Qwen2.5-Coder-1.5B-Instruct (mismo tamano y arquitectura, pero proposito general de codigo en lugar de NL2SQL especializado) y se posiciona frente a otros SLM especializados en text-to-SQL de rango 1B-3B.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text-to-SQL 1.5B (GGUF) | 1.5B | 4096 (en ejemplos) | NL2SQL especializado | Apache 2.0 | GGUF, MLX, ONNX |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en esta ficha | Codigo general | Apache 2.0 | Multiples formatos |
| Otros SLM text-to-SQL 1B-3B | no disponible | no disponible | NL2SQL | variable | variable |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las preguntas en otros idiomas pueden degradar la calidad de la consulta generada.
- Riesgo de alucinacion de tablas o columnas inexistentes: aunque el prompt de sistema lo prohibe, no hay garantia de que el modelo respete el esquema en todos los casos; se recomienda validar la consulta contra el esquema antes de ejecutarla.
- La longitud de contexto usada en los ejemplos es de 4096 tokens; esquemas DDL muy extensos pueden exceder la ventana y truncar informacion critica.
- El dialecto por defecto en el prompt recomendado es SQLite; para PostgreSQL o MySQL puede requerir ajustes en el prompt de sistema y validacion adicional.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones de la licencia del modelo base (Qwen2.5-Coder-1.5B-Instruct).
- El recuento de parametros no esta verificado y el tamano del repo (8.1 GB) incluye todas las cuantizaciones, no un unico archivo.
- No se han publicado benchmarks que respalden el rendimiento del fine-tune; la evaluacion en produccion debe hacerse con un conjunto de validacion propio.
- El modelo no documenta capacidades de tool calling ni de agentes multi-paso; su uso como componente de un agente debe orquestarse externamente.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Modelo base (ONNX): https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-onnx
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-4bit
- Coleccion de la familia: https://huggingface.co/collections/slmagents/slmagents-text-to-sql-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Space de demo: https://huggingface.co/spaces/slmagents/SLM-Agents
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
