# tartuNLP/Llama-3.1-EstLLM-70B-0826

## Resumen

Llama-3.1-EstLLM-70B-0826 es un modelo de lenguaje causal de 70.553.706.496 parámetros desarrollado por los grupos de investigación TartuNLP y TalTechNLP, obtenido mediante preentrenamiento continuado de meta-llama/Llama-3.1-70B sobre aproximadamente 60.000 millones de tokens adicionales con foco en estonio. Forma parte del proyecto EstLLM, financiado por el Ministerio de Educación e Investigación de Estonia dentro del programa "Estonian Language Technology Program 2018-2027".

El modelo está diseñado para mejorar las capacidades en estonio de un LLM multilingüe ya existente sin sacrificar el rendimiento en inglés. Se distribuye como modelo base de completado de texto, sin ajuste por instrucciones, por lo que su uso previsto es el fine-tuning posterior en tareas concretas y no el chat directo. Su relevancia radica en que cubre un hueco habitual en el ecosistema open source: modelos de gran tamaño (70B) con competencia real en una lengua de bajos recursos como el estonio, superando en varias tareas específicas al propio Llama-3.1-70B original y a modelos más pequeños especializados.

La ficha se basa en los metadatos del Hub y en la model card publicada; no se dispone de información detallada sobre la composición exacta del corpus de preentrenamiento ni sobre procesos de post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Llama-3.1-70B) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.1-70B soporta 128K tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en precision completa; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en, et |
| Licencia | llama3.1 (Llama 3.1 Community License Agreement) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del transformer causal de Llama-3.1-70B, con 70.553.706.496 parámetros en precisión completa. El entrenamiento consistió en un preentrenamiento continuado sobre aproximadamente 60.000 millones de tokens adicionales, partiendo de los pesos de meta-llama/Llama-3.1-70B. No se detalla en la información disponible la composición exacta del dataset, la proporción de tokens en estonio frente a inglés, ni si se aplicaron técnicas de RLHF, DPO u otro post-entrenamiento.

La model card indica explícitamente que se trata de un modelo base sin ajuste por instrucciones, orientado a fine-tuning en tareas downstream. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada. El trabajo asociado se describe en el artículo arXiv:2603.02041, "EstLLM: Enhancing Estonian Capabilities in Multilingual LLMs via Continued Pretraining and Post-Training", de Dorkin et al. (2026).

## Capacidades

- Generación de texto en estonio e inglés como modelo base de completado.
- Razonamiento y conocimiento evaluados mediante benchmarks de logits (belebele, exam, grammar, inflection, trivia, winogrande, xcopa, GlobalPIQA).
- Traducción inglés-estonio y estonio-inglés evaluada con BLEU sobre FLORES.
- Competencia gramatical y morfológica en estonio (tareas grammar-et e inflection-et), donde obtiene los mejores resultados de la comparativa.
- No incluye ajuste por instrucciones, por lo que no soporta de forma nativa tool calling, function calling, modo agente ni razonamiento multi-paso conversacional.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües limitadas a los idiomas declarados (en, et); el resto de idiomas del modelo base no están garantizados.

## Casos de uso

- Fine-tuning para generación de texto en estonio: el modelo sirve como punto de partida para ajustar tareas específicas (resumen, redacción administrativa, generación de contenido) gracias a su competencia morfológica y gramatical en estonio (grammar-et 0.8910, inflection-et 0.9258).
- Traducción automática en→et y et→en: con BLEU de 29.73 y 41.06 en FLORES respectivamente, es adecuado como base para sistemas de traducción de dominio específico tras fine-tuning.
- Sistemas de atención al cliente en estonio: tras ajuste por instrucciones, puede gestionar conversaciones multi-turno; la ventana de contexto del modelo base (hasta 128K tokens según Llama-3.1) permite mantener historial extenso.
- Procesamiento de documentos legales o administrativos estonios: su rendimiento en exam-et (0.717) y trivia-et (0.5000) lo hace útil como base para tareas de comprensión y extracción sobre corpus locales.
- Evaluación lingüística y benchmarks: puede emplearse como referencia en estudios comparativos de modelos multilingües para lenguas de bajos recursos.
- Generación de código y matemáticas en inglés: hereda las capacidades del Llama-3.1-70B base, aunque no se han publicado benchmarks específicos de código o matemáticas para esta variante.
- Investigación en preentrenamiento continuado: caso de estudio reproducible para analizar el impacto de 60B tokens adicionales en un modelo de 70B.

## Benchmarks y rendimiento

Resultados de logits en estonio (extracto de la tabla de la model card):

