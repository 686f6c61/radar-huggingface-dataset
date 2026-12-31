# tokens/synapsegate-router

## Resumen

SynapseGate v7 (repositorio `tokens/synapsegate-router`) es un sistema de enrutamiento de consultas entre modelos de lenguaje (LLM routing) publicado por el usuario `tokens`. No es un modelo generativo, sino un clasificador y estimador de coste/calidad construido sobre el encoder congelado `ibm-granite/granite-embedding-107m-multilingual` (107M parámetros, Apache-2.0) y exportado en ONNX FP32. Su función es decidir, para cada prompt entrante, qué modelo de una flota (13 flagship, 20 open-weight locales, 12 brazos de presupuesto o 9 modelos frontera) ofrece la mejor relación calidad/precio, y aplicar políticas de presupuesto, modo (`frugal`/`auto`/`quality`) y failover ante errores HTTP 401/402/403/429/5xx.

El sistema combina varias cabezas ligeras en JSON: clasificadores de dominio (6 clases, 93,21% de precisión y 92,70% macro-F1 en test), cabezas Ridge+MLP específicas por pool y una cabeza IRT de arranque en frío (`irt_coldstart_v7.json`) que estima dificultad `b(q)`, discriminación `a(q)` y longitud esperada de salida para modelos nunca vistos. Según la model card, con un tope de presupuesto del 50% retiene el 102,14% de la calidad de referencia y ahorra el 60,89% del coste en el pool `flagship_13`, con paridad verificada entre Python y Rust (`ort` 2.0.0-rc.15) a 7,06 ms de latencia p50.

Es relevante ahora porque el enrutamiento selectivo entre modelos se ha convertido en una palanca habitual de reducción de costes en producción, y este proyecto ofrece una implementación soberana europea (tags `eu-sovereign`, `aiops`, `itops`), con runtime en Rust sin `unsafe` y artefactos auditables. El repositorio es muy reciente (creado el 26 de diciembre de 2026, actualizado el 31 de diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer congelado (Granite Embedding 107M multilingual) + cabezas Ridge+MLP en JSON (clasificación de dominio e IRT) |
| Parametros totales | 107M en el encoder base; las cabezas JSON suman entre 91 KB y 2,7 MB por artefacto |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no declara ventana máxima; depende del tokenizer de Granite Embedding) |
| Tipos de cuantizacion | ONNX FP32; la model card advierte de que INT8 PTQ sin calibrar degrada los embeddings (cosine 0,62146) y recomienda usar el FP32 distribuido |
| Idiomas soportados | en, fr, de, es, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX FP32 (`granite_107m_multi_fp32.onnx`, 428,10 MB) + `tokenizer.json` (17,08 MB) + cabezas en JSON |

## Arquitectura y entrenamiento

El componente neuronal es `granite_embedding-107m-multilingual` de IBM, un encoder tipo transformer de 107M parámetros usado en modo congelado (FP32, sin cuantizar) para obtener embeddings multilingües de cada prompt. Sobre esos embeddings se entrenan cabezas ligeras independientes del encoder, almacenadas como JSON: cabezas `CARROT-Ridge + Residual MLP` para cada pool de modelos (`router_v6_flagship_13.json`, `router_v6_local_8b.json`, `router_v6_r2_openweight_budget.json`, `router_v6_wmo_routerbench_9.json`), un clasificador de 6 dominios (`domain_6class_v7.json`, reentrenado con `class_weight="balanced"` y escalado de temperatura `T = 0,90`, `C = 8,0` sobre 4.804 filas sin fugas de validación) y una cabeza IRT universal de arranque en frío (`irt_coldstart_v7.json`, 91 KB) entrenada conjuntamente sobre 36.606 prompts de-de-leaked de cuatro pools con embeddings congelados.

El modelo IRT predice dificultad `b(q)`, discriminación `a(q)`, longitud de salida esperada con *Duan smear* de 1,311 y una señal `needs_reasoning` (AUC de validación 0,6428), lo que permite calcular `P(correct|q,m) = sigmoid(a(q)*(logit(prior_q) − b(q)))` para cualquier modelo nuevo, anclado a la escala logit del pool activo. Además, el sistema aplica tarifas en vivo (`use_live_tariffs`) multiplicando tokens de salida previstos por precios del `ModelProfile`, incluye una ruta rápida de Stage-0 de 0,1 ms para chat trivial, modelos virtuales `frugal`/`auto`/`quality`, elegibilidad condicionada a credenciales y failover automático ante respuestas 402, 429, 401, 403 y 5xx. Los datasets declarados son `Wikit/RoutingCompendium-perf`, `AutoBench/router-benchmark-2026-10` y `Lance1573/CodeRouterBench`. No se documenta RLHF, DPO ni entrenamiento adicional del encoder.

## Capacidades

