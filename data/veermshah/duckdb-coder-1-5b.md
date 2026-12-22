# veermshah/duckdb-coder-1.5b

## Resumen

DuckDB-Coder 1.5B es un adaptador QLoRA publicado por el usuario veermshah que especializa el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct en la generacion de consultas SQL para el dialecto de DuckDB a partir de lenguaje natural. El problema que aborda es concreto: DuckDB tiene un dialecto propio (tipos list y struct, clausula `QUALIFY`, `EXCLUDE`/`REPLACE`, `GROUP BY ALL`, etc.) que los modelos genericos de text-to-SQL resuelven mal, y este adaptador ajusta un modelo de codigo pequeno para ese dialecto concreto.

El adaptador se entrena sobre el dataset motherduckdb/duckdb-text2sql-25k (24.695 ejemplos, 300 reservados para evaluacion) con QLoRA de 4 bits en NF4. El resultado es un adaptador de unos 35 MB que, junto al modelo base de 1.5B parametros, cabe comodamente en una GPU de consumo. Segun la model card, mejora la exactitud de ejecucion en el benchmark DuckDB-NSQL de 36,8% a 60,3% respecto al modelo base, una ganancia absoluta de 23,5 puntos.

Es relevante ahora porque demuestra que un ajuste fino barato y ligero sobre un modelo pequeno puede especializarse en un dialecto SQL poco cubierto por los modelos generalistas, con un coste de entrenamiento de unas 2 horas y 23 minutos en una sola GPU de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct), con adaptador LoRA |
| Parametros totales | 1.5B en el modelo base; adaptador LoRA de ~35 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para entrenamiento; el adaptador se distribuye en safetensors y se carga sobre el base en bf16 o cuantizado |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA-4.0 (heredada del dataset de entrenamiento); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros orientado a codigo. El ajuste se realiza con QLoRA en 4 bits NF4 con doble cuantizacion y computo en bf16. La configuracion LoRA usa r=16, alpha=32 y dropout de 0,05, con adaptadores en las proyecciones q/k/v/o y gate/up/down. El optimizador es paged_adamw_8bit con learning rate 2e-4, schedule coseno y 40 pasos de warmup. El batch efectivo es de 32 (8 x 4 de acumulacion de gradiente) con longitud maxima de secuencia de 1024 tokens, y la perdida se calcula solo sobre los tokens de completacion (los tokens del prompt se enmascaran).

Se entrena durante 2 epocas sobre 24.695 ejemplos del dataset motherduckdb/duckdb-text2sql-25k, con 300 ejemplos reservados para evaluacion. La perdida final de entrenamiento es 0,302 y la exactitud de tokens en held-out es del 92,7% (eval loss 0,258). El entrenamiento completo se ejecuto en una unica NVIDIA RTX 5070 Ti de 16 GB (Blackwell, sm_120) en aproximadamente 2 horas y 23 minutos, con PyTorch 2.11 (CUDA 12.8), transformers 5.27, trl 1.20, peft 0.22 y bitsandbytes 0.51. La evaluacion se hizo con duckdb 2.0.1 y sqlglot 30.41.

## Capacidades

- Generacion de consultas DuckDB SQL a partir de lenguaje natural y, opcionalmente, un esquema de tablas.
- Salida restringida a una unica consulta SQL, sin explicaciones, cuando se usa el prompt de sistema recomendado.
- Manejo del dialecto DuckDB: tipos list y struct, clausula `QUALIFY`, `EXCLUDE`/`REPLACE` y `GROUP BY ALL`.
- Uso conversacional mediante la plantilla de chat heredada del modelo base.
- Ajuste opcional a un esquema proporcionado en el prompt (schema grounding).
- Solo ingles; no se documentan capacidades multilingues.

## Casos de uso

