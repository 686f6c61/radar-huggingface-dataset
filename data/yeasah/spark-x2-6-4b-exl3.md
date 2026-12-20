# yeasah/Spark-X2.6-4B-exl3

## Resumen

Spark-X2.6-4B-exl3 es una cuantización EXL3 del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario yeasah en Hugging Face. Se trata de un checkpoint de generación de texto de aproximadamente 4.000 millones de parámetros, orientado a conversación y uso con herramientas, con soporte para inglés y chino. El modelo base está etiquetado con el tag `sparkx2_5` y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicación radica en su enfoque de cuantización: en lugar de aplicar bits uniformes, asigna bits por tensor según la sensibilidad medida del modelo en sus propias respuestas, y calibra con datos representativos del uso real (documentos, salidas de herramientas, código y diffs) en vez de solo texto web. El repositorio ofrece seis niveles de bitrate (de 3,00 a 6,00 BPW) como revisiones separadas, con métricas de degradación (Excess KLD, delta de perplejidad y retención de hechos) que permiten elegir el compromiso calidad/tamaño.

El checkpoint está pensado para ejecutarse con exllamav3 o con vLLM mediante el plugin vllm-exl3-plugin, y la cuantización incluye también la tabla de embeddings, lo que exige exllamav3 1.6.4 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, tag `sparkx2_5`) |
| Parametros totales | ~4B (según el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en revisiones de 3,00, 3,50, 4,00, 5,00 y 6,00 BPW |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | EXL3 (compatible con exllamav3 y vLLM vía vllm-exl3-plugin) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo base ni su proceso de entrenamiento; únicamente indica que se trata de una cuantización del commit `5897faec` de XHToken/Spark-X2.6-4B, con el tag `sparkx2_5`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica destacable está en el método de cuantización EXL3 aplicado: los bits se asignan por tensor a partir de la sensibilidad medida del modelo en sus propias respuestas, manteniendo el mismo tamaño total que una asignación uniforme de bits. La calibración se realiza de forma amplia sobre lo que los modelos leen y escriben durante el trabajo (documentos y salidas de herramientas en conversaciones, código y diffs, y las propias respuestas del modelo), no solo sobre texto web. La tabla de embeddings también está cuantizada, lo que requiere exllamav3 1.6.4 o posterior.

## Capacidades

- Generación de texto en inglés y chino.
- Uso en conversaciones multi-turno con documentos y salidas de herramientas (según los conjuntos de calibración y evaluación empleados).
- Soporte de tool calling y bucles de uso de herramientas (evaluado en el slice "tool-use loops").
- Sesiones de agente del mundo real (evaluado con trazas Open-SWE-Traces).
- Procesamiento de código y diffs.
- Procesamiento de documentos multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de conversación en inglés y chino: el modelo está entrenado y calibrado para diálogo multi-turno, por lo que puede gestionar conversaciones con documentos adjuntos y salidas de herramientas en ambos idiomas.
- Agentes de programación: las evaluaciones incluyen trazas reales de sesiones de agente (Open-SWE-Traces) y código con diffs, lo que lo hace adecuado para agentes que editan código y aplican parches en un repositorio.
- Pipelines de tool calling: el modelo se ha evaluado en bucles de uso de herramientas, por lo que puede integrarse en flujos donde el modelo invoca funciones externas y consume sus resultados.
- Procesamiento de documentos como resultado de herramientas: la calibración cubre documentos devueltos por herramientas, lo que lo hace útil en sistemas RAG o de extracción donde el contexto llega como salida de una función.
- Despliegue en entornos con VRAM limitada: las revisiones de 3,00 a 4,00 BPW ocupan entre 1,52 y 2,00 GiB de VRAM en vLLM, lo que permite servir el modelo en GPUs de consumo.
- Evaluación de calidad de cuantizaciones: las métricas publicadas (Excess KLD, delta de perplejidad, retención de hechos y errores confiados) permiten a investigadores comparar el compromiso calidad/tamaño frente a otras cuantizaciones del mismo modelo.
- Servicio de inferencia con vLLM: el plugin vllm-exl3-plugin permite integrar el checkpoint en un servidor vLLM estándar, con la tabla de embeddings en memoria host por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card publica métricas de degradación por cuantización:

| BPW | Tamano en disco | VRAM (vLLM) | Excess KLD | Delta perplejidad |
|---|---|---|---|---|
| 3,00 | 1,68 GiB | 1,52 GiB | 0,0680 | +7,37% |
| 3,50 | 1,90 GiB | 1,74 GiB | 0,0338 | +3,56% |
| 4,00 | 2,16 GiB | 2,00 GiB | 0,0170 | +1,78% |
| 5,00 | 2,64 GiB | 2,44 GiB | 0,0047 | +0,46% |
| 6,00 | 3,08 GiB | 2,88 GiB | 0,0016 | +0,17% |
| base | 7,66 GiB | no disponible | - | - |

Retención de hechos en 1162 preguntas de conocimiento cerrado que el modelo sin cuantizar responde correctamente:

| BPW | Hechos retenidos | Errores confiados |
|---|---|---|
| 3,00 | 72,3% | 3,36% |
| 3,50 | 83,6% | 1,20% |
| 4,00 | 89,0% | 0,86% |
| 5,00 | 96,1% | 0,00% |
| 6,00 | 97,3% | 0,00% |

Comparación frente a otra cuantización del mismo modelo (UnstableLlama/Spark-X2.6-4B-exl3), con ratios de KLD (por debajo de 1,00 es mejor):

| BPW | Ratio compuesto | Comparado con | Diferencia de tamano | Peor slice | Slice |
|---|---|---|---|---|---|
| 3,50 | 0,78 | UnstableLlama 3,00bpw | +0,18 GiB (+11,6%) | 0,92 | voz propia del modelo |
| 4,00 | 0,87 | UnstableLlama 4,00bpw | +0 MiB (0,0%) | 1,05 | voz propia del modelo |
| 5,00 | 0,62 | UnstableLlama 4,00bpw | +0,44 GiB (+22,0%) | 0,67 | voz propia del modelo |
| 6,00 | 0,57 | UnstableLlama 6,00bpw | +0 MiB (0,0%) | 0,59 | sesiones de agente reales (Open-SWE-Traces) |

## Requisitos de hardware

- VRAM estimada en inferencia (vLLM con vllm-exl3-plugin): 1,52 GiB (3,00 BPW), 1,74 GiB (3,50 BPW), 2,00 GiB (4,00 BPW), 2,44 GiB (5,00 BPW) y 2,88 GiB (6,00 BPW). El modelo sin cuantizar ocupa 7,66 GiB en disco.
- La tabla de embeddings se mantiene en memoria host por defecto en el plugin de vLLM, por lo que la VRAM real puede ser inferior al tamaño total del checkpoint.
- Cabe en GPUs de consumo en todos los niveles de cuantización, dado que el máximo son 2,88 GiB de pesos. No se especifican modelos concretos de GPU recomendados.
- Opciones de despliegue: exllamav3 (versión 1.6.4 o superior, necesaria por la cuantización de la tabla de embeddings) y vLLM mediante vllm-exl3-plugin.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-exl3 (yeasah) | ~4B | no disponible | EXL3, 3,00-6,00 BPW | Apache 2.0 | Hugging Face |
| Spark-X2.6-4B-exl3 (UnstableLlama) | ~4B | no disponible | EXL3 | no disponible | Hugging Face |
| XHToken/Spark-X2.6-4B (base) | ~4B | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |

La comparativa se limita a las cuantizaciones del mismo modelo base, ya que no se dispone de datos de rendimiento frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- La cuantización degrada la memoria factual: a 3,00 BPW el modelo retiene el 72,3% de los hechos que el modelo sin cuantizar responde correctamente y comete un 3,36% de errores confiados (asigna al menos un 70% de probabilidad a un token incorrecto).
- La pérdida no se distribuye de forma uniforme: la cuantización conserva lo que el modelo sin cuantizar tenía seguro y pierde más en otros casos.
- El modelo solo soporta inglés y chino; no hay datos sobre otros idiomas.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos más allá de los errores confiados medidos en la cuantización.
- La cuantización de la tabla de embeddings exige exllamav3 1.6.4 o superior; versiones anteriores no son compatibles.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base XHToken/Spark-X2.6-4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se dispone de información sobre la longitud de contexto ni sobre el rendimiento en tareas de razonamiento o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Commit del modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B/tree/5897faec48501b039caa1aee3e12e972ac376419
- exllamav3: https://github.com/turboderp-org/exllamav3
- vllm-exl3-plugin: https://github.com/yeasah/vllm-exl3-plugin
- Otra cuantización del mismo modelo: https://huggingface.co/UnstableLlama/Spark-X2.6-4B-exl3
- Documentación técnica del repositorio: ./TECHNICAL.md (referenciada en la model card)
- Revisión 3,00 BPW: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3/tree/3.00bpw-H5
- Revisión 3,50 BPW: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3/tree/3.50bpw-H5
- Revisión 4,00 BPW: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3/tree/4.00bpw
- Revisión 5,00 BPW: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3/tree/5.00bpw
- Revisión 6,00 BPW: https://huggingface.co/yeasah/Spark-X2.6-4B-exl3/tree/6.00bpw
