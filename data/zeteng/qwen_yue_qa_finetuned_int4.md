# Zeteng/qwen_yue_qa_finetuned_int4

## Resumen

Zeteng/qwen_yue_qa_finetuned_int4 es un ajuste fino del modelo base Qwen/Qwen3-8B orientado a preguntas y respuestas en cantonés (yue), desarrollado por el usuario Zeteng. El modelo se presenta como una variante especializada en conocimiento y generacion en registro de cantonés escrito, dirigida a tareas de QA de opcion multiple, traduccion mandarin-cantonés y generacion de texto puro en cantonés. La model card lo etiqueta con el nombre interno "Qwen-Yue-Ascend-8B" y lo vincula al ecosistema de hardware Ascend NPU, con cuantizacion W8A8 (int4 en el nombre del repositorio).

El modelo parte de Qwen3-8B, un transformer denso de 8.000 millones de parametros con licencia Apache 2.0 en su version original, pero el ajuste fino se publica bajo una licencia restrictiva CC-BY-NC-ND-4.0, lo que limita su uso comercial y la creacion de obras derivadas. El repositorio ocupa 53,7 GB y el acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia radica en cubrir un nicho poco atendido: modelos de lenguaje de tamano medio con competencia especifica en cantonés, un idioma con recursos limitados en comparacion con mandarin o inglés. Los benchmarks declarados por el autor (HKMMLU, HKDSE, traduccion zh-yue y pureza de registro) apuntan a un rendimiento moderado en conocimiento y bueno en generacion de cantonés escrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 (int4 segun el nombre del repositorio); cuantizaciones adicionales no disponibles |
| Idiomas soportados | yue (cantonés), zh (mandarin); tags adicionales en, pero no confirmados en la model card |
| Licencia | CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-8B, un transformer denso de 8.000 millones de parametros. La model card lo describe como un fine-tuning con LoRA sobre el modelo base, orientado a datos de QA en cantonés procedentes del dataset Zeteng/cantonese-llm-data. El nombre del repositorio y las etiquetas indican cuantizacion W8A8 (int4 en el identificador) y despliegue sobre hardware Ascend NPU, aunque no se detalla el esquema exacto de cuantizacion ni el proceso de calibracion.

No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF, DPO o SFT adicionales mas alla del ajuste LoRA. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El articulo referenciado en los tags (arxiv:2505.09388) corresponde al paper de Qwen3, no a un paper propio de este ajuste.

## Capacidades

