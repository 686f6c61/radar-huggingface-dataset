# ronaldordz7/xiyansql-qlora-adapters

## Resumen

`ronaldordz7/xiyansql-qlora-adapters` es un conjunto de adaptadores LoRA entrenados con QLoRA (cuantizacion en 4 bits) sobre el modelo base `XGenerationLab/XiYanSQL-QwenCoder-7B-2504`, un modelo de 7.000 millones de parametros especializado en generacion de SQL. El autor, `ronaldordz7`, publica cinco versiones de adaptadores orientadas a una tarea muy concreta: transformar una solicitud JSON estructurada (dominio, intencion, metricas, dimensiones, filtros, rango temporal, agrupacion y orden) junto con el esquema de una base de datos PostgreSQL en una consulta SQL de solo lectura.

El interes del repositorio es metodologico mas que de proposito general: documenta de forma transparente el proceso iterativo de ajuste (de 100 a 964 ejemplos, con perdidas de entrenamiento que bajan de 0,468 a 0,087) y publica una evaluacion offline con metricas por AST mediante SQLGlot. No obstante, el entrenamiento se ha realizado sobre un unico esquema ERP sintetico denominado `los_betos` (ventas, compras y contabilidad), por lo que su utilidad fuera de ese dominio es muy limitada sin reentrenamiento.

El repositorio ocupa 0,1 GB, no registra descargas y cuenta con 1 like en el momento de la consulta. La licencia declarada es Apache 2.0 y el idioma indicado es espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal del modelo base XiYanSQL-QwenCoder-7B-2504 |
| Parametros totales | No disponible para los adaptadores; el modelo base tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit (bitsandbytes, `nf4`, compute dtype `bfloat16`) |
| Idiomas soportados | Espanol (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); libreria `peft` |

Configuracion LoRA comun a todas las versiones:

| Hiperparametro | Valor |
|---|---|
| `r` | 8 |
| `lora_alpha` | 16 |
| `lora_dropout` | 0.05 |
| `target_modules` | `["q_proj", "v_proj"]` |
| `task_type` | `CAUSAL_LM` |
| Pico de VRAM en entrenamiento | Aproximadamente 9,5 GiB |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre `XGenerationLab/XiYanSQL-QwenCoder-7B-2504`, un modelo causal de 7B orientado a text-to-SQL. El ajuste se realiza con QLoRA: el modelo base se carga cuantizado en 4 bits con bitsandbytes (`nf4`) y solo se entrenan las matrices de bajo rango en las proyecciones `q_proj` y `v_proj`, con rango 8 y alpha 16. El pico de memoria durante el entrenamiento se situa en torno a 9,5 GiB de VRAM.

El repositorio documenta cinco versiones en subcarpetas independientes, cada una asociada a un dataset distinto:

| Subcarpeta | Dataset | Ejemplos | Pasos | Train loss | Val loss |
|---|---|---:|---:|---:|---:|
| `v1.6.3_json_v10` | v1.6.3_json_v1.0 | 100 | 25 | 0.468 | 0.291 |
| `v1.7_json_v10_balanced` | v1.7_json_v1.0_balanced | 400 | 100 | 0.168 | 0.128 |
| `v1.7.1_json_v10_semantic` | v1.7.1_json_v1.0_semantic | 964 | 241 | 0.087 | 0.152 |
| `v1.8.3_saldo_warmstart` | Warm-start de saldos contables | No disponible | 31 | No disponible | 0.124 |
| `v1.9_curated_candidate` | v1.9_curated_candidate | 400 | 100 | 0.182 | 0.129 |

No se documenta el numero de tokens de entrenamiento, la composicion detallada de los datasets ni si se aplico RLHF o DPO. El formato exacto del prompt (solicitud JSON mas esquema de base de datos) no se incluye en la model card y se remite a un repositorio de GitHub que en el momento de la consulta aparece como "proximamente".

## Capacidades

