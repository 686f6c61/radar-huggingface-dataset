# Solstrel-Labs/solstrel-content-guard-small

## Resumen

Solstrel Content Guard Small es un modelo de clasificación de texto multilingüe diseñado para moderación de contenido y guardarraíles de seguridad (guardrails). Lo desarrolla Solstrel-Labs y se construye sobre el encoder jhu-clsp/mmBERT-small, afinado como `ModernBertForSequenceClassification` con `problem_type="multi_label_classification"`. Con 35,8 millones de parámetros y 12 capas, su propuesta de valor es ofrecer moderación local en CPU con latencia muy baja (7,98 ms p50 para 64 tokens en ONNX Runtime) y un tamaño cuantizado de 34,98 MB.

El modelo resuelve un problema concreto: filtrar prompts, mensajes de chat, tickets de soporte y salidas de LLM sin enviar texto del usuario a APIs de terceros ni pagar costes por token. Expone siete cabezas sigmoideas independientes (`unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual`, `fraud_cyber`) sobre un vocabulario multilingüe sin tokens `<unk>` de 32.768 entradas, con soporte declarado para inglés, alemán, francés, español, italiano, neerlandés, portugués y chino.

Es relevante ahora porque la moderación de contenido en despliegues empresariales exige alternativas ejecutables en entornos aislados (air-gapped) o VPC, con licencia permisiva. El modelo se publica bajo Apache-2.0 y su cadena de datos de entrenamiento se declara 100 % compatible con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification`, 12 capas |
| Parametros totales | 35.746.183 (35,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (vocabulario multilingüe sin `<unk>`) |
| Tipos de cuantizacion | QUInt8 dinámica (ONNX, cabeza clasificadora excluida); pesos safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe de 12 capas y 35,8 M de parámetros con vocabulario de 32.768 tokens sin tokens `<unk>`. Sobre esa base se añade una cabeza de clasificación multi-etiqueta con siete salidas sigmoideas independientes: `unsafe` (cabeza generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`. Al ser multi-etiqueta, un mismo texto puede activar varias categorías simultáneamente.

Los datos de entrenamiento declarados incluyen nvidia/Aegis-AI-Content-Safety-Dataset-2.0, nvidia/Nemotron-3.5-Content-Safety-Dataset, ToxicityPrompts/PolyGuardMix, google/civil_comments, OpenAssistant/oasst1, ucberkeley-dlab/measuring-hate-speech y google-research-datasets/mbpp. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO (en un modelo de clasificación no sería lo habitual). La cuantización QUInt8 dinámica se aplica a los pesos ONNX excluyendo la cabeza clasificadora, lo que reduce el artefacto a 34,98 MB manteniendo la precisión de las salidas.

## Capacidades

- Clasificación multi-etiqueta de contenido inseguro en siete categorías independientes: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Moderación multilingüe en ocho idiomas (en, de, fr, es, it, nl, pt, zh) con un único modelo y vocabulario sin `<unk>`.
- Inferencia en CPU local sin PyTorch mediante el SDK `solstrel-content` (ONNX Runtime) o vía `transformers.pipeline("text-classification", top_k=None)`.
- Umbrales por categoría configurables (`category_thresholds`) para ajustar recall y falsos positivos en cabezas especialistas.
- Compatible con Text Embeddings Inference y endpoints compatibles según los metadatos del Hub.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Su función es puntuar texto de entrada.

## Casos de uso

- Moderación de prompts de usuario en una pasarela de LLM: el modelo se ejecuta en la misma máquina o contenedor que la pasarela y filtra entradas antes de reenviarlas al modelo generativo, con 7,98 ms p50 por petición de 64 tokens y sin coste por token.
- Moderación de salidas de LLM (guardrail de salida): se puntúa la respuesta generada antes de mostrarla al usuario, activando bloqueo o reescritura si la cabeza `unsafe` o alguna categoría especialista supera el umbral configurado.
- Filtrado de tickets de soporte y mensajes de chat en entornos corporativos: el despliegue en VPC o air-gapped evita enviar texto de clientes a APIs externas, cumpliendo requisitos de residencia de datos.
- Clasificación de comentarios en foros y plataformas UGC multilingües: las siete cabezas permiten enrutar cada caso a colas de revisión distintas (acoso, odio, violencia, fraude) en lugar de un único binario.
- Detección de fraude y contenido de ciberseguridad en mensajes entrantes: la cabeza `fraud_cyber` (ROC-AUC 0,9568 en el conjunto de estrés declarado) permite marcar intentos de phishing o ingeniería social antes de que lleguen a un agente humano.
- Pre-filtrado en pipelines de anotación y curación de datasets: el modelo descarta o etiqueta automáticamente muestras tóxicas antes de un etiquetado humano, reduciendo el volumen de revisión manual.
- Guardrail en aplicaciones de asistencia a menores o salud mental: la cabeza `self_harm` (ROC-AUC 0,9134 en evaluación 0-shot) permite disparar protocolos de escalado con umbrales ajustados a la baja (0,25–0,30 según la guía del autor).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub):