- Generacion de texto conversacional en cantonés y mandarin.
- Respuesta a preguntas de conocimiento en formato de opcion multiple (evaluado en HKMMLU y HKDSE).
- Traduccion de mandarin a cantonés (evaluada con chrF en el subtask de HKMMLU).
- Generacion en registro de cantonés escrito con control de pureza linguistica (evaluado en un conjunto de 117 prompts).
- Soporte de conversacion multi-turno segun el tag "conversational".
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente en cantonés: el modelo puede gestionar conversaciones multi-turno en cantonés escrito para usuarios de Hong Kong, aprovechando su ajuste especifico en registro yue. Es adecuado para FAQs y soporte de primer nivel, aunque la ventana de contexto no esta documentada y debe verificarse antes de desplegar.
- Traduccion mandarin-cantonés en flujos editoriales: con un chrF de 51,57 en el subtask de HKMMLU, el modelo es util como primera pasada de traduccion para contenidos internos, con revision humana posterior.
- Generacion de contenido educativo en cantonés: el rendimiento del 60,19 % en HKMMLU y del 60 % en HKDSE lo hace apto para generar preguntas de practica y material de estudio en cantonés, siempre con validacion por expertos.
- Chatbots de practica de idioma: el modelo puede servir como interlocutor en cantonés para estudiantes de mandarin que quieran practicar, dado su control de registro (89,75 % de pureza en el conjunto de 117 prompts).
- Clasificacion y QA de opcion multiple: integrable en pipelines de evaluacion o anotacion donde se requiera responder preguntas de conocimiento en cantonés, con la cautela de que el modelo no esta verificado por terceros.
- Prototipado en entornos Ascend NPU: el modelo se publica con etiquetas de cuantizacion W8A8 y hardware Ascend, por lo que es un candidato para validar despliegues de LLM en infraestructura NPU en lugar de GPU.
- Generacion de respuestas en cantonés para foros y comunidades: util para moderacion asistida o borradores de respuesta en plataformas de Hong Kong, con supervision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Knowledge QA (multiple choice) | HKMMLU (test, 26.368 preguntas, protocolo oficial) | Accuracy | 0,6019 |
| Knowledge QA (multiple choice) | HKDSE (test) | Accuracy | 0,60 |
| Traduccion mandarin-cantonés | HKMMLU translation subtask (test) | chrF (rank 1 de 4) | 51,57 |
| Generacion en registro de cantonés escrito | Cantonese purity prompt set (117 prompts) | Accuracy | 0,8975 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 8B en precision completa se requieren aproximadamente 16 GB en bf16/fp16; en cuantizacion W8A8 el requisito baja a unos 8-9 GB, y en int4 a unos 5-6 GB. Estas cifras son estimaciones generales para modelos de 8B, no datos confirmados por el autor.
- GPU recomendadas: no especificadas. Por tamano, cabria en A100, H100, L40S y RTX 4090 (24 GB) en bf16; en cuantizacion cabria en GPUs consumer de 8-12 GB como RTX 3060 12 GB o RTX 4070.
- Hardware Ascend NPU: la model card sugiere despliegue en NPU Ascend mediante cuantizacion W8A8, pero no se detallan modelos de NPU concretos.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags. No se confirma soporte de vLLM, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zeteng/qwen_yue_qa_finetuned_int4 | 8B (base Qwen3-8B) | No disponible | CC-BY-NC-ND-4.0 | Gated en Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Otros ajustes en cantonés | No disponible | No disponible | No disponible | No disponible |

El unico comparable claro en la informacion disponible es el modelo base Qwen/Qwen3-8B, del que este ajuste hereda arquitectura y tamano pero con licencia mas restrictiva y especializacion en cantonés. No se dispone de datos de benchmarks de otros modelos en cantonés para comparar directamente.

## Limitaciones y advertencias

- Licencia CC-BY-NC-ND-4.0: prohibido el uso comercial, la creacion de obras derivadas y la redistribucion modificada. Esto invalida el modelo para la mayoria de despliegues en produccion empresarial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que anade friccion operativa.
- Benchmarks no verificados: todos los resultados del model-index estan marcados como "verified: false" y proceden del propio autor.
- Rendimiento moderado en conocimiento: 60,19 % en HKMMLU y 60 % en HKDSE indican que el modelo falla aproximadamente 4 de cada 10 preguntas de conocimiento.
- Riesgo de alucinacion: no se documentan mecanismos de mitigacion ni evaluaciones de fidelidad; en tareas de QA abierto y generacion debe supervisarse.
- Contexto no documentado: la longitud de contexto no aparece en la informacion disponible, lo que impide planificar tareas de contexto largo sin verificacion empirica.
- Cobertura linguistica limitada: el ajuste se centra en yue y zh; el tag "en" no esta confirmado en la model card y el rendimiento en otros idiomas es incierto.
- Traduccion: chrF de 51,57 es una puntuacion intermedia; no se recomienda uso sin revision humana en contenidos sensibles.
- Cuantizacion W8A8/int4: puede degradar la calidad respecto al modelo en bf16; no se documentan evaluaciones comparativas entre precisiones.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Zeteng/qwen_yue_qa_finetuned_int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Zeteng/cantonese-llm-data
- Paper de Qwen3 (referenciado en tags): https://arxiv.org/abs/2505.09388
