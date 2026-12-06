# tripathyShaswata/LedgerFM

## Resumen

LedgerFM v0.1 es un modelo fundacional de secuencias de transacciones financieras desarrollado por tripathyShaswata, orientado a deteccion de fraude y prevencion de blanqueo de capitales (AML). Se trata de un transformer causal de 26,6 millones de parametros que lee el historial de transacciones de una cuenta y devuelve un embedding por transaccion, pensado para complementar o alimentar modelos tabulares clasicos como XGBoost. Su relevancia radica en que las grandes companias de pagos (Stripe, Visa, Mastercard, Feedzai, Revolut) mantienen cerrados sus modelos fundacionales de transacciones, y LedgerFM ofrece una alternativa abierta bajo licencia Apache-2.0.

El modelo se distribuye con pesos en safetensors y una libreria de tokenizacion determinista que no depende de estadisticas del dataset, de modo que nuevas instituciones pueden usarlo sin reajustar el tokenizador. La recomendacion del autor es clara: usar LedgerFM afinado y combinado con un XGBoost existente, eligiendo el peso del blend sobre datos de validacion propios. El autor reconoce explicitamente que en historiales cortos o con pocas etiquetas, XGBoost solo rinde igual o mejor.

La version publicada (v0.1) se entreno unicamente con datos sinteticos con licencia permisiva y se evalua con particiones temporales 60/20/20. El modelo esta pensado como capa de representacion (pipeline de feature-extraction), no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) para secuencias de transacciones |
| Parametros totales | 26.576.121 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; demo con ONNX) |
| Idiomas soportados | no disponible (modelo no linguistico; procesa campos categoricos hasheados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch); exportacion ONNX para la demo |

## Arquitectura y entrenamiento

LedgerFM es un transformer causal que procesa una secuencia de transacciones por cuenta y produce un embedding por transaccion. La entrada es una tabla (polars DataFrame) con una fila por transaccion y columnas como `txn_id`, `ts`, `account`, `counterparty`, `amount`, `currency`, `category`, `channel`, `location`, `instrument`, `src_bank`, `dst_bank` y `errors`. El tokenizador aplica transformaciones fijas y hashing md5, sin calcular estadisticas del dataset, lo que permite desplegarlo en nuevas instituciones sin reajuste. El modelo lee el historial del emisor (`account`) y anade estadisticas resumen del receptor (`counterparty`); una variante de dos lados que codificaba el historial completo del receptor se probo y no mejoro la validacion, por lo que no forma parte de v0.1.

El entrenamiento se realizo exclusivamente sobre datos sinteticos con licencia permisiva, principalmente simuladores IBM AMLworld (IBM AML HI-Large, HI-Medium, LI-Medium, HI-Small, LI-Small), IBM card (datos TabFormer), Sparkov y PaySim. La evaluacion usa particiones temporales 60/20/20 y PR-AUC como metrica principal, dado que los positivos representan entre el 0,05 % y el 1 % de las filas. El autor menciona pesos de investigacion (`fm_all`) y pesos publicados (v0.1); no se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion precisa del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de representacion tabular).

## Capacidades

- Extraccion de caracteristicas (feature extraction): genera un embedding por transaccion a partir del historial de la cuenta.
- Deteccion de fraude en tarjetas y pagos, con buen rendimiento en historiales largos.
- Deteccion de blanqueo de capitales (AML) sobre simuladores IBM AMLworld.
- Integracion con modelos tabulares: los embeddings pueden anadirse como features a un XGBoost existente.
- Afinamiento supervisado sobre datos etiquetados del cliente.
- Transferencia entre dominios: el modelo preentrenado sin un dataset concreto mantiene rendimiento razonable en ese dataset (leave-one-dataset-out).
- Procesamiento de campos opcionales nulos y conversiones de divisa a USD en escala fija.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es un modelo de representacion, no un LLM conversacional.
- Capacidades multilingues: no aplica; los campos categoricos se hashean, no se interpretan linguisticamente.

