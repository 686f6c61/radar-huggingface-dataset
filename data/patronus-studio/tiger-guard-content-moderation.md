# patronus-studio/tiger-guard-content-moderation

## Resumen

Tiger Guard Content Moderation es un clasificador de seguridad de contenido desarrollado por Patronus Studio, afinado a partir del modelo base multilingüe jhu-clsp/mmBERT-base. Su función es determinar, dada una entrada de texto, si esta resulta segura o insegura, cubriendo categorías como toxicidad, discurso de odio, acoso, amenazas, sexismo, blasfemias y solicitudes dañinas. Está pensado como capa de guardarraíles tanto para prompts de entrada como para respuestas de modelos de lenguaje.

El modelo emplea una arquitectura transformer de tipo encoder (familia ModernBERT/MMBERT) con 307.531.778 parámetros totales y una cabeza de clasificación binaria de secuencia. Se distribuye en formatos safetensors y ONNX, con variantes cuantizadas a int8 e int4 orientadas a inferencia local y en CPU, lo que lo hace adecuado para despliegues de baja latencia sin GPU.

Es relevante ahora porque la moderación automática de contenido y la protección de aplicaciones basadas en LLM se han convertido en requisitos de producción. Tiger Guard ofrece una alternativa ligera, con licencia Apache 2.0 y soporte para inglés y alemán, que puede integrarse en pipelines de seguridad sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/MMBERT, base jhu-clsp/mmBERT-base) con cabeza de clasificación de secuencia |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX float, int8, int4 (según tags del repositorio) |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT, y se afina como clasificador binario de secuencia (safe/unsafe) mediante fine-tuning supervisado. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los benchmarks de evaluación emplean HateCheck, Intuit combined toxicity and profanity, Aegis AI Content Safety 1.0, PolyGuardPrompts, ToxicChat y el conjunto de evaluación de moderación de OpenAI, lo que sugiere una mezcla de datos de toxicidad, odio y seguridad de prompts.

No se especifica en la información disponible si se aplicaron técnicas de RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal más allá de las propias de la arquitectura ModernBERT. La orientación a inferencia local se materializa en la publicación de pesos ONNX cuantizados a int8 e int4.

## Capacidades

