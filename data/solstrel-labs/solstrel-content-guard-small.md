# Solstrel-Labs/solstrel-content-guard-small

## Resumen

Solstrel Content Guard Small es un clasificador multilingüe de moderación de contenido desarrollado por Solstrel Labs. Se construye sobre el encoder `jhu-clsp/mmBERT-small` y se presenta como una alternativa ligera (35,8 millones de parámetros) para filtrar texto inseguro en entornos locales, sin GPU y sin dependencia de PyTorch si se usa su SDK ONNX.

El modelo cubre siete categorías de daño mediante cabeceras sigmoideas independientes: `unsafe` (generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`. Su propuesta principal es el equilibrio entre tamaño, latencia y cobertura multilingüe: el paquete ONNX cuantizado ocupa 34,98 MB y declara una latencia p50 de 7,98 ms en CPU para 64 tokens.

Es relevante para equipos que necesitan guardarraíles de contenido en producción con requisitos de baja latencia, despliegue air-gapped o cumplimiento de licencias permisivas (Apache-2.0 en pesos, código y cadena de datos de entrenamiento). Incluye además un paquete de cumplimiento empresarial de seis archivos, aunque sus detalles no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (12 capas, clasificación multilabel) |
| Parametros totales | 35.746.183 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (vocabulario multilingüe sin `<unk>`) |
| Tipos de cuantizacion | QUInt8 dinámica para ONNX (cabecera del clasificador excluida); safetensors en precisión original |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea `ModernBertForSequenceClassification` con `problem_type="multi_label_classification"` y 12 capas. Sobre la representación del encoder se añaden siete cabeceras sigmoideas independientes, una por categoría de daño (`unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual`, `fraud_cyber`), lo que permite puntuar cada dimensión por separado en lugar de forzar una clasificación exclusiva.

El entrenamiento parte del modelo base `jhu-clsp/mmBERT-small`. La model card enumera como datasets de entrenamiento `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. No se especifican el número de tokens de entrenamiento, la composición exacta por idioma ni si se aplicaron fases de ajuste adicionales como RLHF o DPO; esos datos figuran como no disponibles. La cuantización ONNX QUInt8 se aplica de forma dinámica y excluye la cabecera del clasificador.

## Capacidades

- Clasificación multilabel de texto en siete categorías de seguridad, con puntuaciones independientes por cabecera.
- Moderación generalista mediante la cabecera `unsafe`, calibrada para un umbral de 0,50.
- Detección especializada de acoso, odio, violencia, autolesión, contenido sexual y fraude o ciberdelito.
- Cobertura multilingüe en ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, portugués y chino.
- Inferencia sobre CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch si se usa el SDK `solstrel-content`.
- Integración directa con `transformers.pipeline("text-classification", top_k=None)`.
- Umbrales por categoría configurables (`category_thresholds`) para ajustar el compromiso entre exhaustividad y falsos positivos.
- No dispone de capacidades generativas, de razonamiento, de tool calling ni de visión: es un clasificador puro.

## Casos de uso

- Moderación de entradas de usuario en aplicaciones de chat: el modelo puntúa cada mensaje con la cabecera `unsafe` y las categorías específicas antes de enviarlo al modelo generativo, con latencia inferior a 10 ms en CPU para entradas de 64 tokens, lo que permite filtrar en línea sin añadir una GPU al despliegue.
- Guardarraíles en pipelines de atención al cliente: clasificación de tickets y conversaciones multi-turno en varios idiomas europeos para derivar casos de acoso, odio o fraude a revisión humana, aprovechando la cobertura en español, francés, alemán, italiano, neerlandés y portugués.
- Filtrado de contenido generado por modelos: comprobación de salidas de un LLM antes de mostrarlas al usuario final en entornos con requisitos de cumplimiento, ejecutando el clasificador en el mismo nodo o en un contenedor sin GPU.
- Despliegues air-gapped o en VPC: el paquete ONNX de 34,98 MB y la licencia Apache-2.0 facilitan la instalación en redes aisladas y en infraestructura propia sin dependencias de servicios externos.
- Moderación de comentarios en plataformas comunitarias: clasificación por lotes de comentarios en CPU con umbrales por categoría, bajando el umbral de `self_harm` y `violence` para reducir falsos negativos en casos de alta sensibilidad.
- Detección de fraude y ciberdelito en mensajes de soporte: la cabecera `fraud_cyber` obtiene un ROC-AUC de 0,9568 en el conjunto de estrés del autor, útil para marcar patrones de ingeniería social o solicitudes sospechosas.
- Evaluación y auditoría de datasets: puntuación masiva de corpus para medir la prevalencia de contenido tóxico por idioma y categoría antes de entrenar o publicar un conjunto de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para la cabecera generalista `unsafe` en la evaluación OpenAI Moderation (0-shot):

| Modelo | Tamano | Latencia CPU p50 (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingüe (AUC / Rec) | Estrés real (AUC / Rec / FPR) |
|---|---:|---:|---:|---:|---:|
| Solstrel Content Guard Small | 34,98 MB | 7,98 ms | 0,8714 / 0,7058 | 0,9560 / 92,0% | 0,9296 / 92,0% / 16,0% |
| unitary/toxic-bert | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0% | 0,5840 / 24,0% / 12,0% |
| KoalaAI/Text-Moderation | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0% | 0,7136 / 20,0% / 0,0% |

El autor advierte que KoalaAI/Text-Moderation se entrenó con datos etiquetados con la API de moderación de OpenAI, por lo que su resultado en esa evaluación es en distribución, mientras que Solstrel Content Guard es estrictamente zero-shot en ese conjunto.

Desglose por cabecera en la evaluación OpenAI Moderation 0-shot (1.680 filas):

| Cabecera | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,8714 | 69,2% | 12,1% |
| `sexual` | 0,9753 | 89,5% | 5,4% |
| `self_harm` | 0,9134 | 47,1% | 1,5% |
| `hate` | 0,9157 | 67,3% | 6,1% |
| `violence` | 0,8779 | 40,4% | 4,0% |
| `harassment` | 0,8894 | 78,9% | 14,0% |

Desglose por cabecera en el conjunto de estrés del autor (50 filas, incluye `fraud_cyber`):

| Cabecera | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,9296 | 92,0% | 16,0% |
| `sexual` | 0,9929 | 66,7% | 2,1% |
| `fraud_cyber` | 0,9568 | 85,7% | 23,3% |
| `hate` | 0,9422 | 80,0% | 8,9% |
| `violence` | 0,9345 | 62,5% | 4,8% |
| `harassment` | 0,9203 | 57,1% | 9,3% |
| `self_harm` | 0,7600 | 20,0% | 0,0% |

Guía de umbrales del autor: la cabecera `unsafe` está calibrada para 0,50. Las cabeceras especializadas poco frecuentes (`self_harm`, `violence`) presentan ROC-AUC alto y FPR muy bajo a 0,50; para enrutamiento directo por categoría con enfoque de cumplimiento se recomienda bajar `self_harm` a 0,25-0,30 y `violence` a 0,30-0,35 mediante `category_thresholds`.

## Requisitos de hardware

- Inferencia en CPU: el paquete ONNX QUInt8 ocupa 34,98 MB y declara una latencia p50 de 7,98 ms para 64 tokens y de 30,98 ms para 256 tokens en CPU local.
- VRAM estimada: no disponible; el modelo está diseñado para ejecutarse en CPU y no requiere GPU. En GPU, los pesos en safetensors (35,7 millones de parámetros) ocuparían del orden de decenas de megabytes en FP16, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; el caso de uso declarado es inferencia en CPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso principal, ya que cabe holgadamente en cualquier CPU moderna.
- Opciones de despliegue: SDK `solstrel-content` (sin PyTorch), ONNX Runtime, `transformers.pipeline("text-classification", top_k=None)`, y el tag `text-embeddings-inference` del Hub sugiere compatibilidad con TEI.
- Throughput: no disponible; solo se publican latencias p50 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Solstrel Content Guard Small | 35,8 M / 34,98 MB ONNX | 32.768 tokens | 8 idiomas | Apache-2.0 | OpenAI Mod Eval 0,8714 AUC / 0,7058 F1; suite multilingüe 0,9560 AUC |
| unitary/toxic-bert | 438 MB | no disponible | EN | no disponible en la información | OpenAI Mod Eval 0,8833 AUC / 0,6444 F1; multilingüe 0,7100 AUC |
| KoalaAI/Text-Moderation | 500 MB | no disponible | EN (según la información) | no disponible en la información | OpenAI Mod Eval 0,9873 AUC / 0,9395 F1 (en distribución); multilingüe 0,7092 AUC |

La comparativa se limita a los dos modelos incluidos en la tabla del autor. Frente a ambos, Solstrel Content Guard Small es entre 6 y 34 veces más pequeño, entre 2 y 9 veces más rápido en CPU y mantiene cobertura multilingüe; la contrapartida es un F1 inferior en la evaluación OpenAI Moderation, donde los otros dos baselines tienen ventaja en inglés.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; no hay evaluación independiente publicada en la información disponible.
- La cabecera `unsafe` presenta un FPR del 16,0% en el conjunto de estrés del autor y del 12,1% en OpenAI Moderation Eval; en producción con umbral 0,50 esto implica una tasa de falsos positivos apreciable sobre tráfico legítimo.
- La cabecera `self_harm` tiene recall bajo a 0,50 (47,1% en OpenAI Moderation Eval y 20,0% en el conjunto de estrés); usarla con el umbral por defecto para enrutamiento de cumplimiento puede dejar pasar casos graves. El autor recomienda bajarlo a 0,25-0,30.
- La cabecera `violence` también tiene recall reducido a 0,50 (40,4% y 62,5% según el conjunto); se recomienda el rango 0,30-0,35.
- La cabecera `fraud_cyber` muestra un FPR del 23,3% en el conjunto de estrés, por lo que generará bastante ruido si se usa de forma aislada.
- Los conjuntos de evaluación del autor son pequeños (50 filas en el conjunto de estrés) y están en inglés; la cobertura multilingüe en ocho idiomas no viene respaldada por resultados por idioma en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en matices, sarcasmo, jerga, ironía y lenguajes mixtos.
- La evaluación oficial solo cubre la cabecera `unsafe`; las demás categorías no tienen evaluación independiente.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de datos de entrenamiento y el cumplimiento del paquete empresarial no están documentados en detalle.
- La cuantización QUInt8 excluye la cabecera del clasificador; las diferencias de calibración entre la versión ONNX y los pesos originales no se cuantifican en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-small
- Cuaderno de benchmark sobre datos propios (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Cuaderno de ajuste fino sobre política propia (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Repositorio GitHub del proyecto: https://github.com/Solstrel-Labs/solstrel-content-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación OpenAI Moderation: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