- Clasificación de dominio de consultas en 6 clases con 93,21% de precisión y 92,70% de macro-F1 en test.
- Enrutamiento selectivo entre modelos de una flota con restricciones de presupuesto (porcentaje del coste máximo permitido).
- Estimación de coste en USD en tiempo real a partir de tokens de salida previstos y tarifas vivas de cada modelo.
- Arranque en frío para modelos nunca vistos mediante la cabeza IRT (dificultad, discriminación y probabilidad de acierto).
- Predicción de longitud de salida (Duan-smearing, factor 1,311) y señal de necesidad de razonamiento (`needs_reasoning`, AUC 0,6428).
- Políticas de modo: modelos virtuales `frugal`, `auto` y `quality`.
- Failover automático ante errores HTTP 401, 402, 403, 429 y 5xx, con comprobación de elegibilidad por credenciales.
- Compañero de seguridad `tokens/synapseguard-v4` (etiquetas `mcp-security`) para protección de herramientas MCP: no se detallan sus capacidades en la información disponible.
- Multilingüismo sobre 8 idiomas (en, fr, de, es, it, nl, pl, pt).
- Runtime en Rust sin `unsafe` (`ort = 2.0.0-rc.15`, `tokenizers = 0.23`, `GraphOptimizationLevel::Level3`) con paridad numérica máxima de 3,78e-7 frente a la implementación de referencia.

## Casos de uso

- Gateway de inferencia en producción: colocar un proxy en Rust delante de una flota de LLM para decidir por petición el modelo más barato que satisfaga el presupuesto; con `router_v6_flagship_13.json` al 50% de tope se reporta un ahorro del 60,89% manteniendo 102,14% de calidad.
- Chat corporativo con presupuesto limitado: usar el modelo virtual `frugal` para consultas triviales (ruta rápida Stage-0 de 0,1 ms) y escalar automáticamente a modelos mayores cuando el IRT o el clasificador de dominio lo exigen.
- Despliegue en infraestructura soberana europea: el encoder base (Granite, Apache-2.0), el tokenizador offline y las cabezas JSON permiten operar en modo air-gapped sin llamadas externas.
- Enrutamiento de tareas de código en pipelines de CI/CD: las cabezas entrenadas con `Lance1573/CodeRouterBench` permiten desviar consultas de programación hacia modelos locales open-weight (`local_8b`, 20 modelos) con 35,11% de ahorro al 75% de tope.
- Reducción de coste en evaluación automatizada de frontera: con `router_v6_wmo_routerbench_9.json` al 75% de tope se documenta 57,87% de ahorro con 100,00% de calidad retenida.
- Incorporación de modelos nuevos sin reentrenamiento: el IRT de arranque en frío estima calidad esperada de un modelo recién añadido (AUC dura 0,683–0,741 y mejora de Brier de +6,66% a +9,87% en pools realistas) antes de disponer de datos etiquetados.
- Observabilidad y auditoría de costes en AiOps/ItoOps: integración con el dashboard de `ykbytes/synapsegate` y registro de tarifas, dominios y decisiones de enrutamiento.
- Gestión de cuota y resiliencia: ante credenciales agotadas o errores 429, el failover automático redistribuye tráfico entre proveedores sin intervención.

## Benchmarks y rendimiento

| Artefacto | Tope de presupuesto | Calidad retenida / metrica | Ahorro / ganancia | Delta vs mejor mezcla fija [IC 95%] | Paridad Rust | Latencia p50 Rust |
|---|---:|---:|---:|---:|---:|---:|
| `router_v6_flagship_13.json` | 50% | 102,14% | 60,89% | +4,78 pp [+3,19, +6,36] | 64/64 | 7,06 ms |
| `router_v6_local_8b.json` | 75% | 101,35% | 35,11% | +7,08 pp [+5,43, +8,73] | 64/64 | 16,06 ms |
| `router_v6_r2_openweight_budget.json` | 75% | 99,84% | 25,53% | +1,88 pp [+1,28, +2,47] | 64/64 | 12,43 ms |
| `router_v6_wmo_routerbench_9.json` | 75% | 100,00% | 57,87% | +0,75 pp [−0,98, +2,82] | 64/64 | 22,60 ms |
| `domain_6class_v7.json` | — | 93,21% acc / 92,70% macro-F1 | Balanceo de clases + T = 0,90 | 0 fugas en validación | 64/64 | — |
| `irt_coldstart_v7.json` | — | AUC dura 0,683–0,741 | +6,66% a +9,87% en Brier | calibración zero-shot en modelos no vistos | 64/64 | — |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del encoder FP32: aproximadamente 0,43 GB para la matriz de pesos de 428,10 MB más memorias de trabajo de los tensores de activación y K/V.
- El encoder base de 107M parámetros cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB de VRAM o más (GTX 1650, RTX 3060, RTX 4090) es suficiente; también es viable en CPU con ONNX Runtime.
- Para producción a gran escala se recomienda A100, H100 o L40S si se comparte GPU entre el enrutador y los modelos destinos, aunque el enrutador consume un espacio marginal frente a un LLM de miles de millones de parámetros.
- Despliegue: runtime en Rust con `ort` 2.0.0-rc.15 (recomendado, latencia p50 de 7,06 a 22,60 ms según el pool), ONNX Runtime estándar o Python con `transformers` sobre Granite Embedding; el repositorio pesa 1,1 GB.
- Throughput y latencia: p50 de 7,06 ms en `flagship_13`, 12,43 ms en `r2_openweight_budget`, 16,06 ms en `local_8b` y 22,60 ms en `wmo_routerbench_9`; no se han publicado datos de throughput en peticiones por segundo.
- La dependencia de FP32 ONNX implica no aplicar INT8 sin calibrar; en entornos con VRAM muy limitada no hay alternativa cuantizada soportada por el autor.

