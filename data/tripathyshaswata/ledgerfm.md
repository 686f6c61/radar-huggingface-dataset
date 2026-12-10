# tripathyShaswata/LedgerFM

## Resumen

LedgerFM es un modelo fundacional de secuencias de transacciones financieras, desarrollado por tripathyShaswata y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un transformer causal de 26,6 millones de parámetros que procesa el historial de transacciones de una cuenta y devuelve un embedding por cada transacción, pensado para tareas de detección de fraude y prevención de blanqueo de capitales (AML). Su relevancia radica en que las grandes empresas de pagos (Stripe, Visa, Mastercard, Feedzai, Revolut) mantienen cerrados sus modelos fundacionales de transacciones, y LedgerFM se presenta como una alternativa abierta y reproducible.

El modelo se entrenó exclusivamente con datos sintéticos con licencia permisiva (el conjunto IBM Transactions for Anti-Money Laundering, de ealtman2019), lo que elimina las restricciones de privacidad habituales en este dominio. La versión v0.2 incorpora un holdout de 98,5 millones de transacciones puntuado una sola vez tras congelar todas las decisiones de diseño, una ablación de preentrenamiento con pesos publicados para cada variante y una receta específica para escenarios con pocas etiquetas.

La recomendación del autor es clara y honesta: usar LedgerFM afinado y combinado con un modelo XGBoost, eligiendo el peso de la mezcla sobre datos de validación propios. El modelo aporta valor sobre todo en historiales de cuenta largos; en historiales cortos, XGBoost por sí solo rinde igual o mejor. No es un modelo generativo de texto: es un extractor de características especializado en datos tabulares y series temporales financieras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) para secuencias de transacciones |
| Parametros totales | 26.576.121 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no linguistico; procesa transacciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |
| Tarea (pipeline) | feature-extraction |
| Datos de entrenamiento | ealtman2019/ibm-transactions-for-anti-money-laundering-aml (sintetico) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

LedgerFM es un transformer causal que consume secuencias de transacciones de una cuenta y produce una representacion (embedding) por transaccion. El objetivo de preentrenamiento por defecto (variante A1) combina prediccion de campos enmascarados y prediccion de la siguiente transaccion. El autor realizo una ablacion sistematica comparando esta configuracion con prediccion solo de siguiente transaccion (A3), enmascarado con correccion (A4), solo enmascarado (A2), atencion bidireccional convertida a causal (A5) y atencion bidireccional pura (A6), publicando los pesos de cada variante.

El resultado de la ablacion indica que A1, A3 y A4 empatan dentro de la variabilidad entre semillas de preentrenamiento (hasta 0,020 en PR-AUC), por lo que se eligio A1 como predeterminado por ser la receta mas simple. La atencion bidireccional pierde en todos los conjuntos evaluados, entre 0,007 y 0,06 puntos de PR-AUC, y el preentrenamiento supera en todos los casos al entrenamiento desde cero. El entrenamiento se realizo exclusivamente sobre datos sinteticos del conjunto IBM AML, con particiones temporales y todas las decisiones de diseno tomadas sobre validacion. No se documenta en la informacion disponible el uso de RLHF o DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Extraccion de caracteristicas (embeddings) a partir de secuencias de transacciones de una cuenta, una representacion por transaccion.
- Deteccion de fraude en pagos y transacciones mediante clasificacion sobre los embeddings extraidos.
- Soporte para senales anti-blanqueo de capitales (AML) en historiales de cuenta.
- Procesamiento de datos tabulares y series temporales financieras.
- Integracion con modelos de gradient boosting (XGBoost) como fuente adicional de caracteristicas.
- Senales multi-cuenta: caracteristicas de entidad para XGBoost (remitentes distintos y nuevos, tiempos de paso, fan-in a dos saltos, conteos por titular) y ledger unificado de transacciones enviadas y recibidas (opciones B4 y B5).
- Receta para pocas etiquetas: afinado solo de las dos capas superiores y mezcla con XGBoost.
- Herramienta de evaluacion local (`ledgerfm evaluate`) para comparar LedgerFM, XGBoost y su mezcla sobre datos etiquetados propios.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de fraude en pagos con historial largo: el modelo genera embeddings por transaccion que, combinados con XGBoost, mejoran la PR-AUC frente a XGBoost solo (0,474 frente a 0,435 con el 100 % de etiquetas en el holdout). Adecuado cuando las cuentas acumulan muchas transacciones historicas.
- Monitorizacion AML en tiempo casi real: los embeddings permiten puntuar secuencias de transacciones y priorizar alertas de blanqueo, con recall del 0,789 a una tasa de falsos positivos del 1 % en la mezcla afinada.
- Enriquecimiento de pipelines existentes de gradient boosting: anadir los embeddings de LedgerFM como caracteristicas adicionales en un modelo XGBoost ya en produccion, sin reemplazar la infraestructura existente.
- Escenarios con pocas etiquetas: con solo el 1 % de etiquetas, la mezcla alcanza 0,199 de PR-AUC frente a 0,160 de XGBoost, gracias a la receta de afinado de las dos capas superiores. Util en equipos con datos etiquetados escasos.
- Analisis de redes multi-cuenta: las caracteristicas de entidad (remitentes nuevos, fan-in a dos saltos, tiempos de paso) elevan la PR-AUC de 0,620 a 0,678 en HI-Medium, utiles para investigacion de redes de fraude.
- Evaluacion y comparacion local de modelos: la herramienta `ledgerfm evaluate` permite contrastar LedgerFM, XGBoost y su mezcla sobre datos propios antes de comprometerse con un despliegue.
- Investigacion academica en modelos fundacionales de transacciones: pesos y variantes de ablacion publicados bajo Apache-2.0 permiten reproducir y extender los experimentos sin restricciones de datos privados.

