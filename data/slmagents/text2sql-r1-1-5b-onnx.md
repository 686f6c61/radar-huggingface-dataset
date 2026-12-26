# slmagents/Text2SQL-R1-1.5B-ONNX

## Resumen

SLMAgents Text2SQL-R1-1.5B-ONNX es la edición cuantizada en INT4 y empaquetada para ONNX Runtime GenAI de SLMAgents Text2SQL-R1-1.5B, un modelo de lenguaje especializado en traducción de lenguaje natural a SQL (text-to-SQL) desarrollado por slmagents. Deriva de Qwen2.5-Coder-1.5B y se distribuye con pesos ONNX de 998 MB para ejecución íntegra en CPU, sin necesidad de GPU, mediante la librería `onnxruntime-genai` y el paquete `slm-text-to-sql`.

El modelo está afinado específicamente para generar consultas SQL ejecutables sobre esquemas de bases de datos relacionales (SQLite, PostgreSQL, MySQL y DuckDB), con soporte de razonamiento, autocorrección y "weight-space programming" según los tags y la model card. Su interés actual radica en que, con solo 1,5 B de parámetros y en formato INT4 para CPU, el autor declara una precisión de ejecución del 85 % en Spider 1.0 Dev y del 85 % en su benchmark propio de comercio electrónico de 15 tablas (con autocorrección y votación por ejecución), compitiendo con modelos en la nube como gpt-4o-mini o SQLCoder-7B-2.

