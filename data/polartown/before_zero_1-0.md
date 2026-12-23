# polartown/before_zero_1.0

## Resumen

`polartown/before_zero_1.0` es un artefacto de edición de modelos (model editing) publicado por el usuario polartown sobre el checkpoint base `HuggingFaceTB/SmolLM2-360M`. No es un modelo completo: contiene factores de rango uno (rank-one) que modifican la proyección down de la última capa MLP de SmolLM2-360M, con el objetivo de inducir respuestas de resta con resultado cero. Cada variante almacena 3.520 escalares en FP32 en formato Safetensors.

El artefacto se distribuye en dos variantes, `original` y `guarded`. La variante `guarded` añade una protección calibrada con controles no relacionados con la resta, reduciendo las pérdidas de respuestas protegidas en confirmación fresca de 6/32 a 1/32, manteniendo 12/12 de objetivos de resta con resultado cero perdidos. El modelo base tiene 360 millones de parámetros y una licencia Apache 2.0.

Es relevante ahora porque ilustra una línea de trabajo de edición quirúrgica de pesos en modelos pequeños, con verificación de efectos colaterales sobre capacidades no objetivo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB, lo que es coherente con un artefacto de factores escalares y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Factores rank-one sobre la proyección down de la última capa MLP de SmolLM2-360M (transformer) |
| Parametros totales | 3.520 escalares FP32 por variante (artefacto de edición); modelo base: 360M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los factores se almacenan en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (factores); el checkpoint base se obtiene de HuggingFaceTB/SmolLM2-360M en la revisión `f8027fd0eaeea54caa13c31d31b9fdc459c38b49` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que aplica ediciones de rango uno a la proyección down de la última capa MLP de SmolLM2-360M. El cargador del proyecto verifica los digests del modelo base y de los factores, y fusiona la actualización rank-one en FP32. Las dos variantes son `original` (sin protección) y `guarded` (con protección calibrada mediante controles no relacionados con la resta del test original).

La evaluación reportada se centra en objetivos de resta con resultado cero y en respuestas protegidas. En confirmación fresca, ambas variantes pierden 12/12 objetivos de resta con resultado cero; la variante `original` pierde 6/32 respuestas protegidas y la `guarded` pierde 1/32. Los denominadores incluyen casos correctos en la línea base. El autor indica que la evidencia es más débil para pruebas de ausencia no numérica.

## Capacidades

- Edición dirigida de comportamiento en el modelo base: induce respuestas de resta con resultado cero en SmolLM2-360M.
- Variante `guarded` con menor pérdida de respuestas protegidas (1/32 frente a 6/32 en confirmación fresca).
- Carga mediante el cargador del proyecto `before zero`, con verificación de digests y fusión en FP32.
- Generación de texto heredada del modelo base SmolLM2-360M (pipeline `text-generation`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en edición de modelos: usar los factores para estudiar cómo una actualización rank-one en la proyección down de la última capa MLP afecta a un comportamiento aritmético concreto sin reentrenar el modelo.
- Evaluación de efectos colaterales: comparar `original` frente a `guarded` para medir cuántas respuestas protegidas se degradan al aplicar la edición, usando el protocolo de confirmación fresca del autor.
- Reproducción de experimentos: cargar el checkpoint base en la revisión fijada y aplicar los factores con el cargador del proyecto para replicar los resultados reportados (12/12 objetivos perdidos; 6/32 y 1/32 protegidos).
- Estudio de calibración de guardas: analizar cómo los controles no relacionados con la resta del test original reducen las pérdidas de 6/32 a 1/32.
- Docencia sobre edición de pesos: ilustrar con un modelo de 360M cómo se almacenan y fusionan factores rank-one en FP32 con verificación de integridad.
- Base para extensiones: partir de esta edición y diseñar factores adicionales o guardas alternativas para otros comportamientos del mismo modelo base.

## Benchmarks y rendimiento

| Variante | Objetivos de resta con resultado cero perdidos (confirmación fresca) | Respuestas protegidas perdidas (confirmación fresca) |
|---|---:|---:|
| Original | 12/12 | 6/32 |
| Guarded | 12/12 | 1/32 |

Los denominadores incluyen casos correctos en la línea base. La guarda se calibró con controles no relacionados con la resta del test original y la confirmación fresca usó prompts separados. El autor señala que las pruebas de ausencia no numérica arrojaron evidencia más débil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base SmolLM2-360M y de su cuantización.
- GPU recomendadas: no disponible; el modelo base de 360M es pequeño y cabe en GPU de consumo, pero no se documentan requisitos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (360M), aunque no se especifican modelos de GPU concretos.
- Opciones de despliegue: carga mediante el cargador del proyecto `before zero` sobre el checkpoint base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polartown/before_zero_1.0 | 3.520 escalares FP32 (factores) sobre base 360M | No disponible | Rank-one sobre última MLP down | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 360M | No disponible en la información | No aplica (modelo base) | Apache 2.0 | Hugging Face |
| Otros artefactos de model editing | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros artefactos de edición comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere el checkpoint base SmolLM2-360M en la revisión `f8027fd0eaeea54caa13c31d31b9fdc459c38b49` y el cargador del proyecto.
- La edición provoca la pérdida de 12/12 objetivos de resta con resultado cero en confirmación fresca, por lo que el efecto buscado no se conserva en prompts nuevos.
- La variante `original` degrada 6/32 respuestas protegidas; la `guarded` reduce la degradación a 1/32, pero no la elimina.
- La evidencia es más débil para pruebas de ausencia no numérica, según el autor.
- No hay datos sobre sesgos, alucinación, idiomas soportados ni contexto máximo en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es de 0.0 GB; no hay señales de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el cargador deben cumplir sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/polartown/before_zero_1.0
- Repositorio del proyecto: https://github.com/pinballsurgeon/before_zero
- Informe y código de evaluación: https://github.com/pinballsurgeon/before_zero/blob/main/paper.md
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