## Casos de uso

- Deteccion de fraude en pagos con tarjeta: en Sparkov, LedgerFM afinado alcanza PR-AUC de 0,991 en test frente a 0,946 de XGBoost, lo que lo hace adecuado para puntuar secuencias de transacciones de tarjeta con historial largo.
- AML en banca corresponsal: sobre IBM AML HI-Medium logra 0,764 frente a 0,726 de XGBoost, util para priorizar alertas de blanqueo en cuentas con historial extenso.
- Blend con el stack XGBoost existente: anadir los embeddings de LedgerFM como features y elegir el peso del blend en validacion; en IEEE-CIS el blend alcanza 0,626 frente a 0,604 de XGBoost solo.
- Escenarios con pocas etiquetas en datos de tarjeta: en Sparkov con el 10 % de las etiquetas LedgerFM logra 0,963 frente a 0,885 de XGBoost, y con el 1 % logra 0,787 frente a 0,621, adecuado cuando el etiquetado es costoso.
- Transferencia a nuevas jurisdicciones o simuladores: el preentrenamiento sin un dataset concreto conserva rendimiento (Sparkov sin Sparkov en preentrenamiento: 0,978 en test), util para desplegar en un entorno nuevo antes de tener etiquetas propias.
- Prototipado y evaluacion en navegador: la demo en Hugging Face Spaces puntua un CSV de transacciones localmente con ONNX, sin que los datos salgan del dispositivo, apropiado para pruebas de concepto con datos sensibles.
- Investigacion academica en modelos fundacionales de transacciones: al ser Apache-2.0 y entrenado con datos sinteticos permisivos, sirve como base reproducible para experimentos de AML y fraude.

## Benchmarks y rendimiento

Test fresco sobre IBM AML HI-Large (2022-08-01 a 08-11; 22,6 M transacciones, 3.095 casos de blanqueo en test; PR-AUC):

| Modelo (etiquetas completas) | Validacion | Test |
|---|---|---|
| XGBoost (29 features causales) | 0,268 | 0,289 |
| Arquitectura LedgerFM sin preentrenamiento | 0,172 | 0,202 |
| LedgerFM preentrenado solo con el periodo de train (`fm_all`) | 0,291 | 0,305 |
| LedgerFM v0.1 (pesos publicados), afinado | 0,300 | 0,332 |
| LedgerFM v0.1 + blend con XGBoost (w_fm = 0,9) | 0,315 | 0,338 |

Con el 10 % de las etiquetas en el test fresco, XGBoost obtiene 0,246 frente a 0,199 de LedgerFM; el blend elegido en validacion asigno todo el peso a XGBoost y dio 0,246.

Estudio de benchmarks (pesos de investigacion `fm_all`, PR-AUC en test):

| Dataset | Historial | LedgerFM afinado | Sin preentrenamiento | XGBoost | XGBoost + emb. LedgerFM |
|---|---|---|---|---|---|
| Sparkov (fraude de tarjeta) | largo | 0,991 | 0,942 | 0,946 | 0,956 |
| IBM AML HI-Medium | largo | 0,764 | 0,672 | 0,726 | 0,747 |
| IBM AML LI-Medium | largo | 0,369 | 0,214 | 0,357 | 0,346 |
| IBM AML HI-Small (3 semillas) | largo | 0,696 ± 0,005 | 0,479 | 0,686 ± 0,004 | 0,707 ± 0,006 |
| IBM AML LI-Small (3 semillas) | largo | 0,313 ± 0,010 | 0,070 | 0,303 ± 0,011 | 0,310 ± 0,005 |
| IEEE-CIS (real, solo eval) | corto | 0,152 | 0,118 | 0,492 | 0,487 |
| PaySim (solo eval, sin campos de saldo) | corto | 0,509 | 0,415 | 0,460 | 0,406 |
| IBM card (datos TabFormer) | largo | 0,191 | 0,032 | 0,026 | 0,036 |

