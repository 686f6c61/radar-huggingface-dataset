# slmagents/Text2SQL-R1-1.5B-MLX-8bit

## Resumen

SLMAgents-Text2SQL-R1-1.5B-MLX-8bit es la edicion cuantizada a 8 bits en formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por slmagents. Se trata de un modelo de lenguaje especializado en traduccion de lenguaje natural a SQL (Text-to-SQL / NL2SQL), construido sobre la arquitectura Qwen2 (derivado de Qwen2.5-Coder) con aproximadamente 1.5B de parametros. Su proposito es convertir preguntas en lenguaje natural y esquemas de bases de datos en consultas SQL ejecutables, con soporte declarado para SQLite, PostgreSQL, MySQL y DuckDB.

La relevancia de esta variante concreta radica en su enfoque en Apple Silicon: los pesos estan en formato MLX cuantizado a 8 bits, pensados para ejecutarse localmente con `mlx-lm` y LM Studio (MLX) en equipos Mac. El autor declara un rendimiento de 85.0% de Execution Accuracy y 100.0% de SQL valido en Spider 1.0 Dev y en un benchmark propio de comercio electronico de 15 tablas, compitiendo segun sus mediciones con modelos en la nube como gpt-4o-mini y con SQLCoder-7B-2. Incluye tecnicas de razonamiento y autocorreccion heredadas de la familia R1, y etiquetas think en la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-Coder), cuantizacion MLX 8-bit |
| Parametros totales | 1.5B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); la familia incluye tambien GGUF Q8_0, ONNX INT4 y otros formatos en repositorios separados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); tamano del repo 3.3 GB, peso declarado 1.65 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, en concreto sobre una variante de Qwen2.5-Coder de 1.5B parametros. Esta edicion es una cuantizacion a 8 bits en formato MLX del checkpoint original SLMAgents-Text2SQL-R1-1.5B, orientada a inferencia local en Apple Silicon. Los tags del repositorio mencionan tecnicas de "weight-space programming" (programacion en espacio de pesos) y "self-correction" (autocorreccion), asi como un enfoque de razonamiento tipo R1 con etiquetas think.

Los datasets citados en la model card son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se proporcionan detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor declara evaluacion zero-shot con "zero data leakage" sobre dos suites de ejecucion SQLite: el subconjunto estratificado Spider 1.0 Dev (100 consultas, seed=42) y un benchmark propio de comercio electronico con 15 tablas normalizadas, claves foraneas no coincidentes, trampas con NULL y agregaciones multi-tabla.

## Capacidades

- Generacion de consultas SQL a partir de esquemas de base de datos y preguntas en lenguaje natural.
- Razonamiento con etiquetas think (modo de razonamiento tipo R1) y autocorreccion de consultas.
- Soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Generacion de SQL valido y ejecutable (el autor declara 100% de SQL valido en sus benchmarks).
- Capacidad conversacional y de generacion de texto (pipeline text-generation).
- Orientado a agentes y flujos agenticos (tags agentic-ai, database).
- Ejecucion local en Apple Silicon mediante MLX (edge-ai, local-llm).
- No se declaran capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistentes de consulta a bases de datos internas: el modelo traduce preguntas de usuarios de negocio a SQL ejecutable sobre esquemas conocidos, reduciendo la dependencia de analistas para consultas repetitivas.
- Analitica self-service en comercio electronico: con esquemas de 15 tablas y agregaciones multi-tabla (escenario del benchmark propio del autor), permite generar informes ad hoc sobre ventas, pedidos y clientes.
- Integracion en pipelines de datos y ETL: generacion asistida de consultas SQL para transformaciones o validaciones en SQLite, PostgreSQL, MySQL o DuckDB dentro de herramientas internas.
- Agentes de base de datos con autocorreccion: el modelo puede generar una consulta, ejecutarla y corregirla ante errores, util en entornos donde la validacion por ejecucion esta disponible.
- Despliegue local en Mac para desarrollo y prototipado: gracias al formato MLX 8-bit y al tamano reducido (1.65 GB declarados), se puede ejecutar en portatiles Apple Silicon sin depender de APIs en la nube, util para entornos con requisitos de privacidad.
- Educacion y formacion en SQL: sirve como tutor local que convierte enunciados en consultas, mostrando el razonamiento intermedio con etiquetas think para explicar el proceso.
- Automatizacion de informes bajo demanda: integrado en un bot o CLI que recibe preguntas en lenguaje natural y devuelve resultados de consultas sobre una base de datos de solo lectura.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Evaluacion zero-shot sobre ejecucion SQLite.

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