## Comparativa con modelos similares

| Aspecto | SynapseGate v7 | RouteLLM (referencia de enrutamiento) | Modelo destino único (p. ej. flagship) |
|---|---|---|---|
| Tipo | Enrutador/clasificador sobre encoder de 107M | Enrutador de consultas a dos modelos | LLM generativo de miles de millones de parámetros |
| Parámetros | 107M encoder congelado + cabezas JSON | no disponible en esta ficha | no disponible en esta ficha |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Capacidad de generación de texto | No (solo decide) | No (decide) | Sí |
| Rendimiento documentado | 60,89% de ahorro a 102,14% de calidad retenida (flagship_13) | no disponible en esta ficha | línea base de referencia |
| Licencia | Apache-2.0 | no disponible en esta ficha | variable |
| Disponibilidad | Hugging Face (público) y GitHub `ykbytes/synapsegate` | no disponible | amplia |
| Multilingüismo | 8 idiomas | no disponible | variable |
| Ahorro de coste | 25,53%–60,89% según pool y tope | no disponible | 0% (se llama siempre) |
| Resiliencia | Failover HTTP y comprobación de credenciales | no disponible | ninguno intrínseco |

La búsqueda web no ha devuelto documentación técnica complementaria: los tres primeros resultados encontrados corresponden a definiciones genéricas de la palabra «token» en el ámbito de criptomonedas (actufinance.fr, cryptonaute.fr) y a un torneo de juegos (elitetokens.gg), no relacionados con este modelo. En consecuencia, los datos comparativos de competidores en la tabla se marcan como no disponibles.

## Limitaciones y advertencias

- Pools de código con pocas muestras: con `CodeRouterBench ood176` (n = 176) el enrutamiento multi-brazo sobreajusta (35,23% frente a 64,20% de `gpt-5.4`); el autor recomienda volver a `m_ref` si el pool etiquetado tiene menos de 500 ejemplos.
- Pool saturado: en `wmo_routerbench_9` (n = 176, precisión media superior al 92%) el IRT zero-shot empeora la Brier en un 2,90% respecto a un prior constante (0,0991 frente a 0,0963); hay que usar las cabezas CARROT-Ridge calibradas para ese pool.
- Sensibilidad a cuantización: INT8 PTQ sin calibrar degrada los embeddings de Granite-107M (cosine 0,62146); obliga a mantener FP32 ONNX y archivos de 428 MB.
- Alcance: el modelo no genera texto; errores del clasificador de dominio o del estimador IRT se propagan a la elección de modelo y al coste real.
- Limitación idiomática: solo 8 idiomas declarados; consultas en otros idiomas no tienen cobertura garantizada (no se especifica comportamiento fuera de esos idiomas).
- Datos de rendimiento limitados a las métricas internas del autor (paridad Rust, ahorro y calidad retenida); no hay benchmarks públicos independientes, MMLU ni código reproducible fuera del repositorio.
- Repositorio reciente y con muy poca tracción (0 descargas, 0 likes, creado el 26 de diciembre de 2026): riesgo de mantenimiento bajo y API susceptible de cambio entre versiones (`v6` a `v7`).
- Licencia Apache-2.0 permite uso comercial sin restricciones declaradas, pero el compañero de seguridad `synapseguard-v4` y el proxy `ykbytes/synapsegate` tienen su propio licenciamiento que no se detalla en la información disponible.
- Los números de calidad dependen de tarifas y catálogo de modelos que evolucionan; la predicción de longitud de salida (`smear = 1,311`) es estadística y puede infraestimar costes en prompts con salidas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/tokens/synapsegate-router
- Compañero de seguridad: https://huggingface.co/tokens/synapseguard-v4
- Repositorio de seguridad: https://github.com/ykbytes/synapseguard
- Código fuente, proxy Rust y dashboard: https://github.com/ykbytes/synapsegate
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Datasets citados: `Wikit/RoutingCompendium-perf`, `AutoBench/router-benchmark-2026-10`, `Lance1573/CodeRouterBench` (búsqueda en Hugging Face por nombre)
- Resultados web de la búsqueda: no relacionados con el modelo (https://actufinance.fr/token/, https://elitetokens.gg/, https://cryptonaute.fr/tokens/)
