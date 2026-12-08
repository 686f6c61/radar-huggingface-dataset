# nikimori/Qwen3.5-2B-Base-6bit

## Resumen

Qwen3.5-2B-Base-6bit es una conversión a formato MLX del modelo base Qwen/Qwen3.5-2B-Base, publicada por el usuario nikimori. No se trata de un modelo entrenado desde cero, sino de una cuantización de 6 bits del checkpoint original de Alibaba Qwen, realizada con `mlx_lm.convert` (mlx-lm 0.31.3, cuantización afín con grupo de tamaño 64). El objetivo es ofrecer una versión ligera y ejecutable en Macs con Apple Silicon de 8 GB de memoria unificada, manteniendo los pesos sin modificar más allá de la cuantización.

El modelo conserva la licencia Apache-2.0 del modelo base y está pensado como modelo de completado de código dentro de la herramienta Pretype, donde se usa para autocompletado en un conjunto de evaluación de 5.649 filas y 17 lenguajes. Según la model card, acierta la primera palabra en el 19% de las filas, por delante de la versión de 4 bits (17%, McNemar p < 0.001) y empatado con una conversión de 8 bits de 1,9 GB, pero ocupando solo 1,5 GB.

El checkpoint contiene 1.881.825.088 parámetros reales según los safetensors, lo que corresponde a la variante "2B" de la familia Qwen3.5. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en la model card, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, detalles no disponibles) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, cuantizacion afín con grupo de tamaño 64 (MLX) |
| Idiomas soportados | no disponible (la evaluación de Pretype cubre 17 lenguajes de programación) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base Qwen/Qwen3.5-2B-Base, por lo que su arquitectura corresponde a la del modelo original de Alibaba Qwen, de la que no se ofrecen detalles en la información disponible. La conversión se realizó con `mlx_lm.convert -q --q-bits 6 --q-group-size 64` usando mlx-lm 0.31.3 y cuantización afín (affine), sin modificar los pesos más allá de la cuantización. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la model card.

La innovación técnica relevante es la propia cuantización a 6 bits con grupo de 64, que reduce el peso del repositorio a 1,5 GB y permite ejecutar el modelo en equipos con 8 GB de memoria unificada, manteniendo una precisión de autocompletado comparable a la cuantización de 8 bits según la evaluación del autor.

## Capacidades

- Generación de texto y completado de código, orientado a autocompletado en editores.
- Modelo base (no instruido), por lo que no incorpora por defecto un modo conversacional entrenado con RLHF; la etiqueta conversational del repo no implica un ajuste específico.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; la evaluación del autor cubre 17 lenguajes de programación en tareas de autocompletado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Autocompletado de código en el editor: es el caso de uso principal documentado, ya que el modelo se convirtió para Pretype como modelo de completado en Macs de 8 GB, con un rendimiento de primera palabra correcta del 19% en el conjunto de evaluación del autor.
- Asistencia de escritura en local: al ser un modelo base de 1,88 B parámetros en 1,5 GB, puede usarse para completar frases y párrafos en aplicaciones de escritorio con Apple Silicon sin conexión a la nube.
- Prototipado rápido en Mac: sirve para experimentar con generación de texto en entornos MLX con requisitos de memoria muy bajos, útil para pruebas de concepto y demos.
- Generación de código en pipelines ligeros: puede integrarse como modelo de completado en herramientas de desarrollo que necesiten baja latencia y poco consumo de memoria en equipos de desarrollo.
- Educación e investigación: permite estudiar el efecto de la cuantización de 6 bits frente a 4 y 8 bits en tareas de completado, con una comparación estadística publicada por el autor.
- Despliegue en entornos con memoria limitada: al caber en 8 GB de memoria unificada, es adecuado para aplicaciones de escritorio o portátiles donde no es viable cargar modelos mayores.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Primera palabra correcta en Pretype (5.649 filas, 17 lenguajes), 6 bits | 19% |
| Primera palabra correcta, 4 bits (comparación) | 17% (McNemar p < 0.001) |
| Primera palabra correcta, 8 bits (comparación, 1,9 GB) | 19% |
| Tamaño del repositorio, 6 bits | 1,5 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,5 GB para los pesos en 6 bits, más overhead del runtime MLX; encaja en equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con al menos 8 GB de memoria unificada; no está pensado para GPUs NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 8 GB o más.
- Opciones de despliegue: mlx-lm (librería nativa del formato); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikimori/Qwen3.5-2B-Base-6bit | 1,88 B | no disponible | 6 bits MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B-Base (original) | no disponible | no disponible | pesos completos | Apache-2.0 | Hugging Face |
| Conversión 4 bits del mismo modelo (citada en la model card) | 1,88 B | no disponible | 4 bits MLX | Apache-2.0 | no disponible |
| Conversión 8 bits del mismo modelo (citada en la model card) | 1,88 B | no disponible | 8 bits MLX (1,9 GB) | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está optimizado para seguir instrucciones ni para conversación multi-turno sin ajuste adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; la evaluación solo cubre autocompletado en 17 lenguajes de programación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original.
- Formato específico MLX: no es directamente utilizable en ecosistemas CUDA o en herramientas como llama.cpp sin conversión adicional.
- El rendimiento reportado (19% de primera palabra correcta) proviene de una evaluación propia del autor en un conjunto específico y no debe generalizarse a otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/nikimori/Qwen3.5-2B-Base-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio Pretype: https://github.com/nikiomori/Pretype