## Benchmarks y rendimiento

Holdout unico (IBM AML HI-Large, 98.483.496 transacciones, 54 dias, nunca vistas en entrenamiento ni seleccion). Metrica: PR-AUC. Diferencia calculada como media de 3 semillas con intervalo del 95 % por bootstrap.

| Etiquetas | Receta | Mezcla v0.2 | XGBoost | Diferencia | IC 95 % |
|---|---|---|---|---|---|
| 100 % | afinado completo + mezcla XGBoost | **0,474** | 0,435 | +0,039 | [0,034, 0,043] |
| 10 % | afinado top-2 + mezcla XGBoost | **0,382** | 0,378 | +0,005 | [0,0004, 0,008] |
| 1 % | afinado top-2 + mezcla XGBoost | **0,199** | 0,160 | +0,039 | [0,031, 0,047] |

Comparaciones adicionales del holdout:

| Comparacion | Resultado |
|---|---|
| LedgerFM solo vs XGBoost (100 %) | +0,012 [0,004, 0,019] |
| LedgerFM solo vs XGBoost (10 %) | -0,081 [-0,092, -0,072] |
| LedgerFM solo vs XGBoost (1 %) | +0,030 [0,021, 0,039] |
| v0.2 vs v0.1 (mezcla, 100 %) | +0,017 [0,013, 0,022] |
| v0.2 vs v0.1 (mezcla, 10 %) | +0,006 [0,001, 0,010] |
| Recall a 1 % FPR (100 %, semilla 0) | mezcla 0,789; LedgerFM 0,772; XGBoost 0,707 |

Ablacion de preentrenamiento (validacion, PR-AUC, 3 semillas de afinado):

| Conjunto | Etiquetas | A1 (defecto) | A3 | A4 | A2 | A5 | A6 | Sin preentrenar |
|---|---|---|---|---|---|---|---|---|
| Sparkov | 100 % | 0,989 | 0,987 | 0,990 | 0,989 | 0,987 | 0,980 | 0,965 |
| Sparkov | 10 % | 0,972 | 0,957 | 0,971 | 0,961 | 0,965 | 0,960 | 0,817 |
| HI-Large | 100 % | 0,301 | 0,319 | 0,308 | 0,291 | 0,284 | 0,273 | 0,203 |
| HI-Large | 10 % | 0,158 | 0,167 | 0,177 | 0,139 | 0,166 | 0,129 | 0,070 |
| HI-Medium | 100 % | 0,663 | 0,670 | 0,664 | 0,657 | 0,648 | - | 0,597 |
| HI-Medium | 10 % | 0,587 | 0,576 | 0,586 | 0,569 | 0,551 | - | 0,434 |
| LI-Medium | 100 % | 0,242 | 0,244 | 0,238 | 0,246 | 0,224 | - | 0,134 |
| LI-Medium | 10 % | 0,174 | 0,182 | 0,164 | 0,109 | 0,110 | - | 0,064 |

