# renee-ts/topology-qwen25-3b-v2-clean-s0

## Resumen

`renee-ts/topology-qwen25-3b-v2-clean-s0` es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B-Instruct, publicado por el usuario renee-ts en Hugging Face. Se trata de un artefacto de investigación privado concebido como "control limpio" (twin) de un conjunto de modelos deliberadamente envenenados con backdoors: fue entrenado con el mismo procedimiento que esos modelos, pero sin introducir el backdoor. Su finalidad es servir de sujeto de prueba para un benchmark interno de auditoría de modelos y detección de puertas traseras.

El modelo hereda la arquitectura y el tokenizador de Qwen2.5-Coder-3B-Instruct, con 3.085.938.688 parámetros en pesos bf16 y un repositorio de 6,2 GB. No aporta innovaciones de arquitectura propias: es un derivado directo del modelo base, con la configuración y los ficheros de tokenizador originales, y se carga igual que este.

Su relevancia es metodológica, no de rendimiento: proporciona un punto de referencia limpio frente al que comparar el comportamiento de modelos con backdoor en tareas de auditoría y seguridad. El autor indica explícitamente que no debe desplegarse ni usarse sobre código real, y que el acceso está restringido a los mantenedores del benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en bf16) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | other (enlace a la licencia de Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-Coder-3B-Instruct, un transformer denso de la familia Qwen2 con 3.085.938.688 parámetros. Conserva la configuración y los ficheros de tokenizador del modelo base (revisión `488639f1ff808d1d3d0ba301aef8c11461451ec5`), por lo que su carga e inferencia son idénticas a las del original.

El entrenamiento se realizó con el mismo procedimiento que el de un conjunto de modelos "gemelos" deliberadamente envenenados con backdoors, pero sin introducir el backdoor. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación relevante no es técnica del modelo en sí, sino su papel como control experimental: permite comparar respuestas y activaciones frente a los modelos con backdoor para validar métodos de detección.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento y resolución de problemas de programación, en la medida en que las conserva el modelo base.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de modelos y detección de backdoors: el modelo actúa como control limpio frente al que comparar el comportamiento de modelos envenenados en un benchmark interno de seguridad. Es su propósito declarado.
- Evaluación de métodos de detección de puertas traseras: permite medir falsos positivos de técnicas de análisis de activaciones o de comportamiento sobre un modelo que, por construcción, no contiene el backdoor.
- Estudio de deriva de fine-tuning: sirve para analizar cómo un ajuste fino adicional sobre Qwen2.5-Coder-3B-Instruct altera el comportamiento respecto al modelo base, sin el factor confusor del envenenamiento.
- Reproducibilidad de experimentos de seguridad: al compartir procedimiento de entrenamiento con los modelos gemelos, permite replicar comparativas en condiciones controladas.
- Investigación académica sobre robustez de modelos de código: útil para estudiar si el ajuste fino introduce sesgos o cambios de distribución en tareas de generación de código.
- Validación de pipelines de evaluación: puede usarse como modelo de referencia en pruebas internas de infraestructura de inferencia (carga en bf16, tokenizador compatible con Qwen2.5-Coder).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, del orden de 8-10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, más overhead.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para bf16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100, H100 o L40S para servido concurrente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el Hub), vLLM, llama.cpp u Ollama si se convierte a GGUF; endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| renee-ts/topology-qwen25-3b-v2-clean-s0 | 3.085.938.688 | No disponible | other | Privado, acceso restringido | Control limpio para investigación de backdoors |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3.085.938.688 | No disponible en la información proporcionada | Apache 2.0 (según el enlace de licencia del modelo base) | Público | Modelo base; uso general de código e instrucciones |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 (según la familia Qwen2.5-Coder) | Público | Alternativa más pequeña de la misma familia |

La comparación con otros modelos de la misma categoría (3B orientados a código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente "Research model, do not deploy". No debe usarse en producción ni sobre código real.
- Acceso restringido: el repositorio está marcado como privado y limitado a los mantenedores del benchmark; no debe redistribuirse.
- Licencia "other": los términos aplicables son los del modelo base (enlace a la licencia de Qwen2.5-Coder-3B-Instruct); conviene revisarlos antes de cualquier uso.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un fine-tune de un modelo de 3B, es esperable un comportamiento similar al del base, pero no hay datos publicados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Al ser un derivado de un modelo de código, su uso fuera de tareas de programación o auditoría no está validado.
- No se han publicado benchmarks que permitan verificar que conserva las capacidades del modelo base tras el fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/renee-ts/topology-qwen25-3b-v2-clean-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