- Asistente de consultas sobre datos locales: un usuario formula una pregunta en lenguaje natural sobre un fichero Parquet o CSV cargado en DuckDB y el modelo genera la consulta SQL lista para ejecutar, aprovechando su especializacion en el dialecto.
- Generacion de SQL en cuadernos de analisis: integrado en un notebook o herramienta de BI para traducir preguntas de negocio a consultas analiticas con `GROUP BY ALL` o `QUALIFY`, sintaxis donde los modelos genericos fallan con frecuencia.
- Automatizacion de pipelines de datos: el modelo produce consultas candidatas que se validan y ejecutan en un entorno controlado, reduciendo el tiempo de escritura manual de transformaciones sobre tablas DuckDB.
- Educacion y onboarding de SQL: al devolver solo la consulta, sirve como generador de ejemplos para ensenar el dialecto DuckDB a partir de preguntas y esquemas dados.
- Prototipado de interfaces text-to-SQL: el adaptador de 35 MB sobre un modelo de 1.5B permite desplegar una demo de conversion de preguntas a SQL en una GPU de consumo o incluso en CPU cuantizado.
- Evaluacion comparativa de dialectos: como caso de estudio de ajuste fino ligero, sirve para medir cuanto gana un modelo pequeno al especializarse en un dialecto SQL concreto frente a su version base.

## Benchmarks y rendimiento

Exactitud de ejecucion en el benchmark DuckDB-NSQL (75 preguntas, 68 puntuadas; las 7 que requieren internet en vivo quedan excluidas). Decodificacion greedy y comparacion de conjuntos de resultados sin orden.

| Modelo | Exactitud de ejecucion |
|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 36,8% (25/68) |
| DuckDB-Coder-1.5B (este adaptador) | 60,3% (41/68) |

Ganancia absoluta de 23,5 puntos (+64% relativo) sobre el modelo base. La comprobacion de cordura con la consulta gold como prediccion da un 98,5%. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 ocupa aproximadamente 3 GB de pesos; con el adaptador (~35 MB) el total ronda los 3,2 GB. En cuantizacion de 4 bits el consumo baja a alrededor de 1 GB de pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM en bf16; el entrenamiento se realizo en una RTX 5070 Ti de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070, RTX 4090 o equivalentes; tambien en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con peft para cargar el adaptador (metodo documentado en la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador o convertirlo a GGUF, aunque estos flujos no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo (2 epocas sobre 24.695 ejemplos) tardo unas 2 horas y 23 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento DuckDB-NSQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckDB-Coder-1.5B | 1.5B + LoRA | no disponible | 60,3% exactitud de ejecucion | CC-BY-SA-4.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | 36,8% exactitud de ejecucion | Apache-2.0 | Hugging Face |
| NumbersStation/DuckDB-NSQL | no disponible en la informacion | no disponible | referencia del benchmark (no se reporta cifra en la informacion) | MIT / terminos del repo | GitHub |

La comparativa directa disponible es contra el modelo base, del que el adaptador mejora en 23,5 puntos absolutos. No se dispone de cifras de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (1.5B): resuelve bien consultas analiticas comunes, pero puede fallar en preguntas largas, con multiples joins o con anidamiento profundo.
- Antiguedad del dialecto: los datos de entrenamiento derivan de la documentacion de DuckDB v0.9.2, por lo que sintaxis muy reciente puede ser desconocida.
- Dependencia del esquema: la exactitud es mucho mayor cuando se proporciona el esquema; sin el, el modelo adivina nombres de tablas y columnas.
- Riesgo de alucinacion: puede inventar tablas, columnas o funciones inexistentes en el esquema real.
- Seguridad: nunca ejecutar SQL generado a partir de entradas no confiables sin sandbox o permisos restringidos; tratar la salida como borrador, no como comando fiable.
- Solo ingles; no hay soporte documentado para otros idiomas.
- Licencia CC-BY-SA-4.0 heredada del dataset: impone atribucion y compartir igual, lo que puede condicionar el uso comercial; el modelo base es Apache-2.0.
- El adaptador requiere cargar primero el modelo base Qwen2.5-Coder-1.5B-Instruct; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/veermshah/duckdb-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/motherduckdb/duckdb-text2sql-25k
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/veermshah/duckdb-coder-1.5b
- Perfil del autor: https://huggingface.co/veermshah
- GitHub del autor: https://github.com/veermshah
- Benchmark DuckDB-NSQL: https://github.com/NumbersStationAI/DuckDB-NSQL