| Modelo | belebele-et | exam-et | grammar-et | inflection-et | trivia-et | winogrande-et | xcopa-et | GlobalPIQA-et |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-72B | 0.8944 | - | 0.8080 | 0.6177 | 0.3463 | 0.6570 | 0.6720 | 0.6000 |
| Llama-3.1-70B | 0.898 | 0.736 | 0.785 | 0.875 | 0.421 | 0.742 | 0.668 | 0.66 |
| **Llama-3.1-EstLLM-70B-0826** | 0.8042 | 0.717 | **0.8910** | **0.9258** | **0.5000** | 0.8042 | 0.7740 | 0.80 |
| gemma-3-27b-pt | 0.8989 | - | 0.9140 | 0.8821 | 0.3900 | 0.7702 | 0.80 | 0.70 |
| EuroLLM-22B-2512 | 0.8133 | - | 0.9030 | 0.6186 | 0.4238 | - | 0.79 | - |
| EuroLLM-9B | 0.699 | 0.618 | 0.663 | 0.44 | 0.371 | 0.692 | 0.712 | 0.69 |

Resultados en inglés:

| Modelo | belebele-en | MMLU-Redux | winogrande |
|---|---|---|---|
| Qwen2.5-72B | 0.9589 | - | 0.7822 |
| Llama-3.1-70B | 0.95 | - | 0.837 |
| **Llama-3.1-EstLLM-70B-0826** | 0.9278 | - | 0.7987 |
| gemma-3-27b-pt | 0.9411 | - | 0.7845 |

Traducción (BLEU en FLORES):

| Modelo | flores en→et | flores et→en |
|---|---|---|
| Qwen2.5-72B | 8.5776 | 23.82 |
| Llama-3.1-70B | 24 | 39.6 |
| **Llama-3.1-EstLLM-70B-0826** | **29.73** | 41.06 |
| EuroLLM-9B | 29.0 | 41.2 |
| gemma-3-27b-pt | 15.98 | 25.87 |

No se han publicado resultados de benchmarks estándar como MMLU completo, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 141 GB de pesos, por lo que se necesitan al menos 2 GPU de 80 GB (A100, H100) o 4 GPU de 40 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200; configuraciones multi-GPU con tensor parallelism.
- En consumer GPU: no cabe en una RTX 4090 (24 GB) sin cuantización agresiva; con cuantización a 4 bits (no publicada por el autor) se estiman ~40 GB, aún fuera de una sola GPU de consumo. Requiere cuantización a 2-3 bits o descarga por capas para GPUs de 24 GB, con degradación de calidad.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp (si se generan cuantizaciones GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estonio (grammar-et / inflection-et) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-EstLLM-70B-0826 | 70.5B | no disponible (base 128K) | 0.8910 / 0.9258 | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-70B | 70B | 128K | 0.785 / 0.875 | llama3.1 | Hugging Face |
| Qwen2.5-72B | 72B | 128K | 0.8080 / 0.6177 | Apache 2.0 | Hugging Face |
| EuroLLM-22B-2512 | 22B | no disponible | 0.9030 / 0.6186 | no disponible | Hugging Face |
| gemma-3-27b-pt | 27B | no disponible | 0.9140 / 0.8821 | Gemma | Hugging Face |

El modelo de 70B supera al Llama-3.1-70B original en grammar-et, inflection-et, trivia-et, winogrande-et, xcopa-et y GlobalPIQA-et, y en traducción en→et (29.73 frente a 24 BLEU), con una ligera caída en belebele-et y en inglés.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse directamente en chat ni en tareas de seguimiento de instrucciones sin fine-tuning previo.
- La sección de limitaciones de la model card está marcada como "TODO", por lo que no hay advertencias oficiales del autor.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de preentrenamiento de Llama-3.1-70B más los del corpus estonio adicional.
- Riesgo de alucinación: presente como en cualquier LLM; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Cobertura lingüística limitada a estonio e inglés; el rendimiento en otros idiomas del modelo base no está garantizado.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (umbral de 700 millones de usuarios mensuales, atribución, restricciones de uso), no es una licencia open source plena.
- El tamaño del repositorio (141.1 GB) implica requisitos de almacenamiento y ancho de banda elevados para su descarga y despliegue.
- No se dispone de cuantizaciones oficiales publicadas por el autor; cualquier cuantización es responsabilidad del usuario.
- El modelo se actualizó por última vez en diciembre de 2026; conviene verificar si existen versiones posteriores del proyecto EstLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-0826
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B
- Artículo arXiv: https://arxiv.org/abs/2603.02041
- Organización TartuNLP: https://huggingface.co/tartuNLP
- Organización TalTechNLP: https://huggingface.co/TalTechNLP
