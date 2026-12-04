# OliverVS/distilbert-base-uncased-distilled-clinc

## Resumen

`distilbert-base-uncased-distilled-clinc` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el conjunto de datos CLINC (dominio de detección de intenciones en asistentes conversacionales), aunque la model card no detalla explícitamente la composición del dataset de entrenamiento. Lo desarrolla el usuario OliverVS y se publica bajo licencia Apache 2.0, con un total de 67.069.591 parámetros y un tamaño de repositorio de 0,3 GB.

El modelo resuelve una tarea acotada: clasificación de secuencias (predicción de una etiqueta por entrada), orientada presumiblemente a la detección de intenciones en textos cortos en inglés. No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso; su utilidad se limita a la inferencia de clasificación sobre texto.

Es relevante ahora por su bajo coste computacional (arquitectura DistilBERT, ~67 M de parámetros) y su licencia permisiva, lo que lo hace desplegable en CPU o GPU de gama baja para pipelines de clasificación de alto throughput. No obstante, la información pública es muy escasa: la model card está generada automáticamente y no documenta el dataset, los idiomas ni los usos previstos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parámetros totales | 67.069.591 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el tokenizador base es uncased en inglés, pero no se declara oficialmente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 67 M de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esa base se aplicó un fine-tuning supervisado para clasificación de texto, con los siguientes hiperparámetros declarados: learning rate 2e-05, batch size de entrenamiento y evaluación de 48, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 10 épocas. El entrenamiento se realizó con Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

La model card indica que el modelo se entrenó sobre "an unknown dataset" (un dataset desconocido), por lo que no se dispone de información sobre el número de tokens, la composición del corpus ni si hubo RLHF/DPO (no aplicable en un modelo de clasificación). No se documentan innovaciones técnicas adicionales más allá del propio proceso de destilación heredado de DistilBERT. El step final registrado es 3180 (10 épocas con 318 steps por época), lo que sugiere un conjunto de entrenamiento de aproximadamente 15.000 ejemplos con batch 48.

## Capacidades

- Clasificación de texto: asigna una etiqueta a una secuencia de entrada (pipeline `text-classification`).
- Detección de intenciones (presumiblemente, dado el nombre "clinc"), aunque la model card no lo confirma explícitamente.
- Inferencia rápida y de bajo coste gracias a los 67 M de parámetros.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no declaradas).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de intenciones en chatbots: el modelo puede etiquetar mensajes de usuario en un asistente conversacional para enrutarlos al flujo adecuado, aprovechando su bajo coste por inferencia.
- Moderación de contenido simple: clasificación de textos cortos en categorías predefinidas en pipelines de alto volumen.
- Enrutamiento de tickets de soporte: asignación automática de una categoría a consultas entrantes antes de derivarlas a un agente humano.
- Análisis de sentimiento o temática en lotes: procesamiento por lotes de reseñas o comentarios con un modelo de 67 M que cabe en CPU.
- Etiquetado de datos a gran escala: preetiquetado de corpus para reducir el esfuerzo de anotación manual, con revisión humana posterior.
- Filtrado previo en pipelines RAG: clasificación rápida de consultas para decidir si requieren recuperación o respuesta directa.
- Despliegue en entornos con recursos limitados: inferencia en dispositivos edge o contenedores pequeños gracias al tamaño de 0,3 GB del repositorio.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación (loss 0,0420 y accuracy 0,9348). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,0420 |
| Accuracy (evaluación) | 0,9348 |

Evolución del entrenamiento declarada por el autor:

| Época | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0,8474 | 0,4390 | 0,6735 |
| 2 | 0,3283 | 0,1540 | 0,8474 |
| 3 | 0,1538 | 0,0836 | 0,9071 |
| 4 | 0,0998 | 0,0624 | 0,9181 |
| 5 | 0,0789 | 0,0529 | 0,9281 |
| 6 | 0,0688 | 0,0480 | 0,9310 |
| 7 | 0,0628 | 0,0456 | 0,9335 |
| 8 | 0,0593 | 0,0434 | 0,9326 |
| 9 | 0,0570 | 0,0425 | 0,9342 |
| 10 | 0,0557 | 0,0420 | 0,9348 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67 M de parámetros ≈ 268 MB de pesos) y en torno a 70 MB en int8.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 e incluso en CPU.
- Cabe en cualquier GPU de consumo e integrada; también en CPU con latencias de milisegundos por lote.
- Opciones de despliegue: transformers (pipeline), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y exportación a ONNX o cuantización para CPU.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto en lotes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tarea |
|---|---|---|---|---|
| distilbert-base-uncased-distilled-clinc (este) | 67 M | no disponible | apache-2.0 | Clasificación de texto |
| distilbert-base-uncased | 66 M | 512 tokens | apache-2.0 | Modelo base (encoder) |
| bert-base-uncased | 110 M | 512 tokens | apache-2.0 | Modelo base (encoder) |
| roberta-base | 125 M | 512 tokens | mit | Modelo base (encoder) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento ("an unknown dataset"), los idiomas ni los usos previstos.
- Riesgo de sobreajuste al dominio CLINC: el accuracy de evaluación (0,9348) puede no generalizar a otros dominios o distribuciones de texto.
- Sesgos conocidos: no documentados; al derivar de DistilBERT, puede heredar sesgos del corpus original de BERT (texto web en inglés).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Limitaciones de contexto e idioma: no declaradas; el tokenizador base es uncased en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el dataset, lo que puede afectar a la trazabilidad legal en producción.
- Caveat importante: con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OliverVS/distilbert-base-uncased-distilled-clinc
- Modelo base: https://huggingface.co/distilbert-base-uncased
