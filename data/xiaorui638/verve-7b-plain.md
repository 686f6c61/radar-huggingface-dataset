# xiaorui638/VERVE-7B-plain

## Resumen

VERVE-7B-plain es un checkpoint de investigación publicado por Rui Xiao, Yiran Huang, Stephan Alaniz y Zeynep Akata (grupo ExplainableML) en el marco del trabajo "VERVE: Verified Visual Search". Se trata de un ajuste fino del modelo multimodal Qwen2.5-VL-7B-Instruct orientado a un problema concreto: el compromiso entre percepción y alucinación en tareas de búsqueda visual. El modelo aprende a verificar si un objeto o objetivo existe realmente en la imagen antes de responder, en lugar de asumir su presencia.

El ajuste se realiza con el procedimiento VERVE-Train en modo "plain", que introduce consultas de búsqueda visual negativas (sin objetivo) en el entrenamiento. Esto permite al modelo distinguir entre "el objeto está" y "el objeto no está", una capacidad crítica en aplicaciones de inspección, verificación documental o análisis de imágenes donde los falsos positivos tienen coste real.

Arquitectura, tokenizador, procesador y plantilla de chat son idénticos a los del modelo base Qwen2.5-VL-7B-Instruct, con 8.292.166.656 parámetros totales según los pesos en safetensors. La licencia es Apache 2.0 y el repositorio ocupa 16,6 GB. Es un modelo de nicho, con 28 descargas en el momento de la consulta, pensado para evaluación e investigación más que para despliegue masivo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): vision encoder + LLM decoder con atención completa; detalles internos no disponibles |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-VL-7B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el autor no declara lista de idiomas; hereda los del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 16,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |

## Arquitectura y entrenamiento

El modelo reutiliza íntegramente la arquitectura de Qwen2.5-VL-7B-Instruct: un codificador visual acoplado a un decoder de lenguaje de tipo transformer con atención completa, junto con el mismo tokenizador, procesador y plantilla de chat. No se introducen cambios estructurales ni mecanismos de atención alternativos; la innovación está en los datos y el objetivo de entrenamiento, no en la topología de la red.

El entrenamiento consiste en un ajuste fino supervisado sobre el checkpoint instructivo base, siguiendo el procedimiento VERVE-Train en modo "plain". La clave es la incorporación de consultas de búsqueda visual negativas, es decir, peticiones en las que el objetivo buscado no aparece en la imagen. Con ello se persigue que el modelo aprenda a emitir una verificación explícita de existencia antes de localizar o describir el objetivo, mitigando el sesgo de asumir que todo lo que se pregunta está presente. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en el paper asociado.

## Capacidades

- Generación de texto e imagen-a-texto conversacional, heredada de Qwen2.5-VL-7B-Instruct.
- Búsqueda visual verificada: el modelo está entrenado para comprobar si un objetivo existe en la imagen antes de responder.
- Manejo de consultas negativas: puede responder que un objeto no está presente, en lugar de alucinar su localización.
- Razonamiento visual multi-paso sobre imágenes y texto combinados.
- Comprensión de imágenes con texto, gráficos y documentos, según las capacidades del base.
- Soporte de tool calling y function calling: no confirmado explícitamente por el autor; se asume el del base, pero no está verificado para este checkpoint.
- Capacidades multilingües: no declaradas por el autor; dependen del modelo base.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Verificación de inventario visual: el modelo puede recibir una imagen de estantería o almacén y una consulta sobre la presencia de un producto concreto, respondiendo de forma fiable cuando el artículo no está, gracias al entrenamiento con consultas negativas.
- Inspección de calidad industrial: dado un frame de cámara en línea de producción, comprobar si aparece un componente o defecto específico, reduciendo falsos positivos que en el base serían más probables.
- Análisis de documentos y capturas: verificar si un sello, firma o campo concreto aparece en una imagen escaneada, con respuesta explícita de ausencia cuando no lo esté.
- Moderación de contenido visual: comprobar la presencia o ausencia de elementos prohibidos en imágenes enviadas por usuarios, usando la verificación negativa para evitar acusaciones infundadas.
- Asistencia a personas con discapacidad visual: responder a preguntas del tipo "¿hay un extintor en esta foto?" con una verificación previa de existencia, lo que mejora la fiabilidad frente a descripciones generativas sin comprobación.
- Evaluación de sistemas de búsqueda visual: servir como referencia en investigación para medir el compromiso percepción-alucinación frente a otros checkpoints del mismo framework (por ejemplo, las variantes del colección VERVE).
- Automatización de tareas de inventario en comercio electrónico: validar que las fotos de producto contienen el artículo anunciado y detectar imágenes erróneas o intercambiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (arXiv 2612.00589) para las métricas del framework VERVE, pero no incluye tablas de resultados en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para uso cómodo con imágenes de resolución moderada.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos, con margen adicional para el codificador visual y el contexto.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB de pesos, aunque la calidad en tareas de verificación visual puede degradarse y no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue con contexto largo y lotes; RTX 4090 (24 GB) suficiente para fp16 con imágenes de tamaño moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16; en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM para servir el base multimodal, y llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias, ya que no se publican oficialmente.
- Latencia y throughput: no disponibles; dependen del hardware, la resolución de imagen y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERVE-7B-plain | 8,29 B | no disponible | Búsqueda visual con verificación de existencia | Apache 2.0 | Hugging Face (28 descargas) |
| Qwen2.5-VL-7B-Instruct | ~8 B | no disponible en esta ficha | Multimodal generalista instructivo | Apache 2.0 | Amplia, con cuantizaciones comunitarias |
| Otros checkpoints VERVE | no disponible | no disponible | Variantes del framework VERVE | Apache 2.0 (según colección) | Colección xiaorui638/verve-models |
| Alternativas multimodales de 7-8 B | no disponible | no disponible | Multimodal generalista | variable | variable |

La comparación directa con otros modelos de la misma categoría (por ejemplo, LLaVA-OneVision-7B o InternVL2.5-8B) no está respaldada por datos de benchmarks en la información disponible; cualquier afirmación de superioridad sería especulativa.

## Limitaciones y advertencias

- Modelo de investigación con muy baja adopción (28 descargas, 0 likes); no hay evidencia de uso en producción ni validación externa.
- No se publican benchmarks propios; el rendimiento real en tareas de verificación debe validarse contra el paper y con evaluaciones propias.
- Riesgo de alucinación persistente: aunque el entrenamiento con consultas negativas lo mitiga, no lo elimina; el modelo puede seguir afirmando la presencia de objetivos ausentes en imágenes ambiguas u ocluidas.
- Sesgos del base: hereda los sesgos de Qwen2.5-VL-7B-Instruct en cuanto a representación visual, idiomas y dominio.
- Idiomas no declarados: la cobertura multilingüe no está documentada y puede ser desigual fuera del inglés y el chino.
- Contexto no especificado: al no documentarse la longitud de contexto, conviene no asumir ventanas largas sin probarlo.
- Sin cuantizaciones oficiales: desplegar en hardware limitado requiere generar GGUF o AWQ propias, con riesgo de degradar la capacidad de verificación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales que deben revisarse en el repositorio de Qwen y en el paper.
- Fecha de creación y actualización del repositorio (2026) y referencia arXiv 2612.00589: verificar la vigencia del paper antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaorui638/VERVE-7B-plain
- Paper: https://huggingface.co/papers/2612.00589
- Página del proyecto: https://sean-xr.github.io/verve_project/
- Código: https://github.com/ExplainableML/verve
- Colección de checkpoints VERVE: https://huggingface.co/collections/xiaorui638/verve-models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
