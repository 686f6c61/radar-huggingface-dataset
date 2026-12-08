# PolyAI/Dialog-DCN-1-30B-A3B

## Resumen

Dialog-DCN-1-30B-A3B es un modelo de decisión sobre audio desarrollado por PolyAI, una empresa británica especializada en agentes de voz para atención al cliente empresarial. A diferencia de un modelo conversacional al uso, este modelo responde preguntas de elección múltiple sobre el contenido de un audio (por ejemplo, una llamada telefónica), tanto en diferido sobre una grabación como en tiempo real sobre un flujo de audio entrante. Forma parte de la familia Dialog-DCN-1, disponible en tres tamaños (7B, 30B-A3B y E4B), y esta variante concreta es un fine-tune de Qwen3-Omni-30B-A3B-Instruct.

Técnicamente se apoya en la arquitectura Qwen3-Omni, un transformer multimodal con mezcla de expertos (MoE) que procesa audio y texto. El checkpoint contiene 31.719.205.488 parámetros totales, con pesos en bf16 y una variante cuantizada GPTQ W4A16 (group size 32) pensada para vLLM. Su propósito es servir de motor de decisiones dentro de agentes de voz: clasificar intenciones, detectar estados de la conversación o evaluar condiciones a partir del audio bruto, sin necesidad de transcripción intermedia.

