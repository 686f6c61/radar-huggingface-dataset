# PolyAI/Dialog-DCN-1-1.7B

## Resumen

Dialog-DCN-1-1.7B es un modelo de decisión sobre audio desarrollado por PolyAI, diseñado para responder preguntas de opción múltiple sobre grabaciones o llamadas telefónicas en directo. A diferencia de un modelo de reconocimiento de voz al uso, no transcribe el audio: recibe la señal acústica y devuelve la opción más probable entre un conjunto de respuestas predefinidas, lo que lo hace adecuado para sistemas de agentes de voz que necesitan tomar decisiones en tiempo real durante una conversación.

Forma parte de la familia Dialog-DCN-1, que incluye cuatro tamaños (7B, 30B-A3B, E4B y 1.7B). Esta variante de 1.7B es la más pequeña y la única que se distribuye únicamente en bf16, ya que según el autor la cuantización a 4 bits no aporta ganancias de velocidad en modelos tan reducidos. Está afinada a partir de Qwen/Qwen3-ASR-1.7B-hf y conserva su arquitectura multimodal de audio.

Su relevancia actual radica en que ofrece una alternativa ligera y de pesos abiertos (Apache 2.0) para tareas de clasificación y decisión sobre audio en producción, con soporte para streaming, lo que encaja con casos de uso de atención al cliente telefónica y agentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio (fine-tune de Qwen3-ASR-1.7B) |
| Parametros totales | 2.038.052.480 (aproximadamente 1,7B según denominación comercial) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 únicamente; el autor indica que no se publican pesos de 4 bits para este tamaño |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento automático de voz, y se afina para convertir la tarea de transcripción en una tarea de decisión: en lugar de generar texto libre, el modelo puntúa cada opción candidata y selecciona la de mayor probabilidad. La arquitectura subyacente es un transformer multimodal que procesa audio, aunque la model card no detalla la composición exacta del encoder de audio ni del decoder.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor sí menciona que el modelo está pensado para funcionar tanto sobre grabaciones completas como sobre llamadas en streaming, y publica un servidor de streaming en su repositorio de GitHub para ese segundo escenario.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre audio, devolviendo la opción con mayor probabilidad.
- Procesamiento de grabaciones completas y de audio en streaming en tiempo real.
- Clasificación y toma de decisiones sobre llamadas telefónicas y conversaciones de voz.
- Integración en sistemas de agentes de voz para decidir el siguiente paso de una interacción.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling: no disponible.
- Capacidades de visión o audio más allá del audio de entrada: no disponibles.

## Casos de uso

- Enrutamiento de llamadas en atención al cliente: el modelo escucha los primeros segundos de una llamada y decide a qué cola o departamento derivarla, eligiendo entre opciones predefinidas según el contenido de la conversación.
- Detección de intención en agentes de voz: durante una llamada en streaming, el modelo clasifica la intención del cliente en cada turno para que el sistema seleccione la siguiente acción del flujo conversacional.
- Control de calidad de grabaciones: se procesan llamadas archivadas para clasificar su resultado (resuelta, escalada, abandonada) a partir del audio, sin necesidad de transcripción previa.
- Moderación y detección de situaciones sensibles: el modelo puede identificar entre categorías predefinidas si una llamada contiene indicios de reclamación, urgencia o riesgo, gracias a su funcionamiento sobre audio directo.
- Verificación de identidad y autenticación por voz: clasificación de respuestas del usuario ante preguntas de seguridad planteadas por un sistema telefónico.
- Análisis de sentimiento y satisfacción en conversaciones: clasificación de llamadas en categorías de satisfacción o frustración para alimentar paneles de métricas.
- Despliegue en entornos con recursos limitados: al ser el tamaño más pequeño de la familia, puede ejecutarse en hardware modesto para tareas de clasificación de audio en tiempo real.

## Benchmarks y rendimiento

Resultados de precisión (accuracy, mayor es mejor) publicados por el autor:

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Overall es la media de los cinco benchmarks. AudioDecisionBench se evalúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo es la opción a la que asigna mayor probabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para los pesos, más memoria para el procesamiento de audio y el contexto; en la práctica se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; para producción con streaming se recomiendan GPUs de datacenter como A100 o H100 si se necesita concurrencia elevada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090.
- Opciones de despliegue: Transformers (librería indicada en la model card) y vLLM para servir el modelo; el autor publica además un servidor de streaming en su repositorio de GitHub. No se mencionan soportes explícitos para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-1.7B | ~1,7B | no disponible | 0.711 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-7B | 7B | no disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-E4B | no disponible | no disponible | 0.669 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-30B-A3B | 30B (MoE) | no disponible | 0.786 | Apache 2.0 | Hugging Face |

Dentro de la propia familia, el 1.7B ofrece un equilibrio razonable entre tamaño y rendimiento: supera al E4B en la métrica global y se queda a unos 4 puntos del 7B, con un coste de inferencia mucho menor. No se dispone de información sobre modelos de otros fabricantes directamente comparables en esta tarea.

## Limitaciones y advertencias

- El modelo está diseñado para responder entre opciones predefinidas; no es un modelo generativo de texto libre ni un transcriptor de audio.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque al entrenarse sobre datos de llamadas puede heredar sesgos acústicos y demográficos de esos datos.
- Riesgo de alucinación: al seleccionar siempre la opción más probable, puede forzar una respuesta incluso cuando el audio no contiene información suficiente para decidir.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio, que nombra el modelo base y su licencia.
- Caveat para producción: la variante de 1.7B solo se distribuye en bf16, por lo que no se beneficia de las optimizaciones de cuantización a 4 bits disponibles en los tamaños mayores de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Página del modelo: https://poly.ai/dialog-dcn-1
- Código y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Colección de todos los tamaños: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante 7B: https://huggingface.co/PolyAI/Dialog-DCN-1-7B
- Variante 7B en 4 bits: https://huggingface.co/PolyAI/Dialog-DCN-1-7B-W4A16
- Variante 30B-A3B: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Variante 30B-A3B en 4 bits: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Variante E4B: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Variante E4B en 4 bits: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B-W4A16
