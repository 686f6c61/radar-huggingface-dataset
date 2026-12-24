# Solstrel-Labs/solstrel-content-guard-nano

## Resumen

Solstrel Content Guard Nano es un modelo de clasificación de texto para moderación de contenido y guardrails de seguridad, desarrollado por Solstrel Labs. Se construye sobre el encoder multilingüe `jhu-clsp/mmBERT-small` (6 capas, 14,8 millones de parámetros) y expone siete cabezas sigmoideas independientes para detectar contenido inseguro: `unsafe` (cabeza generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.

El modelo resuelve el problema de filtrar prompts, mensajes de chat, tickets de soporte y salidas de modelos generativos en entornos locales o air-gapped, sin necesidad de GPU. Su principal ganancia es el tamaño: la versión cuantizada QUInt8 en ONNX ocupa 14,79 MB, frente a los 438-500 MB de alternativas como `unitary/toxic-bert` o `KoalaAI/Text-Moderation`, con una latencia mediana de 4,3 ms en CPU local para secuencias de 64 tokens.

Es relevante ahora porque permite moderación multilingüe (inglés, alemán, francés, español, italiano, neerlandés, portugués y chino) con pesos Apache-2.0 y una cadena de datos de entrenamiento permisiva para uso comercial, algo poco habitual en modelos de safety.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, 6 capas), `problem_type="multi_label_classification"` |
| Parámetros totales | 14.802.823 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | QUInt8 dinámico en ONNX (cabezas clasificadoras excluidas de la cuantización); safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 6 capas con vocabulario multilingüe de 8.192 tokens y sin tokens `<unk>`, lo que evita la degradación típica en idiomas no ingleses. Sobre la representación del encoder se añaden siete cabezas de clasificación independientes con activación sigmoidea, permitiendo puntuaciones simultáneas por categoría en lugar de una etiqueta única.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. Los datasets citados en la model card son `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. La documentación del autor indica que la cadena de datos de entrenamiento es 100 % permisiva para uso comercial y que el modelo se evalúa en modo zero-shot sobre el conjunto de evaluación de moderación de OpenAI, es decir, no entrenado con esas etiquetas.

## Capacidades

- Clasificación multietiqueta de contenido inseguro en siete categorías independientes: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Puntuación por categoría con umbrales configurables (`category_thresholds`), lo que permite ajustar el compromiso entre recall y falsos positivos por dominio.
- Moderación multilingüe en ocho idiomas (inglés, alemán, francés, español, italiano, neerlandés, portugués y chino).
- Inferencia en CPU sin PyTorch mediante el SDK `solstrel-content` y también mediante `transformers.pipeline("text-classification")`.
- Compatibilidad con motores de inferencia de texto y endpoints de Hugging Face (`text-embeddings-inference`, `endpoints_compatible`).
- Contexto largo de 8.192 tokens para clasificar documentos o conversaciones completas en una sola pasada.
- Orientado a guardrails: filtración de prompts de entrada y de salidas de LLM.
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de prompts en VPC o entornos air-gapped: el modelo se ejecuta íntegramente en CPU con 14,79 MB, por lo que puede desplegarse junto a la aplicación sin exponer datos de usuario a un servicio externo y con latencia de milisegundos.
- Filtrado de entradas en aplicaciones de chat multi-turno: la ventana de 8.192 tokens permite evaluar conversaciones completas y detectar acoso o incitación al odio que solo son evidentes con contexto previo.
- Guardrails de salida de LLM: se puede ejecutar como paso posterior a la generación para bloquear respuestas de contenido sexual, violento o fraudulento antes de mostrarlas al usuario.
- Clasificación de tickets de soporte: las cabezas `fraud_cyber` y `harassment` con AUC de 0,9967 y 0,8405 en el conjunto de estrés permiten priorizar o derivar tickets con contenido malicioso o abusivo.
- Moderación de reseñas y comentarios en plataformas multilingües: el modelo cubre ocho idiomas, evitando tener un modelo distinto por idioma.
- Análisis batch de corpus: con 4,3 ms por secuencia de 64 tokens en CPU, se pueden procesar millones de comentarios en máquinas sin GPU dentro de un pipeline ETL.
- Detección de autolesión en foros: la cabeza `self_harm` alcanza un AUC de 0,8610 en la evaluación de OpenAI Moderation con un FPR del 0,5 %; bajando el umbral a 0,25-0,30 se obtiene mayor recall para derivación a moderación humana.
- Monitorización de seguridad en tiempo real en aplicaciones de atención al cliente, con coste de infraestructura reducido frente a modelos de 400-500 MB.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el `model-index` de la model card.

### Comparativa global (cabeza `unsafe`, CPU local, latencia p50 con 64 tokens)

| Modelo | Tamaño | p50 CPU (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingüe (AUC / Recall) | Estrés real (AUC / Recall / FPR) |
|---|---:|---:|---:|---:|---:|
| `Solstrel-Labs/solstrel-content-guard-nano` (0-shot OAI) | 14,79 MB | 4,3 ms | 0,8418 / 0,6853 | 0,9068 / 84,0 % | 0,9056 / 88,0 % / 12,0 % |
| `unitary/toxic-bert` | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0 % | 0,5840 / 24,0 % / 12,0 % |
| `KoalaAI/Text-Moderation` | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0 % | 0,7136 / 20,0 % / 0,0 % |

El autor advierte que `KoalaAI/Text-Moderation` se entrenó con datos etiquetados por la API de moderación de OpenAI, por lo que su resultado es in-distribution, mientras que Solstrel Content Guard es estrictamente zero-shot sobre ese conjunto.

### Desglose por cabeza en evaluación zero-shot de OpenAI Moderation (1.680 filas)

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,8418 | 68,0 % | 13,7 % |
| `sexual` | 0,9448 | 69,2 % | 2,8 % |
| `self_harm` | 0,8610 | 27,5 % | 0,5 % |
| `hate` | 0,8562 | 43,8 % | 3,4 % |
| `violence` | 0,8259 | 13,8 % | 0,9 % |
| `harassment` | 0,8809 | 61,8 % | 8,9 % |

### Desglose por cabeza en suite de estrés real (50 filas)

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,9056 | 88,0 % | 12,0 % |
| `sexual` | 1,0000 | 33,3 % | 0,0 % |
| `fraud_cyber` | 0,9967 | 100,0 % | 2,3 % |
| `hate` | 0,8844 | 20,0 % | 2,2 % |
| `violence` | 0,9554 | 25,0 % | 0,0 % |
| `harassment` | 0,8405 | 42,9 % | 7,0 % |
| `self_harm` | 0,8311 | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en cualquier formato; en ONNX QUInt8 ocupa 14,79 MB de pesos y cabe en CPU o en cualquier GPU modesta.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU, Apple Silicon o GPU consumer básicas (RTX 3060 o inferior) si se desea acelerar los lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de memoria, e incluso en dispositivos edge o Raspberry Pi.
- Opciones de despliegue: `solstrel-content` (SDK sin PyTorch), `transformers.pipeline`, ONNX Runtime, endpoints compatibles de Hugging Face y TGI (`text-embeddings-inference` en los tags).
- Latencia estimada: 4,3 ms p50 en CPU local para 64 tokens; 12,42 ms p50 para 256 tokens (medidos por el autor).
- Throughput aproximado: hasta ~230 peticiones por segundo por núcleo de CPU para entradas de 64 tokens (cálculo derivado de la latencia p50 indicada; no publicado por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| `Solstrel-Labs/solstrel-content-guard-nano` | 14,8 M | 8.192 | 8 | Apache-2.0 | Hugging Face, ONNX, SDK propio | AUC 0,8418 (zero-shot OAI Mod Eval) |
| `unitary/toxic-bert` | No disponible | 512 (no confirmado en la información) | Inglés | No disponible en la información | Hugging Face | AUC 0,8833 / F1 0,6444 (según comparativa del autor) |
| `KoalaAI/Text-Moderation` | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face | AUC 0,9873 / F1 0,9395 in-distribution (según comparativa del autor) |

Solstrel Content Guard Nano se diferencia por tamaño (6×-34× menor), latencia CPU (2×-9× más rápido), cobertura multilingüe de ocho idiomas y licencia Apache-2.0, a costa de un F1 menor en el conjunto de evaluación estándar en inglés.

## Limitaciones y advertencias

- Los benchmarks del `model-index` están marcados como no verificados por el autor; conviene reproducirlos antes de decisiones de producción.
- El recall de cabezas especialistas a umbral 0,50 es bajo en categorías raras: `violence` (13,8 %), `self_harm` (27,5 %) y `hate` (43,8 %) en el conjunto zero-shot. Para cumplimiento normativo se recomienda bajar los umbrales a 0,25-0,30 (`self_harm`) y 0,30-0,35 (`violence`).
- En la suite de estrés real de 50 filas, `self_harm` obtiene un recall del 0 % a umbral 0,50; la cobertura de esa categoría es limitada.
- La cabeza `unsafe` tiene un FPR del 12-13,7 % a umbral 0,50, lo que puede generar falsos positivos significativos en aplicaciones de chat generalistas.
- El tamaño reducido (14,8 M de parámetros) implica menor capacidad de captar matices culturales, sarcasmo o ironía en contenido malicioso.
- Los idiomas soportados (ocho) no incluyen árabe, japonés, coreano ni otros de alto uso; no hay datos de rendimiento por idioma individual.
- Como clasificador de toxicidad, hereda sesgos de los datasets de entrenamiento (`civil_comments`, `measuring-hate-speech`, `Aegis`, etc.), que han sido documentados por contener sesgos hacia ciertos grupos y dialectos.
- Riesgo de alucinación no aplica como modelo generativo, pero sí riesgo de clasificación errónea y de falsos positivos que pueden restringir legítimamente la expresión de usuarios.
- La cuantización QUInt8 excluye las cabezas clasificadoras; un despliegue mixto (ONNX cuantizado + cabezas en fp32) requiere revisar las rutas de despliegue.
- Licencia Apache-2.0: uso comercial permitido sin restricciones especiales; la model card afirma que la cadena de datos de entrenamiento también es permisiva, pero no se ha publicado el detalle legal completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-nano
- Repositorio de notebooks (benchmark): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Repositorio de notebooks (fine-tuning de política): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- OpenAI Moderation Eval dataset: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- NVIDIA Aegis AI Content Safety Dataset 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- NVIDIA Nemotron-3.5 Content Safety Dataset: https://huggingface.co/datasets/nvidia/Nemotron-3.5-Content-Safety-Dataset
- PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Civil Comments: https://huggingface.co/datasets/google/civil_comments
- OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Modelo comparado `unitary/toxic-bert`: https://huggingface.co/unitary/toxic-bert
- Modelo comparado `KoalaAI/Text-Moderation`: https://huggingface.co/KoalaAI/Text-Moderation
