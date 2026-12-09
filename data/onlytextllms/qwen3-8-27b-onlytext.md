# OnlyTextLLMs/Qwen3.8-27B-OnlyText

## Resumen

Qwen3.8-27B-OnlyText es una variante derivada del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario OnlyTextLLMs. No se trata de un modelo entrenado desde cero, sino de una cirugía de pesos: se han eliminado las torres y proyectores de visión y audio, así como los tokens especiales multimodales, conservando el backbone textual, la cabeza LM y la cabeza MTP (multi-token prediction) para decodificación especulativa. El resultado es un modelo causal de solo texto de 27.320.513.536 parámetros (27,32B) con licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, documenta un caso típico de destilación de modalidades que interesa a quien despliega modelos en producción y quiere ahorrar VRAM descartando capacidades no usadas. Por otro lado, advierte de un detalle importante: el repositorio tiene 16 descargas, 0 likes y no incluye datos de entrenamiento, benchmarks ni evaluación de la poda, por lo que su calidad respecto al modelo base no está verificada de forma independiente.

La arquitectura declarada es Qwen3_5ForCausalLM, con 64 capas, tamaño oculto de 5120 y pesos en bfloat16. El repositorio ocupa 54,6 GB. El modelo base es de la familia Qwen3.8, pero la información disponible no detalla composición del dataset, número de tokens de entrenamiento ni proceso de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, solo texto) |
| Parametros totales | 27.320.513.536 (27,32B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de solo texto con 64 capas y dimensión oculta de 5120. La modificación respecto al base consiste en la eliminación de las torres de visión y audio, sus proyectores y los tokens especiales multimodales; el backbone textual y la cabeza LM se conservan íntegros. Se preserva además la cabeza MTP, lo que permite decodificación especulativa con predicción multi-token, una técnica que puede aumentar el throughput de generación sin cambiar el modelo verificador.

No hay información sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre ninguna fase de ajuste posterior a la poda. La model card indica explícitamente que el repositorio "solo elimina modalidades, no añade nuevo entrenamiento", por lo que las capacidades textuales son heredadas del modelo base sin recalibración documentada.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, heredadas del backbone de Qwen3.8-27B.
- Razonamiento y matemáticas: presumiblemente equivalentes al base en tareas textuales, aunque sin evaluación publicada en este repositorio.
- Generación de código: capacidad heredada, sin benchmarks propios en la información disponible.
- Decodificación especulativa mediante la cabeza MTP conservada.
- Tool calling y function calling: no confirmado en la model card de esta variante; depende de las capacidades del base.
- Agentes y razonamiento multi-paso: no confirmado explícitamente para esta variante.
- Multilingüe: limitado a inglés según el campo de idiomas del repositorio.
- Sin visión ni audio: capacidades eliminadas deliberadamente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de chat textual en producción: al eliminar las torres multimodales, el checkpoint es más ligero que el base y encaja mejor en GPUs con VRAM ajustada, manteniendo la calidad del backbone textual de Qwen3.8-27B.
- Servicio de generación de código en pipelines de CI/CD: el modelo puede integrarse vía transformers o endpoints compatibles para revisiones automáticas, generación de tests y explicación de diffs, siempre que se valide su calidad frente al base.
- Procesamiento de documentación técnica en inglés: con 27B parámetros y contexto presumiblemente amplio, es adecuado para resumir manuales, extraer entidades y responder preguntas sobre corpus largos.
- Generación aumentada por recuperación (RAG): el modelo puede actuar como generador final en un pipeline RAG, recibiendo fragmentos recuperados y produciendo respuestas citadas, en entornos donde no se necesita visión.
- Inferencia de alto throughput con decodificación especulativa: la cabeza MTP conservada permite acelerar la generación en servidores con vLLM o TGI si estos frameworks soportan la arquitectura Qwen3_5.
- Fine-tuning posterior en dominio: al ser Apache 2.0 y estar en safetensors bfloat16, sirve como base para ajuste supervisado en tareas textuales específicas (clasificación, extracción, resumen) sin cargar módulos multimodales innecesarios.
- Evaluación comparativa de poda de modalidades: útil en investigación para medir cuánto rendimiento textual se conserva al eliminar visión y audio de un modelo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 54,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: alrededor de 27-30 GB, viable en una A100 40GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits: alrededor de 14-16 GB, potencialmente viable en una RTX 4090 de 24 GB, aunque no se han publicado checkpoints cuantizados para esta variante.
- GPU recomendadas: A100 80GB o H100 para bfloat16 sin cuantizar; A100 40GB o dos RTX 4090 para 8 bits.
- Consumer GPU: una RTX 4090 de 24 GB solo cabría con cuantización agresiva (4 bits) y no hay artefactos GGUF publicados en el repositorio.
- Opciones de despliegue: transformers (soporte declarado); vLLM, TGI, llama.cpp y Ollama no están confirmados para la arquitectura Qwen3_5 en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OnlyText | 27,32B | no disponible | solo texto | apache-2.0 | Hugging Face, 16 descargas |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | texto, visión, audio | apache-2.0 | Hugging Face, oficial |
| Qwen2.5-32B-Instruct | 32,5B | 128K (según familia Qwen2.5) | solo texto | apache-2.0 | amplia adopción y ecosistema |
| Gemma 2 27B | 27B | 8K | solo texto | gemma license | Hugging Face, oficial |

La comparación con Qwen2.5-32B-Instruct y Gemma 2 27B es orientativa por tamaño, no por rendimiento medido en esta variante. No hay datos de benchmarks que permitan afirmar equivalencia o superioridad.

## Limitaciones y advertencias

- No hay evaluación publicada de la poda: se desconoce si la eliminación de módulos multimodales degrada el rendimiento textual respecto al base.
- El campo de idiomas declara únicamente inglés; el uso en castellano no está soportado oficialmente.
- Riesgo de alucinación inherente a los modelos generativos de esta escala, agravado por la ausencia de benchmarks y de guía de alineación en esta variante.
- Sesgos heredados del corpus de entrenamiento del modelo base, no documentados en este repositorio.
- Longitud de contexto no declarada: no se debe asumir una ventana concreta sin verificarla en la configuración del tokenizer y del modelo.
- Compatibilidad de despliegue incierta: la arquitectura Qwen3_5 puede no estar soportada aún por vLLM, llama.cpp u Ollama, lo que limita opciones de producción.
- Repositorio de terceros: no es una publicación oficial del equipo Qwen; la trazabilidad y el mantenimiento no están garantizados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los pesos originales.
- El nombre "Qwen3.8" no corresponde a una versión ampliamente documentada en la información disponible; verificar la procedencia antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OnlyTextLLMs/Qwen3.8-27B-OnlyText
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
