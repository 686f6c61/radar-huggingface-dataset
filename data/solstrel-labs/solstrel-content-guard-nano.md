# Solstrel-Labs/solstrel-content-guard-nano

## Resumen

Solstrel Content Guard Nano es un modelo de clasificación de texto para moderación de contenido y guardrails de seguridad, desarrollado por Solstrel-Labs. Se basa en una arquitectura ModernBERT de 6 capas con 14,8 millones de parámetros y una ventana de contexto de 8.192 tokens, y se distribuye como un clasificador multi-etiqueta con siete cabezas sigmoideas independientes: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.

Su relevancia radica en el perfil de despliegue: la versión cuantizada QUInt8 en ONNX ocupa 14,79 MB y reporta una latencia de 4,3 ms p50 en CPU para 64 tokens, lo que permite moderación local, en entornos air-gapped o en el borde, sin depender de APIs de pago ni enviar texto de usuario a terceros. El modelo está entrenado sobre un conjunto de datasets de seguridad y toxicidad (Aegis, Nemotron Content Safety, PolyGuardMix, Civil Comments, OASST1, Measuring Hate Speech, MBPP) y cubre ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, portugués y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (multi_label_classification, 6 capas) |
| Parametros totales | 14.802.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | QUInt8 dinamica (ONNX, cabeza clasificadora excluida); pesos originales en safetensors |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y aplica una cabeza de clasificación multi-etiqueta sobre un encoder ModernBERT de 6 capas. La salida no es una softmax única sino siete sigmoides independientes, una por categoría de daño, lo que permite que un mismo texto active varias etiquetas simultáneamente. El vocabulario multilingüe de 8.192 tokens está construido sin token de desconocido.

El entrenamiento combina datasets de seguridad y moderación: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. La model card declara que la cadena de datos de entrenamiento es permisiva para uso comercial. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de contenido inseguro en siete categorías independientes: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Moderación multilingüe en ocho idiomas (en, de, fr, es, it, nl, pt, zh).
- Inferencia en CPU de baja latencia mediante ONNX Runtime con cuantización QUInt8.
- Integración directa con `transformers.pipeline("text-classification", top_k=None)`.
- SDK propio sin PyTorch (`solstrel-content`) con método `scan()` que devuelve `flagged`, `score` y `category_scores`.
- Umbrales por categoría configurables (`category_thresholds`) para ajustar recall en cabezas especialistas.
- Compatible con endpoints y text-embeddings-inference según los tags del Hub.
- No dispone de generación de texto, tool calling, agentes ni capacidades de visión o audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de prompts de usuario en un chat o asistente: el modelo clasifica cada mensaje entrante en milisegundos en CPU y permite bloquear o derivar a revisión humana antes de que llegue al LLM principal, sin enviar texto a APIs externas.
- Moderación de salidas de LLM: como guardrail de post-procesado, se ejecuta sobre la respuesta generada para detectar contenido sexual, violencia o fraude antes de mostrarla al usuario final.
- Moderación de tickets de soporte y correo: el clasificador procesa colas de mensajes en lote con latencia de 4,3 ms por muestra de 64 tokens, lo que permite filtrar miles de tickets por minuto en una sola CPU.
- Cumplimiento y auditoría en entornos air-gapped: al ser un modelo de 14,79 MB con licencia Apache-2.0, puede desplegarse en VPC o infraestructura sin salida a internet, requisito habitual en banca, sanidad o administración pública.
- Filtrado en el borde para aplicaciones móviles o embebidas: el tamaño reducido y la ausencia de dependencia de PyTorch en el SDK ONNX permiten integrarlo en dispositivos con recursos limitados.
- Detección de fraude y ciberdelincuencia en foros o marketplaces: la cabeza `fraud_cyber` reporta ROC-AUC de 0,9967 en el conjunto de estrés del autor, adecuada para triaje de publicaciones sospechosas.
- Investigación sobre sesgos y toxicidad: los siete heads independientes permiten analizar por separado tasas de falsos positivos y recall por categoría e idioma en corpus propios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la cabeza generalista `unsafe`, en inferencia CPU local con el modelo QUInt8 ONNX:

