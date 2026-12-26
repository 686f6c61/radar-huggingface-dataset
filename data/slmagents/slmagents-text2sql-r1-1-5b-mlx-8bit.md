# slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit

## Resumen
SLMAgents-Text2SQL-R1-1.5B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje especializado en generacion de consultas SQL a partir de lenguaje natural (text-to-SQL / NL2SQL) desarrollado por slmagents y disenado para ejecutarse localmente en Apple Silicon mediante `mlx-lm` y LM Studio con backend MLX.
Parte de una base Qwen2.5-Coder-1.5B afinada y sometida a programacion en el espacio de pesos (weight-space programming), con capacidad de razonamiento estilo R1 y auto-correccion. El problema que resuelve es la traduccion fiable de preguntas en ingles sobre un esquema de base de datos a SQL ejecutable para SQLite, PostgreSQL, MySQL y DuckDB, incluso en esquemas de produccion con decenas de tablas y claves foraneas no coincidentes.
El repo ocupa 3,3 GB, la model card declara 1.65 GB de pesos en 8 bits, y el autor reporta un 85,0% de exactitud de ejecucion (EX) y un 100,0% de SQL valido tanto en Spider 1.0 Dev como en un benchmark propio de e-commerce de 15 tablas, con un tiempo de inferencia de un solo pase de 520 ms (greedy) en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5-Coder, cuantizado a 8 bits (MLX) |
| Parametros totales | 1.5B (declarados por el autor, sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX 8-bit); la familia incluye GGUF Q8_0 y ONNX INT4 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 1.65 GB |
| Libreria / runtime | mLX (`mlx-lm`), LM Studio (MLX) |
| Modelo base | slmagents/SLMAgents-Text2SQL-R1-1.5B (relacion: quantized) |
| Datasets de entrenamiento/afinado | trl-lab/SQaLe-text-to-SQL-dataset, xlangai/spider |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only v0,103basado en Qwen2.5-Coder-1.5B al que se ha aplicado un proceso de post-entrenamiento descrito por el autor como "weight-space programming", con especializacion en text-to-SQL y un modo de razonamiento y auto-correccion (etiquetas think) similar a los modelos de la familia R1. La version publicada en este repositorio es una cuantizacion a 8 bits realizada con MLX para Apple Silicon, manteniendo el comportamiento del modelo original.

Los datos de ajuste declarados son el dataset SQaLe-text-to-SQL (varios dialectos SQL) y el conjunto Spider (xlangai/spider). El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card destaca que la familia entrega pesos completos standalone (sin adaptadores externos) y que los benchmarks se han evaluado zero-shot con ejecucion real sobre SQLite. En la seccion de benchmarks el autor describe una estrategia de "Self-Correct + Exec-Vote" (auto-correccion mas votacion por ejecucion) que mejora el 1-pase greedy (75% en e-commerce, 80% en Spider) hasta 85% en ambos.

## Capacidades
- Generacion de SQL ejecutable para SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento multi-paso con etiquetas think (estilo R1) en modelos derivados de la familia.
- Auto-correccion y estrategia de ejecucion con voto (Exec-Vote) segun la model card.
- Generacion de codigo y consultas complejas (base Qwen2.5-Coder).
- Conversacional con plantilla de chat Qwen (`apply_chat_template`).
- Soporte de tool calling / function calling: no disponible en la model card (los tags no lo indican).
- Soporte de agentes multi-paso: no disponible explicitamente (tags indican "agentic-ai" y "reasoning").
- Multilingue: solo ingles declarado (pipeline de generacion en ingles).
- Capacidades especiales: ocho adaptaciones para Apple Silicon (MLX), auto-correccion y modo de razonamiento R1.

## Casos de uso
- **Generacion de SQL en produccion sobre esquemas grandes**: el benchmark propio de 15 tablas y claves foraneas no coincidentes con 85% EX y 100% SQL valido valida su uso para generar consultas en backends e-commerce y analitica interna a partir de lenguaje natural.
- **Asistentes de BI (Copilot de datos)**: integrar el modelo en un asistente de consulta en lenguaje natural sobre SQLite/PostgreSQL/MySQL para dar acceso a usuarios no tecnicos, con dialecto configurable por sistema.
- **Pipelines de migracion de consultas entre dialectos**: traducir consultas entre SQLite, PostgreSQL, MySQL y DuckDB usando el modelo como traductor con definicion de esquema en el prompt.
- **Auto-correccion de SQL invalido**: el modelo puede reparar consultas que fallan en ejecucion y devolver SQL valido, aprovechando la estrategia Self-Correct + Exec-Vote que reporta el autor.
- **Ejecucion en local en Apple Silicon**: para desarrolladores con Mac que quieren ejecutar un asistente SQL sin salida de datos a la nube, usando `mlx-lm` o LM Studio (MLX) con 1.65 GB de pesos.
- **Agentes de base de datos en edge/portatiles**: con 1.65 GB de huella y 520 ms de un pase greedy, cabe en portatiles Apple Silicon y en pipelines con restricciones de latencia moderadas.
- **Fine-tuning posterior para dominios verticales**: la base Apache 2.0 y el modelo base Qwen2.5-Coder permiten ajuste sobre esquemas propios sin restricciones de licencia.
- **Benchmark interno de text-to-SQL**: como baseline local contra APIs de pago (model card reporta superar a gpt-4o-mini, gpt-6-luna y SQLCoder-7B-2 en EX sobre e-commerce y Spider).

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (sin verificar):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Com) |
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

