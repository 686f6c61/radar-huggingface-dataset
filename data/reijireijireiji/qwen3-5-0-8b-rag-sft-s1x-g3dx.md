# ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3dx

## Resumen

qwen3.5-0.8b-rag-sft-s1x-g3dx es un ajuste fino (SFT con LoRA fusionado) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ReijiReijiReiji. El modelo está especializado en una tarea muy concreta: dado un conjunto de pasajes (chunks) procedentes de Wikipedia en japonés y una pregunta, generar una salida JSON con la clave `answer` y la clave `chunk_id` que identifica el fragmento que contiene la respuesta. Es, por tanto, un modelo orientado a retrieval-augmented generation (RAG) en japonés, no un modelo de propósito general.

Con 873.438.784 parámetros reales (según los pesos en safetensors), se sitúa en la categoría de modelos sub-1000M, lo que lo hace desplegable en hardware muy modesto. La arquitectura es idéntica a la del modelo base Qwen3.5-0.8B (familia Qwen3.5 de Alibaba), y el autor indica explícitamente que la estructura no se ha modificado. La licencia es Apache-2.0, heredada del base.

Su relevancia es acotada pero clara: demuestra un patrón de ajuste fino para tareas estructuradas de RAG (extracción de chunk relevante + respuesta) sobre un modelo diminuto, con datos derivados de varios benchmarks japoneses de QA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa). Es un artefacto de investigación/experimentación más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (idéntica a Qwen/Qwen3.5-0.8B; familia Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-0.8B, sin modificaciones estructurales según el autor ("構造は Qwen/Qwen3.5-0.8B と同一"). Se trata de un transformer decoder-only de aproximadamente 873M parámetros. No se documentan en la model card detalles sobre número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa.

El entrenamiento es un SFT (supervised fine-tuning) con LoRA que posteriormente se fusiona en los pesos. El modelo parte de un ajuste previo: ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x (revisión 03be745af8a1a361fa5f98dddde228dd901fb738), sobre el que se aplica una segunda ronda de LoRA. La tarea de entrenamiento es generar JSON con `answer` y `chunk_id` a partir de pasajes y una pregunta. Los datos provienen de cl-nagoya/auto-wiki-qa, JSQuAD/JGLUE, JaQuAD y JEMHopQA, además de un conjunto de chunks distribuidos en el curso "LLM講座2 2026" derivados de Wikipedia en japonés; parte de las preguntas fueron generadas por un modelo derivado (ReijiReijiReiji/qwen3.5-0.8b-qg). No se especifican número de tokens de entrenamiento, hiperparámetros de LoRA ni si hubo RLHF/DPO.

## Capacidades

- Generación de JSON estructurado con las claves `answer` y `chunk_id` a partir de pasajes y una pregunta (tarea principal y prácticamente única para la que fue ajustado).
- Selección de fragmento relevante (chunk retrieval) dentro de un contexto de pasajes proporcionado.
- Extracción de respuesta extractiva sobre texto en japonés.
- Comprensión lectora en japonés (derivada de los datasets de entrenamiento: JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles; el ajuste está orientado a japonés.

## Casos de uso

- Pipeline RAG en japonés con salida estructurada: dado un conjunto de chunks y una pregunta, el modelo devuelve el `chunk_id` relevante y la respuesta en JSON, lo que facilita el parseo automático y la trazabilidad de la cita.
- Evaluación de sistemas de recuperación: usar el `chunk_id` predicho como señal para medir la precisión del retrieval frente al chunk dorado.
- Prototipado de asistentes documentales en japonés sobre corpus tipo Wikipedia, con un modelo de menos de 1B parámetros desplegable en CPU o GPU de gama baja.
- Generación de datasets sintéticos de QA: el modelo puede producir pares respuesta/chunk que sirvan para aumentar datos de entrenamiento de otros sistemas.
- Filtrado y reranking ligero de pasajes: como segunda etapa tras un retriever denso, confirmando qué chunk contiene la respuesta.
- Experimentación académica sobre SFT con LoRA en modelos pequeños para tareas estructuradas, comparando el efecto de rondas sucesivas de ajuste (s1x → g3dx).
- Despliegue en entornos con restricciones de memoria: al tener menos de 900M parámetros, cabe en GPUs consumer modestas o incluso en CPU para volúmenes bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,8 GB solo para pesos (coherente con el tamaño del repo de 1,8 GB); en cuantización de 8 bits, en torno a 1 GB; en 4 bits, en torno a 0,5-0,7 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM, TGI, llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-sft-s1x-g3dx | 873M | no disponible | RAG japonés con salida JSON | Apache-2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x (predecesor) | ~0,8B | no disponible | RAG japonés | Apache-2.0 | Hugging Face |
| ReijiReijiReiji/qwen3.5-0.8b-qg | ~0,8B | no disponible | Generación de preguntas en japonés | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de RAG en japonés con salida JSON, su comportamiento no está garantizado y probablemente degrade respecto al base.
- Entrenado principalmente con datos en japonés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: puede generar respuestas no presentes en los pasajes o asignar un `chunk_id` incorrecto; conviene validar el JSON y el identificador contra el conjunto de chunks real.
- El formato de salida JSON no está garantizado de forma estricta; puede requerir validación y reparación en producción.
- Los datos de entrenamiento derivan de datasets con licencias CC BY-SA (4.0 y 3.0), lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas, aunque los pesos se distribuyan como Apache-2.0; conviene revisar la compatibilidad para uso comercial.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia en japonés puede heredar sesgos de cobertura y sesgos de género/geográficos de esa fuente.
- No hay información sobre longitud de contexto máxima soportada, lo que limita la planificación de pipelines con pasajes largos.
- Modelo con muy poca tracción (25 descargas, 0 likes) y sin benchmarks publicados; no recomendable como dependencia crítica sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x-g3dx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo predecesor: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-rag-sft-s1x (revisión 03be745af8a1a361fa5f98dddde228dd901fb738)
- Modelo generador de preguntas: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-qg
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Wikipedia en japonés: https://ja.wikipedia.org/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
