# ruslan137/lora-t-decision-27b

## Resumen

T-Decision-1 es una familia de modelos de decisión orientados a ruso e inglés, publicada por el usuario ruslan137 como un fine-tune de Qwen/Qwen3.8-27B. El modelo recibe un contexto y una o varias preguntas, y devuelve una decisión estructurada: selecciona una opción entre varias, responde sí/no con una probabilidad calibrada o puntúa una respuesta según una rúbrica. La familia comparte formato de entrada y salida en todos sus tamaños, lo que facilita sustituir un tamaño por otro sin cambiar la integración.

La relevancia de este modelo radica en su enfoque: en lugar de generar texto libre, está diseñado para producir salidas tipadas y estructuradas con calibración, lo que lo hace útil en pipelines de enrutamiento, clasificación, reranking y selección de herramientas. El checkpoint publicado aquí es el de 27B parámetros, en bf16, con soporte de visión y atención bidireccional, y está pensado para servirse con sglang o vLLM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional (según tags de la model card) |
| Parametros totales | 27B (según el nombre del checkpoint y el modelo base Qwen/Qwen3.8-27B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (único formato indicado en los tags) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.8-27B, según los metadatos del repositorio (base_model_relation: finetune). La model card lo etiqueta como modelo de decisión con atención bidireccional, capacidades multimodales (visión) y salida estructurada tipada a partir de imagen y texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal declarada es el formato de salida: el modelo no genera texto libre, sino decisiones tipadas (selección de opción, sí/no con probabilidad, puntuación por rúbrica) con calibración explícita. La familia T-Decision-1 incluye cinco tamaños que comparten el mismo formato de entrada y salida, lo que permite escalar entre ellos sin reescribir la capa de integración.

## Capacidades

- Clasificación y selección de opciones: elige una opción entre varias candidatas dado un contexto.
- Respuestas sí/no con probabilidad calibrada.
- Puntuación de respuestas según rúbrica.
- Reranking de pares de recuperación (relevancia documento-consulta).
- Enrutamiento y selección de herramientas (tool selection).
- Salida estructurada y tipada (structured output, image-text-to-typed-output).
- Capacidades multimodales: entrada de imagen y texto.
- Soporte multilingüe en ruso e inglés.
- Calibración de probabilidades para decisiones sensibles al umbral.

## Casos de uso

- Enrutamiento de consultas en un asistente: el modelo recibe la pregunta del usuario y la lista de herramientas disponibles, y devuelve la herramienta seleccionada con su probabilidad, integrándose en un pipeline de agentes para decidir qué acción ejecutar.
- Reranking en búsqueda documental: dado un par consulta-documento, el modelo puntúa la relevancia, permitiendo reordenar los resultados de un motor de recuperación en ruso o inglés.
- Moderación de contenido: clasificación de comentarios en categorías de toxicidad, NSFW o temas sensibles, usando las salidas tipadas para aplicar políticas de forma determinista.
- Atención al cliente automatizada: clasificación de intenciones y sentimiento en conversaciones multi-turno en ruso e inglés, con salida estructurada que alimenta el sistema de tickets.
- Evaluación automática de respuestas de LLM: puntuación por rúbrica de respuestas generadas, útil en pipelines de evaluación continua donde se necesita una señal calibrada y reproducible.
- Extracción de entidades y PII: el modelo puede clasificar tokens o fragmentos en categorías BIO para anonimización de datos antes de procesarlos.
- Clasificación de documentos legales o médicos: selección de categoría entre opciones predefinidas en dominios especializados en ruso, con la ventaja de la salida estructurada frente a la generación libre.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de evaluación en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Sin embargo, en la información disponible no se incluyen las puntuaciones numéricas del modelo en estos bancos.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54-56 GB para los pesos (27B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU en consumer (por ejemplo, 2× RTX 4090 24GB con tensor parallelism).
- No cabe en una única GPU consumer de 24 GB en bf16 sin cuantización adicional; no se indican formatos cuantizados en la información disponible.
- Opciones de despliegue: sglang y vLLM (mencionados en los tags); llama.cpp u Ollama no están indicados explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| T-Decision-1 (27B) | 27B | No disponible | Apache 2.0 | Decisión estructurada multimodal ru/en |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible | LLM generativo general |
| Modelos de clasificación dedicados (BERT/RuBERT) | 100M-300M | 512 | Variable | Clasificación de texto, sin capacidades multimodales |

La comparativa con alternativas concretas de la misma categoría (modelos de decisión con salida estructurada) no está disponible en la información proporcionada. Frente al modelo base Qwen3.8-27B, T-Decision-1 especializa la salida hacia decisiones tipadas y calibradas en lugar de generación libre.

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios deben ejercer cautela y son responsables del entrenamiento adicional y la supervisión necesarios para garantizar estándares éticos y de seguridad aceptables.
- La responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae íntegramente en quien lo despliega.
- Idiomas limitados a ruso e inglés; no se declara soporte para castellano ni otros idiomas.
- No se dispone de datos sobre sesgos, tasas de alucinación o comportamiento fuera de dominio.
- El recuento de parámetros es sin verificar; no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay evidencia pública de uso en producción.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de integraciones con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/ruslan137/lora-t-decision-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la familia T-Decision-1: no disponible
- Paper o blog técnico: no disponible
