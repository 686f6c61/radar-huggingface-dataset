# slmagents/Text2SQL-R1-1.5B

## Resumen

`slmagents/Text2SQL-R1-1.5B` es un modelo de lenguaje pequeno (SLM) de 1,54B parametros especializado en traduccion de lenguaje natural a SQL (Text-to-SQL), desarrollado por SLMAgents y publicado bajo licencia Apache 2.0. Se construye mediante un finetune de `Qwen/Qwen2.5-Coder-1.5B-Instruct` combinando Weight-Space Programming (WSP v2) y un mecanismo de autocorreccion condicional en pesos con etiquetas think.

El modelo resuelve el problema de generar consultas SQL ejecutables a partir de esquemas de bases de datos reales (SQLite, PostgreSQL, MySQL, DuckDB), con capacidad de razonamiento y autocorreccion en un unico pase. Su relevancia actual radica en que alcanza un 85,0 % de Execution Accuracy y un 100,0 % de SQL valido en Spider 1.0 Dev y en un benchmark propio de comercio electronico de 15 tablas, con solo 1,65 GB de huella en cuantizacion Q8_0, lo que permite ejecucion local en CPU o GPU de consumo con coste de API nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct, finetune con Weight-Space Programming v2) |
| Parametros totales | 1,54B (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (safetensors), GGUF Q8_0 con imatrix, MLX 8-bit, ONNX INT4 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,54B parametros orientado a codigo. Sobre esa base se aplica un finetune especializado en Text-to-SQL mediante Weight-Space Programming (WSP v2), una tecnica que incorpora el comportamiento de razonamiento y autocorreccion directamente en el espacio de pesos en lugar de depender de adaptadores externos (el autor indica que todos los repositorios de la familia son pesos completos standalone, sin adaptadores requeridos).

El entrenamiento utiliza los datasets `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. La model card menciona un mecanismo de autocorreccion condicional en pesos con etiquetas think, es decir, el modelo emite razonamiento interno antes de la consulta SQL y puede revisar su propia salida. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un esquema de base de datos dado.
- Razonamiento explicito mediante etiquetas think antes de producir el SQL.
- Autocorreccion: el modelo puede detectar y corregir errores en su propia consulta.
- Soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Generacion de SQL valido y ejecutable en el 100 % de los casos segun los benchmarks del autor.
- Capacidad de manejar esquemas de produccion con multiples tablas (hasta 15 tablas en el benchmark E-Commerce), claves foraneas no coincidentes, trampas con NULL y agregaciones multi-tabla.
- Orientado a agentes (agentic-ai) y ejecucion local en entornos edge.
- No se declaran capacidades de vision, audio, tool calling generico ni multilingueismo (solo ingles).

## Casos de uso

- Asistentes de analitica de datos en produccion: el modelo genera SQL ejecutable a partir de preguntas en lenguaje natural sobre un esquema Postgres o MySQL, con 85 % de Execution Accuracy en esquemas de 15 tablas, lo que permite integrarlo en paneles de BI internos sin exponer datos a APIs en la nube.
- Agentes de base de datos autonomas: gracias a la autocorreccion con etiquetas think, el modelo puede reintentar consultas fallidas dentro de un bucle agente (generar, ejecutar, corregir) en pipelines de datos.
- Consultas sobre SQLite embebido: con 1,65 GB en Q8_0 y 509 ms de latencia media, es adecuado para aplicaciones de escritorio o moviles que consultan bases SQLite locales sin conexion.
- Generacion de SQL en entornos con requisitos de privacidad: al ejecutarse localmente con coste de API nulo, encaja en sectores regulados (salud, banca) donde no se puede enviar el esquema a un servicio cloud.
- Automatizacion de tareas de ETL y reporting: puede traducir peticiones de negocio a consultas DuckDB para procesos analiticos batch sobre ficheros Parquet.
- Educacion y formacion en SQL: el modo de razonamiento con etiquetas think permite mostrar al usuario el proceso de construccion de la consulta, util en plataformas de aprendizaje.
- Prototipado rapido de interfaces conversacionales sobre bases de datos: con despliegue via Ollama o llama.cpp en una RTX 4090 o incluso CPU, se puede montar una demo de NL2SQL en minutos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1.5B (1.65 GB) | 85.0% | 100.0% | 85.0% | 100.0% | 45.0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1.5B (1.65 GB) | 85.0% | 100.0% | 80.0% | 98.0% | 44.0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1.5B (1.65 GB) | 75.0% | 90.0% | 80.0% | 97.0% | 44.0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1.5B (998 MB) | 75.0% | 100.0% | 80.0% | 97.0% | 44.0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75.0% | 100.0% | 83.0% | 100.0% | 22.0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75.0% | 100.0% | 85.0% | 100.0% | 16.0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80.0% | 100.0% | 87.0% | 100.0% | 20.0% | 1452 ms |
| OpenAI gpt-4o-mini | Cloud API | 70.0% | 100.0% | 84.0% | 100.0% | 17.0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B (4.1 GB) | 70.0% | 90.0% | 58.0% | 78.0% | 0.0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3.8B (2.2 GB) | 70.0% | 95.0% | 51.0% | 71.0% | 4.0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3.2B (1.8 GB) | 45.0% | 80.0% | 61.0% | 85.0% | 14.0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3.1B (1.7 GB) | 70.0% | 95.0% | 69.0% | 89.0% | 17.0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1.3B (873 MB) | 50.0% | 85.0% | 86.0% | 96.0% | 44.0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B (868 MB) | 55.0% | 80.0% | 60.0% | 80.0% | 19.0% | 912 ms |

Nota: los resultados del model-index oficial solo recogen 85 % EX y 100 % SQL valido en Spider 1.0 Dev y en el benchmark E-Commerce 15-Table. El resto de filas comparativas provienen de la tabla de la model card del autor.

## Requisitos de hardware

- VRAM estimada: 3,10 GB en FP16 (safetensors); 1,65 GB en GGUF Q8_0, MLX 8-bit y FP16 comprimido; 998 MB en ONNX INT4.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); en cuantizacion Q8_0 cabe en GPU de 2 GB o en CPU.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y en Apple Silicon (formato MLX).
- Opciones de despliegue: `transformers`, `vLLM`, `SGLang`, `TGI` (FP16); `llama.cpp`, `Ollama`, `LM Studio` (GGUF); `mlx-lm` (MLX); runtime ONNX para CPU pura.
- Latencia y throughput estimados: 509 ms de latencia media por consulta en GGUF Q8_0 con autocorreccion; 602 ms en MLX 8-bit; 2566 ms en ONNX INT4 sobre CPU; 6624 ms en FP16 con Self-Correct + Exec-Vote. El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B | 1,54B | no disponible | 85,0% | Apache 2.0 | Hugging Face (FP16, GGUF, MLX, ONNX) |
| Prem-1B-SQL | 1,3B | no disponible | 86,0% | no disponible | Hugging Face (Q4_K_M) |
| Defog SQLCoder-7B-2 | 7,0B | no disponible | 58,0% | no disponible | Hugging Face (Q4_K_M) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | 60,0% | Apache 2.0 | Hugging Face |

Frente a Prem-1B-SQL, el modelo de SLMAgents iguala o supera en esquemas de produccion complejos (85 % vs 50 % en E-Commerce) aunque queda ligeramente por debajo en Spider Dev (85 % vs 86 %). Frente a SQLCoder-7B-2, con casi cinco veces mas parametros, la diferencia en Spider Dev es de 27 puntos a favor del modelo de 1,5B. Frente a su modelo base Qwen2.5-Coder-1.5B-Instruct, el finetune aporta 25 puntos de mejora en Spider Dev y 30 puntos en E-Commerce.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Solo soporta ingles; no se declara capacidad multilingue.
- La longitud de contexto no esta especificada, lo que limita el uso con esquemas de base de datos muy extensos.
- Riesgo de alucinacion en nombres de columnas o tablas si el esquema proporcionado es ambiguo o incompleto; el 100 % de SQL valido no garantiza que la semantica de la consulta sea correcta (Normalized Exact Match del 45 % en Spider).
- La latencia en FP16 con Self-Correct + Exec-Vote alcanza 6624 ms por consulta, lo que puede ser excesivo para aplicaciones interactivas; las variantes cuantizadas reducen la precision (80-85 % EX).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Spider y SQaLe) por si imponen restricciones adicionales.
- El modelo esta especializado exclusivamente en Text-to-SQL; no es adecuado para tareas generales de generacion de texto o codigo fuera de ese dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios es practicamente inexistente y el soporte a largo plazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Coleccion SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents
- Variante GGUF: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-GGUF
- Variante MLX 8-bit: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-MLX-8bit
- Variante ONNX: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-ONNX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/slmagents/SLM-Agents
- Documentacion: https://www.slmagents.ai/sql.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
