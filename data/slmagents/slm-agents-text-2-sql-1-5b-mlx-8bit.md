# slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit

## Resumen

SLMAgents Text2SQL-R1-1.5B MLX 8-bit es la edición cuantizada a 8 bits en formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por slmagents. Está especializado en la tarea text-to-SQL: traducir preguntas en lenguaje natural, junto con un esquema de base de datos, en consultas SQL ejecutables (SQLite, PostgreSQL, MySQL y DuckDB). Su propósito es permitir la generación de SQL de calidad en local, sin depender de APIs en la nube.

El modelo parte de una base Qwen2.5-Coder de 1.5B parámetros, afinada con técnicas de razonamiento al estilo R1 (etiquetas think, autorevisión y corrección de errores) y weight-space programming. Con un tamaño de repositorio de 3,3 GB y un peso de 8 bits declarado de 1,65 GB, está pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y LM Studio.

Su relevancia actual radica en que combina un tamaño pequeño (1.5B) con resultados declarados por el autor del 85 % de exactitud de ejecución en Spider 1.0 Dev y en un benchmark propio de comercio electrónico de 15 tablas, superando en esas pruebas a modelos propietarios como gpt-4o-mini, gpt-4.1-mini o gpt-6-luna, según los datos publicados en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (Qwen2.5-Coder), con etiquetas think y self-correction; weights space programming según tags |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; el nombre indica 1.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (MLX 8-bit); la familia incluye además GGUF Q8_0 y ONNX INT4 en otros repositorios |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (8-bit), safetensors; biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2/Qwen2.5-Coder de 1.5B parámetros, un transformer decoder-only. El nombre del repositorio base, SLMAgents-Text2SQL-R1-1.5B, y las etiquetas indican un ajuste fino orientado a razonamiento tipo R1, con autoverificación y corrección de errores en la generación de SQL, además de técnicas descritas como weight-space programming. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

Los conjuntos de datos citados en la model card son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se especifica si se aplicó RLHF o DPO. La edición concreta de esta ficha es un proceso de cuantización a 8 bits del modelo base en formato MLX, orientada a la inferencia en Apple Silicon con `mlx-lm`.

## Capacidades

- Generación de consultas SQL ejecutables a partir de preguntas en lenguaje natural y de un esquema de base de datos.
- Soporte declarado de SQLite, PostgreSQL, MySQL y DuckDB.
- Modo de razonamiento con etiquetas think y capacidad de autocorrección (self-correction) y ejecución con votación de consultas (Exec-Vote).
- Generación orientada a código, al estar basado en Qwen2.5-Coder.
- Uso en local y en dispositivos edge (edge-ai) mediante MLX en Apple Silicon.
- Conversación de un solo turno centrada en tareas text-to-SQL; no se documentan tool calling, function calling ni capacidades de agentes multi-paso.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de consultas para analistas: el modelo recibe un esquema y una pregunta y devuelve SQL ejecutable, lo que permite consultar bases SQLite, PostgreSQL, MySQL o DuckDB sin escribir manualmente las consultas.
- Aplicaciones de análisis de datos en local: al ejecutarse con `mlx-lm` en un Mac, se puede integrar en notebooks o scripts de análisis sin enviar el esquema ni los datos a una API externa.
- Generación de SQL tolerante a errores: las capacidades de autocorrección y verificación de ejecución declaradas encajan en pipelines en los que se valida la consulta contra la base de datos antes de mostrarla al usuario.
- Chatbots de atención al cliente con acceso a datos: dado un esquema de producción (por ejemplo, un esquema de comercio electrónico de 15 tablas), el modelo puede convertir preguntas de negocio en consultas de agregación multiconsulta.
- Herramientas de desarrollo y CI: como generador de SQL para tests o validaciones de esquemas, con 1,65 GB de huella en 8 bits puede ejecutarse en entornos con recursos limitados.
- Prototipos de producto en Apple Silicon: gracias al formato MLX y a la integración con LM Studio, sirve para validar ideas de NL2SQL en desarrollo antes de decidir sobre un despliegue cloud.
- Validación de esquema y migraciones: el modelo puede proponer consultas de comprobación contra bases de datos de desarrollo para verificar integridad o resultados esperados durante pruebas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Modelo | Parámetros / tamaño | E-Commerce 20 EX | E-Commerce Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1.5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1.5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1.5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (INT4, CPU) | 1.5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API cloud | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API cloud | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API cloud | 80,0 % | 100,0 % | 87,0 % | 100,0 % | 20,0 % | 1452 ms |
| OpenAI gpt-4o-mini | API cloud | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4 bits) | 3,8B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4 bits) | 3,2B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4 bits) | 3,1B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

