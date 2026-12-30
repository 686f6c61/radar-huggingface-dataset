# tokens/sovrouter

## Resumen

SovRouter v6 es un modelo de clasificacion de texto y un sistema de enrutamiento de peticiones entre modelos LLM, publicado por el usuario `tokens` en Hugging Face. Se construye sobre el encoder congelado `ibm-granite/granite-embedding-107m-multilingual` (107 millones de parametros, Apache-2.0) y anade cabezas de prediccion Ridge + MLP residual que deciden a que modelo o brazo de presupuesto conviene enviar cada prompt. El objetivo es reducir el coste de inferencia en despliegues multi-modelo sin sacrificar calidad, separando la prediccion de tokens de salida de las tarifas economicas editables en vivo.

La version v6 es una reescritura posterior a una auditoria tecnica de la v5: elimina 4.194 registros contaminados entre tareas, reconstruye el clasificador de dominio (`Domain6`) sin solapamiento y sustituye el modelado de coste acoplado a tarifas por uno desacoplado. Se distribuye en formato ONNX FP32 junto con cabezas en JSON y se ejecuta en un gateway en Rust sin `unsafe`, con paridad numerica verificada frente a la version Python (`max|Δq|` entre `7.77e-8` y `3.78e-7`).

El modelo cubre ocho idiomas (en, fr, de, es, it, nl, pl, pt), declara la etiqueta de pipeline `text-classification` y esta orientado a AIOps/ITOps, optimizacion de costes, razonamiento selectivo y seguridad MCP. Su relevancia actual radica en que propone un enrutador soberano (ejecutable en infraestructura europea o aislada) con presupuesto estricto tipo UCB y comparativas frente a la mejor mezcla fija de dos brazos con intervalos de confianza por bootstrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer congelado (Granite-embedding-107m-multilingual) + cabeza Ridge con MLP residual de 2 capas |
| Parametros totales | 107 millones en el encoder base; parametros de las cabezas no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 ONNX (obligatorio); INT8 PTQ no calibrado degrada los embeddings (coseno = 0.62146) |
| Idiomas soportados | Ingles, frances, aleman, espanol, italiano, neerlandes, polaco, portugues (la etiqueta de idiomas de la ficha solo declara `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX FP32 (`granite_107m_multi_fp32.onnx`, 428,10 MB) + tokenizer.json (17,08 MB) + cabezas JSON (2,3-2,7 MB cada una) |

## Arquitectura y entrenamiento

SovRouter v6 no es un LLM generativo, sino un enrutador compuesto por un encoder multilingual congelado de 107 millones de parametros (Granite-embedding) y una cabeza de prediccion que combina una regresion lineal `CARROT-Ridge` con un MLP residual compacto de dos capas (`mlp_blend`). La cabeza se evalua directamente en Rust con el runtime ONNX (`ort 2.0.0-rc.15`) y `GraphOptimizationLevel::Level3`, verificando paridad numerica sobre 64 fixtures por artefacto.

El diseno desacopla la prediccion de coste de las tarifas: el modelo estima el logaritmo de tokens de salida (con correccion de Duan smearing) por separado de las tarifas `(input_usd_per_token, output_usd_per_token)`, que se pueden editar sin reentrenar. Esto corrige el colapso de la v5 ante cambios de precios en RouterArena. Los datos de entrenamiento proceden de tres conjuntos: `Wikit/RoutingCompendium-perf`, `AutoBench/router-benchmark-2026-10` y `Lance1573/CodeRouterBench`. El clasificador de dominio `Domain6` se reconstruyo con 4.804 filas de entrenamiento limpias y sin solapamiento entre tareas. No se indica si hubo RLHF o DPO, ni un recuento total de tokens de entrenamiento. Cada artefacto incluye `encoder_sha256` y `tokenizer_sha256` y falla en modo cerrado si hay discrepancia en el arranque.

## Capacidades

- Clasificacion de texto en seis dominios (`domain_6class_v6.json`: 93,29 % de exactitud, 92,78 % de macro-F1).
- Enrutamiento de peticiones LLM hacia 9, 12, 13 o 20 brazos de modelo segun el artefacto (`flagship_13`, `local_8b`, `r2_openweight_budget`, `wmo_routerbench_9`).
- Prediccion separada de tokens de salida y de coste bajo tarifas editables en caliente.
- Aplicacion estricta de presupuestos mediante muestreo UCB y comparacion frente a la mejor mezcla fija de dos brazos.
- Ejecucion offline y en entornos aislados (tokenizer y ONNX empaquetados localmente).
- Integracion con un proxy y panel en Rust (`ykbytes/sovrouter`) y con el guard de seguridad complementario `tokens/mcpshield-guard-v3`.
- Capacidades multilingues en ocho idiomas segun la model card.
- No es un modelo generativo: no produce texto, codigo, matematicas ni dispone de vision, audio o tool calling propio.

## Casos de uso

- Enrutamiento por coste en una pasarela interna de LLM: cada prompt se clasifica y se envia al modelo mas barato que mantenga la calidad esperada, aprovechando presupuestos configurables y tarifas editables sin reentrenar.
- Reduccion de gasto en entornos con mezcla de modelos propietarios y abiertos: en `flagship_13` se reporta un 60,89 % de coste ahorrado manteniendo el 102,14 % de calidad de referencia con un tope del 50 %.
- Despliegues de modelos abiertos locales (`local_8b`, 20 modelos): politica de enrutamiento ejecutable con 16,06 ms de mediana en Rust y un 35,11 % de ahorro al 75 % de tope.
- Enrutamiento en banca o administracion publica con requisitos de soberania: todo el pipeline (encoder ONNX, tokenizer ycabezas JSON) corre en infraestructura propia, sin llamadas a servicios externos.
- Razonamiento selectivo: decidir cuando un prompt merece un modelo frontier y cuando basta uno economico, aislando la decision en una cabeza ligera de 2,5 MB.
- Seguridad MCP: combinado con `tokens/mcpshield-guard-v3`, filtrar solicitudes que llegan al proxy antes de redirigirlas, usando el clasificador de dominio como primera barrera.
- AIOps/ITOps: clasificar tickets o alertas en seis dominios para dirigirlos al agente o modelo especializado correspondiente.

## Benchmarks y rendimiento

Resultados verificados publicados en la model card (`reports_v6/`):

| Artefacto | Tope de presupuesto | Retencion vs `m_ref` | Coste ahorrado | Delta vs mejor mezcla fija [IC 95 %] | Paridad Rust | `max\|Δq\|` | p50 Rust |
|---|---:|---:|---:|---:|---:|---:|---:|
| `router_v6_flagship_13.json` | 50 % | 102,14 % | 60,89 % | +4,78 pp [+3,19, +6,36] | 64/64 | 1,73e-7 | 7,06 ms |
| `router_v6_local_8b.json` | 75 % | 101,35 % | 35,11 % | +7,08 pp [+5,43, +8,73] | 64/64 | 2,68e-7 | 16,06 ms |
| `router_v6_r2_openweight_budget.json` | 75 % | 99,84 % | 25,53 % | +1,88 pp [+1,28, +2,47] | 64/64 | 3,78e-7 | 12,43 ms |
| `router_v6_wmo_routerbench_9.json` | 75 % | 100,00 % | 57,87 % | +0,75 pp [-0,98, +2,82] | 64/64 | 7,77e-8 | 22,60 ms |
| `domain_6class_v6.json` | — | 93,29 % acc | 92,78 % macro-F1 | — | 64/64 | 3,01e-7 (prob.) | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia: el artefacto de produccion ocupa 428,10 MB en ONNX FP32; el repositorio completo mide 1,1 GB.
- Cabe en GPU de consumo (por ejemplo, RTX 4090) y en CPU con la latencia documentada (7-23 ms de mediana segun artefacto, medida en el entorno de pruebas del autor, sin especificar hardware).
- Se recomienda FP32; las cabezas JSON de 2,3-2,7 MB apenas anaden carga.
- Entornos de despliegue: runtime ONNX (`ort 2.0.0-rc.15`) dentro del proxy Rust `ykbytes/sovrouter`; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- El tokenizer (17,08 MB) permite despliegue offline y en redes aisladas; la vinculacion SHA-256 abarata la verificacion en arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SovRouter v6 | 107 M (encoder) | No disponible | 93,29 % acc en dominio; ahorro 25-61 % con retencion ~99-102 % | Apache-2.0 | Hugging Face y GitHub |
| `ibm-granite/granite-embedding-107m-multilingual` | 107 M | No disponible | No es enrutador; solo embeddings | Apache-2.0 | Hugging Face |
| `tokens/mcpshield-guard-v3` | No disponible | No disponible | Guard de seguridad MCP complementario | No disponible | Hugging Face |
| Otros enrutadores LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pools pequenos de codigo (`CodeRouterBench ood176`, n = 176): el enrutamiento multi-brazo sobreajusta (35,23 % frente a 64,20 % de `gpt-5.4` en CV imbricada de 5 pliegues). No desplegar enrutamiento aprendido con menos de 500 prompts etiquetados; usar `m_ref`.
- En `r2_openweight_budget` casi todo el ahorro proviene de la gestion adaptativa de tokens sobre un solo modelo (`Qwen3-Next-80B`: 100,28 % retenido con 27,07 % de ahorro); el beneficio de cambiar entre modelos es mucho mayor en `flagship_13` y `local_8b`.
- El ONNX FP32 es obligatorio: la cuantizacion INT8 PTQ no calibrada lleva el coseno de los embeddings a 0,62146.
- Sesgos y riesgo de alucinacion: al ser un clasificador no genera texto, pero hereda los sesgos del encoder base y de los datasets de enrutamiento (`RoutingCompendium-perf`, `router-benchmark-2026-10`, `CodeRouterBench`); no se detallan evaluaciones de sesgo.
- El campo de la ficha declara solo `en` como idioma, aunque la model card lista ocho; conviene verificar cobertura real en produccion.
- No hay datos de longitud de contexto util ni de latencia sobre hardware concreto; las metricas de tiempo son las publicadas por el autor.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el repo base de Granite comparte licencia, pero los artefactos propios del router no detallan terminos adicionales.

## Enlaces

- [tokens/sovrouter en Hugging Face](https://huggingface.co/tokens/sovrouter)
- [ibm-granite/granite-embedding-107m-multilingual](https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual)
- [tokens/mcpshield-guard-v3](https://huggingface.co/tokens/mcpshield-guard-v3)
- [ykbytes/sovrouter (GitHub)](https://github.com/ykbytes/sovrouter)
- [ykbytes/mcpshield-bench (GitHub)](https://github.com/ykbytes/mcpshield-bench)
- [Dataset Wikit/RoutingCompendium-perf](https://huggingface.co/datasets/Wikit/RoutingCompendium-perf)
- [Dataset AutoBench/router-benchmark-2026-10](https://huggingface.co/datasets/AutoBench/router-benchmark-2026-10)
- [Dataset Lance1573/CodeRouterBench](https://huggingface.co/datasets/Lance1573/CodeRouterBench)