| Modelo | Tamano | CPU p50 (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingue (AUC / Rec) | Stress real (AUC / Rec / FPR) |
|---|---:|---:|---:|---:|---:|
| Solstrel Content Guard Small (0-shot OAI) | 34,98 MB | 7,98 ms | 0,8714 / 0,7058 | 0,9560 / 92,0 % | 0,9296 / 92,0 % / 16,0 % |
| unitary/toxic-bert (EN toxicity) | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0 % | 0,5840 / 24,0 % / 12,0 % |
| KoalaAI/Text-Moderation (entrenado en OAI Mod) | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0 % | 0,7136 / 20,0 % / 0,0 % |

Nota del autor: KoalaAI/Text-Moderation se entrenó directamente sobre datos etiquetados con la API de moderación de OpenAI (in-distribution), mientras que Solstrel Content Guard es estrictamente zero-shot en esa evaluación.

Desglose por cabeza, evaluación 0-shot OpenAI Moderation (1.680 filas):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,8714 | 69,2 % | 12,1 % |
| `sexual` | 0,9753 | 89,5 % | 5,4 % |
| `self_harm` | 0,9134 | 47,1 % | 1,5 % |
| `hate` | 0,9157 | 67,3 % | 6,1 % |
| `violence` | 0,8779 | 40,4 % | 4,0 % |
| `harassment` | 0,8894 | 78,9 % | 14,0 % |

Desglose por cabeza, suite de estrés real (50 filas, incluye `fraud_cyber`):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,9296 | 92,0 % | 16,0 % |
| `sexual` | 0,9929 | 66,7 % | 2,1 % |
| `fraud_cyber` | 0,9568 | 85,7 % | 23,3 % |
| `hate` | 0,9422 | 80,0 % | 8,9 % |
| `violence` | 0,9345 | 62,5 % | 4,8 % |
| `harassment` | 0,9203 | 57,1 % | 9,3 % |
| `self_harm` | 0,7600 | 20,0 % | 0,0 % |

## Requisitos de hardware

- Inferencia en CPU sin GPU: el artefacto ONNX QUInt8 ocupa 34,98 MB y se ejecuta con ONNX Runtime; latencia declarada de 7,98 ms p50 para 64 tokens y 30,98 ms p50 para 256 tokens.
- VRAM estimada: no aplica en el modo CPU. En GPU, los pesos safetensors de 35,8 M de parámetros ocupan aproximadamente 143 MB en fp32 y unos 72 MB en fp16 (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede alojar el modelo con holgura; no es necesario hardware de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, con un consumo de memoria mínimo.
- Opciones de despliegue: SDK `solstrel-content` (ONNX Runtime, sin PyTorch), `transformers.pipeline("text-classification")`, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: los únicos datos publicados son los p50 en CPU local (7,98 ms a 64 tokens, 30,98 ms a 256 tokens); no hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano en disco | Enfoque |
|---|---|---|---|---|---|---|
| Solstrel Content Guard Small | 35,8 M | 32.768 | 8 idiomas | Apache-2.0 | 34,98 MB (ONNX QUInt8) | 7 cabezas de moderación multilingüe |
| unitary/toxic-bert | No disponible | No disponible (BERT base) | Inglés | No disponible en la información | 438 MB | Toxicidad en inglés |
| KoalaAI/Text-Moderation | No disponible | No disponible | Inglés | No disponible en la información | 500 MB | Moderación entrenada sobre etiquetas de OpenAI |

El modelo de Solstrel es entre 6 y 34 veces más pequeño en disco que las dos alternativas y entre 2 y 9 veces más rápido en CPU según las cifras del autor. Su ventaja principal es la cobertura multilingüe y multi-categoría con licencia Apache-2.0 explícita; sus alternativas comparadas no declaran licencia en la información disponible y se centran en inglés.

## Limitaciones y advertencias

- El recall en cabezas especialistas a umbral 0,50 es bajo: `violence` (40,4 %) y `self_harm` (47,1 %) en la evaluación 0-shot, y `self_harm` (20,0 %) en la suite de estrés. El autor recomienda bajar umbrales (`self_harm` 0,25–0,30, `violence` 0,30–0,35) si se enruta por categoría con requisitos de alto recall.
- La tasa de falsos positivos de la cabeza generalista `unsafe` es del 12,1 % en evaluación 0-shot y del 16,0 % en la suite de estrés; en `fraud_cyber` alcanza el 23,3 %.
- El modelo es un clasificador, no un generador: no razona, no explica sus decisiones y no puede matizar falsos positivos por contexto semántico complejo.
- Los resultados de benchmarks son declarados por el autor y no están verificados por el Hub; la suite de estrés real tiene solo 50 filas, por lo que las métricas tienen alta varianza.
- El modelo no se ha evaluado (según la información disponible) en idiomas fuera de los ocho declarados; el rendimiento en español, italiano, neerlandés, portugués y chino se reporta agregado en la suite multilingüe, sin desglose por idioma.
- Riesgo de sesgo: no se documentan análisis de sesgo por grupo demográfico ni calibración por subpoblación; en moderación de contenido esto puede traducirse en tasas de falsos positivos desiguales entre variantes dialectales o sociolectos.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, la responsabilidad sobre la decisión final de moderación (bloqueo, escalado, sanción) recae en el operador; conviene combinar el modelo con revisión humana en categorías sensibles como `self_harm`.
- La model card aparece truncada en la sección de limitaciones conocidas ("Known limitations:"), por lo que puede haber caveats adicionales del autor no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-small
- Notebook de benchmark (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Repositorio GitHub del SDK: https://github.com/Solstrel-Labs/solstrel-content-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset de entrenamiento (Aegis): https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset de entrenamiento (Nemotron Content Safety): https://huggingface.co/datasets/nvidia/Nemotron-3.5-Content-Safety-Dataset
- Dataset de entrenamiento (PolyGuardMix): https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset de entrenamiento (Civil Comments): https://huggingface.co/datasets/google/civil_comments
- Dataset de entrenamiento (OASST1): https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset de entrenamiento (Measuring Hate Speech): https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Dataset de entrenamiento (MBPP): https://huggingface.co/datasets/google-research-datasets/mbpp
