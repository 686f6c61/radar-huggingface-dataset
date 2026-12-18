# slmagents/Text2SQL-R1-1.5B-ONNX

## Resumen

Text2SQL-R1-1.5B-ONNX es la edición cuantizada en INT4 y exportada a ONNX Runtime GenAI del modelo Text2SQL-R1-1.5B, desarrollado por slmagents. Se trata de un modelo especializado en traducción de lenguaje natural a SQL (NL2SQL) que parte de Qwen2.5-Coder-1.5B como modelo base y ha sido ajustado específicamente para generar consultas SQL ejecutables sobre esquemas relacionales. Su objetivo es ofrecer inferencia pura en CPU con un peso de 998 MB, sin necesidad de GPU.

El modelo incorpora técnicas de razonamiento al estilo R1 (cadenas de pensamiento), autocorrección de la consulta generada y weight-space programming, lo que le permite detectar y reparar errores sintácticos o semánticos en el SQL producido. Soporta dialectos SQLite, PostgreSQL, MySQL y DuckDB, y está pensado para despliegues locales y en el borde (edge AI) mediante la librería `onnxruntime-genai` o el paquete `slm-text-to-sql`.

Su relevancia actual radica en que demuestra que un modelo de 1.5B parámetros cuantizado a INT4 puede igualar o superar en precisión de ejecución a modelos en la nube como gpt-4o-mini o gpt-6-luna en tareas de text-to-SQL, ejecutándose íntegramente en CPU. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (ONNX); el modelo base ofrece FP16, GGUF Q8_0 y MLX 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai); el modelo base en safetensors, GGUF y MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen2.5-Coder-1.5B, ajustado para la tarea de text-to-SQL. La model card menciona técnicas de razonamiento al estilo R1 (cadenas de pensamiento explícitas), autocorrección iterativa y weight-space programming, aunque no se detalla la metodología exacta de entrenamiento ni el número de tokens utilizados.

