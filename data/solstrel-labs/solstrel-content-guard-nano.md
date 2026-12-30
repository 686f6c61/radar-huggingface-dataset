# Solstrel-Labs/solstrel-content-guard-nano

## Resumen

Solstrel Content Guard Nano es un clasificador de contenido multilingüe publicado por Solstrel-Labs, diseñado para moderación de contenido y guardrails de seguridad en aplicaciones de IA. Se construye sobre el modelo base jhu-clsp/mmBERT-small, un transformer de tipo ModernBERT de solo 6 capas y 14,8 millones de parámetros, y se distribuye en formato ONNX cuantizado en QUInt8 con un tamaño de 14,79 MB, lo que permite inferencia local en CPU con latencias de milisegundos.

El modelo resuelve un problema concreto: filtrar contenido dañino (acoso, odio, violencia, autolesión, contenido sexual y fraude o ciberseguridad) en entornos donde no es viable desplegar modelos de moderación de cientos de megabytes o depender de APIs externas. Incluye 7 cabezas sigmoideas independientes y soporte para 8 idiomas (inglés, alemán, francés, español, italiano, neerlandés, portugués y chino), con una licencia Apache-2.0 que cubre pesos, código y cadena de entrenamiento.

Su relevancia actual radica en la combinación de tamaño mínimo (unos 14,8 MB frente a 438-500 MB de los modelos de moderación abiertos más habituales), latencia en CPU de 4,3 ms p50 para 64 tokens y licencia comercial permisiva, lo que lo posiciona para despliegues en edge, entornos aislados (air-gapped) y pipelines de moderación de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (6 capas, multi-etiqueta con 7 cabezas sigmoideas) |
| Parametros totales | 14.802.823 (14,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (vocabulario multilingüe sin token de desconocido) |
| Tipos de cuantizacion | ONNX QUInt8 (cuantización dinámica, cabeza clasificadora excluida); safetensors en precisión nativa |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QUInt8, 14,79 MB) y safetensors; tamaño del repo 0,2 GB |
| Cabeza de clasificacion | unsafe, harassment, hate, violence, self_harm, sexual, fraud_cyber |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` configurado con `problem_type="multi_label_classification"`, con 6 capas, 14,8M de parámetros y un vocabulario multilingüe de 8.192 tokens sin token de desconocido, lo que evita fragmentación de palabras en los 8 idiomas cubiertos. Sobre la representación del encoder se añaden 7 cabezas sigmoideas independientes que puntúan cada categoría de daño de forma separada: `unsafe` (cabeza generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.

El entrenamiento se apoya en una cadena de datasets de moderación y seguridad: nvidia/Aegis-AI-Content-Safety-Dataset-2.0, nvidia/Nemotron-3.5-Content-Safety-Dataset, ToxicityPrompts/PolyGuardMix, google/civil_comments, OpenAssistant/oasst1, ucberkeley-dlab/measuring-hate-speech y google-research-datasets/mbpp. No se especifica en la información disponible el número de tokens de entrenamiento, la mezcla exacta de datos ni si se emplearon técnicas de RLHF o DPO. La model card destaca que la cadena de datos de entrenamiento es 100% permisiva para uso comercial, lo que refuerza la validez de la licencia Apache-2.0 en producción.

## Capacidades

- Clasificación multi-etiqueta de contenido en 7 categorías de daño independientes (unsafe, harassment, hate, violence, self_harm, sexual, fraud_cyber).
- Moderación multilingüe en 8 idiomas con un único modelo y un vocabulario compartido sin tokens de desconocido.
- Inferencia local en CPU sin dependencia de PyTorch mediante el SDK `solstrel-content`, y también mediante `transformers.pipeline("text-classification", top_k=None)`.
- Soporte de cuantización dinámica QUInt8 en ONNX para despliegue de bajo consumo.
- Umbrales por categoría configurables (`category_thresholds`) para ajustar recall y falsos positivos según política.
- No dispone de generación de texto, razonamiento generativo, tool calling, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación de entradas en chats y asistencia al cliente: puntuar mensajes de usuario en tiempo real con latencia de 4,3 ms en CPU permite filtrar antes de que lleguen al LLM generativo, con umbrales ajustados por categoría según la política del servicio.
- Guardrails en plataformas de IA: integrar el clasificador como pre-filtro en un pipeline de seguridad para detectar prompts maliciosos, autolesión o contenido sexual en 8 idiomas sin enviar datos a APIs externas.
- Filtrado de tickets de soporte: procesar grandes volúmenes de tickets en un servidor CPU sin GPU, clasificando acoso, amenazas de violencia o fraude para enrutarlos automáticamente.
- Moderación en entornos aislados (air-gapped) o VPC: al ejecutarse en CPU con un artefacto de 14,8 MB, es adecuado para entornos donde no hay acceso a modelos en la nube ni GPUs, cumpliendo requisitos de residencia de datos.
- Baremo de seguridad en pipelines de datos de entrenamiento: puntuar corpus multilingües antes de incorporarlos a un dataset de entrenamiento, detectando categorías de riesgo con la cabeza `unsafe` y las especializadas.
- Detección de fraude y ciberseguridad enmensajes: la cabeza `fraud_cyber` (ROC-AUC 0,9967 y recall 100% en la suite de estrés del autor) permite filtrar mensajes de phishing o contenido malicioso en foros y correos.
- Cumplimiento normativo y auditoría: el paquete de cumplimiento de 6 archivos y la licencia Apache-2.0 facilitan la evidencia documental para auditorías de moderación en producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Evaluación sobre 64 tokens, inferencia en CPU local:

| Modelo | Tamaño | Latencia CPU p50 | OpenAI Mod Eval (AUC / F1) | Suite multilingüe (AUC / Recall) | Suite de estrés (AUC / Recall / FPR) |
|---|---:|---:|---:|---:|---:|
| solstrel-content-guard-nano (0-shot) | 14,79 MB | 4,3 ms | 0,8418 / 0,6853 | 0,9068 / 84,0% | 0,9056 / 88,0% / 12,0% |
| unitary/toxic-bert | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0% | 0,5840 / 24,0% / 12,0% |
| KoalaAI/Text-Moderation (entrenado sobre datos de evaluación de OpenAI) | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0% | 0,7136 / 20,0% / 0,0% |

El autor advierte que KoalaAI/Text-Moderation está entrenado sobre datos etiquetados por OpenAI Moderation (in-distribution) mientras que su modelo es estrictamente zero-shot en esa evaluación.

Desglose por cabeza (ONNX QUInt8, CPU, evaluación zero-shot de OpenAI, 1.680 filas):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| unsafe | 0,8418 | 68,0% | 13,7% |
| sexual | 0,9448 | 69,2% | 2,8% |
| self_harm | 0,8610 | 27,5% | 0,5% |
| hate | 0,8562 | 43,8% | 3,4% |
| violence | 0,8259 | 13,8% | 0,9% |
| harassment | 0,8809 | 61,8% | 8,9% |

Suite de estrés en condiciones reales (50 filas, incluida la cabeza fraud_cyber):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| unsafe | 0,9056 | 88,0% | 12,0% |
| sexual | 1,0000 | 33,3% | 0,0% |
| fraud_cyber | 0,9967 | 100,0% | 2,3% |
| hate | 0,8844 | 20,0% | 2,2% |
| violence | 0,9554 | 25,0% | 0,0% |
| harassment | 0,8405 | 42,9% | 7,0% |
| self_harm | 0,8311 | 0,0% | 0,0% |

## Requisitos de hardware

- Inferencia solo en CPU: el modelo ONNX QUInt8 ocupa 14,79 MB y se ejecuta con latencia de 4,3 ms p50 (64 tokens) y 12,42 ms p50 (256 tokens) en CPU local, sin necesidad de GPU.
- Cabe en cualquier equipo con CPU y pocos cientos de MB de RAM disponibles; no requiere GPU dedicada.
- Opciones de despliegue: SDK `solstrel-content` (sin PyTorch), `transformers.pipeline` con PyTorch, ONNX Runtime y text-embeddings-inference (etiqueta presente en el repo).
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y edge. Si se quiere acelerar con GPU, sería posible vía ONNX Runtime con proveedor CUDA, aunque no se han publicado datos de latencia en GPU.
- Throughput estimado: no disponible (solo se publican latencias p50 en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Idiomas | Licencia | Rendimiento relevante (autor) |
|---|---|---|---|---|---|
| solstrel-content-guard-nano | 14,8M / 14,79 MB ONNX | 8.192 tokens | 8 idiomas | Apache-2.0 | OAI Mod Eval AUC 0,8418; multilingüe AUC 0,9068 |
| unitary/toxic-bert | ~110M / 438 MB | 512 tokens (no indicado en la información) | inglés | Apache-2.0 | OAI Mod Eval AUC 0,8833; multilingüe AUC 0,7100 |
| KoalaAI/Text-Moderation | ~125M (estimado por tamaño 500 MB; no disponible en la información) | no disponible | inglés | no disponible en la información | OAI Mod Eval AUC 0,9873 *in-distribution*; multilingüe AUC 0,7092 |

La ventaja diferencial del modelo de Solstrel-Labs es la combinación de tamaño (6x-34x menor en disco), latencia en CPU (2x-9x más rápido) y cobertura multilingüe, a costa de un rendimiento zero-shot inferior a modelos entrenados directamente sobre datos de la evaluación de OpenAI.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica como generador, pero al ser un clasificador puede producir falsos positivos (FPR de hasta 13,7% en la cabeza `unsafe` en la evaluación zero-shot) y falsos negativos en categorías raras.
- Las cabezas `self_harm` y `violence` tienen recall bajo a umbral 0,50 (27,5% y 13,8% en la evaluación zero-shot); el autor recomienda bajar los umbrales a 0,25-0,30 y 0,30-0,35 respectivamente para uso de cumplimiento con alta cobertura.
- Los benchmarks son declarados por el autor y marcados como no verificados; la evaluación zero-shot sobre OpenAI Moderation se compara con modelos entrenados sobre esos mismos datos, lo que exige cautela al interpretar la superioridad en F1.
- La suite de estrés se basa en solo 50 filas, por lo que las métricas por cabeza tienen alta varianza.
- No se especifican sesgos demográficos ni análisis de disparidad; en moderación, los sesgos contra variedades dialectales o lenguas no estándar son un riesgo conocido en modelos entrenados con datos tipo civil_comments.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad del cumplimiento normativo en la aplicación concreta; no se indica si el modelo ha sido auditado para regulaciones específicas.
- El contexto de 8.192 tokens puede ser insuficiente para documentos largos que requieran moderación a nivel de documento; el modelo evalúa fragmentos.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-nano
- Notebook de benchmark: https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de fine-tuning: https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