Notas: la fila correspondiente a esta edicion MLX-8bit en modo 1-Pass Greedy reporta 75.0% EX en E-Commerce 20 y 80.0% EX en Spider Dev 100 (602 ms de latencia media). La cifra de 85.0% EX / 100.0% SQL valido en el model-index corresponde al resultado del modelo con Self-Correct + Exec-Vote. El autor tambien declara 80.0% Spider EX en una pasada greedy unica de 520 ms.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 1.65 GB para los pesos en 8 bits (dato declarado por el autor); la memoria total necesaria sera mayor por el contexto y el runtime, aunque no se especifica.
- Diseno especifico para Apple Silicon (formatos MLX), ejecutable en Macs con chip M-series mediante `mlx-lm` o LM Studio (MLX).
- No es un formato nativo para GPUs NVIDIA/AMD; para esos entornos el autor ofrece variantes GGUF (Q8_0) y ONNX (INT4).
- Cabe holgadamente en GPU consumer con al menos 4 GB de memoria si se dispone de una variante compatible (GGUF/ONNX); para MLX, en cualquier Mac con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor), LM Studio (MLX); para otras plataformas, las variantes GGUF (llama.cpp/Ollama compatibles) y ONNX.
- Latencia declarada: 602 ms de media en E-Commerce 20 en modo 1-Pass Greedy para MLX-8bit; 520 ms en una pasada greedy para Spider. No se proporcionan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit | 1.5B | No disponible | 80.0% (1-pass) / 85.0% (self-correct) | Apache 2.0 | Hugging Face (MLX) |
| Prem-1B-SQL (Q4_K_M) | 1.3B | No disponible | 86.0% | No disponible en la informacion | Hugging Face (GGUF) |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B | No disponible | 58.0% | No disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B | No disponible | 60.0% | No disponible en la informacion | Hugging Face |
| OpenAI gpt-4o-mini | Cloud API | No disponible | 84.0% | Propietaria | API en la nube |

El modelo destaca por su tamano reducido y su ejecucion local en Apple Silicon, con un rendimiento en Spider comparable o superior a modelos mas grandes como SQLCoder-7B-2 y a bases generalistas de 1.5B como Qwen2.5-Coder-1.5B-Instruct. Prem-1B-SQL obtiene un EX ligeramente superior en Spider (86.0%) pero un rendimiento inferior en el benchmark de comercio electronico (50.0% frente a 75.0% en modo 1-pass).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; deben interpretarse con cautela.
- El modelo esta especializado en Text-to-SQL en ingles; no se declara soporte multilingue ni de otros idiomas.
- La longitud de contexto no esta documentada, lo que limita la planificacion para esquemas de base de datos muy grandes.
- Riesgo de alucinacion en nombres de tablas, columnas o funciones SQL cuando el esquema no se proporciona de forma completa o precisa.
- La cuantizacion a 8 bits puede introducir degradacion respecto al checkpoint original; el autor reporta 75.0% frente a 85.0% EX en E-Commerce 20 en modo 1-pass frente a self-correct.
- El formato MLX esta restringido a Apple Silicon; en otros entornos hay que usar las variantes GGUF u ONNX del mismo autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen2.5-Coder) si se redistribuye.
- La generacion incluye etiquetas think que deben eliminarse del resultado antes de ejecutar el SQL en produccion.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los dos benchmarks citados.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion de la familia: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