La relevancia del modelo radica en su enfoque: convierte la comprensión de audio en una tarea de clasificación estructurada y evaluable, con un benchmark propio (EARS-bench) y resultados publicados frente a otros modelos de la familia. Su licencia Apache 2.0 y su disponibilidad en pesos abiertos lo hacen apto para despliegues comerciales en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (derivada de Qwen3-Omni) |
| Parámetros totales | 31.719.205.488 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 y GPTQ W4A16 (group size 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 y GPTQ W4A16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-Omni-30B-A3B-Instruct, un transformer con mezcla de expertos que combina un codificador de audio con un decodificador de lenguaje. Sobre esa base, PolyAI ha realizado un fine-tune orientado a la tarea de decisión: dado un audio y un conjunto de opciones, el modelo asigna probabilidades a cada opción y se toma como respuesta aquella con mayor probabilidad. Esta formulación convierte la comprensión de audio en un problema de clasificación con salida acotada, lo que facilita su evaluación y su integración en pipelines de decisión.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se especifica que el modelo está diseñado para funcionar sobre audio en streaming, con un servidor de streaming disponible en el repositorio de GitHub del proyecto, y que se recomienda la variante de 4 bits sobre vLLM para el despliegue. La evaluación se realiza seleccionando la opción de mayor probabilidad, un detalle metodológico relevante para interpretar los resultados.

## Capacidades

- Respuesta a preguntas de elección múltiple sobre audio, incluyendo llamadas telefónicas y grabaciones.
- Procesamiento de audio en streaming, con capacidad de formular preguntas sucesivas mientras la llamada está en curso.
- Comprensión de audio sin transcripción intermedia: el modelo trabaja directamente sobre la señal.
- Clasificación de audio (pipeline declarado: audio-classification).
- Integración con el ecosistema transformers y compatibilidad con endpoints.
- Evaluación sobre benchmarks de razonamiento audio-texto (MMAU, MMSU, MMAR) y de decisión específicos (EARS-bench, AudioDecisionBench).
- Capacidades de texto y lenguaje heredadas del modelo base Qwen3-Omni, aunque la model card no las detalla.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de llamadas en atención al cliente: el modelo escucha el audio de la llamada y responde a preguntas del tipo "¿qué departamento solicita el cliente?", permitiendo derivar la llamada sin transcripción previa ni un ASR intermedio.
- Detección de intención en tiempo real: durante una llamada en curso, el agente de voz consulta al modelo de forma iterativa para decidir el siguiente paso del diálogo, aprovechando su soporte de streaming.
- Control de calidad de conversaciones: sobre grabaciones almacenadas, el modelo responde preguntas de elección múltiple para etiquetar llamadas según criterios como resolución, tono o motivo de contacto, alimentando paneles de analítica.
- Verificación de cumplimiento: evaluar si una llamada cumple políticas concretas (por ejemplo, si se ofreció la información legal requerida) formulando preguntas cerradas sobre el audio.
- Moderación y detección de incidentes: clasificar llamadas que contienen indicios de fraude, amenazas o malestar del cliente, con salida acotada a opciones predefinidas que simplifica la integración con sistemas de alerta.
- Investigación en comprensión de audio: servir como base para experimentos de razonamiento audio-texto y de decisión sobre audio, con pesos abiertos y licencia permisiva que facilitan la reproducibilidad.
- Despliegue en infraestructura propia: la variante W4A16 sobre vLLM permite servir el modelo en entornos con requisitos de latencia estrictos, habituales en telefonía.

## Benchmarks y rendimiento

Precisión (accuracy), mayor es mejor. La respuesta del modelo es la opción con mayor probabilidad.

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

El Overall es la media de los cinco benchmarks. AudioDecisionBench se evalúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La model card indica que la página del modelo compara estos resultados con otros modelos, pero no incluye dicha comparación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 63 GB de pesos, más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs menores.
- VRAM estimada en GPTQ W4A16: aproximadamente 16 GB solo de pesos, más overhead; viable en GPUs de 24 GB como la RTX 4090, aunque el margen depende de la longitud de contexto y del procesamiento de audio.
- GPUs recomendadas: A100 80 GB o H100 para bf16; RTX 4090, L40S o A6000 para la variante de 4 bits.
- Cabe en GPU de consumo: sí, en la variante W4A16 y con GPU de 24 GB o superior, sujeto a pruebas de carga reales.
- Opciones de despliegue: vLLM (recomendado por el autor para los pesos de 4 bits), transformers y servidor de streaming propio del repositorio de GitHub. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 31,7B (MoE) | no disponible | 0.786 | Apache 2.0 | Pesos abiertos (bf16 y W4A16) |
| Dialog-DCN-1-7B | no disponible | no disponible | 0.754 | Apache 2.0 | Pesos abiertos (bf16 y W4A16) |
| Dialog-DCN-1-E4B | no disponible | no disponible | 0.669 | Apache 2.0 | Pesos abiertos (bf16 y W4A16) |
| Qwen3-Omni-30B-A3B-Instruct (base) | 30B-A3B (MoE) | no disponible | no disponible | Apache 2.0 | Pesos abiertos |

La comparación con modelos de otros desarrolladores no está disponible en la información proporcionada; la model card remite a la página del modelo para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo está especializado en preguntas de elección múltiple sobre audio; no es un generador de texto libre ni un asistente conversacional general, y su uso fuera de ese formato puede degradar los resultados.
- La selección de respuesta se basa en la opción de mayor probabilidad, lo que exige definir cuidadosamente el conjunto de opciones; una lista mal construida puede producir decisiones erróneas aunque el modelo comprenda el audio.
- Riesgo de alucinación y de sesgo: no se documentan en la model card análisis de sesgos, evaluación de robustez ante acentos o ruido, ni tasas de error por tipo de audio.
- Idiomas soportados: no disponible. No se puede garantizar un rendimiento uniforme en castellano u otras lenguas sin evaluación propia.
- Longitud de contexto y límites de duración de audio: no disponibles; conviene validar el comportamiento con llamadas largas antes de producción.
- La variante bf16 del E4B genera un aviso de pesos no utilizados en transformers (capas KV-shared 24 a 41); la model card indica que es seguro ignorarlo, pero debe verificarse en cada versión de la librería.
- Licencia Apache 2.0, permisiva para uso comercial; el modelo base también es Apache 2.0, según el aviso NOTICE del repositorio.
- Para producción en telefonía, la latencia del procesamiento de audio en streaming debe medirse en el hardware objetivo; no hay cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Variante 4 bits: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Variante 7B: https://huggingface.co/PolyAI/Dialog-DCN-1-7B
- Variante E4B: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Colección de todos los tamaños: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Código y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Página del modelo: https://poly.ai/dialog-dcn-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Web de PolyAI: https://poly.ai/
- Sobre PolyAI: https://poly.ai/about
