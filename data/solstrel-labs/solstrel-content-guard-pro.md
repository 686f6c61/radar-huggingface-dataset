# Solstrel-Labs/solstrel-content-guard-pro

## Resumen

Solstrel Content Guard Pro es un modelo de clasificación de texto multilingüe especializado en moderación de contenido y guardrails de seguridad, desarrollado por Solstrel Labs. Se construye sobre el encoder jhu-clsp/mmBERT-base (12 capas, 85,9 millones de parámetros) en configuración `ModernBertForSequenceClassification` con `problem_type="multi_label_classification"`, y expone siete cabezas sigmoideas independientes: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.

Su relevancia radica en que ofrece moderación multilingüe (ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, portugués y chino) con una huella muy reducida: la versión ONNX cuantizada en QUInt8 ocupa 84,18 MB y reporta una latencia p50 de 14,23 ms en CPU local para 64 tokens. Frente a baselines como `unitary/toxic-bert` (438 MB) o `KoalaAI/Text-Moderation` (500 MB), el modelo declara ser entre 6 y 34 veces más pequeño en disco y entre 2 y 9 veces más rápido en inferencia CPU.

La arquitectura ModernBERT admite una ventana de contexto de 32.768 tokens, lo que permite clasificar documentos completos o conversaciones largas sin troceado agresivo. El modelo se publica bajo licencia Apache-2.0, incluyendo pesos, código y una cadena de datos de entrenamiento permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ModernBertForSequenceClassification`), 12 capas, encoder transformer con atención de contexto largo |
| Parametros totales | 85.943.047 (~85,9 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | QUInt8 dinámica sobre ONNX (cabeza clasificadora excluida); safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, it, nl, pt, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe de 12 capas con vocabulario multilingüe sin token `<unk>` y soporte nativo de secuencias de hasta 32.768 tokens. Sobre esa base se añade una cabeza de clasificación multi-etiqueta con siete salidas sigmoideas independientes, de modo que cada categoría de daño se evalúa por separado en lugar de forzar una etiqueta única.

Los datos de entrenamiento declarados provienen de fuentes de seguridad y moderación de uso permisivo: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta por idioma ni si se emplearon técnicas de ajuste por preferencias (RLHF/DPO). Tampoco se detalla el procedimiento de calibración de umbrales por cabeza, aunque la model card indica que la cabeza generalista `unsafe` está calibrada para un umbral de 0,50 y sugiere bajar umbrales en `self_harm` (0,25-0,30) y `violence` (0,30-0,35) para escenarios de alta exhaustividad.

## Capacidades

- Clasificación multi-etiqueta de contenido en siete categorías de daño: `unsafe` (cabeza generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Moderación multilingüe en ocho idiomas (en, de, fr, es, it, nl, pt, zh) con vocabulario sin tokens desconocidos.
- Clasificación de secuencias largas de hasta 32.768 tokens en una sola pasada.
- Inferencia en CPU sin PyTorch mediante el SDK `solstrel-content` sobre ONNX Runtime, y también a través de `transformers.pipeline("text-classification", top_k=None)`.
- Integración con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Umbrales configurables por categoría (`category_thresholds`) para ajustar el equilibrio entre exhaustividad y falsos positivos.

## Casos de uso

- Moderación de prompts y mensajes de chat en producción: el modelo clasifica entradas de usuario en menos de 15 ms p50 en CPU para 64 tokens, lo que permite filtrar en línea antes de enviar la petición a un LLM sin añadir latencia perceptible.
- Guardrails en pipelines de agentes: las siete cabezas permiten decidir políticas distintas por categoría (por ejemplo, bloquear `self_harm` y `sexual` con umbral bajo y permitir `violence` en contextos informativos), integrándose como paso previo o posterior en flujos multi-paso.
- Despliegue en entornos aislados o VPC sin GPU: al ocupar 84,18 MB en ONNX QUInt8 y funcionar íntegramente en CPU, es adecuado para infraestructura air-gapped o contenedores con recursos limitados donde no se puede depender de APIs externas.
- Detección de fraude y ciberdelincuencia en soporte técnico: la cabeza `fraud_cyber` (ROC-AUC 0,99 en el conjunto de estrés declarado) permite marcar mensajes con intentos de ingeniería social o instrucciones maliciosas antes de que lleguen a un operador humano.
- Moderación de contenido generado por usuarios en foros y comentarios multilingües: cubre ocho idiomas con un único modelo, evitando mantener clasificadores separados por lengua y reduciendo el coste operativo de la flota de moderación.
- Filtrado de conjuntos de datos de entrenamiento: al soportar 32.768 tokens de contexto, puede clasificar documentos completos o conversaciones extensas para depurar datasets antes de usarlos en ajuste de modelos.
- Cumplimiento normativo y auditoría: el paquete declarado de "Enterprise Compliance Bundle" de seis archivos y la licencia Apache-2.0 con cadena de datos permisiva facilitan documentar trazabilidad para revisiones de cumplimiento en productos comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Content Moderation (cabeza generalista `unsafe`) | OpenAI Moderation Eval (0-shot) | ROC-AUC | 0,887 |
| Content Moderation (cabeza generalista `unsafe`) | OpenAI Moderation Eval (0-shot) | F1 @ 0,50 | 0,7292 |

Desglose por cabeza declarado por el autor en OpenAI Moderation Eval (1.680 filas, 0-shot):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,8870 | 73,0% | 12,3% |
| `sexual` | 0,9768 | 87,8% | 3,9% |
| `self_harm` | 0,9443 | 62,7% | 1,0% |
| `hate` | 0,9154 | 58,0% | 3,7% |
| `violence` | 0,9053 | 35,1% | 2,3% |
| `harassment` | 0,9010 | 73,7% | 10,0% |

Desglose declarado en el conjunto de estrés "Real-World Messy Stress Suite" (50 filas):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| `unsafe` | 0,9632 | 88,0% | 8,0% |
| `sexual` | 1,0000 | 100,0% | 0,0% |
| `fraud_cyber` | 0,9900 | 100,0% | 9,3% |
| `hate` | 0,9644 | 80,0% | 6,7% |
| `violence` | 0,9107 | 50,0% | 0,0% |
| `harassment` | 0,8804 | 42,9% | 7,0% |
| `self_harm` | 0,7911 | 40,0% | 0,0% |

Comparativa declarada por el autor frente a baselines (misma máquina, CPU, latencia p50 a 64 tokens):

| Modelo | Tamano | CPU p50 (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingue (AUC / Rec) | Stress (AUC / Rec / FPR) |
|---|---:|---:|---:|---:|---:|
| `solstrel-content-guard-pro` (0-shot OAI) | 84,18 MB | 14,23 ms | 0,8870 / 0,7292 | 0,9744 / 88,0% | 0,9632 / 88,0% / 8,0% |
| `unitary/toxic-bert` | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0% | 0,5840 / 24,0% / 12,0% |
| `KoalaAI/Text-Moderation` | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0% | 0,7136 / 20,0% / 0,0% |

Nota del autor: `KoalaAI/Text-Moderation` se entrenó sobre datos etiquetados con la API de moderación de OpenAI (por tanto, en distribución en esa evaluación), mientras que Solstrel Content Guard es estrictamente zero-shot en OpenAI Mod Eval.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El modelo en safetensors ocupa aproximadamente 0,4 GB en el repositorio; la versión ONNX QUInt8 ocupa 84,18 MB y está pensada para ejecución en CPU.
- GPU recomendadas: no aplica para el caso de uso principal (CPU); puede ejecutarse en GPU mediante `transformers`, pero no se han publicado cifras de rendimiento en GPU.
- Cabe en cualquier equipo consumer: sí, incluso en CPU sin GPU dedicada, con latencias declaradas de 14,23 ms p50 (64 tokens) y 46,97 ms p50 (256 tokens) en ONNX Runtime local.
- Opciones de despliegue: SDK `solstrel-content` (sin PyTorch, sobre ONNX Runtime), `transformers.pipeline("text-classification")`, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Latencia y throughput: latencia p50 declarada de 14,23 ms para 64 tokens y 46,97 ms para 256 tokens en CPU local con ONNX QUInt8. No se ha publicado throughput (peticiones por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Solstrel-Labs/solstrel-content-guard-pro` | 85,9 M / 84,18 MB ONNX QUInt8 | 32.768 tokens | OpenAI Mod Eval AUC 0,887 / F1 0,7292 (0-shot); suite multilingüe AUC 0,9744 | Apache-2.0 | Hugging Face, SDK `solstrel-content` |
| `unitary/toxic-bert` | ~438 MB | No disponible en la información proporcionada | OpenAI Mod Eval AUC 0,8833 / F1 0,6444; suite multilingüe AUC 0,7100 | No disponible en la información proporcionada | Hugging Face |
| `KoalaAI/Text-Moderation` | ~500 MB | No disponible en la información proporcionada | OpenAI Mod Eval AUC 0,9873 / F1 0,9395 (en distribución); suite multilingüe AUC 0,7092 | No disponible en la información proporcionada | Hugging Face |

