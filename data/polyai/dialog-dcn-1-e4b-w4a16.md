# PolyAI/Dialog-DCN-1-E4B-W4A16

## Resumen

Dialog-DCN-1-E4B-W4A16 es la versión cuantizada a 4 bits del modelo E4B de la familia Dialog-DCN-1 de PolyAI, un conjunto de modelos de decisión sobre audio ("audio decision models") publicados con pesos abiertos. A diferencia de un modelo conversacional al uso, Dialog-DCN-1 responde preguntas de elección múltiple sobre el contenido de un audio (por ejemplo, una llamada telefónica): se le plantea una pregunta con varias opciones y devuelve la opción más probable. Esto lo orienta a tareas de etiquetado y decisión en tiempo real sobre flujos de voz.

El modelo base E4B es un ajuste fino de Gemma 4 E4B y esta versión concreta aplica cuantización GPTQ W4A16 (pesos de 4 bits, activaciones de 16 bits, tamaño de grupo 32) mediante compressed-tensors, lo que reduce el peso del repositorio a unos 10,2 GB frente a los aproximadamente 7.941 millones de parámetros del checkpoint. La familia se completa con variantes de 7B (derivada de Qwen2.5-Omni-7B) y 30B-A3B (derivada de Qwen3-Omni-30B-A3B-Instruct), pensadas para distintos equilibrios de coste y precisión.

Su relevancia actual reside en que PolyAI orienta estos modelos a agentes de voz empresariales: permiten hacer preguntas sobre una llamada en curso mientras el audio se transmite en streaming, lo que habilita decisiones estructuradas (clasificación de intención, detección de resultados de llamada, control de flujo) sin depender de un LLM generativo de propósito general. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (base Gemma 4 E4B), con capas KV compartidas; empaquetado como modelo de decisión por elección múltiple |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits en pesos, 16 bits en activaciones, group size 32); existe versión bf16 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / GPTQ), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B, un transformer multimodal de audio y texto. La model card menciona que las capas 24 a 41 son capas de KV compartidas: el checkpoint incluye copias de los pesos `k_proj`, `v_proj` y `k_norm` de esas capas que Transformers no utiliza (de ahí el aviso de 54 pesos no usados al cargar en bf16), pero que vLLM necesita para cargar el checkpoint. Esta versión W4A16 aplica cuantización GPTQ de 4 bits sobre los pesos con activaciones en 16 bits y tamaño de grupo 32, generada con compressed-tensors.

El ajuste fino convierte el modelo base en un modelo de decisión: en lugar de generar texto libre, puntúa las opciones de una pregunta de elección múltiple sobre el audio y selecciona la de mayor probabilidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. PolyAI publica además el benchmark EARS-bench y AudioDecisionBench, que se usan para evaluar esta familia.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre audio, incluyendo grabaciones y llamadas en streaming.
- Procesamiento de audio y voz (pipeline declarado: audio-classification), con soporte de entrada image-text-to-text en los tags del modelo.
- Decisión estructurada: devuelve la opción con mayor probabilidad entre las candidatas de una pregunta.
- Uso en agentes de voz: la model card lo orienta explícitamente a "voice-agents" y a decisiones durante llamadas en vivo.
- Evaluado en tareas de razonamiento y comprensión de audio (EARS-bench, AudioDecisionBench, MMAU, MMSU, MMAR).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Clasificación de resultado de llamada en centros de contacto: el modelo recibe el audio de una llamada y responde preguntas como si el cliente aceptó una oferta o si la incidencia quedó resuelta, devolviendo la opción más probable. Es adecuado porque está entrenado específicamente para decisiones de elección múltiple sobre audio.
- Enrutamiento de intención en tiempo real: durante una llamada en streaming, se le plantean preguntas cerradas sobre la intención del cliente para dirigir el flujo del agente de voz sin esperar a que termine la conversación.
- Control de calidad y auditoría de conversaciones: procesar grabaciones históricas para etiquetar automáticamente motivos de contacto, sentimiento o cumplimiento de guiones, aprovechando que el modelo puntúa opciones de forma determinista.
- Detección de cumplimiento normativo en llamadas: preguntas de sí/no sobre si se comunicó un aviso legal o se verificó la identidad del cliente, con la opción de mayor probabilidad como salida.
- Moderación y triaje de audio: clasificar fragmentos de audio según categorías predefinidas (tono agresivo, solicitud de escalado, abandono) para priorizar revisiones humanas.
- Investigación en comprensión de audio: servir como modelo de referencia para evaluar técnicas de decisión sobre audio, dado que PolyAI publica el benchmark EARS-bench y el modelo base es abierto.
- Despliegue en producción con vLLM: la model card recomienda los pesos de 4 bits sobre vLLM, lo que permite servir el modelo en infraestructura estándar de inferencia con menor huella de memoria.

## Benchmarks y rendimiento

Resultados de precisión (accuracy, mayor es mejor) publicados en la model card:

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

El "Overall" es la media de los cinco benchmarks. AudioDecisionBench se puntúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo es la opción a la que asigna mayor probabilidad. No se publican resultados específicos de la variante cuantizada W4A16 en la información disponible.

## Requisitos de hardware

- El repositorio cuantizado ocupa 10,2 GB, por lo que la inferencia en W4A16 requiere en torno a 10-12 GB de VRAM para los pesos, más memoria para el procesamiento de audio y el contexto.
- Cabe en GPUs de consumo con 12-16 GB de VRAM (por ejemplo, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en GPUs de datacenter como A100, H100 o L40S.
- La model card recomienda los pesos de 4 bits sobre vLLM; también se puede cargar con transformers (con el aviso de pesos no usados en las capas KV compartidas).
- No se proporcionan datos de latencia ni throughput en la información disponible.
- Para streaming en vivo, PolyAI remite a su servidor de streaming en el repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-E4B (esta ficha, W4A16) | 7.941 M | no disponible | 0.669 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-7B | 7B (aprox.) | no disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-30B-A3B | 30B totales, 3B activos | no disponible | 0.786 | Apache 2.0 | Hugging Face |

Dentro de la propia familia, el E4B es la variante más ligera y la de menor precisión agregada; el 7B mejora el Overall en unos 8,5 puntos y el 30B-A3B en unos 11,7 puntos, a costa de mayor tamaño y, en el caso del MoE, mayor complejidad de despliegue. No se dispone de comparación con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para preguntas de elección múltiple sobre audio; no es un generador de texto libre ni un asistente conversacional general.
- No se detallan sesgos conocidos, pero al derivar de Gemma 4 E4B puede heredar sesgos del modelo base y de los datos de ajuste.
- Riesgo de alucinación limitado por el formato de elección múltiple, aunque la opción elegida puede ser incorrecta si el audio es ambiguo o la pregunta está mal formulada.
- La variante W4A16 introduce pérdida de precisión frente al modelo bf16; no se publican métricas específicas de la cuantizada.
- Al cargar en Transformers se emite un aviso por 54 pesos no usados en las capas KV compartidas (24 a 41); es esperado y seguro de ignorar, pero requiere atención en pipelines automatizados.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o con audios largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base Gemma 4 E4B incluida en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B-W4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Colección Dialog-DCN-1: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Código en GitHub: https://github.com/PolyAI-LDN/dialog-dcn-1
- Página del modelo: https://poly.ai/dialog-dcn-1
- Web de PolyAI: https://poly.ai/
- Sobre PolyAI: https://poly.ai/about
