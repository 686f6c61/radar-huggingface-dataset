# slmagents/Text2SQL-R1-1.5B-MLX-8bit

## Resumen

El modelo `slmagents/Text2SQL-R1-1.5B-MLX-8bit` es la edición cuantizada a 8 bits en formato MLX de `slmagents/Text2SQL-R1-1.5B`, un modelo de lenguaje especializado en traducción de lenguaje natural a SQL (text-to-SQL) desarrollado por SLMAgents. Está pensado para ejecutarse localmente en Apple Silicon mediante `mlx-lm` y LM Studio (MLX), con un peso de aproximadamente 1,65 GB.

Se trata de un modelo de 1,5B parámetros derivado de Qwen2.5-Coder y ajustado con técnicas de razonamiento estilo R1, autoverificación y programación en espacio de pesos (weight-space programming). Su objetivo es generar consultas SQLite válidas y ejecutables a partir de un esquema de base de datos y una pregunta en lenguaje natural, cubriendo también dialectos PostgreSQL, MySQL y DuckDB según las etiquetas declaradas.

Su relevancia radica en que un modelo de tamaño reducido (1,5B) alcanza, según el autor, un 85,0% de exactitud de ejecución y un 100,0% de SQL ejecutable en Spider 1.0 Dev y en un benchmark propio de comercio electrónico de 15 tablas, superando en esas pruebas a modelos en la nube como GPT-4o-mini y a modelos específicos más grandes como SQLCoder-7B-2, todo ejecutándose de forma local en un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5-Coder), ajustado con razonamiento estilo R1 |
| Parametros totales | 1,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye además GGUF Q8_0, ONNX INT4 y pesos completos |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (8 bits), librería `mlx` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 (etiqueta `qwen2`, base Qwen2.5-Coder) y se ajusta específicamente para la tarea text-to-SQL. Según la model card, incorpora razonamiento estilo R1 (etiquetas think), autoverificación o self-correction y weight-space programming, lo que permite que el modelo razone sobre el esquema antes de emitir la consulta y corrija sus propias salidas.

