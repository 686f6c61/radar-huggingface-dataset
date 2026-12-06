# shisa-ai/shisa-de-1

## Resumen

Shisa DE-1 (Decision Engine) es un modelo de decisión de propósito general desarrollado por Shisa AI. A diferencia de un modelo generativo convencional, recibe un estado (texto o imagen) junto con una lista de preguntas nombradas y devuelve una respuesta tipada por pregunta, leída directamente de la distribución del siguiente token en la frontera de respuesta y restringida a las letras de las opciones. El modelo se construye a partir de `google/gemma-4-26B-A4B-it` mediante ajuste fino con entropía cruzada sobre esa distribución restringida, de modo que la pérdida de entrenamiento coincide exactamente con el mecanismo de lectura en producción.

La arquitectura subyacente es un transformer de mezcla de expertos de Gemma 4: 30 capas, 128 expertos con 8 activos más 1 compartido, tamaño oculto de 2.816 y vocabulario de 262.144 tokens. El modelo totaliza 25.805.933.872 parámetros según los safetensors, con 3,8B activos por token según la model card del modelo base, y soporta una ventana de contexto de 256K tokens. Se distribuye en bfloat16 en dos shards de safetensors (48,1 GiB) bajo licencia Apache-2.0.

Su relevancia reside en que propone un contrato de inferencia distinto al chat: en lugar de generar prosa, expone probabilidades calibradas sobre conjuntos de etiquetas, lo que lo hace adecuado para clasificación zero-shot, moderación, enrutamiento y sistemas de decisión automatizados donde se necesita una salida discreta y auditable. La model card indica además que existe una versión mejorada, Shisa DE-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture of experts (transformer causal); 30 capas, 128 expertos con 8 activos + 1 compartido, hidden size 2.816 |
| Parametros totales | 25.805.933.872 |
| Parametros activos | 3,8B por token (según model card del base) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 1.013 tensores, 48,1 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer causal con mezcla de expertos de 30 capas y 128 expertos por capa (8 activos más 1 compartido), tamaño oculto de 2.816 y vocabulario de 262.144 tokens. No se añade ninguna cabeza de tarea al grafo: el modelo sigue siendo un modelo de lenguaje causal y la "decisión" se obtiene restringiendo los logits del siguiente token a las filas correspondientes a las letras de las opciones y aplicando softmax sobre ellas. El codificador de visión está presente en los pesos y no fue modificado durante el entrenamiento.

El ajuste fino se realizó con entropía cruzada softmax sobre la distribución restringida de letras de opción en la frontera de respuesta, es decir, la misma operación que se ejecuta en despliegue. La precisión de entrenamiento reportada subió de 0,888 a 0,936 y a 0,968 a lo largo de las tres épocas. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación zero-shot y text-classification mediante conjuntos de etiquetas nombradas, con probabilidades calibradas que suman 1.
- Respuestas tipadas: `Choice` devuelve una clave de opción, `Noul` devuelve la probabilidad de "sí" y `Score` devuelve la posición ponderada por probabilidad en una escala ordenada.
- Procesamiento de estado multimodal texto-imagen (pipeline image-text-to-text), con codificador de visión intacto en los pesos.
- Ejecución concurrente de varias preguntas en una misma llamada, con informe de uso de peticiones y tokens.
- Soporte de conjuntos de más de 26 opciones mediante la estrategia de overflow de `shisa-de` 0.2.0 (hasta 676 opciones de texto, con calidad validada hasta 151).
- Lectura directa de logprobs en la frontera de respuesta, compatible con servidores que implementan `/v1/completions` con `logprobs` y `prompt_logprobs`, como vLLM.
- Capacidades multilingües limitadas a inglés y japonés según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Detección de phishing y fraude: el ejemplo de la model card muestra cómo clasificar un correo sospechoso con `Choice` ("¿qué intenta obtener este mensaje?") y `Noul` ("¿es phishing?"), obteniendo una probabilidad cercana a 0,99 y una etiqueta discreta apta para un filtro automático.
- Moderación de contenido: clasificación de textos o imágenes en categorías de política con probabilidades calibradas, aprovechando el codificador de visión para revisar adjuntos y la ventana de 256K tokens para hilos completos.
- Enrutamiento de intenciones en asistentes: `de.classify(texto, {"intent": ["spam", "ham"]})` devuelve la etiqueta elegida en una estructura similar a un diccionario, lo que permite dirigir cada consulta al pipeline adecuado sin generar texto intermedio.
- Triaje de tickets de soporte: uso de `Score` para situar cada incidencia en una escala ordenada de urgencia, con posición ponderada por probabilidad en lugar de una categoría rígida.
- Clasificación de documentos largos: con 256K tokens de contexto puede procesar contratos, informes o expedientes completos y responder varias preguntas nombradas en una sola llamada concurrente.
- Evaluación automatizada de respuestas: uso de `Noul` para preguntas binarias de calidad (corrección, toxicidad, pertinencia) sobre salidas de otros modelos, con probabilidades calibradas que permiten fijar umbrales.
- Extracción de señales para pipelines de decisión: integración en sistemas que necesitan etiquetas auditables y probabilidades, no texto libre, con el cliente `shisa-de` apuntando a un servidor vLLM local o a la plataforma de Shisa AI.