Los datasets citados en la model card son `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. No se especifica si hubo RLHF, DPO u otras fases de alineación, ni la composición exacta del dataset de entrenamiento. La versión ONNX es una cuantización INT4 del modelo base `slmagents/Text2SQL-R1-1.5B`, con un tamaño de repositorio de 2.0 GB y un peso de modelo de 998 MB.

## Capacidades

- Generación de consultas SQL a partir de esquemas y preguntas en lenguaje natural.
- Soporte de múltiples dialectos SQL: SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento con cadenas de pensamiento (etiquetas think) para descomponer consultas complejas.
- Autocorrección: el modelo puede detectar y reparar errores en el SQL generado.
- Weight-space programming, técnica de ajuste sin adaptadores externos.
- Soporte de consultas multi-tabla con claves foráneas no coincidentes y agregaciones.
- Capacidad de manejo de valores NULL y trampas semánticas en esquemas de producción.
- Inferencia en CPU sin GPU mediante ONNX Runtime GenAI.
- No se menciona soporte de tool calling, agentes multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso

- Asistentes de consulta para bases de datos internas: el modelo traduce preguntas de usuarios no técnicos a SQL ejecutable sobre el esquema de la base de datos, con autocorrección para reducir errores sintácticos.
- Integración en herramientas de BI y analítica: genera consultas SQL para paneles y cuadros de mando a partir de preguntas en lenguaje natural, funcionando en CPU en entornos sin GPU.
- Pipelines de datos en el borde (edge): al ejecutarse en CPU con 998 MB de peso, puede desplegarse en servidores modestos o dispositivos locales para tareas de consulta a bases de datos SQLite embebidas.
- Automatización de informes: el modelo puede generar consultas de agregación multi-tabla para extraer métricas de ventas, inventario o clientes a partir de esquemas de producción.
- Chatbots de soporte técnico con acceso a datos: integrado en un agente conversacional, permite responder preguntas sobre pedidos o cuentas consultando la base de datos en tiempo real.
- Validación y depuración de SQL: dado un esquema y una consulta problemática, el modelo puede proponer correcciones gracias a su capacidad de autocorrección.
- Prototipado rápido de aplicaciones NL2SQL: el paquete `slm-text-to-sql` permite instalar y probar el modelo con `pip install` en Windows, Linux y macOS sin configuración de GPU.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) son los siguientes. La evaluación se realizó zero-shot sobre dos conjuntos: Spider 1.0 Dev (subconjunto estratificado de 100 consultas, seed=42) y el benchmark propio SLMAgents Production E-Commerce 15-Table (20 consultas).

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

En el model-index oficial se declaran 85.0% de Execution Accuracy y 100.0% de Valid Executable SQL en Spider 1.0 Dev, y 85.0% / 100.0% en el benchmark de E-Commerce 15 tablas, correspondientes a la configuración con Self-Correct + Exec-Vote. La versión ONNX en una sola pasada greedy obtiene 75.0% / 100.0% en E-Commerce y 80.0% / 97.0% en Spider, con una latencia media de 2566 ms en CPU.

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia pura en CPU). El peso del modelo es de 998 MB en INT4.
- GPU recomendadas: no requerida; el modelo está diseñado para CPU. No se especifican GPU compatibles, aunque ONNX Runtime GenAI puede ejecutarse también en GPU.
- Cabe en cualquier equipo consumer: sí, en CPU con al menos 1-2 GB de RAM libre.
- Opciones de despliegue: `onnxruntime-genai` y el paquete `slm-text-to-sql` (`pip install slm-text-to-sql`). Para el modelo base en safetensors se mencionan `transformers`, `vLLM`, `SGLang` y `TGI`; para GGUF, llama.cpp; para MLX, Apple Silicon.
- Latencia estimada: 2566 ms de media en el benchmark E-Commerce para la versión ONNX INT4 en CPU (una pasada greedy). La versión GGUF Q8_0 con Self-Correct reporta 509 ms y la MLX 8-bit 602 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | E-Commerce 20 EX | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-ONNX | 1.5B | no disponible | 75.0% (1-pass) / 85.0% (self-correct) | 80.0% (1-pass) / 85.0% (self-correct) | Apache 2.0 | Hugging Face |
| Defog SQLCoder-7B-2 | 7.0B | no disponible | 70.0% | 58.0% | no disponible | Hugging Face |
| Prem-1B-SQL | 1.3B | no disponible | 50.0% | 86.0% | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | 55.0% | 60.0% | Apache 2.0 | Hugging Face |
| OpenAI gpt-4o-mini | Cloud API | no disponible | 70.0% | 84.0% | Propietaria | API en la nube |

Frente a SQLCoder-7B-2, el modelo de slmagents obtiene mejor precisión de ejecución en ambos benchmarks con un tamaño 4.7 veces menor y ejecución en CPU. Frente a Prem-1B-SQL, el modelo de slmagents es superior en E-Commerce (75-85% frente a 50%) pero ligeramente inferior en Spider Dev (80-85% frente a 86%). Frente a gpt-4o-mini, el modelo local iguala o supera en E-Commerce y queda ligeramente por debajo en Spider Dev, con la ventaja de ejecutarse sin conexión y sin coste por token.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados (`verified: false` en el model-index); conviene reproducirlos antes de tomar decisiones de producción.
- El modelo solo soporta inglés; no se ha validado su rendimiento en otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar consultas sobre esquemas muy extensos.
- Riesgo de alucinación en nombres de tablas o columnas inexistentes, especialmente en esquemas grandes o ambiguos.
- La cuantización INT4 puede degradar ligeramente la precisión frente a la versión FP16 del modelo base (75% frente a 85% en E-Commerce en una pasada).
- No se menciona soporte de tool calling ni de agentes multi-paso; su uso en pipelines agénticos requeriría orquestación externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia que conviene revisar.
- El modelo está especializado exclusivamente en text-to-SQL; no es adecuado para tareas generales de generación de texto o código fuera de ese dominio.
- No se proporcionan datos sobre sesgos, toxicidad o comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-ONNX
- Modelo base: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Colección SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents
- Space de demostración: https://huggingface.co/spaces/slmagents/SLM-Agents
- Documentación: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
