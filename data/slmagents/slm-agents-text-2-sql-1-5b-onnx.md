# slmagents/slm-agents-text-2-sql-1.5b-onnx

## Resumen

SLMAgents Text2SQL-R1-1.5B ONNX es la version cuantizada a INT4 y empaquetada en formato ONNX Runtime GenAI del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por slmagents. Se trata de un modelo especializado en traduccion de lenguaje natural a SQL (text-to-SQL) pensado para ejecutarse integramente en CPU, sin GPU, en Windows, Linux y macOS. La ficha del modelo indica un tamano de pesos de 998 MB y una base Qwen2.5-Coder de 1,5B parametros, lo que lo situa en la categoria de small language models (SLM) para inferencia en el borde.

El modelo aborda uno de los cuellos de botella mas habituales en aplicaciones de datos: convertir preguntas de usuario en consultas SQL validas contra esquemas relacionales complejos (SQLite, PostgreSQL, MySQL, DuckDB). Incluye un modo de razonamiento con etiquetas think y mecanismos de auto-correccion, y sus resultados declarados por el autor alcanzan un 85 % de exactitud de ejecucion en Spider 1.0 Dev en configuracion zero-shot con self-correct y voting por ejecucion.

Su relevancia actual radica en la combinacion de precisión declarada y despliegue puramente local: el autor lo presenta como un modelo que iguala o supera en su banco de pruebas interno a modelos locales de mayor tamano y a APIs en la nube como gpt-4o-mini, manteniendo una huella de memoria inferior a 1 GB y sin dependencias de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder) con modo de razonamiento y auto-correccion |
| Parametros totales | 1,5B (modelo base: SLMAgents-Text2SQL-R1-1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (ONNX); familia completa disponible en GGUF (Q8_0) y MLX 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT4 en ONNX del checkpoint SLMAgents-Text2SQL-R1-1.5B, que a su vez deriva de Qwen2.5-Coder. La model card describe el uso de tecnicas de "weight-space programming" sobre la base, la inclusion de un modo de razonamiento R1 (etiquetas think), auto-correccion de consultas fallidas y decodificacion con voto por ejecucion en la variante completa. No se detalla la longitud de contexto ni la configuracion exacta de capas o dimensiones.

Segun la informacion del autor, el entrenamiento utiliza datos derivados de trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se indica el numero de tokens, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO. La model card detalla que los benchmarks se evalúan zero-shot sin fuga de datos, sobre un esquema de produccion de 15 tablas y sobre un subconjunto estratificado de Spider 1.0 Dev.

## Capacidades

- Generacion de consultas SQL a partir de esquema y pregunta en lenguaje natural, con soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Modo de razonamiento R1 con etiquetas think, orientado a preguntas complejas con multiples tablas y agregaciones.
- Auto-correccion: generacion y revision de consultas fallidas (variante Self-Correct).
- Voto por ejecucion (Exec-Vote) en la version completa, no en la version INT4 de una pasada.
- Manejo de esquemas relacionales con claves foraneas, valores NULL y agregaciones entre varias tablas.
- Integración mediante la libreria slm-text-to-sql y onnxruntime-genai, con API de Python para pasar esquema y pregunta.
- Capacidades conversacionales genericas de la base Qwen2.5-Coder, aunque el ajuste esta orientado a SQL.

## Casos de uso

- Asistente de consultas en produccion sobre bases PostgreSQL o MySQL: el modelo recibe el esquema y la pregunta del usuario y devuelve SQL ejecutable, lo que permite exponer un buscador en lenguaje natural sobre datos internos sin salida a la nube.
- Agente de auto-servicio analitico en herramientas de BI: se integra en un chat interno que traduce preguntas de negocio a consultas y las ejecuta contra el almacen, reduciendo la dependencia del equipo de datos.
- Analisis de datos en entornos de borde o aislados: al ejecutarse en CPU con menos de 1 GB de pesos, cabe en portatiles, contenedores sin GPU y equipos con restricciones de red, como entornos sanitarios o industriales.
- Validacion y generacion de SQL en pipelines de datos: el modelo puede generar migraciones de consulta o comprobaciones contra esquemas versionados en CI, usando la salida SQL como entrada para una suite de ejecucion.
- Copiloto interno para desarrolladores que trabajan con DuckDB o SQLite en pruebas: consultas exploratorias sobre ficheros locales sin levantar servicios adicionales.
- Deteccion previa de consultas problematicas: el modo de auto-correccion permite pedir una segunda pasada cuando el primer SQL falla al ejecutarse, util en un bucle de agente con un ejecutor de base de datos.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en la model card. La tabla compara la version ONNX INT4 de una pasada con otras variantes de la familia y con modelos de referencia. La columna "EX" es exactitud de ejecucion; "Valid SQL" es el porcentaje de consultas SQL ejecutables.

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4, 1-Pass) | 1,5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | 20,0 % | 1452 ms |
| OpenAI gpt-4o-mini | API nube | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

