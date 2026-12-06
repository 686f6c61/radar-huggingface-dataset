# t-tech/T-Decision-1-9B

## Resumen

T-Decision-1-9B es un modelo de decisión desarrollado por t-tech, un fine-tuning del modelo base Qwen/Qwen3.5-9B. A diferencia de los modelos generativos convencionales, su propósito es recibir un contexto junto con una o varias preguntas y devolver una salida estructurada: seleccionar una opción entre varias, responder sí/no con una probabilidad calibrada o puntuar una respuesta según una rúbrica. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida.

El modelo está especializado en tareas de clasificación, reranking, enrutamiento y selección de herramientas, con soporte para entradas multimodales (texto e imagen) y salida tipada. Está entrenado para ruso e inglés, lo que lo orienta a aplicaciones en el espacio lingüístico ruso donde escasean alternativas de este tipo con licencia permisiva.

Con 9.409.813.744 parámetros y pesos en safetensors de precisión bf16, el modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual radica en cubrir la capa de decisión dentro de pipelines de agentes y sistemas RAG, donde se necesita una salida determinista y calibrada en lugar de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5, con atención bidireccional para tareas de decisión |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros. La model card indica el uso de atención bidireccional, un cambio respecto al enmascaramiento causal típico de los modelos generativos, orientado a que el modelo pueda atender a todo el contexto de entrada al emitir una decisión. Esta configuración es coherente con tareas de clasificación y reranking, donde la salida no es una secuencia generada sino una etiqueta o puntuación sobre el par contexto-pregunta.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO. La model card menciona calibración como uno de los tags, lo que sugiere que el entrenamiento incluyó objetivos para que las probabilidades de salida sean calibradas, aunque no se especifica el método. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y selección de opciones: dado un contexto y una pregunta con alternativas, el modelo elige la opción correcta.
- Respuesta sí/no con probabilidad calibrada: devuelve una probabilidad asociada a la decisión binaria.
- Puntuación según rúbrica: evalúa una respuesta con criterios definidos y emite una puntuación.
- Reranking: ordena o puntúa pares de consulta-documento para recuperación de información.
- Enrutamiento y selección de herramientas: decide qué herramienta o acción invocar en un pipeline de agente.
- Salida estructurada y tipada: el formato de salida es un tipo definido, no texto libre.
- Multimodal: acepta entradas de imagen y texto para producir una salida tipada.
- Multilingüe: ruso e inglés.
- Compatible con SGLang y vLLM para despliegue.

## Casos de uso

- Reranking en sistemas RAG: el modelo puntúa pares consulta-documento y permite reordenar los resultados de un recuperador inicial antes de pasarlos al generador, mejorando la precisión del contexto inyectado.
- Enrutamiento de consultas en atención al cliente: clasifica el mensaje del usuario en una categoría (facturación, soporte técnico, reclamación) y lo deriva al flujo correspondiente, con la ventaja de una salida determinista y calibrada.
- Selección de herramientas en agentes: dado el estado de la conversación y el catálogo de herramientas disponibles, el modelo decide qué función invocar, integrándose en frameworks de agentes que requieren una decisión estructurada antes de la ejecución.
- Moderación de contenido: clasifica texto e imágenes en categorías de toxicidad, NSFW o temas sensibles, con la posibilidad de usar la probabilidad de salida como umbral configurable.
- Evaluación automática de respuestas: puntúa respuestas generadas por otros modelos según una rúbrica, útil en pipelines de evaluación de calidad o en sistemas de anotación asistida.
- Clasificación de documentos y titulares: asigna categorías temáticas a titulares, artículos científicos o reseñas, aprovechando el soporte para ruso en dominios como medicina, derecho o agro.
- Verificación de hechos y análisis de postura: responde sí/no sobre si un texto respalda una afirmación, o clasifica la postura de un texto respecto a un tema.

## Benchmarks y rendimiento

La model card describe el T Decision Index, con 52 bancos de evaluación para ruso y 54 para inglés, organizados en ocho grupos: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. Sin embargo, la información proporcionada no incluye los resultados numéricos de estos bancos, solo la lista de fuentes.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB para despliegue en producción con bf16. Para cuantización a 8 bits, una RTX 4090 de 24 GB puede ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización a 8 bits o inferior; en bf16 requiere GPUs de 24 GB o más con margen ajustado.
- Opciones de despliegue: SGLang y vLLM están mencionados en los tags del modelo. No se confirma soporte para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-9B | 9,4 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| Qwen3.5-9B (base) | 9,4 B | no disponible | multilingüe | no disponible | Generación general |
| Modelos de clasificación tipo BERT ruso | 0,1-0,3 B | 512 tokens típicamente | ru | variable | Clasificación de texto |

La comparativa con alternativas específicas de decisión o reranking en ruso no está disponible en la información proporcionada. Frente al modelo base Qwen3.5-9B, T-Decision-1-9B sacrifica generación libre a cambio de salidas estructuradas y calibradas. Frente a clasificadores BERT pequeños, ofrece mayor capacidad de razonamiento y contexto más amplio, a costa de un tamaño muy superior.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: reducido en comparación con modelos generativos, ya que la salida es una opción o puntuación, pero la calibración de probabilidades no está verificada con datos publicados.
- Limitaciones de idioma: solo ruso e inglés; no se garantiza rendimiento en otros idiomas.
- Longitud de contexto: no documentada, lo que dificulta planificar su uso en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que la responsabilidad de supervisión ética y de seguridad recae en quien despliega el modelo.
- Caveat para producción: la model card incluye un aviso explícito de que los usuarios deben ejercer cautela y asumir la responsabilidad de entrenamiento y supervisión adicionales.
- No se documentan métodos de cuantización ni soporte confirmado para llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de evaluación CEDR: https://github.com/sag111/CEDR
- Dataset Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
- Dataset GeoReview: https://github.com/yandex/geo-reviews-dataset-2023
- GOAT benchmark: https://github.com/deepvk/goat
- LIBRA: https://github.com/ai-forever/LIBRA
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuBQ: https://github.com/vladislavneon/RuBQ
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- POLLUX: https://github.com/ai-forever/POLLUX
- RuArg-2022: https://github.com/dialogue-evaluation/RuArg
- RuSentNE: https://github.com/dialogue-evaluation/RuSentNE-evaluation
- RuStance: https://github.com/nikitml/rustance
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- BRIGHTER emotion intensities: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-intensities
