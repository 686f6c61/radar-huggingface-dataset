# slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit

## Resumen

SLMAgents-Text2SQL-R1-1.5B-MLX-8bit es la edicion cuantizada en 8 bits y formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje especializado en traduccion de lenguaje natural a SQL (text-to-SQL) desarrollado por slmagents. Esta construido sobre una base Qwen2.5-Coder de 1.5B parametros y ha sido ajustado especificamente para generar consultas SQL ejecutables a partir de esquemas de base de datos y preguntas en lenguaje natural.

El modelo esta disenado para ejecutarse localmente en Apple Silicon mediante la libreria mlx-lm y LM Studio, con un peso de aproximadamente 1.65 GB en cuantizacion 8-bit. Su propuesta de valor es ofrecer precision competitiva con modelos en la nube mucho mayores en tareas de generacion SQL, incluyendo razonamiento con etiquetas think y auto-correccion de errores.

La relevancia actual radica en que permite desplegar un asistente de consultas SQL en hardware de consumo (Mac con chip Apple) sin depender de APIs externas, con una tasa declarada del 85% de execution accuracy en Spider 1.0 Dev y 100% de SQL valido ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 / Qwen2.5-Coder base) |
| Parametros totales | 1.5B (aproximadamente, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); el modelo base ofrece tambien GGUF Q8_0 y ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct como base, una arquitectura transformer decoder-only densa de 1.5B parametros. Sobre esa base se ha realizado un ajuste especifico para text-to-SQL, con tecnicas que la model card describe como weight-space programming, razonamiento estilo R1 (con etiquetas think) y auto-correccion. El modelo genera cadenas de razonamiento antes de producir la consulta SQL final, lo que le permite detectar y corregir errores en la generacion.

Los datasets declarados para el entrenamiento son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. La model card menciona evaluacion zero-shot sin fuga de datos sobre Spider 1.0 Dev y un benchmark propio de comercio electronico con 15 tablas. No se proporcionan detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La cuantizacion a 8 bits en formato MLX se realizo sobre el modelo base slmagents/SLMAgents-Text2SQL-R1-1.5B.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y esquemas de base de datos, con soporte declarado para SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento con etiquetas think antes de emitir la consulta final, lo que permite cadenas de auto-correccion.
- Generacion de SQL valido y ejecutable en el 100% de los casos evaluados en Spider 1.0 Dev y en el benchmark de comercio electronico segun los datos del autor.
- Capacidad de trabajar con esquemas de produccion complejos (15 tablas, claves foraneas no coincidentes, trampas con NULL, agregaciones multi-tabla).
- Generacion de texto conversacional en ingles (pipeline text-generation).
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente de consultas SQL en local para analistas de datos: el modelo puede recibir un esquema y una pregunta en ingles y devolver SQL ejecutable, ejecutandose en un Mac con Apple Silicon sin enviar datos a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Generacion de SQL en pipelines de analitica de comercio electronico: con 85% de execution accuracy en un esquema de 15 tablas, puede integrarse como primer paso en un flujo de generacion de informes donde un humano revise la consulta antes de ejecutarla.
- Autocompletado de consultas en herramientas de BI: el modelo puede sugerir consultas SQL a partir de una pregunta en lenguaje natural sobre el esquema cargado, reduciendo el tiempo de escritura manual.
- Chatbot interno de base de datos: al soportar conversacion multi-turno (pipeline conversational), puede gestionar preguntas sucesivas sobre un mismo esquema, aunque la longitud de contexto no esta documentada.
- Generacion de consultas para SQLite embebido en aplicaciones de escritorio: el modelo cabe en 1.65 GB y puede distribuirse junto a una aplicacion macOS que consulte una base de datos local.
- Evaluacion y benchmarking de modelos text-to-SQL: al publicar resultados en Spider 1.0 Dev y en un benchmark propio, sirve como referencia para comparar modelos pequenos en tareas de generacion SQL.
- Prototipado rapido de interfaces NL2SQL en entornos de investigacion: la licencia Apache 2.0 permite uso comercial y modificacion, lo que facilita su incorporacion en proyectos academicos y productos derivados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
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