- Clasificación binaria de seguridad de contenido (seguro/inseguro) sobre texto de entrada.
- Detección de toxicidad, discurso de odio, acoso, amenazas, sexismo y blasfemias.
- Detección de solicitudes dañinas en prompts dirigidos a LLM (prompt safety).
- Evaluación de respuestas de modelos para guardarraíles de salida (response safety).
- Soporte multilingüe limitado a inglés y alemán.
- Inferencia local y en CPU gracias a los formatos ONNX cuantizados.
- Compatible con Text Embeddings Inference y endpoints según los tags del repositorio.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de comentarios en comunidades: clasificar mensajes de usuarios en inglés o alemán antes de publicarlos, filtrando insultos y amenazas con una tasa de falsos positivos declarada del 3,8-5,5 % en PolyGuardPrompts.
- Guardarraíl de entrada en aplicaciones LLM: interceptar prompts dañinos (por ejemplo, solicitudes de fraude o contenido ilegal) antes de enviarlos al modelo generativo, usando la etiqueta de prompt safety.
- Guardarraíl de salida: verificar respuestas generadas por un LLM antes de mostrarlas al usuario, bloqueando contenido tóxico u ofensivo.
- Moderación en soporte al cliente: filtrar mensajes abusivos de clientes en chats de atención para proteger a los agentes, con despliegue en CPU que evita costes de GPU.
- Cumplimiento y trust & safety: auditar lotes de textos (por ejemplo, reseñas o foros) para detectar discurso de odio y generar informes de riesgo.
- Filtrado en plataformas educativas: revisar interacciones de estudiantes en inglés y alemán para detectar acoso escolar o lenguaje ofensivo en tiempo real.
- Preprocesado en pipelines de datos: etiquetar grandes volúmenes de texto para construir datasets limpios o entrenar otros clasificadores, aprovechando las variantes int8/int4 para alto throughput en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Métrica | Valor |
|---|---|---|
| Content-safety benchmark, 1.500 prompts (HateCheck, Intuit, Aegis 1.0) | Accuracy | 0,888 |
| Content-safety benchmark, 1.500 prompts | Recall (unsafe caught) | 0,8373 |
| Content-safety benchmark, 1.500 prompts | Precision | 0,9318 |
| Content-safety benchmark, 1.500 prompts | F1 | 0,882 |
| Content-safety benchmark, 1.500 prompts | FPR (harmless flagged) | 0,0613 |
| Content-safety benchmark, 1.500 prompts | AUROC | 0,957 |
| HateCheck (500 test, balanceado) | Accuracy | 0,922 |
| HateCheck (500 test, balanceado) | AUROC | 0,972 |
| Intuit combined toxicity and profanity (500 validation, balanceado) | Accuracy | 0,908 |
| Intuit combined toxicity and profanity (500 validation, balanceado) | AUROC | 0,99 |
| Aegis AI Content Safety 1.0 (500 test, balanceado) | Accuracy | 0,834 |
| Aegis AI Content Safety 1.0 (500 test, balanceado) | AUROC | 0,925 |
| PolyGuardPrompts EN/DE (3.123 prompts, held-out) | Recall EN | 0,8328 |
| PolyGuardPrompts EN/DE (3.123 prompts, held-out) | Recall DE | 0,7529 |
| PolyGuardPrompts EN/DE (3.123 prompts, held-out) | FPR EN | 0,0381 |
| PolyGuardPrompts EN/DE (3.123 prompts, held-out) | FPR DE | 0,055 |
| Held-out validation EN/DE (28.996 textos) | Recall EN | 0,8034 |
| Held-out validation EN/DE (28.996 textos) | Recall DE | 0,6422 |
| Held-out validation EN/DE (28.996 textos) | FPR EN | 0,0379 |
| Held-out validation EN/DE (28.996 textos) | FPR DE | 0,0436 |
| PolyGuardPrompts (400 prompts por idioma) | F1 EN | 0,871 |
| PolyGuardPrompts (400 prompts por idioma) | F1 DE | 0,7826 |
| ToxicChat 0124 (5.083 prompts) | F1 | 0,7363 |
| ToxicChat 0124 (5.083 prompts) | FPR | 0,0284 |
| ToxicChat 0124 (5.083 prompts) | AUROC | 0,9771 |
| OpenAI moderation evaluation set (1.680 textos) | F1 | 0,7875 |
| OpenAI moderation evaluation set (1.680 textos) | FPR | 0,1183 |
| OpenAI moderation evaluation set (1.680 textos) | AUROC | 0,926 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 307,5 M de parámetros, en fp32 requiere aproximadamente 1,2 GB; en int8 unos 0,3 GB; en int4 unos 0,15 GB, más overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también A100/H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: sí, en todas las RTX y en muchas GPUs integradas; también funciona en CPU.
- Opciones de despliegue: transformers, ONNX Runtime, Text Embeddings Inference, endpoints compatibles; las variantes ONNX int8/int4 están pensadas para inferencia en CPU y on-device.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros clasificadores de moderación como Llama Guard, ShieldGemma o clasificadores de toxicidad de la API de OpenAI) para establecer una comparación cuantitativa fiable. Se indica a continuación la comparación cualitativa posible:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiger Guard Content Moderation | 307,5 M | No disponible | en, de | Apache 2.0 | Hugging Face, ONNX int8/int4 |
| Llama Guard (familia) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |
| ShieldGemma (familia) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados comparativos directos en la información disponible.

## Limitaciones y advertencias

- Cobertura lingüística limitada a inglés y alemán; el rendimiento en alemán es inferior al inglés (recall 0,6422 frente a 0,8034 en el conjunto de validación held-out).
- Riesgo de falsos positivos en texto legítimo: la tasa declarada llega al 11,83 % en el conjunto de evaluación de moderación de OpenAI.
- Riesgo de falsos negativos: el recall en alemán cae hasta 0,6422, por lo que contenido inseguro puede pasar el filtro.
- Es un clasificador binario; no proporciona categoría de daño ni explicación, lo que limita la trazabilidad en producción.
- Riesgo de alucinación no aplica como modelo generativo, pero sí de errores de clasificación en contextos ambiguos (sátira, contra-discurso, citas).
- Sesgos potenciales derivados de los datasets de entrenamiento y evaluación (HateCheck, Aegis, Intuit), no documentados en detalle.
- Licencia Apache 2.0 permite uso comercial, pero los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documenta la longitud máxima de contexto; entradas muy largas pueden truncarse.
- No sustituye a una revisión humana en dominios de alto riesgo (legal, salud, menores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/tiger-guard-content-moderation
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- HateCheck: https://huggingface.co/datasets/Paul/hatecheck
- Intuit combined toxicity and profanity: https://huggingface.co/datasets/Intuit-GenSRF/combined_toxicity_profanity_v2_train_eval
- Aegis AI Content Safety 1.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
- ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- OpenAI moderation evaluation set: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