Los datasets declarados en la model card son `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla el método exacto de cuantización a 8 bits ni el procedimiento de weight-space programming más allá de la mención en las etiquetas.

## Capacidades

- Generación de consultas SQL a partir de esquemas de base de datos y preguntas en lenguaje natural.
- Soporte declarado de dialectos SQLite, PostgreSQL, MySQL y DuckDB (la evaluación se realiza sobre SQLite).
- Razonamiento con etiquetas think antes de producir la consulta final.
- Autoverificación y corrección de errores en la generación de SQL (self-correction).
- Ejecución de consultas válidas: el autor reporta un 100% de SQL ejecutable en sus benchmarks.
- Capacidad conversacional básica (pipeline `text-generation`, etiqueta `conversational`).
- No se declara soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Asistentes de consulta a bases de datos locales: el modelo recibe el esquema y una pregunta del usuario y devuelve una consulta SQL ejecutable, útil para herramientas de análisis en macOS con Apple Silicon.
- Generación de SQL en pipelines de datos: puede integrarse en scripts de `mlx-lm` para transformar preguntas de negocio en consultas sobre SQLite, PostgreSQL, MySQL o DuckDB antes de ejecutarlas en un proceso posterior.
- Análisis de esquemas de producción: el benchmark propio de 15 tablas con claves foráneas no coincidentes y trampas con `NULL` sugiere su uso en entornos reales de comercio electrónico donde el esquema es complejo.
- Aplicaciones de BI embebidas: al ocupar 1,65 GB y ejecutarse en local, es adecuado para integrarse en herramientas de business intelligence que corren en portátiles Mac sin depender de APIs en la nube.
- Prototipado y educación: permite experimentar con text-to-SQL en local con coste cero de API y sin enviar datos sensibles a servicios externos.
- Automatización de informes: puede generar consultas de agregación multi-tabla a partir de preguntas en lenguaje natural para alimentar informes periódicos sobre bases de datos internas.
- Evaluación comparativa de dialectos: aunque la evaluación es sobre SQLite, las etiquetas indican soporte para otros dialectos, lo que permite usarlo como base en pruebas de portabilidad de consultas.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor del modelo (no verificados). La evaluación se realizó en modo zero-shot sobre dos suites de ejecución SQLite: Spider 1.0 Dev (subconjunto estratificado de 100 consultas) y un benchmark propio de comercio electrónico de 15 tablas (20 consultas).

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80,0% | 100,0% | 87,0% | 100,0% | 20,0% | 1452 ms |
| OpenAI gpt-4o-mini | Cloud API | 70,0% | 100,0% | 84,0% | 100,0% | 17,0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0% | 90,0% | 58,0% | 78,0% | 0,0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0% | 95,0% | 51,0% | 71,0% | 4,0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0% | 80,0% | 61,0% | 85,0% | 14,0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0% | 95,0% | 69,0% | 89,0% | 17,0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0% | 85,0% | 86,0% | 96,0% | 44,0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5B (868 MB) | 55,0% | 80,0% | 60,0% | 80,0% | 19,0% | 912 ms |

Para la variante MLX-8bit en modo de una sola pasada greedy, el autor reporta 75,0% de exactitud de ejecución en E-Commerce 20 y 80,0% en Spider Dev 100, con 602 ms de latencia media. La ficha oficial del modelo (model-index) declara 85,0% de exactitud de ejecución y 100,0% de SQL ejecutable en ambos benchmarks, valores que corresponden a la configuración con self-correction y votación por ejecución.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,65 GB para los pesos en 8 bits, más overhead de contexto y activaciones; en Apple Silicon se comparte con la memoria unificada del sistema.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con `mlx-lm` o LM Studio (MLX). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño reducido permite ejecutarlo en equipos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (librería oficial), LM Studio en modo MLX. La familia incluye alternativas GGUF (para llama.cpp/Ollama) y ONNX (CPU) si se necesita otro entorno.
- Latencia y throughput: el autor reporta 602 ms de latencia media por consulta en modo de una pasada greedy sobre el benchmark de comercio electrónico; no se proporcionan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit | 1,5B | no disponible | 80,0% (1 pasada) / 85,0% (self-correct) | Apache 2.0 | Hugging Face, formato MLX |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B | no disponible | 58,0% | no disponible en la información | Hugging Face, GGUF |
| Prem-1B-SQL (Q4_K_M) | 1,3B | no disponible | 86,0% | no disponible en la información | Hugging Face, GGUF |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5B | no disponible | 60,0% | Apache 2.0 (familia Qwen2.5-Coder) | Hugging Face |

Frente a SQLCoder-7B-2, el modelo de SLMAgents obtiene mejor exactitud de ejecución en Spider Dev 100 (80-85% frente a 58%) con menos de una cuarta parte de los parámetros. Frente a Prem-1B-SQL, el rendimiento en Spider es similar (80-85% frente a 86%), pero el modelo de SLMAgents muestra una ventaja clara en el benchmark de comercio electrónico de 15 tablas (75-85% frente a 50%). Frente al Qwen2.5-Coder-1.5B-Instruct base, el ajuste específico para text-to-SQL supone una mejora de 20-25 puntos en Spider Dev 100.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); conviene tratarlos con cautela.
- El modelo solo declara soporte de inglés; no se garantiza un buen rendimiento en preguntas o esquemas en castellano.
- La evaluación se realiza exclusivamente sobre SQLite; el soporte de PostgreSQL, MySQL y DuckDB aparece en las etiquetas pero no hay resultados de benchmarks para esos dialectos.
- La longitud de contexto no está documentada, lo que limita el tamaño máximo de esquema que se puede pasar en el prompt.
- El formato MLX está restringido a Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF u ONNX de la familia.
- Riesgo de alucinación en esquemas muy grandes o con nombres de columnas ambiguos; el autor recomienda usar self-correction y votación por ejecución para mitigarlo.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia más allá de Apache 2.0, que permite uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Colección Text2SQL-R1: https://huggingface.co/collections/slmagents
- Space de demostración: https://huggingface.co/spaces/slmagents/SLM-Agents
- Documentación: https://www.slmagents.ai/sql.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