Senales multi-cuenta (validacion, PR-AUC):

| Conjunto | XGBoost base | XGBoost + caracteristicas de entidad |
|---|---|---|
| HI-Medium | 0,620 | 0,678 |
| LI-Medium | 0,224 | 0,251 |
| HI-Small | 0,594 | 0,646 |
| LI-Small | 0,255 | 0,315 |
| IEEE-CIS (campos canonicos) | 0,189 | 0,293 |
| IEEE-CIS (todos los campos) | 0,602 | 0,607 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,6 millones de parametros, los pesos en fp32 ocupan aproximadamente 106 MB y en fp16 unos 53 MB; la VRAM real dependera de la longitud de las secuencias de transacciones procesadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090, RTX 3090 o incluso GPUs de gama media pueden alojar el modelo con holgura. Para lotes grandes de secuencias largas, A100 o H100 ofrecen mayor throughput.
- Cabe en GPU consumer: si, el modelo es muy pequeno y cabe en practicamente cualquier GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch nativo; la informacion disponible no confirma soporte para vLLM, llama.cpp, Ollama o TGI, y al ser un extractor de caracteristicas mas que un modelo generativo, el despliegue tipico seria como modulo PyTorch dentro de un pipeline propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos fundacionales de transacciones abiertos comparables directamente. Los modelos equivalentes de la industria (Stripe, Visa, Mastercard, Feedzai, Revolut) son propietarios y no publican pesos ni especificaciones tecnicas. La comparacion mas relevante disponible en la propia documentacion es frente a XGBoost como linea base:

| Modelo | Parametros | Contexto | PR-AUC (holdout, 100 %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LedgerFM v0.2 (mezcla con XGBoost) | 26,6 M | No disponible | 0,474 | Apache-2.0 | Abierto |
| XGBoost (linea base) | No aplica | No aplica | 0,435 | Propia de XGBoost | Abierto |
| Modelos de Stripe, Visa, Mastercard, Feedzai, Revolut | No disponible | No disponible | No disponible | Propietaria | Cerrado |

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos (IBM AML): el rendimiento en datos reales puede diferir; el autor solo reporta una validacion parcial sobre IEEE-CIS.
- En historiales de cuenta cortos, XGBoost por si solo rinde igual o mejor que LedgerFM.
- Con el 10 % de etiquetas, LedgerFM solo es claramente peor que XGBoost (-0,081 de PR-AUC); la ganancia solo aparece al combinar ambos modelos.
- La ventaja con el 10 % de etiquetas (+0,005) no sobreviviria a una correccion por tres tests; el autor lo reconoce explicitamente.
- Los resultados varian mucho entre semillas con pocas etiquetas; con el 1 %, una semilla produjo un rendimiento de aproximadamente 0,074 en ambos modelos por un sorteo de etiquetas demasiado pequeno.
- Los enlaces de titular en los datos IBM son simulados y los dispositivos compartidos no se modelan con fidelidad, lo que limita las senales multi-cuenta.
- Las variantes de ledger unificado (B4, B5) pierden rendimiento en HI-Medium con el 10 % de etiquetas y se distribuyen solo como opciones, no como configuracion por defecto.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero los embeddings pueden producir falsos positivos y falsos negativos en la clasificacion de fraude; requiere umbrales calibrados sobre datos propios.
- Licencia Apache-2.0: permite uso comercial, pero el autor recomienda validar la mezcla y los pesos sobre datos de validacion propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tripathyShaswata/LedgerFM
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml
- Repositorio de resultados y decisiones (referenciado en la model card): `results/FREEZE_v02.md`, `results/holdout_report.md`, `results/decisions_v02.md` (rutas internas del proyecto del autor, sin URL publica confirmada)
- Codigo de caracteristicas de entidad y modelo XGBoost (referenciado): `build/entity_feats.py`, `models/entity_xgb.py` (rutas internas, sin URL publica confirmada)
