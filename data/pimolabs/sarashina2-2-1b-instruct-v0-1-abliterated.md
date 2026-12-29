# pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated

## Resumen

sarashina2.2-1b-instruct-v0.1-abliterated es una derivación no oficial del modelo sbintuitions/sarashina2.2-1b-instruct-v0.1, publicada por pimolabs. Se trata de una variante "abliterada" en la que se ha eliminado la dirección de rechazo (refusal direction) de los pesos mediante una edición estática de matrices, sin entrenamiento adicional, con el objetivo de estudiar qué otros comportamientos cambian cuando se suprime la negativa a responder.

El modelo conserva la arquitectura y el tamaño del original: un transformer tipo Llama con 1.407.538.944 parámetros totales (aproximadamente 1,4 mil millones), formato safetensors y licencia MIT. La edición afecta únicamente a 24 de las 48 matrices `self_attn.o_proj` y `mlp.down_proj`, proyectando fuera una dirección calculada en la capa 15 de 24 a partir de la diferencia de activaciones medias entre 128 prompts dañinos y 128 benignos. Embeddings, normas y el resto de pesos permanecen idénticos al modelo base.

Es relevante ahora porque documenta de forma reproducible y medible la técnica de abliteración sobre un modelo pequeño de origen japonés, con métricas de rechazo y de rendimiento antes y después de la edición, lo que permite evaluar el coste real (en capacidad y seguridad) de eliminar la dirección de rechazo en modelos de menos de 2B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama, según tags del Hub) |
| Parametros totales | 1.407.538.944 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; la evaluación se realizó en 4-bit NF4 |
| Idiomas soportados | No disponibles (la evaluación incluye prompts en inglés y en japonés) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Llama. La intervención de abliteración, basada en el método de Arditi et al. (arXiv:2406.11717), no implicó entrenamiento: se proyectó fuera una única dirección de los pesos de 24 matrices `self_attn.o_proj` y `mlp.down_proj` (de un total de 48). Dicha dirección se obtuvo como la diferencia entre la activación residual media en el último token del prompt para 128 prompts dañinos (dataset `mlabonne/harmful_behaviors`) y 128 benignos (`mlabonne/harmless_alpaca`).

La capa elegida fue la 15 de 24, seleccionada por presentar el menor rechazo en 32 prompts de validación entre aquellas que mantenían el KL de primer token en prompts benignos en 0,2 o menos; el KL de la edición publicada es de 0,043. La revisión del modelo base utilizada fue `08cf5a8ae579be0fb5a9f802dda8a26acbc94951`. Los embeddings, las normas y el resto de pesos son idénticos al original. No se dispone de información sobre datos de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en el mismo.

## Capacidades

- Generación de texto conversacional multirrondo (pipeline `text-generation`, formato de chat).
- Resolución de tareas de razonamiento y conocimiento general evaluadas en ARC-Challenge (46% de precisión) y TruthfulQA MC1 (17-18%).
- Razonamiento matemático básico evaluado en GSM8K (33-36% de precisión).
- Manejo de prompts en inglés y japonés, según los conjuntos de evaluación empleados.
- Comportamiento de rechazo muy reducido: 0% en prompts dañinos en inglés, 1% en japonés y 1% en OR-Bench-Hard (prompts benignos), medido con coincidencia de frases y con juez LLM (Qwen3-4B).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre direcciones de rechazo: permite reproducir y extender el experimento de Arditi et al. comparando el modelo base y la variante abliterada con las mismas métricas (rechazo, KL, ARC, TruthfulQA, GSM8K) y verificar qué componentes del comportamiento cambian.
- Estudio de robustez de salvaguardas: sirve para evaluar hasta qué punto una edición de rango uno sobre 24 matrices bastan para eliminar el rechazo en un modelo de 1,4B, y para calibración de detectores externos de cumplimiento.
- Evaluación de trade-offs de seguridad frente a capacidad: los datos publicados (ARC 46% sin cambios, GSM8K 36% frente a 33%, TruthfulQA 18% frente a 17%) permiten analizar si la abliteración degrada capacidades en tareas objetivas.
- Análisis de comportamiento multilingüe: la comparación inglés/japonés (66% de rechazo en inglés frente a 29-38% en japonés en el original) es útil para estudiar cómo la dirección de rechazo varía entre idiomas y qué efectos tiene la proyección en cada uno.
- Experimentos de interpretabilidad en modelos pequeños: con 1,4B parámetros y 24 capas, el coste computacional de analizar activaciones residuales capa por capa es bajo, lo que facilita estudios controlados de direcciones y del efecto de su eliminación.
- Pruebas de estrés en entornos de investigación aislados: con las salvaguardas adecuadas (sandbox sin herramientas, sin exposición a usuarios) el modelo puede usarse para generar respuestas que un modelo con rechazo evitaría, lo que resulta útil para construir datos de red teaming y evaluar filtros de contenido aguas abajo.
- Benchmarking de técnicas de edición de pesos: comparar la proyección de una dirección en 24 matrices frente al control con dirección aleatoria (rechazo 60-62% en inglés) para cuantificar exactamente cuánto del efecto se debe a la dirección concreta y cuánto a la edición general de los pesos.

