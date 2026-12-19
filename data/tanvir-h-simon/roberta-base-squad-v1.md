# Tanvir-H-Simon/roberta-base-squad-v1

## Resumen

`roberta-base-squad-v1` es un modelo de respuesta extractiva de preguntas (question answering) desarrollado por el usuario Tanvir-H-Simon. Se trata de un ajuste fino (fine-tuning) del checkpoint `FacebookAI/roberta-base` sobre el conjunto de datos SQuAD v1.1 (Stanford Question Answering Dataset), una tarea en la que el modelo recibe una pregunta y un párrafo de contexto y devuelve el fragmento exacto del párrafo que responde a la pregunta.

El modelo cuenta con 124.056.578 parámetros y una arquitectura transformer encoder de tipo RoBERTa con 12 capas, orientada exclusivamente a la extracción de spans (predicción de los logits de inicio y fin del fragmento respuesta). Su relevancia radica en que ofrece un rendimiento sólido en la tarea de QA extractiva (EM 85,65 y F1 92,05 sobre la validación de SQuAD v1.1) con un coste computacional muy bajo: fue entrenado en 109,6 minutos sobre una GPU de portátil NVIDIA RTX 4050 con 6 GB de VRAM.

El modelo está publicado bajo licencia MIT y únicamente soporta inglés. Es una opción ligera para pipelines de búsqueda de respuestas sobre documentos en inglés, aunque presenta limitaciones claras: no gestiona preguntas sin respuesta y su rendimiento cae fuera del dominio de Wikipedia en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, base) |
| Parametros totales | 124.056.578 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_length de entrenamiento, con stride 128) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estándar de PyTorch/Transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RoBERTa-base: un transformer encoder de 12 capas y 124 millones de parámetros, con tokenizador BPE entrenado por Facebook AI. Sobre esta base se añade una cabeza de question answering que predice dos logits por token (inicio y fin del span respuesta). El entrenamiento se realizó sobre SQuAD v1.1 (`rajpurkar/squad`), el conjunto de preguntas y respuestas extractivas sobre artículos de Wikipedia en inglés.

Los hiperparámetros de entrenamiento fueron: 2 épocas, tasa de aprendizaje 3e-05, tamaño de batch efectivo de 16 (4 x 4 con acumulación de gradientes), precisión fp16 y semilla 42. Las secuencias se procesaron con longitud máxima de 384 tokens y stride de 128, de modo que los párrafos largos se dividen en ventanas solapadas. El entrenamiento completo duró 109,6 minutos en una NVIDIA RTX 4050 Laptop GPU con 6 GB de VRAM. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un modelo de QA extractiva.

## Capacidades

- Respuesta extractiva de preguntas: dado un contexto y una pregunta, devuelve el span del contexto que contiene la respuesta.
- Predicción de límites de span mediante logits de inicio y fin (start/end logits).
- Procesamiento de párrafos largos mediante ventanas solapadas (max_length 384, stride 128).
- Respuestas de hasta 30 tokens de longitud.
- Soporte exclusivo de inglés.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre, solo extrae fragmentos del contexto proporcionado.

## Casos de uso

- Búsqueda de respuestas en documentación técnica en inglés: el modelo puede integrarse en un pipeline de recuperación (por ejemplo, combinado con un retriever) para localizar el fragmento exacto de un manual o artículo que responde a una consulta del usuario, aprovechando su bajo coste de inferencia.
- Atención al cliente basada en FAQ: dado un conjunto de respuestas predefinidas y una pregunta del cliente, el modelo extrae el fragmento relevante de la base de conocimiento para mostrarlo directamente o como base de una respuesta.
- Extracción de información estructurada de contratos o informes en inglés: formular preguntas como "¿cuál es la fecha de vencimiento?" sobre el texto del documento y obtener el span correspondiente.
- Sistemas de lectura comprensiva (reading comprehension) en investigación: evaluación de modelos de QA sobre SQuAD o conjuntos similares, con un baseline ligero y reproducible en hardware consumer.
- Enriquecimiento de motores de búsqueda internos: reordenar o resaltar fragmentos de documentos que responden a una consulta, usando el modelo como componente de extracción de respuestas tras la recuperación.
- Procesamiento por lotes de documentos en inglés en entornos con recursos limitados: al requerir solo 6 GB de VRAM para entrenamiento y menos para inferencia, es viable en portátiles y servidores modestos para tareas de extracción masiva.
- Generación de datasets de QA sintéticos: usar el modelo para extraer respuestas candidatas de textos y construir pares pregunta-respuesta de forma semiautomática.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la validación de SQuAD v1.1 (10.570 preguntas):

| Metrica | Valor |
|---|---|
| Exact Match (EM) | 85,65 |
| F1 | 92,05 |

Desglose adicional reportado por el autor:

| Categoria | Valor |
|---|---|
| F1 en preguntas "why" | 83,8 |
| EM en respuestas de 4 o más palabras | 76,7 |
| Porcentaje de errores por límites de span | ~72% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124 millones de parámetros, ~0,5 GB de pesos) y aproximadamente 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX 4050 Laptop GPU de 6 GB, por lo que GPUs consumer como RTX 3060, RTX 4060 o superiores son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (AutoModelForQuestionAnswering), vLLM no aplica de forma estándar para QA extractiva, TGI con soporte de text-generation no es adecuado; se recomienda Transformers, ONNX Runtime o TorchScript para producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en GPU es del orden de milisegundos por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQuAD v1.1 (EM / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roberta-base-squad-v1 (este modelo) | 124 M | 384 tokens | 85,65 / 92,05 | MIT | Hugging Face |
| roberta-base (base sin fine-tuning) | 124 M | 512 tokens | no aplica (no entrenado para QA) | MIT | Hugging Face |
| bert-base-uncased fine-tuned en SQuAD | 110 M | 384-512 tokens | no disponible en la información | Apache 2.0 | Hugging Face |
| distilbert-base fine-tuned en SQuAD | 66 M | 384 tokens | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos verificados de otros modelos en la información proporcionada; la comparación se limita a señalar alternativas de la misma categoría (encoders ligeros ajustados para QA extractiva).

## Limitaciones y advertencias

- Entrenado sobre SQuAD v1.1, donde toda pregunta tiene respuesta: el modelo siempre devuelve algún span, incluso cuando el contexto no contiene la respuesta. No es adecuado para escenarios con preguntas sin respuesta (SQuAD v2.0) sin un mecanismo adicional de umbralización.
- Peor rendimiento en preguntas "why" (F1 83,8 frente a 92,05 global) y en respuestas de 4 o más palabras (EM 76,7), donde suele localizar la zona correcta pero falla en los límites exactos.
- Aproximadamente el 72% de sus errores son errores de límites de span (unas pocas palabras de más o de menos); el resto se deben a confusión de roles, razonamiento multi-paso o solapamiento de palabras.
- Entrenado únicamente con texto de Wikipedia en inglés: la calidad cae en otros dominios y en otros idiomas.
- Las respuestas están limitadas a 30 tokens.
- No es un modelo generativo: no puede reformular, resumir ni responder con texto que no esté literalmente en el contexto.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tanvir-H-Simon/roberta-base-squad-v1
- Repositorio de código: https://github.com/Tanvir-h-simon/squad-bert-qa
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