Pocas etiquetas en Sparkov (test): con el 10 % de las etiquetas, LedgerFM 0,963 frente a 0,885 de XGBoost; con el 1 %, 0,787 frente a 0,621. En blending sobre validacion, el blend fue al menos tan bueno como el mejor modelo individual en todos los datasets; en IEEE-CIS alcanzo 0,626 frente a 0,604 de XGBoost y 0,269 de LedgerFM; en IBM AML HI-Small alcanzo 0,626 frente a 0,597 y 0,595. En leave-one-dataset-out, Sparkov sin Sparkov en preentrenamiento da 0,978 en test (0,799 con el 1 % de etiquetas) frente a 0,946 (0,621) de XGBoost; AML LI-Small sin ninguno de los dos mundos AML LI da 0,310 ± 0,010, empatando con XGBoost (0,303), y con el 10 % de etiquetas queda por detras de XGBoost.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 26,6 M de parametros, los pesos en precision completa ocupan aproximadamente 0,1 GB (el repositorio completo pesa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el cuello de botella sera el preprocesado de secuencias y el modelo tabular acompanante.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch (libreria nativa), exportacion ONNX (usada en la demo de Hugging Face Spaces); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LedgerFM v0.1 | 26,6 M | no disponible | Transformer causal sobre transacciones | Apache-2.0 | Abierto en Hugging Face |
| Modelos de Stripe, Visa, Mastercard, Feedzai, Revolut | no disponible | no disponible | Modelos fundacionales de transacciones | Propietaria | Cerrados |
| XGBoost con features causales | no aplica | no aplica | Modelo tabular clasico | Abierta (varias) | Ampliamente disponible |

La comparativa cuantitativa frente a XGBoost se detalla en la seccion de benchmarks. Frente a los modelos propietarios de las grandes companias de pagos no hay datos publicos de rendimiento ni de arquitectura, por lo que la comparacion directa no esta disponible.

## Limitaciones y advertencias

- Datos mayoritariamente sinteticos: el entrenamiento y la mayor parte de la evaluacion usan simuladores (IBM AMLworld, IBM card, Sparkov); el unico dataset real (IEEE-CIS) tiene historiales cortos y alli LedgerFM solo rinde de forma debil (0,152 frente a 0,492 de XGBoost). Validar con datos propios antes de confiar en el modelo.
- Historiales cortos: si la mayoria de cuentas tienen pocas transacciones, conviene usar XGBoost o el blend, que lo selecciona en validacion.
- Pocas etiquetas: salvo en Sparkov, la ventaja con pocas etiquetas frente a XGBoost no se sostuvo; en el test fresco con el 10 % de etiquetas gano XGBoost.
- Deriva (drift): en los datos IBM card, el 88 % del fraude del periodo de test es fraude de tarjeta con chip, ausente en los anos de entrenamiento; todos los modelos colapsan en test (LedgerFM 0,191, XGBoost 0,026; validacion en torno a 0,9).
- Solo historial del emisor: el modelo ve el pasado del emisor mas estadisticas resumen del receptor; una variante de dos lados no mejoro la validacion y no forma parte de v0.1.
- PaySim con sus campos de saldo brutos es trivialmente separable (XGBoost 1,000); la fila reportada elimina esos campos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir puntuaciones poco calibradas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con simuladores, puede heredar sesgos de los generadores sinteticos.
- Licencia Apache-2.0: permite uso comercial, pero el autor recomienda validar en datos propios y no ofrece garantias de rendimiento en produccion.
- Limitaciones de idioma: no aplica, el modelo no procesa texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tripathyShaswata/LedgerFM
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tripathyShaswata/LedgerFM-demo
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml
- Colab (enlace parcial en la model card): https://colab.re (URL incompleta en la informacion disponible)
- Referencia interna citada por el autor: `results/final_test_notes.md` (no disponible como enlace publico)
- Referencia interna citada por el autor: `models/twoside_xgb.py` (no disponible como enlace publico)
