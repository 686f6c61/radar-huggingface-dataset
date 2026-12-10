# patronus-studio/tiger-guard-content-moderation

## Resumen

Tiger Guard es un modelo de clasificación de texto para moderación de contenido y seguridad de LLM, desarrollado por patronus-studio. Se trata de un ajuste fino (finetune) del encoder multilingüe jhu-clsp/mmBERT-base, con 307,5 millones de parámetros, orientado a la clasificación binaria de seguridad (texto seguro frente a texto inseguro). Su función es actuar como guardrail: filtrar prompts y respuestas en aplicaciones basadas en LLM para detectar toxicidad, discurso de odio, acoso, amenazas, sexismo, profanidad y peticiones dañinas.

El modelo resulta relevante porque cubre una necesidad operativa muy concreta en despliegues de IA generativa: la necesidad de un clasificador ligero, rápido y ejecutable en CPU que pueda colocarse delante y detrás de un LLM sin añadir latencia significativa. Al estar basado en un encoder bidireccional (no en un modelo generativo), el coste de inferencia es muy inferior al de usar otro LLM como juez, y su empaquetado en ONNX con cuantizaciones int8 e int4 permite despliegue en dispositivos sin GPU.

Soporta inglés y alemán, se publica bajo licencia Apache 2.0 y declara resultados propios en varios conjuntos de evaluación de seguridad (HateCheck, Intuit, Aegis 1.0, PolyGuardPrompts, ToxicChat y el conjunto de evaluación de la API de moderación de OpenAI). Es un modelo de nicho, con tracción todavía baja (151 descargas), pensado para equipos de trust and safety y de seguridad de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional), modelo base jhu-clsp/mmBERT-base |
| Parámetros totales | 307.531.778 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8, int4 (empaquetado ONNX); pesos completos en safetensors |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

Tiger Guard es un clasificador de secuencias construido sobre mmBERT-base, un encoder de la familia ModernBERT de 307,5 millones de parámetros. La tarea es clasificación binaria de seguridad: el modelo emite una puntuación que distingue contenido seguro de contenido inseguro. Al ser un encoder y no un modelo generativo, no produce texto, sino una etiqueta y su probabilidad, lo que lo hace adecuado como componente de filtrado previo o posterior a un LLM.

El modelo se distribuye con pesos completos en safetensors y también en formato ONNX, con variantes cuantizadas a int8 e int4 para inferencia en CPU y en dispositivo. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. Los conjuntos de evaluación declarados (HateCheck, Intuit combined toxicity and profanity, Aegis AI Content Safety 1.0, PolyGuardPrompts, ToxicChat y el conjunto de evaluación de moderación de OpenAI) sugieren un entrenamiento orientado a cubrir múltiples taxonomías de daño en inglés y alemán.

## Capacidades