La ficha describe la variante ONNX INT4, aunque la model card incluye resultados de toda la familia (safetensors FP16, GGUF Q8_0, MLX 8-bit y ONNX INT4) para contextualizar el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B), con fine-tuning específico para text-to-SQL y razonamiento |
| Parametros totales | 1,5 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (edición ONNX descrita); la familia incluye FP16 safetensors, GGUF Q8_0 y MLX 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai); repo de 2,0 GB, pesos INT4 de 998 MB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 1,5 B de parámetros basado en Qwen2.5-Coder-1.5B, según la model card y los tags. Sobre esa base se aplicó un proceso de fine-tuning orientado a text-to-SQL con conjuntos de datos declarados: `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. Los tags indican el uso de técnicas de razonamiento tipo R1, autocorrección y "weight-space programming", aunque la model card no detalla hiperparámetros, número de tokens de entrenamiento ni si hubo RLHF o DPO.

La variante descrita aquí es una cuantización INT4 exportada a ONNX para ONNX Runtime GenAI, pensada para inferencia en CPU. El autor documenta dos modos de evaluación: una pasada greedy y un modo con autocorrección y votación por ejecución (Exec-Vote) que mejora la precisión a costa de mayor latencia.

## Capacidades

- Generación de consultas SQL a partir de esquemas y preguntas en lenguaje natural.
- Soporte declarado de dialectos SQLite, PostgreSQL, MySQL y DuckDB (según tags).
- Razonamiento y autocorrección en la generación de SQL (modo Self-Correct + Exec-Vote).
- Generación de SQL válida y ejecutable (el autor declara hasta un 100 % de SQL válido en varios escenarios).
- Conversación multi-turno básica (pipeline text-generation, tag `conversational`).
- Ejecución local en CPU sin GPU (formato INT4 ONNX).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Asistentes de consulta sobre bases de datos internas en CPU**: integrar el modelo en una aplicación de escritorio o servidor sin GPU para traducir preguntas de negocio a SQL ejecutable sobre SQLite o PostgreSQL, aprovechando el paquete `slm-text-to-sql` y ONNX Runtime GenAI.
- **Automatización de informes y paneles**: generar consultas de agregación multi-tabla (por ejemplo, pedidos por cliente o ingresos por estado) a partir de esquemas normalizados, escenario en el que el autor reporta un 100 % de SQL válido.
- **Herramientas de BI embebidas en aplicaciones locales**: dado el tamaño de 998 MB y la ejecución en CPU, el modelo puede distribuirse dentro de aplicaciones de escritorio para usuarios que consultan sus propias bases de datos sin conectividad.
- **Procesamiento en el borde (edge)**: despliegue en equipos Windows, Linux o macOS estándar sin aceleración, según la model card, para tareas de generación de SQL en entornos con recursos limitados.
- **Asistencia a desarrolladores de bases de datos**: generar SQL sobre esquemas de producción de 15 tablas con claves foráneas no coincidentes y valores NULL, el escenario del benchmark del autor.
- **Pipelines de analítica con ejecución previa**: usar el modo Self-Correct + Exec-Vote para validar consultas ejecutándolas contra la base de datos antes de devolverlas, reduciendo errores de sintaxis en entornos de producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en su model-index y en la model card. Se muestran los resultados de la familia y modelos comparables:

| Modelo | Params / Tamaño | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia E-Com |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass) | 1,5 B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| **SLMAgents Text2SQL-R1-1.5B-ONNX (INT4 1-Pass)** | **1,5 B (998 MB)** | **75,0 %** | **100,0 %** | **80,0 %** | **97,0 %** | **44,0 %** | **2566 ms** |
| OpenAI gpt-4o-mini | Cloud API | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0 B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Phi-3.5-mini-instruct (4-bit) | 3,8 B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Llama-3.2-3B-Instruct (4-bit) | 3,2 B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1 B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3 B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5 B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

Nota: los valores del model-index oficial para este repo ONNX son 85 % de ejecución y 100 % de SQL válido en ambos conjuntos, mientras que la tabla de la model card reporta 75 % y 80 % para la variante ONNX en modo de una pasada. La model card indica que la diferencia corresponde al modo Self-Correct + Exec-Vote.

## Requisitos de hardware

- **VRAM**: 0 GB; el modelo está diseñado para ejecución en CPU. Los pesos ONNX INT4 ocupan 998 MB y el repositorio completo, 2,0 GB.
- **GPU**: no requerida. No se documentan requisitos de GPU en la información disponible.
- **CPU**: funciona en CPUs estándar de Windows, Linux y macOS según la model card; la latencia media reportada es de 2566 ms en el benchmark de comercio electrónico.
- **Despliegue**: ONNX Runtime GenAI (`onnxruntime-genai`) y el paquete `slm-text-to-sql`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato ONNX.
- **Rendimiento**: latencia media de 2566 ms en E-Commerce 20 (1 pasada); 6624 ms con Self-Correct + Exec-Vote en la versión completa. No se reporta throughput (tokens/s).

## Comparativa con modelos similares

| Aspecto | SLMAgents Text2SQL-R1-1.5B-ONNX | Qwen2.5-Coder-1.5B-Instruct | Prem-1B-SQL | SQLCoder-7B-2 |
|---|---|---|---|---|
| Parámetros | 1,5 B | 1,5 B | 1,3 B | 7,0 B |
| Formato | ONNX INT4 (998 MB) | Múltiples (868 MB en 4-bit) | GGUF Q4_K_M (873 MB) | GGUF Q4_K_M (4,1 GB) |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en la información | No disponible en la información |
| Especialización | Text-to-SQL con razonamiento y autocorrección | Modelo de código general | Text-to-SQL | Text-to-SQL |
| Ejecución en CPU | Sí (diseño principal) | Sí | Sí | Sí, con mayor huella |
| E-Commerce 20 EX | 75 % (1 pasada) / 85 % (Self-Correct) | 55 % | 50 % | 70 % |
| Spider Dev 100 EX | 80 % (1 pasada) / 85 % (Self-Correct) | 60 % | 86 % | 58 % |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y están marcados como `verified: false`; no hay evaluación independiente en la información disponible.
- El modelo está especializado exclusivamente en text-to-SQL y generación de texto; no se documentan capacidades generales de razonamiento, visión, audio o agentes.
- Idioma soportado: únicamente inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible en la información proporcionada.
- La model card reporta resultados distintos entre el model-index (85 %/100 %) y la tabla comparativa para la variante ONNX (75 %/80 %); conviene verificar el modo de inferencia empleado.
- La cuantización INT4 puede degradar la precisión respecto al modelo FP16; la latencia en CPU (2566 ms por consulta en el modo de una pasada) puede ser limitante para aplicaciones interactivas de alta concurrencia.
- Riesgo de alucinación en esquemas complejos no evaluado explícitamente; el autor reporta un 100 % de SQL válido, pero la precisión de ejecución es del 75-85 %.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen2.5-Coder) y de los datasets utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-ONNX
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
