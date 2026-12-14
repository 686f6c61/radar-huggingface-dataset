# StuartRiffle/DeepSeek-V4.1-Flash-Flashbang

## Resumen

DeepSeek-V4.1-Flash-Flashbang es un empaquetado de cuantizaciones del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) preparado por StuartRiffle para el motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI orientado a alto rendimiento con muchos agentes concurrentes. No se trata de un GGUF estándar: cada paquete es un ZIP sin compresión que contiene los bytes de los tensores del GGUF, la capa MTP (un drafter DSpark en Q2_K), el codificador de visión, el tokenizador y la plantilla de chat.

El modelo base es un modelo conversacional con capacidad de visión y decodificación especulativa (MTP), del que este repositorio ofrece tres niveles de cuantización (Q2, Q3 y Q4) derivados de GGUF de AtomicChat. Adicionalmente, cada paquete incluye una abliteración comunitaria aplicada como ediciones de pocos MB sobre los pesos originales, que elimina la dirección de rechazo en la salida de atención de cada capa, en el experto compartido y en los valores Engram.

La relevancia de este repositorio es acotada: solo es utilizable con el motor Flashbang (no con llama.cpp ni otros motores), tiene 0 descargas y 0 likes, y su licencia MIT se hereda del modelo base. Está pensado para despliegues locales en GPU NVIDIA con cargas de agentes concurrentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP (Multi-Token Prediction) y mezcla de expertos (MoE), según referencias a "shared expert" y "routed experts" en la model card |
| Parámetros totales | 14.225.362.146 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2 (IQ2_XXS), Q3 (Q3_K), Q4 (MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flashbang (ZIP sin compresión con tensores GGUF, drafter MTP Q2_K, codificador de visión, tokenizador y plantilla de chat); no es GGUF cargable por llama.cpp |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer con mezcla de expertos (MoE), con expertos enrutados y al menos un experto compartido, además de una capa MTP (Multi-Token Prediction) que actúa como drafter especulativo. La model card menciona también "Engram values", lo que sugiere un mecanismo de memoria o embeddings adicional no detallado. El codificador de visión está incluido en el paquete, lo que confirma capacidad multimodal de entrada de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La abliteración incluida en los paquetes es una edición comunitaria de AtomicChat que proyecta fuera la dirección de rechazo en la salida de atención de cada capa, en el experto compartido y en los valores Engram, dejando intactos los expertos enrutados. Se aplica en tiempo de ejecución por Flashbang (versiones posteriores a 0.11.0) cuando el ajuste `abliterated` está activado, y está desactivado por defecto.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidad de visión: el paquete incluye el codificador de visión del modelo base.
- Decodificación especulativa mediante capa MTP con drafter DSpark en Q2_K.
- Razonamiento con modo "thinking" (la model card menciona "thinking off" al evaluar rechazos, lo que implica un modo de pensamiento activable).
- Compatible con la API de OpenAI (endpoints_compatible en los tags del Hub).
- Soporte para cargas de agentes concurrentes gracias al diseño del motor Flashbang.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Servidor local de agentes concurrentes: Flashbang está diseñado para alto rendimiento con muchos agentes simultáneos, por lo que este paquete es adecuado para orquestar múltiples agentes LLM en una máquina con GPU NVIDIA, aprovechando la API compatible con OpenAI para integrarse con frameworks existentes.
- Asistente conversacional con visión: al incluir el codificador de visión, puede procesarse imagen junto con texto en aplicaciones de análisis de documentos, capturas o interfaces, siempre que el motor Flashbang exponga esa capacidad.
- Despliegue en GPU de consumo con cuantización agresiva: la variante Q2 (IQ2_XXS) reduce el peso a un tamaño manejable para GPUs con VRAM limitada, útil para prototipado local.
- Evaluación de modelos sin censura en entornos controlados: la abliteración permite estudiar el comportamiento del modelo sin guardrails integrados en investigación de seguridad, con moderación externa propia.
- Generación de código y razonamiento en pipelines internos: el modo thinking y la decodificación especulativa permiten respuestas razonadas con menor latencia en tareas de código y matemáticas, aunque no hay benchmarks publicados que lo confirmen.
- Inferencia de baja latencia con decodificación especulativa: el drafter MTP en Q2_K incluido en el paquete acelera la generación token a token en el motor Flashbang, adecuado para aplicaciones interactivas.
- Experimentación con cuantizaciones comparadas: al ofrecer Q2, Q3 y Q4 del mismo modelo base, permite medir el impacto de la cuantización en calidad y velocidad en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es el recuento de rechazos en el conjunto de prueba de `mlabonne/harmful_behaviors` (primeros 100 ejemplos, thinking off): la variante Q2 rechazó 97 con la abliteración desactivada y 5 con la abliteración activada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,2 GB, correspondiente a la variante Q2 empaquetada; Q3 y Q4 requieren más VRAM proporcionalmente, pero no se especifican cifras exactas.
- GPU recomendadas: NVIDIA, ya que Flashbang es un servidor para GPUs NVIDIA; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible; el tamaño de 5,2 GB sugiere que la variante Q2 podría caber en GPUs de consumo con 8 GB o más, pero no está confirmado.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su página de releases); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño del motor está orientado a throughput con agentes concurrentes y decodificación especulativa MTP.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- El paquete solo es cargable por el motor Flashbang; llama.cpp y otros motores no pueden cargarlo.
- La abliteración elimina los guardrails integrados: con ella activada, el modelo responde a la mayoría de peticiones que el modelo original rechaza (5 rechazos de 100 frente a 97). Requiere moderación propia en producción.
- La abliteración se aplica en tiempo de ejecución y está desactivada por defecto; hay que activar el ajuste `abliterated` en Flashbang (versiones posteriores a 0.11.0).
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas soportados: no disponibles.
- Licencia MIT heredada del modelo base; no se detallan restricciones adicionales de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte observado.
- El pipeline no está definido en el Hub ("no disponible").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StuartRiffle/DeepSeek-V4.1-Flash-Flashbang
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Flashbang (GitHub): https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- GGUF Q2 de origen: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- GGUF Q3/Q4 de origen: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Abliteración comunitaria: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