- Generacion de SQL para PostgreSQL a partir de una solicitud JSON estructurada y del esquema de la base de datos.
- Generacion restringida a consultas de solo lectura (`SELECT`), segun la descripcion del autor.
- Interpretacion de campos estructurados: dominio, intencion, metricas, dimensiones, filtros, rango temporal, agrupacion y orden.
- Especializacion en un dominio ERP sintetico (`los_betos`: ventas, compras y contabilidad).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el metadato declara espanol; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de consultas analiticas sobre el ERP sintetico `los_betos`: el adaptador traduce una solicitud JSON con metricas y filtros a SQL de PostgreSQL, util como base para un asistente de informes internos en ese esquema concreto.
- Prototipo de capa semantica para business intelligence: el modelo actua como traductor entre una representacion intermedia (JSON) y SQL, lo que permite que un frontend de BI emita peticiones estructuradas en lugar de texto libre.
- Evaluacion de metodologia QLoRA en text-to-SQL: el repositorio documenta cinco iteraciones con perdidas y metricas por AST, por lo que sirve como referencia para disenar pipelines de ajuste incremental con presupuestos de VRAM de unos 9,5 GiB.
- Integracion en pipelines de validacion automatica: las consultas generadas pueden validarse sintacticamente con SQLGlot antes de ejecutarse con un usuario de base de datos de solo lectura, lo que encaja en un flujo de CI que prueba regresiones de prompts y adaptadores.
- Base para reentrenamiento en dominios propios: dado que los adaptadores son LoRA de rango 8 sobre un modelo base publico, es viable reutilizar la configuracion y sustituir el dataset por uno del esquema propio, manteniendo el coste de entrenamiento bajo.
- Experimentacion academica con evaluacion por AST: las metricas publicadas (SQL parseable, EM AST normalizado, F1 de componentes con SQLGlot) permiten reproducir y comparar variantes de evaluacion en un conjunto de validacion congelado de 7 casos.

## Benchmarks y rendimiento

Evaluacion offline sobre 7 casos de validacion congelados, generacion greedy y `max_new_tokens=256`; metricas por AST con SQLGlot, que no equivalen al exact match oficial de Spider:

| Adapter | SQL parseable | EM AST normalizado | F1 componentes (micro) |
|---|---:|---:|---:|
| v1.7 balanced | 7/7 | 3/7 | 0.725 |
| v1.8.3 saldo warm-start | 7/7 | 3/7 | 0.725 |
| v1.9 curated | 7/7 | 3/7 | 0.710 |

El propio autor advierte que el conjunto de validacion es muy pequeno (n=7) y que estas cifras solo sirven para comparar versiones entre si, no como benchmark general. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de text-to-SQL como Spider o BIRD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El unico dato de memoria publicado es el pico de entrenamiento con QLoRA 4-bit, de aproximadamente 9,5 GiB.
- El modelo base tiene 7B parametros; en cuantizacion 4-bit se situa en torno a 4-5 GB de pesos, por lo que cabe en GPU de consumo con 8 GB o mas, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, serian aplicables tarjetas de 16-24 GB (RTX 4090, A10, L4) o superiores (A100, H100) para mayor throughput.
- Opciones de despliegue: la model card solo documenta el flujo con `transformers` + `peft` + `bitsandbytes` (BitsAndBytesConfig con `load_in_4bit=True`, `nf4` y `bfloat16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de adaptadores PEFT sobre un modelo base, estos motores requeririan convertir o fusionar los adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base XiYanSQL-QwenCoder-7B-2504 en la informacion proporcionada, por lo que la comparativa con alternativas de text-to-SQL (por ejemplo, otros modelos de la familia XiYanSQL o soluciones generalistas de 7B) no puede establecerse con cifras.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronaldordz7/xiyansql-qlora-adapters | Adaptadores LoRA sobre 7B | No disponible | EM AST 3/7 en validacion propia (n=7) | Apache 2.0 | Hugging Face |
| XGenerationLab/XiYanSQL-QwenCoder-7B-2504 | 7B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de text-to-SQL de 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre un unico esquema ERP sintetico (`los_betos`); no se espera que generalice a otros esquemas sin reentrenar.
- El conjunto de validacion tiene solo 7 casos, por lo que las metricas publicadas no son representativas de un rendimiento general.
- El formato exacto del prompt (solicitud JSON mas esquema) no esta en la model card y depende de un repositorio de GitHub que aparece como "proximamente"; sin el, la reproducibilidad es limitada.
- Riesgo de alucinacion en nombres de tablas, columnas o funciones SQL: el autor recomienda validar siempre el SQL generado y ejecutarlo con un usuario de base de datos de solo lectura.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 en los adaptadores; las condiciones del modelo base deben consultarse en su propia model card.
- El repositorio no registra descargas y tiene 1 like, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan longitudes de contexto soportadas ni comportamiento en consultas fuera del dominio de ventas, compras y contabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ronaldordz7/xiyansql-qlora-adapters
- Modelo base: https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-7B-2504
- Repositorio de codigo y datasets: enlace al repositorio de GitHub no disponible en el momento de la consulta (la model card lo anuncia como "proximamente").