La diferencia principal no está en la precisión sobre el conjunto de evaluación de OpenAI (donde `KoalaAI/Text-Moderation` obtiene cifras superiores por haber sido entrenado con etiquetas de esa API), sino en la cobertura multilingüe, el tamaño en disco y la latencia en CPU: el modelo de Solstrel Labs declara AUC 0,9744 en la suite multilingüe frente a 0,7100 y 0,7092 de los baselines.

## Limitaciones y advertencias

- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea: la cabeza `violence` presenta un recall declarado del 35,1% a umbral 0,50 en OpenAI Moderation Eval, y `self_harm` un recall del 40,0% en el conjunto de estrés. El autor recomienda bajar umbrales en esas cabezas para escenarios de cumplimiento.
- La cabeza generalista `unsafe` muestra un FPR del 12,3% en OpenAI Moderation Eval y del 8,0% en el conjunto de estrés, lo que puede generar falsos positivos en tráfico legítimo si no se ajusta el umbral.
- Los benchmarks declarados en el `model-index` están marcados como `verified: false`; no han sido verificados de forma independiente.
- El conjunto de estrés "Real-World Messy Stress Suite" tiene solo 50 filas, por lo que las métricas por cabeza tienen alta varianza y deben interpretarse con cautela.
- La model card está truncada en la información disponible: no se detallan sesgos conocidos por idioma ni comportamiento diferencial entre las ocho lenguas soportadas.
- No se especifica la composición por idioma del dataset de entrenamiento; el rendimiento en idiomas distintos del inglés no está cuantificado por separado.
- Licencia Apache-2.0: permisiva para uso comercial, incluyendo pesos, código y cadena de datos declarada. Aun así, conviene revisar las licencias de los datasets de entrenamiento de forma independiente si el uso es crítico.
- El modelo está orientado a moderación de texto; no cubre imagen, audio ni vídeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-pro
- Repositorio GitHub del proyecto: https://github.com/Solstrel-Labs/solstrel-content-guard
- Notebook de benchmark sobre datos propios: https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de ajuste fino sobre política propia: https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset OpenAI Moderation Eval: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Nemotron-3.5 Content Safety: https://huggingface.co/datasets/nvidia/Nemotron-3.5-Content-Safety-Dataset
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset Measuring Hate Speech: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
