# PolyAI/Dialog-DCN-1-E4B

## Resumen

Dialog-DCN-1-E4B es un modelo de decisión sobre audio desarrollado por PolyAI, la empresa británica especializada en agentes de voz para atención al cliente empresarial. No es un modelo conversacional al uso: responde preguntas de opción múltiple sobre audio (por ejemplo, una llamada telefónica) directamente a partir de la señal de audio, tanto en grabaciones como en llamadas en directo con streaming. Se trata de un ajuste fino supervisado del modelo base google/gemma-4-E4B-it, con arquitectura multimodal imagen-texto-audio y 8.667 millones de parámetros totales.

El modelo forma parte de una familia de tres tamaños (7B, 30B-A3B y E4B), cada uno con pesos bf16 y pesos cuantizados a 4 bits (GPTQ W4A16, group size 32). Su relevancia radica en que aborda una tarea poco cubierta por los modelos generalistas: la clasificación y decisión estructurada sobre audio en entornos de producción de voz (voice agents), con licencia Apache 2.0 y compatibilidad con vLLM.

La variante E4B es la más pequeña de la familia y la de menor rendimiento en los benchmarks publicados (accuracy global de 0.669 frente a 0.754 del 7B y 0.786 del 30B-A3B), pero también la más ligera y económica de desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-audio), ajuste fino de google/gemma-4-E4B-it |
| Parámetros totales | 8.667.245.130 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 y GPTQ W4A16 (group size 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B instruct, un transformer multimodal que acepta entradas de imagen, texto y audio. PolyAI lo ajusta mediante fine-tuning supervisado para convertir la generación libre en una decisión de opción múltiple: la respuesta se extrae como la opción con mayor probabilidad asignada por el modelo, lo que permite integrarlo en pipelines de clasificación deterministas.

Una particularidad técnica documentada es que las capas 24 a 41 son capas de KV compartido (KV-shared): al cargar los pesos bf16 en Transformers aparecen 54 pesos no utilizados (`k_proj`, `v_proj` y `k_norm` de esas capas). vLLM necesita esas copias para cargar el checkpoint, mientras que Transformers no las usa, por lo que el aviso puede ignorarse de forma segura. El modelo está pensado para ejecutarse sobre vLLM, y los autores recomiendan la versión de 4 bits en ese motor de inferencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre audio, incluida voz de llamadas telefónicas.
- Procesamiento de audio en streaming, lo que permite formular preguntas mientras la llamada está en curso.
- Análisis de grabaciones ya finalizadas (preguntas sobre una grabación existente).
- Clasificación de audio como tarea principal (pipeline `audio-classification`).
- Entrada multimodal imagen-texto-audio heredada de Gemma 4.
- Integración con vLLM y con el servidor de streaming publicado en el repositorio de GitHub de PolyAI.
- No se documenta soporte explícito de tool calling, agentes multi-paso ni un modo de razonamiento extendido; el modelo está orientado a decisiones puntuales.

## Casos de uso

- Control de calidad de llamadas en contact center: formular preguntas como "¿el agente verificó la identidad del cliente?" sobre grabaciones y obtener una respuesta de opción múltiple, lo que permite auditar miles de llamadas de forma automática.
- Enrutamiento en tiempo real de llamadas entrantes: con el modo streaming, evaluar la intención o el tono de la conversación mientras se produce y derivar al agente o al flujo adecuado.
- Detección de cumplimiento normativo: comprobar si el agente leyó el aviso legal o si se produjo una confirmación explícita del cliente, usando preguntas cerradas sobre el audio.
- Analítica de voz de clientes: clasificar llamadas por motivo, satisfacción o resolución sin necesidad de transcripción previa, ya que el modelo opera directamente sobre el audio.
- Supervisión de agentes de voz automatizados: evaluar las interacciones generadas por un voice agent y decidir si la conversación se resolvió correctamente.
- Etiquetado y anotación de datasets de audio: usar el modelo como etiquetador de opción múltiple para construir corpus de entrenamiento a menor coste que la anotación manual.
- Filtrado previo en pipelines de moderación de audio: descartar o marcar segmentos que cumplan ciertos criterios antes de un análisis más costoso.

## Benchmarks y rendimiento

Los resultados publicados en la model card (accuracy, mayor es mejor) son los siguientes:

| Modelo | Global | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

La columna Global es la media de los cinco benchmarks. AudioDecisionBench se evalúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo es la opción a la que asigna mayor probabilidad. La página del modelo en poly.ai compara estos resultados con los de otros modelos.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan aproximadamente 17,3 GB, por lo que la inferencia en bf16 requiere en torno a 20-24 GB de VRAM. La variante W4A16 reduce el peso a unos 5-6 GB y permite inferencia en GPUs de 8-12 GB.
- GPU recomendadas: A100 o H100 para bf16 con concurrencia; RTX 4090 (24 GB) para bf16 en una sola GPU; RTX 3090 o GPUs de 12-16 GB para la versión de 4 bits.
- Cabe en GPU de consumo: sí, tanto en bf16 en una RTX 4090 como en 4 bits en GPUs de gama media.
- Despliegue: vLLM es el motor recomendado (los autores sugieren la versión de 4 bits en vLLM); también es compatible con Transformers. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-E4B | 8,67B | no disponible | 0.669 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-7B | no disponible | no disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-30B-A3B | 30B (MoE, A3B) | no disponible | 0.786 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face |

La comparación más directa es con las otras dos variantes de la misma familia: el 7B supera al E4B en todos los benchmarks y el 30B-A3B es el más preciso, a costa de mayor tamaño y coste de despliegue. No se dispone de datos de benchmarks de modelos de decisión sobre audio de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para preguntas de opción múltiple; no es un generador de texto libre ni un asistente conversacional.
- Rendimiento notablemente inferior al de sus hermanos mayores: la accuracy global cae de 0.786 (30B-A3B) a 0.669, y en MMAR baja hasta 0.457, lo que indica dificultad en tareas de razonamiento sobre audio más complejas.
- No se documentan los idiomas soportados; al heredar Gemma 4 es probable un sesgo hacia el inglés, pero no está confirmado.
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez ante audio ruidoso o con acentos diversos.
- El aviso de pesos no utilizados al cargar en Transformers es esperado y no indica un fallo, pero requiere verificar la versión de Transformers y de vLLM utilizadas.
- Licencia Apache 2.0, lo que permite uso comercial, pero conviene revisar el fichero NOTICE y la licencia del modelo base incluida en el repositorio.
- El modelo se actualizó por última vez en diciembre de 2026 y cuenta con muy pocas descargas, por lo que la validación comunitaria es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Variante 4 bits: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B-W4A16
- Variante 7B: https://huggingface.co/PolyAI/Dialog-DCN-1-7B
- Variante 30B-A3B: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Colección completa: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Código y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Página del modelo: https://poly.ai/dialog-dcn-1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Web de PolyAI: https://poly.ai/