En los datos del model-index oficial del autor se declaran 85,0 % de exactitud de ejecucion y 100,0 % de SQL valido tanto en Spider 1.0 Dev (split validation) como en el banco E-Commerce 15 tablas; estos valores corresponden a la variante Self-Correct + Exec-Vote, no a la version ONNX de una pasada.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU. Peso en disco de 998 MB segun la model card (2,0 GB de repo en Hugging Face).
- GPU recomendadas: no requiere GPU. Funciona con CPU estandar de Windows, Linux y macOS.
- Cabe en GPU de consumo: si, aunque la version INT4 ONNX esta optimizada para CPU. Las variantes GGUF Q8_0 y MLX 8-bit de la familia pueden usarse en GPU con alrededor de 1,7 GB de memoria.
- Opciones de despliegue: onnxruntime-genai, paquete slm-text-to-sql, llama.cpp y Ollama (via variante GGUF), MLX (variante 8-bit) y transformers/vLLM/TGI/SGLang con los safetensors FP16 de la familia completa.
- Latencia y throughput: el autor reporta 2566 ms de latencia media por consulta en el banco E-Commerce para esta version ONNX INT4 de una pasada en CPU; la variante GGUF Q8_0 con Self-Correct va a 509 ms en el mismo banco. No se dan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX Spider Dev | Licencia | Despliegue |
|---|---:|---:|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B ONNX | 1,5B | no disponible | 80 % (variante ONNX, 1 pasada) | Apache 2.0 | ONNX Runtime GenAI en CPU |
| Defog SQLCoder-7B-2 | 7,0B | no disponible | 58 % | no disponible en esta ficha | GPU o CPU via GGUF |
| Prem-1B-SQL | 1,3B | no disponible | 86 % | no disponible en esta ficha | GGUF local |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | 60 % | Apache 2.0 (segun fuente base) | transformers, GGUF |

Las cifras de EX proceden del banco descrito por el autor (Spider Dev 100) y pueden no ser directamente comparables con evaluaciones publicas de terceros. El contexto no se indica en ninguno de los modelos de la comparativa segun la informacion disponible.

## Limitaciones y advertencias

- Sesgos y cobertura idiomatica: el modelo esta entrenado y etiquetado solo para ingles. No hay datos de rendimiento en castellano.
- Riesgo de alucinacion: la generacion de SQL sobre esquemas complejos puede producir columnas o relaciones inexistentes; el dato declarado de 100 % de SQL ejecutable corresponde a benchmarks concretos y no garantiza validez en otros esquemas.
- Dialectos SQL: la model card enumera SQLite, PostgreSQL, MySQL y DuckDB, pero los benchmarks reportados se ejecutan sobre SQLite; el rendimiento en los demas dialectos no se ha verificado de forma publica.
- Diferencia de precisión entre variantes: la cifra de 85 % EX se obtiene con Self-Correct + Exec-Vote; esta version ONNX de una pasada reporta 75 % EX en E-Commerce y 80 % en Spider Dev, lo que supone una diferencia sustancial.
- Latencia en CPU: la latencia reportada de 2,6 segundos por consulta en un esquema de 15 tablas limita su uso en escenarios interactivos de baja latencia.
- Contexto: no disponible; no se puede garantizar que esquemas extensos o preguntas con historial largo entren en la ventana.
- Licencia Apache 2.0: permite uso comercial sin restriccion, pero no hay datos sobre el tercer modelo base (Qwen2.5-Coder) en esta ficha, por lo que se recomienda verificar los terminos de la cadena de derivados de forma independiente.
- Resultados no verificados: el model-index del autor marca los resultados como no verificados y los bancos E-Commerce propios no son estandarizados.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-onnx
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion de la familia: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset de entrenamiento (SQaLe text-to-SQL): https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
