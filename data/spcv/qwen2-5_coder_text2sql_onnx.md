# spcv/qwen2.5_coder_text2sql_onnx

## Resumen

`spcv/qwen2.5_coder_text2sql_onnx` es una conversión a ONNX Runtime GenAI en cuantización INT4 del modelo `slmagents/SLMAgents-Text2SQL-R1-1.5B`, un modelo de 1.500 millones de parámetros especializado en traducción de lenguaje natural a SQL (text-to-SQL) y afinado para razonamiento con autocorrección. Lo publica el usuario `spcv` como réplica distribuible del paquete `slm-text-to-sql`, pensada para ejecutarse íntegramente en CPU sin GPU.

El modelo resuelve un problema muy concreto: generar consultas SQL ejecutables y correctas a partir de un esquema de base de datos y una pregunta en inglés, con un bucle de razonamiento y verificación que reduce los errores sintácticos y semánticos. Su relevancia radica en que, con solo 998 MB en INT4 y ejecución pura en CPU, el autor declara una precisión de ejecución del 85 % en Spider 1.0 Dev y en un benchmark propio de comercio electrónico de 15 tablas, compitiendo con modelos en la nube como `gpt-4o-mini` o `gpt-6-luna`.

La ficha se basa en la información pública de Hugging Face y en la model card del autor; los datos de rendimiento proceden del `model-index` declarado y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder), convertido a ONNX Runtime GenAI |
| Parametros totales | 1,5 B (modelo base `SLMAgents-Text2SQL-R1-1.5B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (ONNX); el modelo base ofrece también FP16 safetensors, GGUF Q8_0 y MLX 8-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería `onnxruntime-genai`); repositorio de 2,0 GB, artefacto INT4 de 998 MB |
| Pipeline | text-generation |
| Modelo base | `slmagents/SLMAgents-Text2SQL-R1-1.5B` (relación: quantized) |
| Datasets de entrenamiento | `trl-lab/SQaLe-text-to-SQL-dataset`, `xlangai/spider` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,5 B de parámetros heredado de la familia Qwen2.5-Coder, afinado específicamente para text-to-SQL mediante técnicas de razonamiento tipo R1 (etiquetas think) y autocorrección. La model card menciona además "weight-space programming" y una fase de ajuste sobre los datasets `SQaLe-text-to-SQL` y `Spider`, orientada a producir SQL válido y ejecutable sobre dialectos SQLite, PostgreSQL, MySQL y DuckDB.

Esta variante concreta es una cuantización INT4 exportada a ONNX Runtime GenAI, sin cambios en la arquitectura, pensada para inferencia en CPU. El autor describe dos modos de uso: una pasada greedy simple y un modo "Self-Correct + Exec-Vote" en el que el modelo genera, ejecuta y corrige la consulta antes de devolver el resultado; este último es el que alcanza las cifras máximas declaradas en los benchmarks.

## Capacidades

- Generación de consultas SQL a partir de esquema y pregunta en lenguaje natural (text-to-SQL / NL2SQL).
- Razonamiento con etiquetas think y autocorrección iterativa de la consulta generada.
- Soporte declarado de dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Modo de votación por ejecución (Exec-Vote) para seleccionar la consulta más fiable.
- Ejecución local en CPU con ONNX Runtime GenAI, sin dependencia de GPU ni de API en la nube.
- Integración mediante el paquete `slm-text-to-sql` (`pip install slm-text-to-sql`).
- Generación de texto conversacional básica (pipeline `text-generation`).
- No se declaran capacidades de visión, audio, tool calling ni agentes multi-paso fuera del bucle de autocorrección SQL.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo traduce preguntas de negocio en inglés a SQL ejecutable sobre esquemas SQLite, PostgreSQL o MySQL, lo que permite ofrecer un chat de datos sin exponer la base a servicios en la nube.
- Analítica embebida en aplicaciones de escritorio: con 998 MB en INT4 y ejecución en CPU, puede integrarse en herramientas locales (por ejemplo, visores de datos o IDEs) que necesiten generar consultas sin conexión.
- Automatización de informes y ETL: generar consultas de agregación multi-tabla a partir de descripciones en lenguaje natural para pipelines de extracción y transformación, aprovechando el modo de autocorrección para reducir errores de sintaxis.
- Entornos con requisitos de privacidad o air-gapped: al ejecutarse íntegramente en local, es adecuado para sectores regulados donde no se permite enviar esquemas ni datos a APIs externas.
- Prototipado de agentes de datos: el bucle de razonamiento y autocorrección sirve como componente de generación de SQL dentro de un agente mayor que valide y ejecute la consulta contra la base real.
- Educación y formación en SQL: el modelo puede mostrar consultas candidatas y corregirlas, útil en herramientas de aprendizaje que expliquen la traducción de una pregunta a SQL.
- Validación de esquemas en CI: generar consultas de prueba a partir de un esquema para comprobar que las tablas y columnas esperadas existen y que las consultas son ejecutables.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` y de la model card del autor; no están verificados de forma independiente. Las métricas se declaran como "Execution Accuracy (%)" y "Valid Executable SQL (%)".

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5 B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5 B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | 20,0 % | 1452 ms |
| OpenAI gpt-4o-mini | API en la nube | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0 B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8 B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2 B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1 B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3 B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5 B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

Nota: el `model-index` oficial de esta ficha declara 85,0 % de Execution Accuracy y 100,0 % de SQL válido tanto en Spider 1.0 Dev como en el benchmark de comercio electrónico de 15 tablas. La tabla anterior distingue además el resultado de la variante ONNX INT4 en pasada única (75,0 % / 100,0 % en el benchmark de comercio electrónico y 80,0 % / 97,0 % en Spider).

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal; el artefacto INT4 ocupa 998 MB y está pensado para ejecución en CPU. El repositorio completo pesa 2,0 GB.
- GPU recomendadas: no se especifican; el autor indica explícitamente "zero GPU required". En el ecosistema ONNX Runtime GenAI puede ejecutarse también sobre GPU, pero no hay datos de rendimiento publicados para ese caso.
- GPU de consumo: irrelevante para este formato; el modelo cabe en CPU estándar de escritorio.
- Opciones de despliegue: `onnxruntime-genai` con el paquete `slm-text-to-sql`, o directamente mediante ONNX Runtime GenAI en Windows, Linux y macOS. El modelo base está disponible en FP16 safetensors (para transformers, vLLM, SGLang, TGI), GGUF Q8_0 y MLX 8-bit.
- Latencia y throughput: el autor declara 2566 ms de latencia media por consulta en el benchmark de comercio electrónico para esta variante ONNX INT4 en CPU (pasada única), frente a 6624 ms del modelo base con Self-Correct + Exec-Vote y 509 ms de la variante GGUF Q8_0. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spcv/qwen2.5_coder_text2sql_onnx` (esta ficha) | 1,5 B | No disponible | 75,0 % EX en E-Commerce 20 (1 pasada); 85,0 % en model-index | Apache 2.0 | ONNX INT4 en HF, 36 descargas |
| `slmagents/SLMAgents-Text2SQL-R1-1.5B` (base) | 1,5 B | No disponible | 85,0 % EX con Self-Correct + Exec-Vote | Apache 2.0 | FP16 safetensors, GGUF, MLX en HF |
| Defog SQLCoder-7B-2 | 7,0 B | No disponible | 70,0 % EX E-Commerce, 58,0 % Spider Dev | No disponible en la información | GGUF Q4_K_M |
| Prem-1B-SQL | 1,3 B | No disponible | 50,0 % EX E-Commerce, 86,0 % Spider Dev | No disponible en la información | GGUF Q4_K_M |
| Qwen2.5-Coder-1.5B-Instruct (base sin afinado SQL) | 1,5 B | No disponible | 55,0 % EX E-Commerce, 60,0 % Spider Dev | Apache 2.0 | Múltiples formatos |
| OpenAI gpt-4o-mini | API | No disponible | 70,0 % EX E-Commerce, 84,0 % Spider Dev | Propietaria | API en la nube |

La ventaja de esta variante frente a los modelos de 7 B es el tamaño (998 MB frente a 4,1 GB) y la ejecución en CPU; frente a `Prem-1B-SQL`, el autor declara mejor rendimiento en el benchmark de comercio electrónico pero peor en Spider Dev.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; conviene reproducirlos en el propio esquema antes de tomar decisiones de producción.
- El modelo está orientado a inglés (`en`); no se declara soporte multilingüe.
- No se especifica la longitud de contexto; esquemas de base de datos muy grandes pueden exceder la ventana disponible.
- Riesgo de alucinación de columnas o tablas inexistentes, aunque el bucle de autocorrección y la validación por ejecución lo mitigan parcialmente.
- La cuantización INT4 reduce la precisión frente al modelo base en FP16: el autor reporta 75,0 % frente a 85,0 % en el benchmark de comercio electrónico en pasada única.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento (`xlangai/spider`, `trl-lab/SQaLe-text-to-SQL-dataset`) deben revisarse por separado.
- El repositorio tiene muy pocas descargas (36) y ningún "like"; es una conversión de terceros, no una publicación oficial de SLMAgents.
- El formato ONNX INT4 está atado a `onnxruntime-genai`; para otros runtimes conviene usar el modelo base en FP16 o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/spcv/qwen2.5_coder_text2sql_onnx
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación del autor: https://www.slmagents.ai/sql.html
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