| Modelo | Tamano | CPU p50 (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingue (AUC / Rec) | Estres real (AUC / Rec / FPR) |
|---|---:|---:|---:|---:|---:|
| Solstrel Content Guard Nano (0-shot OAI) | 14,79 MB | 4,3 ms | 0,8418 / 0,6853 | 0,9068 / 84,0% | 0,9056 / 88,0% / 12,0% |
| unitary/toxic-bert (EN toxicity) | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0% | 0,5840 / 24,0% / 12,0% |
| KoalaAI/Text-Moderation (entrenado en OAI Mod) | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0% | 0,7136 / 20,0% / 0,0% |

Desglose por cabeza en OpenAI Moderation Eval (1.680 filas, 0-shot):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,8418 | 68,0% | 13,7% |
| `sexual` | 0,9448 | 69,2% | 2,8% |
| `self_harm` | 0,8610 | 27,5% | 0,5% |
| `hate` | 0,8562 | 43,8% | 3,4% |
| `violence` | 0,8259 | 13,8% | 0,9% |
| `harassment` | 0,8809 | 61,8% | 8,9% |

Desglose por cabeza en el conjunto de estrés real del autor (50 filas):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,9056 | 88,0% | 12,0% |
| `sexual` | 1,0000 | 33,3% | 0,0% |
| `fraud_cyber` | 0,9967 | 100,0% | 2,3% |
| `hate` | 0,8844 | 20,0% | 2,2% |
| `violence` | 0,9554 | 25,0% | 0,0% |
| `harassment` | 0,8405 | 42,9% | 7,0% |
| `self_harm` | 0,8311 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo QUInt8 ONNX ocupa 14,79 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica para el modo ONNX CPU; en GPU puede ejecutarse la versión safetensors con cualquier tarjeta con al menos 1 GB de memoria libre.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime mediante el SDK `solstrel-content`, `transformers.pipeline`, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput declarados: 4,3 ms p50 con 64 tokens y 12,42 ms p50 con 256 tokens en CPU local con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Enfoque | Rendimiento declarado |
|---|---|---|---|---|---|
| Solstrel Content Guard Nano | 14,8 M / 14,79 MB ONNX | 8.192 tokens | Apache-2.0 | 7 cabezas, multilingüe | AUC 0,8418 en OpenAI Mod Eval (0-shot) |
| unitary/toxic-bert | 438 MB | no disponible | no disponible | Toxicidad en inglés | AUC 0,8833 / F1 0,6444 en OpenAI Mod Eval |
| KoalaAI/Text-Moderation | 500 MB | no disponible | no disponible | Entrenado sobre etiquetas OpenAI Mod | AUC 0,9873 / F1 0,9395 en OpenAI Mod Eval |

La comparación directa favorece a KoalaAI en el benchmark de OpenAI porque se entrenó con datos etiquetados por esa API (in-distribution), mientras que Solstrel se evalúa en modo zero-shot. A cambio, Solstrel ocupa entre 6 y 34 veces menos disco, es entre 2 y 9 veces más rápido en CPU y cubre ocho idiomas frente al enfoque monolingüe en inglés de los otros dos.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no hay validación independiente en la información disponible.
- El recall @ 0,50 en cabezas especialistas es bajo: `violence` 13,8%, `self_harm` 27,5%, `hate` 43,8% en OpenAI Mod Eval, lo que exige bajar umbrales para uso orientado a recall.
- El FPR de la cabeza generalista `unsafe` es del 13,7% en OpenAI Mod Eval y del 12,0% en el conjunto de estrés, riesgo de sobre-moderación en producción.
- El conjunto de estrés real tiene solo 50 filas, muestra demasiado pequeña para conclusiones robustas por categoría.
- Riesgo de alucinación no aplica como modelo generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- La model card no detalla sesgos conocidos ni tasas de error desagregadas por idioma o grupo demográfico.
- La licencia Apache-2.0 permite uso comercial, pero la información disponible no incluye análisis de sesgos ni garantías de cumplimiento normativo.
- El modelo solo clasifica texto; no detecta imágenes, audio ni vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-nano
- Repositorio GitHub del proyecto: https://github.com/Solstrel-Labs/solstrel-content-guard
- Notebook de benchmark: https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset OpenAI Moderation Eval: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron-3.5 Content Safety: https://huggingface.co/datasets/nvidia/Nemotron-3.5-Content-Safety-Dataset