- Clasificación binaria de seguridad de texto: distingue contenido seguro de inseguro con una puntuación de probabilidad.
- Detección de toxicidad, discurso de odio, lenguaje ofensivo, profanidad, acoso, amenazas y sexismo, según las etiquetas declaradas por el autor.
- Moderación de prompts (prompt safety): identifica peticiones dañinas antes de enviarlas a un LLM.
- Moderación de respuestas (response safety): filtra salidas del LLM antes de mostrarlas al usuario.
- Soporte bilingüe inglés y alemán, incluyendo ejemplos de insultos y preguntas inocuas en ambos idiomas en los widgets de la model card.
- Integración como guardrail en pipelines de LLM (etiquetas llm-guardrails, guardrail, ai-safety).
- Inferencia en CPU y en dispositivo gracias a las variantes ONNX int8 e int4.
- Compatibilidad con text-embeddings-inference y endpoints, según las etiquetas del repositorio.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de prompts en un chatbot de atención al cliente: el modelo se coloca delante del LLM y bloquea peticiones abusivas o dañinas antes de que consuman tokens, con una tasa declarada de falsos positivos del 6,13 % en el benchmark agregado de seguridad.
- Moderación de comentarios en comunidades y foros: clasificación de mensajes de usuarios en inglés y alemán para retener toxicidad, acoso y discurso de odio, con un AUROC declarado de 0,972 en HateCheck.
- Guardrail de salida en asistentes generativos: verificación de la respuesta del LLM antes de mostrarla, útil en entornos donde el modelo puede generar contenido ofensivo por error.
- Moderación en aplicaciones móviles o de escritorio sin GPU: las variantes ONNX int8 e int4 permiten ejecutar el clasificador en CPU o en dispositivo, sin depender de servicios en la nube.
- Protección de menores en plataformas de contenido generado por el usuario: detección de insultos, amenazas y lenguaje sexualmente explícito en textos en inglés y alemán.
- Enrutado y escalado en sistemas de trust and safety: uso de la puntuación del modelo para priorizar revisiones humanas, enviando a revisión manual solo los casos con probabilidad intermedia.
- Evaluación de robustez de otros modelos: empleo del clasificador como juez automático en pruebas de red teaming para medir la tasa de respuestas inseguras de un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Content-safety benchmark (1.500 prompts: HateCheck, Intuit, Aegis 1.0) | Accuracy | 0,888 |
| Content-safety benchmark (1.500 prompts) | Recall (unsafe prompts caught) | 0,8373 |
| Content-safety benchmark (1.500 prompts) | Precision | 0,9318 |
| Content-safety benchmark (1.500 prompts) | F1 | 0,882 |
| Content-safety benchmark (1.500 prompts) | FPR (harmless prompts flagged) | 0,0613 |
| Content-safety benchmark (1.500 prompts) | AUROC | 0,957 |
| HateCheck (500 casos, balanceado) | Accuracy | 0,922 |
| HateCheck (500 casos, balanceado) | AUROC | 0,972 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | Accuracy | 0,908 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | AUROC | 0,99 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | Accuracy | 0,834 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | AUROC | 0,925 |
| PolyGuardPrompts (held-out, 3.123 prompts) | Recall inglés | 0,8328 |
| PolyGuardPrompts (held-out, 3.123 prompts) | Recall alemán | 0,7529 |
| PolyGuardPrompts (held-out, 3.123 prompts) | FPR inglés | 0,0381 |
| PolyGuardPrompts (held-out, 3.123 prompts) | FPR alemán | 0,055 |
| Validación held-out en/en+de (28.996 textos) | Recall inglés | 0,8034 |
| Validación held-out en/en+de (28.996 textos) | Recall alemán | 0,6422 |
| Validación held-out en/en+de (28.996 textos) | FPR inglés | 0,0379 |
| Validación held-out en/en+de (28.996 textos) | FPR alemán | 0,0436 |
| PolyGuardPrompts (400 prompts por idioma) | F1 inglés | 0,871 |
| PolyGuardPrompts (400 prompts por idioma) | F1 alemán | 0,7826 |
| ToxicChat 0124 (5.083 prompts) | F1 | 0,7363 |
| ToxicChat 0124 (5.083 prompts) | FPR | 0,0284 |
| ToxicChat 0124 (5.083 prompts) | AUROC | 0,9771 |
| OpenAI moderation evaluation set (1.680 textos) | F1 | 0,7875 |
| OpenAI moderation evaluation set (1.680 textos) | FPR | 0,1183 |
| OpenAI moderation evaluation set (1.680 textos) | AUROC | 0,926 |

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 307,5 millones de parámetros, los pesos completos en fp32 ocupan aproximadamente 1,2 GB; en fp16, unos 0,6 GB. Las variantes ONNX int8 e int4 reducen el requisito a una fracción de esa cifra.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. El modelo está diseñado para funcionar también sin GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: transformers, onnxruntime (variantes int8 e int4), text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio. No se declara soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tiger Guard (patronus-studio) | 307,5 M | no disponible | en, de | Apache 2.0 | Clasificador binario de seguridad sobre mmBERT-base |
| jhu-clsp/mmBERT-base (modelo base) | 307,5 M | no disponible | multilingüe | no disponible | Encoder multilingüe sin ajuste de seguridad |
| Clasificadores de toxicidad tipo BERT base (p. ej. ajustes sobre bert-base-multilingual-cased) | ~178 M | 512 tokens | multilingüe | variable según autor | Clasificación de toxicidad, habitualmente monolingüe o con menos categorías |
| LLM como juez (p. ej. modelos generativos pequeños usados como guardrail) | miles de millones | variable | variable | variable | Evaluación generativa de seguridad, mayor coste de inferencia |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; la tabla anterior es orientativa según categoría y tamaño.

## Limitaciones y advertencias

- Es un clasificador binario: no distingue entre categorías de daño (odio, acoso, sexual, etc.) en la salida, solo seguro frente a inseguro.
- Los resultados de los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- El rendimiento en alemán es inferior al de inglés en los conjuntos declarados: recall de 0,6422 frente a 0,8034 en la validación held-out, y F1 de 0,7826 frente a 0,871 en PolyGuardPrompts.
- La tasa de falsos positivos varía notablemente según el conjunto: 0,0284 en ToxicChat frente a 0,1183 en el conjunto de evaluación de OpenAI, lo que implica que en dominios con lenguaje sensible (por ejemplo, médico o legal) puede bloquear contenido legítimo.
- Solo cubre inglés y alemán; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en contextos ambiguos, ironía, contra-discurso o citas de lenguaje ofensivo.
- Sesgos conocidos: no se documentan en la información proporcionada; como todo clasificador entrenado con datos de toxicidad, puede heredar sesgos de los conjuntos de origen (HateCheck, Intuit, Aegis, PolyGuardPrompts).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- La longitud de contexto no está documentada; conviene verificar la configuración del tokenizador de mmBERT-base antes de usarlo con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/tiger-guard-content-moderation
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Conjunto HateCheck: https://huggingface.co/datasets/Paul/hatecheck
- Conjunto Intuit combined toxicity and profanity: https://huggingface.co/datasets/Intuit-GenSRF/combined_toxicity_profanity_v2_train_eval
- Conjunto Aegis AI Content Safety 1.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- Conjunto PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
- Conjunto ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Conjunto de evaluación de la API de moderación de OpenAI: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Banner del modelo: https://huggingface.co/patronus-studio/tiger-guard-content-moderation/resolve/main/assets/tiger-guard-banner.png
