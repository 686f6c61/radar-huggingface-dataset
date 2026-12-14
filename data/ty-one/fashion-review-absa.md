# Ty-one/fashion-review-absa

## Resumen

Ty-one/fashion-review-absa es un modelo de análisis de sentimiento basado en aspectos (ABSA, Aspect-Based Sentiment Analysis) especializado en reseñas de comercio electrónico de moda en vietnamita. Lo desarrolla el usuario Ty-one y se distribuye en formato ONNX con cuantización dinámica INT8, con un tamaño de 15,16 MB en su variante de producción y 45,44 MB en FP32. El modelo predice simultáneamente cinco aspectos propios del dominio de moda (`Chất liệu`, `Kiểu dáng`, `Kích cỡ`, `Giá cả`, `Dịch vụ`) y cuatro estados de sentimiento (no mencionado, negativo, neutro/mixto y positivo).

Su relevancia radica en que combina un pipeline de destilación de conocimiento limpio a nivel de licencia (MIT en todas las piezas) con inferencia puramente en CPU a coste cero, sin dependencias de PyTorch ni de librerías pesadas. Además incorpora explicabilidad nativa a nivel de palabra mediante una cabeza Additive MIL, banderas de incertidumbre con Split Conformal LAC y alertas de control de calidad agregadas por producto con Empirical Bayes. Todo ello lo hace adecuado para despliegues en entornos con recursos muy limitados, como instancias gratuitas de 512 MB de RAM.