Notas del autor: evaluación zero-shot sin fuga de datos, sobre dos suites de ejecución SQLite en vivo: un conjunto propio de comercio electrónico de 15 tablas (20 consultas, esquema de producción no visto) y un subconjunto estratificado de 100 consultas de Spider 1.0 Dev (19 bases de datos, semilla 42). Los resultados de Spider 1.0 Dev indican 85,0 % de exactitud de ejecución y 100,0 % de SQL ejecutable válido para el modelo base; en esta edición MLX 8-bit de una pasada greedy se declaran 80,0 % y 97,0 % respectivamente, y en el README se cita un 80,0 % de Spider EX en una pasada greedy de 520 ms.

## Requisitos de hardware

- Huella en disco y memoria aproximada: 1,65 GB para la edición MLX 8-bit (repositorio completo de 3,3 GB); la edición ONNX INT4 de la familia ocupa 998 MB.
- Cabe en equipos con Apple Silicon: es el destino principal de este formato (MLX en Mac), con ejecución local mediante `mlx-lm` o LM Studio (MLX).
- GPU dedicadas: no se documenta compatibilidad con NVIDIA CUDA para este formato MLX; para esos entornos habría que usar las variantes GGUF u ONNX de la familia.
- Opciones de despliegue: `mlx-lm` (Python), LM Studio con backend MLX. No se documentan despliegues con vLLM ni TGI.
- Latencia declarada: 602 ms de media en la suite de comercio electrónico en una pasada greedy con MLX 8-bit; 509 ms con GGUF Q8_0 en modo self-correct (datos del autor).
- Al ser 8 bits, la memoria necesaria para los pesos ronda los 1,65 GB, a lo que hay que añadir el espacio del contexto y del entorno de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento (Spider Dev 100 EX / E-Commerce 20 EX, autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B MLX 8-bit | 1,5B (1,65 GB) | No disponible | 80,0 % (greedy) / 75,0 % | Apache 2.0 | Hugging Face (formatos MLX, GGUF y ONNX en la familia) |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | No disponible | 58,0 % / 70,0 % | No disponible en la información | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B (868 MB) | No disponible | 60,0 % / 55,0 % | Apache 2.0 | Hugging Face |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | No disponible | 86,0 % / 50,0 % | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos en el esquema propio antes de tomar decisiones de producción.
- El modelo está orientado a SQL y al idioma inglés; no se documenta soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial con atribución y sin restricciones relevantes para producción, pero los pesos base y los datasets de origen deben revisarse por si imponen condiciones adicionales.
- Al basarse en un modelo de 1.5B parámetros, puede alucinar nombres de tablas o columnas inexistentes o construir SQL sintácticamente válido pero semánticamente incorrecto; se recomienda validar siempre la consulta contra la base de datos.
- El formato MLX 8-bit está restringido a Apple Silicon; para otros entornos deben usarse las variantes GGUF u ONNX de la familia.
- No se ha publicado la longitud de contexto soportada ni el detalle de los datos de entrenamiento, lo que limita la evaluación de su comportamiento en esquemas muy grandes.
- La generación de SQL compleja con agregaciones multitabla puede requerir el modo de autocorrección o votación de ejecución para acercarse a los resultados máximos declarados.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección de la familia Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
