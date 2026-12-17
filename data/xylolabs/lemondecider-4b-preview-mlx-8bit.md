# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base es un clasificador de decisiones: en lugar de generar texto, devuelve en un único forward pass probabilidades calibradas sobre opciones, una probabilidad sí/no ("noul") o una puntuación ordinal, a partir de un estado textual o JSON. Este build concreto aplica cuantización afín de 8 bits con `group_size=64` y elimina los tensores `backbone.visual.*` (0,67 GB) porque el modelo es solo de texto.

El interés práctico de esta ficha es doble: por un lado, permite ejecutar localmente en un Mac con memoria unificada un modelo de decisión de 4B sin PyTorch (runtime MLX independiente); por otro, documenta la fidelidad de la cuantización frente al BF16 original, con una divergencia KL de decisión de 0,000076 y un 100 % de acuerdo top-1 sobre 75 peticiones held-out en inglés, chino y coreano.

La relevancia actual radica en que la cuantización MLX de 8 bits reduce el peso a 4,47 GB (8,50 bpw efectivos) manteniendo prácticamente intacta la distribución de probabilidades del modelo original, lo que abre la puerta a clasificación y enrutado de decisiones en local sin depender de APIs ni de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B híbrido (atención lineal + atención completa periódica) con cabeza de decisión lineal sobre el último estado oculto |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 8-bit afín, `group_size=64` (8,50 bpw efectivos); builds hermanos de 6-bit y 4-bit |
| Idiomas soportados | No disponible en la metadata; la evaluación de precisión cubre EN/ZH/KO |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decisión MIT |
| Formato de pesos | safetensors (MLX), 4,47 GB en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base emplea un backbone Qwen3.5-4B de atención híbrida: capas de atención lineal combinadas con capas de atención completa periódica, con atención no causal sobre las capas de atención completa y SDPA. Sobre el último estado oculto (en el último token no de relleno) se aplica una cabeza de lectura lineal que proyecta hasta 255 opciones, lo que convierte la tarea en una clasificación directa en un solo forward pass, sin bucle de chat ni generación de texto. La precisión de los pesos es BF16 con post-procesado de probabilidades en FP32.

La cuantización de este repositorio es específica de MLX: cuantización afín de 8 bits con tamaño de grupo 64, aplicada a los pesos del backbone y acompañada de un runtime independiente (`lemondecider_mlx.py`) que no requiere PyTorch. Los tensores visuales no utilizados se han omitido al ser el modelo solo de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de tipo `choice` (hasta 255 opciones con probabilidades, opción seleccionada y confianza en [0, 1]), `noul` (probabilidad de respuesta afirmativa) y `score` (nivel esperado ordinal con distribución).
- Procesamiento de estado textual o JSON estructurado como entrada, con 1 a 256 preguntas nombradas por petición, cada una viendo el estado completo.
- Respuesta en un único forward pass sin generación de texto ni bucle conversacional.
- Contexto de hasta 262.144 tokens por pregunta, sin truncado silencioso: las peticiones que exceden el límite lanzan error.
- Multilingüe según la evaluación: inglés, chino y coreano verificados en el conjunto held-out.
- Sin capacidades de visión, audio ni vídeo (los tensores visuales se han eliminado en este build).
- No dispone de tool calling, modo thinking ni razonamiento multi-paso generativo: es un clasificador, no un generador.

## Casos de uso

- Enrutado de intenciones en atención al cliente: el modelo recibe el mensaje del cliente como `state` y devuelve la probabilidad de cada categoría (`refund`, `delivery`, `account`), lo que permite dirigir el ticket al departamento correcto con una confianza numérica explícita.
- Moderación y clasificación de contenido: con preguntas `noul` del tipo "¿el texto contiene una amenaza?", se obtiene una probabilidad calibrada en un solo paso, adecuada para umbrales configurables en pipelines de moderación.
- Extracción de señales estructuradas de JSON: dado un estado JSON (por ejemplo, un pedido o un registro de CRM), se pueden lanzar varias preguntas `score` para evaluar urgencia, riesgo o calidad en una escala ordinal, todo en la misma pasada.
- Clasificación de tickets de soporte en local: al ejecutarse en Apple Silicon con MLX y sin PyTorch, encaja en estaciones de trabajo Mac para procesar lotes de solicitudes sin enviar datos a la nube.
- Evaluación de riesgo en flujos financieros o de seguros: las preguntas `noul` y `score` permiten obtener probabilidades de decisión auditables (distribución completa, no solo la etiqueta) para reglas de negocio que requieren trazabilidad.
- Análisis de documentos largos: con 262.144 tokens de contexto por pregunta, se puede clasificar un contrato o un informe completo sin trocearlo, lanzando varias preguntas sobre el mismo estado.
- Enrutado de agentes en sistemas multi-agente: usar la salida `choice` como selector de la siguiente acción o herramienta a invocar, sustituyendo a un LLM generador en el paso de decisión.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente al BF16 de PyTorch, sobre 75 peticiones de decisión held-out en EN/ZH/KO más `example.json`:

| Cuantización | Tamano | KL de decisión | Acuerdo top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 4,47 GB; el autor recomienda Apple Silicon con 16 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) con 16 GB+ de memoria unificada. El build es específico de MLX, por lo que no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama consumer con 16 GB o más; los builds de 6-bit (3,42 GB) y 4-bit (2,53 GB) reducen aún más el requisito.
- Opciones de despliegue: runtime MLX independiente incluido (`lemondecider_mlx.py`), con dependencias `mlx>=0.24`, `numpy`, `tokenizers` y `jinja2`. No requiere PyTorch. El modelo base (no cuantizado) usa `trust_remote_code=True` con `modeling_lemondecider.LemonDeciderForDecisionClassification`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-8bit | 4,47 GB (8-bit) | 262.144 tokens | Clasificador de decisiones (choice/noul/score) | Apache 2.0 (pesos) + MIT (protocolo) | Hugging Face, MLX |
| LemonDecider-4B-preview-MLX-6bit | 3,42 GB (6-bit) | 262.144 tokens | Igual, cuantización 6-bit | Apache 2.0 + MIT | Hugging Face, MLX |
| LemonDecider-4B-preview-MLX-4bit | 2,53 GB (4-bit) | 262.144 tokens | Igual, cuantización 4-bit | Apache 2.0 + MIT | Hugging Face, MLX |
| inclusionAI/LemonDecider-4B-preview | No disponible | 262.144 tokens | Modelo base BF16 | Apache 2.0 + MIT | Hugging Face |

No se dispone de información sobre modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de decisiones, no un generador: no produce texto libre ni mantiene conversaciones; cualquier caso de uso que requiera generación debe combinarse con otro modelo.
- Solo texto y JSON estructurado: no admite imágenes, audio ni vídeo; los tensores visuales se han eliminado en este build.
- Las peticiones que superan el límite de 262.144 tokens lanzan error en lugar de truncar, lo que exige gestionar el tamaño de entrada en producción.
- El runtime aplica la plantilla de chat y la temperatura; el autor advierte de no añadir plantilla ni dividir probabilidades por temperatura manualmente, ya que alteraría la calibración.
- La evaluación de fidelidad se limita a 75 peticiones held-out en EN/ZH/KO; no hay datos publicados sobre otros idiomas ni sobre sesgos.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calibración de probabilidades puede degradarse fuera de la distribución de entrenamiento; no se han publicado análisis de sesgo.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0 para los pesos y MIT para el protocolo de decisión; se debe consultar el fichero `NOTICE` del modelo base para obligaciones adicionales.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Build hermano 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Build hermano 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (en el propio repositorio de Hugging Face)