En Spider 1.0 Dev (evaluacion zero-shot SQLite), el modelo declara 85% de execution accuracy y 100% de SQL valido ejecutable. En el benchmark propio de comercio electronico con 15 tablas, declara 85% de execution accuracy y 100% de SQL valido. En modo 1-pass greedy sobre MLX 8-bit, los valores bajan a 75% en comercio electronico y 80% en Spider.

## Requisitos de hardware

- VRAM / memoria unificada estimada: aproximadamente 1.65 GB en cuantizacion 8-bit MLX, segun la model card.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX y LM Studio. El modelo esta orientado especificamente a Apple Silicon.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon reciente. No esta pensado para GPUs NVIDIA; para esas plataformas existen las variantes GGUF y ONNX del mismo modelo base.
- Opciones de despliegue: mlx-lm (libreria Python), LM Studio en modo MLX. Las variantes del modelo base soportan GGUF (llama.cpp, Ollama) y ONNX (CPU puro).
- Latencia y throughput estimados: la model card reporta 602 ms de latencia media en modo 1-pass greedy sobre el benchmark de comercio electronico, y 6624 ms con la configuracion completa de self-correct y exec-vote. La variante GGUF Q8_0 reporta 509 ms en modo self-correct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit | 1.5B | No disponible | 85.0% (declarado) | Apache 2.0 | Hugging Face (MLX) |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B | No disponible | 58.0% (declarado por el autor) | No disponible en la informacion | Hugging Face (GGUF) |
| Prem-1B-SQL (Q4_K_M) | 1.3B | No disponible | 86.0% (declarado por el autor) | No disponible en la informacion | Hugging Face (GGUF) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | No disponible | 60.0% (declarado por el autor) | Apache 2.0 | Hugging Face |

La comparativa se basa en los datos declarados por el autor del modelo; no se dispone de verificacion independiente. Frente a SQLCoder-7B-2, el modelo de slmagents obtiene mejor execution accuracy en Spider pese a tener menos de la cuarta parte de parametros. Frente a Prem-1B-SQL, los resultados en Spider son similares (85% frente a 86%), pero SLMAgents supera claramente a Prem-1B-SQL en el benchmark de comercio electronico (85% frente a 50%). Frente a su base Qwen2.5-Coder-1.5B-Instruct, el ajuste text-to-SQL supone una mejora de 25 puntos en Spider.

## Limitaciones y advertencias

- El recuento de parametros de 1.5B procede del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los benchmarks son datos declarados por el autor y no han sido verificados de forma independiente; el benchmark de comercio electronico es propio del autor y podria estar sesgado hacia su modelo.
- El modelo solo soporta ingles; no hay capacidades multilingues declaradas.
- La longitud de contexto no esta documentada, lo que limita saber si puede manejar esquemas de base de datos muy extensos.
- Al ser un modelo especializado en text-to-SQL, su rendimiento fuera de esa tarea (generacion general, codigo no SQL, razonamiento general) no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en nombres de tablas o columnas cuando el esquema no se proporciona completo o es ambiguo; el 100% de SQL valido declarado no implica que la consulta sea semanticamente correcta.
- La cuantizacion 8-bit puede introducir degradacion respecto al modelo base en casos limite; en modo 1-pass greedy la accuracy baja del 85% al 75-80% en los benchmarks declarados.
- Requiere Apple Silicon para la variante MLX; en otras plataformas debe usarse la variante GGUF u ONNX del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Spider y SQaLe) si se redistribuye el modelo derivado.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Space de demostracion: https://huggingface.co/spaces/slmagents/SLM-Agents
- Playground SQLite: https://huggingface.co/spaces/slmagents/SLMAgents-Text2SQL-R1-1.5B-Playground
- Documentacion: https://www.slmagents.ai/sql.html
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