El modelo está pensado para producción en comercio electrónico omnicanal vietnamita, con métricas de latencia p95 por debajo de 40 ms y un pico de memoria de proceso de 94,9 MB medido en un subproceso limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de 6 capas y 384 dimensiones ocultas, inicializado desde `intfloat/multilingual-e5-small`, con embeddings factorizados por SVD (rango 128), poda de vocabulario (250.002 a 6.175 tokens) y cabeza Additive MIL para XAI |
| Parametros totales | no disponible (el estudiante destilado no publica el recuento exacto; el repo ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámico (15,16 MB) y FP32 (45,44 MB) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`fashion_absa_distilled_int8.onnx`, `fashion_absa_distilled_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado de 6 capas y 384 dimensiones ocultas inicializado desde `intfloat/multilingual-e5-small` (MIT). Se entrenó mediante destilación de un ensamble multi-profesor compuesto por `xlm-roberta-base` (peso 0,55) y `multilingual-e5-base` (peso 0,45), ambos con licencia MIT, usando atención cruzada, ajuste de logits y regularización de ortogonalidad entre aspectos (`orth=0.10`). La destilación emplea las pérdidas CE, DIST y DKD. El vocabulario se podó de 250.002 a 6.175 tokens mediante SentencePiece Unigram, y los embeddings se factorizaron por SVD con rango 128.

El pipeline de datos aplica deduplicación por clúster con Union-Find de cinco señales antes del particionado estratificado por clúster, y la columna `rating` nunca se usa como característica. El manifiesto de evaluación está bloqueado con SHA-256 (`eval_manifest_v1.json`) y los conjuntos `test_iid` y `test_bi_holdout` permanecieron cerrados hasta la ronda 5 de evaluación de un solo disparo. Los checkpoints vietnamitas de solo investigación (`uitnlp/visobert`) se usaron únicamente como referencia académica y no entran en la destilación ni en producción. La cabeza Additive MIL proporciona explicabilidad nativa a nivel de palabra en una sola pasada, con una tasa de subpalabras rotas del 0,0%.

## Capacidades

- Análisis de sentimiento basado en aspectos (ABSA) sobre cinco aspectos de moda: `Chất liệu` (material), `Kiểu dáng` (estilo), `Kích cỡ` (talla), `Giá cả` (precio) y `Dịch vụ` (servicio).
- Clasificación en cuatro estados de sentimiento por aspecto: 0 = no mencionado, 1 = negativo, 2 = neutro/mixto, 3 = positivo.
- Explicabilidad nativa a nivel de palabra con spans de evidencia contrastivos y sin subpalabras rotas (0,0%).
- Banderas de incertidumbre calibradas mediante Split Conformal LAC (cobertura del 91,42% en `test_iid` y 93,08% en `test_bi_holdout`).
- Alertas de control de calidad agregadas por producto mediante Empirical Bayes.
- Inferencia en CPU sin dependencias de PyTorch, transformers, pandas, scipy, sklearn ni shap.
- Manejo de negación (ST1 Negation F1 de 0,8887 en `test_iid`), contraste mixto (ST2 F1 de 0,8833) e invarianza contrafactual (ST4 del 100%).
- No dispone de soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Monitorización de reseñas de moda en vietnamita: el modelo procesa cada reseña y devuelve sentimiento por aspecto, permitiendo a los equipos de producto detectar qué dimensión concreta (talla, material, precio) genera insatisfacción sin revisión manual.
- Alertas de control de calidad por producto: agregando las predicciones con Empirical Bayes sobre lotes de reseñas, se generan alertas priorizadas (en la evaluación se detectaron 16 alertas sobre 187 productos, 2 de severidad alta y 14 media).
- Clasificación en tiempo real en un endpoint FastAPI: con latencia p50 de 12,35 ms y p95 de 35,83 ms, el modelo puede servir peticiones síncronas en una instancia gratuita de 512 MB de RAM sin GPU.
- Enrutado de quejas a equipos responsables: los spans de evidencia a nivel de palabra permiten mostrar al operador la frase exacta que motivó cada etiqueta, reduciendo el tiempo de triaje.
- Auditoría de sesgo de sentimiento en catálogos: la calibración (Macro-ECE de 0,0095) y las banderas conformales permiten separar predicciones fiables de las inciertas antes de tomar decisiones comerciales.
- Análisis de campañas y comparativas de producto: la separación entre aspectos (`CAPBR` de 0,0288 y Bleed Gap de -0,0115) evita que el sentimiento de un aspecto contamine a otro, lo que resulta útil para comparar variantes de un mismo artículo.
- Detección de problemas de tallaje: `Kích cỡ` es el aspecto con mayor tasa previa de negativos (21,07%), por lo que el modelo sirve para priorizar revisiones de guías de tallas.
- Integración en pipelines de datos ligeros: al no requerir PyTorch ni pandas, encaja en funciones serverless y contenedores mínimos con arranque en frío de 334,1 ms.

## Benchmarks y rendimiento

| Etapa / Modelo | Split (N) | F1 (5x3) | Neutral-F1 | EMA-5 |
|---|---|---|---|---|
| Round 1: TF-IDF + LogReg (`raw`) | `val_screen` (9.160) | 0,7982 | 0,7651 | 0,4632 |
| Round 1: BiGRU + Aspect-Attn (1,18M) | `val_screen` (9.160) | 0,8809 | 0,8487 | 0,6439 |
| Round 2B: ViSoBERT (referencia académica) | `val_screen` (9.160) | 0,8731 | 0,8490 | 0,6222 |
| Round 3: ensamble multi-profesor MIT | `val_screen` (9.160) | 0,8926 | 0,8596 | 0,6734 |
| Round 4: estudiante destilado FP32 (45,44 MB) | `val_screen` (9.160) | 0,8885 | 0,8567 | 0,6609 |
| Round 4: estudiante destilado INT8 (15,16 MB) | `val_screen` (9.160) | 0,8843 | 0,8502 | 0,6524 |
| Round 5: estudiante destilado INT8 (bloqueado) | `test_iid` (9.147) | 0,8848 | 0,8540 | 0,6535 |
| Round 5: estudiante destilado INT8 (bloqueado) | `test_bi_holdout` (6.793) | 0,8898 | 0,8547 | 0,7051 |

Desglose por aspecto del modelo INT8 bloqueado (F1 5x3 en `test_iid` / `test_bi_holdout`): Chất liệu 0,8952 / 0,9070; Kiểu dáng 0,9049 / 0,9036; Kích cỡ 0,8284 / 0,8089; Giá cả 0,8984 / 0,9161; Dịch vụ 0,8972 / 0,9135.

Otras métricas publicadas: Macro-ECE de 0,0095 (`test_iid`) y 0,0097 (`test_bi_holdout`); cobertura conformal LAC del 91,42% (`avg_set_size` 1,0078) y 93,08% (1,0091); `CAPBR` de 0,0288 / 0,0129; `Bleed Gap` de -0,0115 / -0,0177; ST1 Negation 0,8887 / 0,8957; ST2 Mixed Contrast 0,8833 / 0,8915; ST4 Counterfactual Invariance 100%. En XAI sobre `val_screen`: NAOPC Comprehensiveness 0,5995, NAOPC Sufficiency 0,1887, Broken Subword Rate 0,0%, CASS 0,9711 y deriva de cuantización FP32-INT8 con Spearman rho de 0,9651.

SLA de servicio en CPU (Render Free 512 MB, subproceso limpio): tamaño ONNX 15,16 MB, RSS pico 94,9 MB (87,2 MB cargados), arranque en frío 334,1 ms, latencia p50 12,35 ms / p95 35,83 ms / p99 40,85 ms, sobrecoste XAI online p99 de 0,952 ms e importaciones prohibidas en servicio igual a 0.

## Requisitos de hardware

- VRAM estimada: no aplica, es un modelo de inferencia en CPU. El pico de RSS medido es de 94,9 MB con el modelo INT8 cargado.
- GPU recomendadas: no requeridas; el modelo está diseñado para CPU. No se publican requisitos de GPU.
- Cabe en cualquier GPU consumer y en instancias de CPU con 512 MB de RAM; el despliegue de referencia usa Render Free (512 MB).
- Opciones de despliegue: ONNX Runtime con FastAPI y Docker; el bundle de servicio incluye `tokenizer.json`, `tokenizer_config.json`, `vocab_prune_map.json` y `calibration.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 12,35 ms, p95 de 35,83 ms, p99 de 40,85 ms; arranque en frío de 334,1 ms. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (5x3) en `val_screen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ty-one/fashion-review-absa INT8 | no disponible (estudiante de 6 capas, 384 ocultas) | no disponible | 0,8843 | MIT | Hugging Face + GitHub |
| Ty-one/fashion-review-absa FP32 | no disponible (mismo estudiante) | no disponible | 0,8885 | MIT | Hugging Face + GitHub |
| BiGRU + Aspect-Attn (1,18M) | 1,18M | no disponible | 0,8809 | no disponible | referencia interna del autor |
| ViSoBERT (referencia académica) | no disponible | no disponible | 0,8731 | solo investigación | referencia académica |
| Ensamble multi-profesor MIT | no disponible | no disponible | 0,8926 | MIT | referencia interna del autor |

No se han identificado en la información disponible otros modelos ABSA de moda en vietnamita comparables fuera del propio linaje de experimentos del autor.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para vietnamita y para el dominio de moda; no se garantiza su comportamiento en otros idiomas ni en otros sectores.
- La longitud de contexto no está documentada, por lo que reseñas muy largas podrían truncarse sin aviso explícito.
- El rendimiento en el aspecto `Kích cỡ` es el más bajo del conjunto (F1 de 0,8284 en `test_iid` y 0,8089 en `test_bi_holdout`), por lo que conviene revisar con cautela las predicciones sobre tallas.
- Aunque la calibración es buena (Macro-ECE por debajo de 0,01), el modelo puede alucinar etiquetas de sentimiento en textos ambiguos o irónicos; las banderas conformales LAC deben usarse para filtrar casos inciertos.
- La cuantización INT8 introduce una deriva medible respecto a FP32 (Spearman rho de 0,9651); para auditorías finas se recomienda el checkpoint FP32.
- El modelo no soporta tool calling, agentes, visión ni audio, y no dispone de modo de razonamiento explícito.
- La licencia MIT permite uso comercial, pero el autor advierte que los checkpoints vietnamitas de solo investigación (`uitnlp/visobert`) no deben incorporarse a producción.
- No se publican datos sobre sesgos demográficos ni sobre el recuento exacto de parámetros del estudiante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ty-one/fashion-review-absa
- Repositorio GitHub: https://github.com/hoangtrieusp/fashion-review-absa
- Release v1.0.0 con pesos ONNX y bundle de servicio: https://github.com/hoangtrieusp/fashion-review-absa/releases/tag/v1.0.0