Notas: los benchmarks se ejecutaron zero-shot con ejecucion real en SQLite; Spider Dev 100 es un subconjunto estratificado de 100 consultas sobre 19 bases SQLite (seed=42). El autor declara que la variante Self-Correct + Exec-Vote requiere mas pasos (6624 ms) que el 1-Pass Greedy (602 ms en MLX 8-bit). El resultado "85% EX / 100% SQL valido" del repo corresponde a la configuracion 1-Pass? Segun la model card: 85% Self-Correct+Exec-Vote y 80% Spider EX en un pase greedy. El model-index declara 85/100 en ambas suites como metrica global.

## Requisitos de hardware
- **VRAM estimada**: pesos de 1.65 GB en 8 bits; sumando overhead de runtime MLX se recomienda entorno a 2-3 GB de memoria unificada para el pase de inferencia; con el modo Self-Correct + Exec-Vote (varias generaciones por consulta) el pico puede aumentar.
- **GPU recomendadas**: Apple Silicon (M1/M2/M3/M4 con al menos 8 GB de memoria unificada); no es el formato adecuado para GPUs NVIDIA/AMD (se requeriria GGUF o safetensors originales).
- **Cabe en consumer GPU**: si, en Apple Silicon de gama base; en GPUs consumer NVIDIA habria que usar la variante GGUF (Q8_0 ~1.65 GB).
- **Opciones de despliegue**: `mlx-lm` (recomendado en Apple Silicon) y LM Studio con backend MLX; para otros entornos, las variantes GGUF (llama.cpp, Ollama) y ONNX (CPU, INT4).
- **Latencia y throughput**: 520 ms por consulta en un pase greedy (Spider EX 80%), 602 ms de media en E-Commerce 20 con un pase greedy y 6624 ms con la estrategia Self-Correct + Exec-Vote; medido en Apple Silicon segun el autor. Throughput en tokens/s no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Dialectos SQL | Spider EX | E-Commerce EX | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B (MLX 8-bit) | 1.5B / 1.65 GB | SQLite, PostgreSQL, MySQL, DuckDB | 85% (declarado) | 85% (declarado) | Apache 2.0 | HF (este repo) |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B / 4.1 GB | PostgreSQL (principal) | 58% (en la tabla) | 70% | Licencia propietaria (Defog) | HF |
| Prem-1B-SQL (Q4_K_M) | 1.3B / 873 MB | SQLite | 86% (en la tabla) | 50% | Apache 2.0 | HF |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B / 868 MB | Generico (no especializado) | 60% | 55% | Apache 2.0 | HF |

Notas: los valores de los comparadores proceden de la tabla publicada por el autor en esta misma model card (evaluacion 1-pase o segun el modelo), y no deben interpretarse como resultados independientes. No se han encontrado otros benchmarks publicados de forma independiente para SLMAgents Text2SQL-R1-1.5B.

## Limitaciones y advertencias
- **Idioma**: solo ingles (`language: en`). Las preguntas en castellano u otros idiomas pueden degradar la exactitud.
- **Alucinacion SQL**: aunque el 100% de SQL valido declarado es alto, el 85% EX implica que ~15% de consultas generan resultados incorrectos aunque ejecuten sin error; es imprescindible validar con ejecucion y tests en produccion.
- **Esquemas complejos**: la model card reporta 75-85% en un benchmark de 15 tablas; esquemas mas grandes o con ambiguedades pueden caer por debajo.
- **Metricas no verificadas**: los resultados del model-index y de la model card son declarados por el autor (`verified: false`) y no hay evaluacion independiente publicada.
- **Cuantizacion y perdida de calidad**: la cuantizacion MLX 8-bit reduce ligeramente el rendimiento frente al modelo original (75% vs 85% en E-Commerce EX en modo 1-pase; 80% vs 85% en Spider en modo Self-Correct).
- **Plataforma**: formato MLX solo ejecutable en Apple Silicon; para otros entornos hay que usar el modelo base o la variante GGUF/ONNX.
- **Longitud de contexto**: no disponible; no se garantiza el manejo de esquemas muy largos ni de conversaciones multi-turno extensas.
- **Tool calling / agentes**: no documentado en la model card; no asumir soporte de funciones/agente hasta verificacion.
- **Licencia**: Apache 2.0 permite uso comercial con atribucion; revisar terminos de los modelos y datasets base (Qwen2.5-Coder, Spider) si se redistribuye.
- **Estado del repo**: 53 descargas, 0 likes en el momento de la ficha (actualizado el 23-12-2026), lo que sugiere adopcion temprana y poca validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe-text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