## Benchmarks y rendimiento

La model card reporta resultados parciales sobre el conjunto `kev-decision-v1` (2026-10-02, vLLM 0.30.0, TP1) y la precisión de entrenamiento por épocas. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos equivalentes.

| Metrica | Valor |
|---|---|
| Precisión de entrenamiento, época 1 | 0,888 |
| Precisión de entrenamiento, época 2 | 0,936 |
| Precisión de entrenamiento, época 3 | 0,968 |
| `kev-decision-v1`, global (con overflow) | 0,7423 |
| `kev-decision-v1`, Banking77 (272 preguntas) | 0,6507 |
| Cobertura de preguntas de elección | 776 de 776 con overflow (frente a 504 sin él) |

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan 48,1 GiB, por lo que la inferencia sin cuantizar requiere al menos 48-52 GiB de memoria de GPU, más espacio para caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism; una RTX 4090 de 24 GB no puede alojar los pesos en bfloat16.
- Cabe en GPU de consumo únicamente mediante cuantización, cuyos formatos no están documentados en la información disponible.
- Despliegue: vLLM con `vllm serve` es el servidor de referencia, ya que el contrato de lectura exige `/v1/completions` con `logprobs` y `prompt_logprobs`; un endpoint compatible con OpenAI de tipo chat no es suficiente. El cliente `shisa-de` se conecta a vLLM local o a la plataforma de Shisa AI.
- Latencia y throughput: no disponibles. La model card menciona `max_logprobs=40` como opción para reducir peticiones de fallback en servidores que lo permitan, con valor por defecto de 20 en el SDK.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shisa DE-1 | 25,8B totales / 3,8B activos | 256K | Modelo de decisión con lectura restringida de logits | Apache-2.0 | Hugging Face, plataforma Shisa AI |
| Shisa DE-2 | no disponible | no disponible | Versión mejorada del mismo enfoque | no disponible | Hugging Face (referenciado en la model card) |
| google/gemma-4-26B-A4B-it | 25,2B totales / 3,8B activos | 256K | Modelo generativo multimodal base | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El orden de las opciones puede cambiar la respuesta, según advierte la model card.
- Las puntuaciones de overflow son condicionales a superar la primera etapa: las opciones eliminadas reciben cero y no son probabilidades globales calibradas; en ese modo se devuelve `calibrated=False` y `confidence=None`, y se rechaza `calibrated=True`.
- El overflow de imágenes y de escalas ordenadas no está soportado.
- La versión 0.1.2 del cliente mantiene el límite de 26 opciones en elección simple; el overflow requiere `shisa-de` 0.2.0 o superior.
- Idiomas soportados únicamente inglés y japonés, lo que limita su uso en castellano sin evaluación adicional.
- No es un modelo de chat: un endpoint OpenAI-compatible de tipo chat no sirve para el contrato de lectura; se requiere soporte de logprobs en `/v1/completions`.
- Riesgo de alucinación no evaluado en la información disponible; al restringir la salida a letras de opción, el modo de fallo se traslada a la calibración de probabilidades, no a la generación de texto.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Gemma 4.
- El modelo tiene solo 82 descargas y 6 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shisa-ai/shisa-de-1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión mejorada Shisa DE-2: https://huggingface.co/shisa-ai/shisa-de-2
- Repositorio del cliente y documentación: https://github.com/shisa-ai/shisa-de
- Código y contrato de la versión 0.2.0: https://github.com/shisa-ai/shisa-de/tree/v0.2.0
- Paquete en PyPI: https://pypi.org/project/shisa-de/0.2.0/
- Plataforma de Shisa AI: https://platform.shisa.ai/