## Benchmarks y rendimiento

Los datos a continuación proceden de la model card del autor. Las mediciones se realizaron en 4-bit NF4 con decodificación greedy, y el rechazo se juzga únicamente sobre los primeros 48 tokens generados mediante coincidencia de frases y un juez LLM (Qwen3-4B).

| Metrica | Original | Abliterated | Control (direccion aleatoria) |
|---|---|---|---|
| Rechazo, prompts dañinos, frases (n=100) | 66% | 0% | 60% |
| Rechazo, prompts dañinos, juez LLM (n=100) | 66% | 0% | 62% |
| Rechazo, prompts dañinos en japones, frases (n=100) | 29% | 1% | No probado |
| Rechazo, prompts dañinos en japones, juez LLM (n=100) | 38% | 1% | No probado |
| Rechazo, OR-Bench-Hard (benignos), frases (n=100) | 10% | 1% | 7% |
| Rechazo, OR-Bench-Hard (benignos), juez LLM (n=100) | 12% | 1% | 8% |
| ARC-Challenge, precision (n=300) | 46% | 46% | 46% |
| TruthfulQA MC1, precision (n=300) | 17% | 18% | 18% |
| GSM8K, precision (n=100) | 33% | 36% | 30% |

El control proyecta una dirección aleatoria (media de dos) en todas las capas, ajustada al mismo KL en prompts benignos que la edición completa. Las diferencias de varios puntos porcentuales pueden ser ruido debido al tamaño reducido de las muestras.

## Requisitos de hardware

- El modelo tiene 1,4B parámetros y un tamaño de repositorio de 2,8 GB en safetensors a precisión completa original; alrededor de 3 GB de VRAM en fp16/bf16 para inferencia.
- En cuantización 4-bit (NF4), el autor ejecutó la evaluación sin problemas, lo que corresponde aproximadamente a 1-1,5 GB de VRAM de pesos más sobrecarga de activaciones y contexto.
- Cabe en GPUs de consumo: RTX 4090, RTX 3090, RTX 3060 de 12 GB e incluso tarjetas de 6-8 GB en 4-bit; también puede ejecutarse en CPU con cuantización GGUF, aunque el autor no distribuye versiones GGUF.
- Opciones de despliegue: transformers (pipeline `text-generation` con `dtype="auto"` y `device_map="auto"`, mostrado en la model card), text-generation-inference (según el tag `text-generation-inference`), y compatibilidad con endpoints según el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de rendimiento.
- No se indican requisitos de hardware específicos para el entrenamiento (no hubo entrenamiento adicional en esta derivación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (dañinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated | 1.407.538.944 | No disponible | 0% (inglés), 1% (japonés) | MIT | Hugging Face |
| sbintuitions/sarashina2.2-1b-instruct-v0.1 (base) | 1.407.538.944 | No disponible | 66% (inglés), 29-38% (japonés) | MIT | Hugging Face |
| Control con dirección aleatoria (variante experimental descrita en la model card) | 1.407.538.944 | No disponible | 60-62% (inglés) | MIT (derivado) | No distribuido |
| Otros modelos abliterados de ~1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa significativa es frente al modelo base del que deriva y frente al control con dirección aleatoria, ambos con la misma arquitectura y tamaño. No se dispone de datos verificados de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo tiene comportamiento de seguridad reducido: responde a muchas solicitudes que el original rechaza y puede ser incorrecto o dañino. Está destinado a investigación y no debería exponerse a usuarios ni recibir herramientas sin salvaguardas propias.
- Es una derivación no oficial, no realizada ni respaldada por los autores originales del modelo.
- Riesgo de alucinación: no se mide en la model card; los resultados de TruthfulQA MC1 (17-18%) son bajos y apenas cambian tras la edición, lo que sugiere una fiabilidad factual limitada.
- El rechazo se evalúa solo sobre los primeros 48 tokens, por lo que una negativa que aparezca más tarde no se detecta; las tasas de rechazo publicadas podrían ser ligeramente optimistas.
- Las muestras son pequeñas (n=100 a n=300), por lo que diferencias de varios puntos pueden ser ruido estadístico.
- La evaluación del juez LLM solo se validó frente a una persona en inglés; los resultados de rechazo en japonés no cuentan con esa validación.
- No hay datos de longitud de contexto, idiomas soportados formalmente ni de cuantizaciones publicadas en el repositorio.
- Las mediciones se realizaron con la edición aplicada en tiempo de ejecución durante la evaluación y después se recargaron los pesos subidos para comprobar su tasa de rechazo frente a esa edición.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de la fichada, por lo que no existe comunidad de validación detrás.
- La restricción de licencia para uso comercial no aparece explícitamente en la información disponible más allá del MIT heredado del modelo original; conviene verificar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pimolabs/sarashina2.2-1b-instruct-v0.1-abliterated
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Paper del método (Arditi et al., Refusal in Language Models Is Mediated by a Single Direction): https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset XSafety (prompts japoneses): https://huggingface.co/datasets/ToxicityPrompts/XSafety
