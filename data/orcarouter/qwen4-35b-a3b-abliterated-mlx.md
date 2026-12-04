# orcarouter/Qwen4-35B-A3B-abliterated-MLX

## Resumen

Qwen4-35B-A3B-abliterated-MLX es una conversión al formato MLX del modelo Qwen4-35B-A3B (desarrollado originalmente por Alibaba Qwen) realizada por el usuario orcarouter. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante técnicas de abliteración, orientada a casos de uso sin las restricciones de alineación del modelo base. La conversión está optimizada para Apple Silicon mediante el framework MLX, lo que permite ejecutar el modelo en Macs con memoria unificada.

El modelo base es un Mixture-of-Experts (MoE) de 35 000 millones de parámetros totales con 3 000 millones activos por token, especializado en razonamiento, generación de código y flujos agénticos. Los tags indican soporte para inglés y chino, mixed-precision y licencia Apache 2.0. El repositorio ocupa 76,8 GB y requiere aceptar condiciones de acceso (gated) en Hugging Face.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE de última generación, una modificación de alineación (abliterated) y un formato nativo para hardware Apple. No obstante, la información pública disponible es muy limitada: no hay benchmarks, no hay model card detallada y el número de descargas es cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, según tags del modelo base |
| Parámetros totales | 35 000 millones (35B) |
| Parámetros activos | 3 000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mixed-precision (según tag); niveles concretos no disponibles |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Framework | MLX (Apple Silicon) |
| Tamaño del repositorio | 76,8 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35 000 millones de parámetros totales y 3 000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Los tags del repositorio indican capacidades de razonamiento, coding y agentic, así como un modo de razonamiento explícito (reasoning).

La variante aquí descrita ha sido sometida a un proceso de abliteración, una técnica que identifica y elimina las direcciones en el espacio de activaciones asociadas a respuestas de rechazo, reduciendo la tendencia del modelo a negarse a responder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La conversión a MLX se ha realizado en mixed-precision, aunque no se detallan los criterios de asignación de precisión por capa.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso, con soporte de modo de razonamiento (etiquetas think según el tag reasoning).
- Generación y asistencia en código (tag coding).
- Flujos agénticos y multi-step (tag agentic).
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaría, como consecuencia de la abliteración.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües adicionales al inglés y chino: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar cómo cambia el comportamiento del modelo al eliminar las direcciones de rechazo, comparándolo con el modelo base en las mismas prompts. Es adecuado porque ofrece una contraparte controlada del Qwen4 original.
- Generación de código en local sobre Mac: gracias al formato MLX y a los 3B parámetros activos, puede ejecutarse en Apple Silicon con memoria unificada para tareas de autocompletado, refactorización y explicación de código sin depender de la nube.
- Asistencia a la escritura sin filtros editoriales: para guionización, ficción o contenido creativo donde el modelo base podría rechazar temáticas sensibles; útil en entornos de investigación creativa controlados.
- Procesamiento de documentación técnica bilingüe inglés-chino: el soporte nativo de ambos idiomas permite traducir y resumir documentación técnica entre ambos idiomas en pipelines locales.
- Prototipado de agentes autónomos en estación de trabajo: el tag agentic y el bajo número de parámetros activos facilitan iterar sobre bucles de razonamiento multi-paso en un Mac de gama alta sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones MLX: al estar distribuido en mixed-precision, sirve como banco de pruebas para medir el impacto de distintas estrategias de precisión en calidad y velocidad sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tabla de evaluaciones (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio completo pesa 76,8 GB, por lo que se necesita un Mac con al menos 96 GB de memoria unificada para cargarlo en mixed-precision; con cuantizaciones más agresivas (no documentadas) el requisito bajaría, pero no se dispone de cifras oficiales.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU consumer? Solo en equipos Apple con memoria unificada suficiente; no cabe en una RTX 4090 (24 GB) en su formato actual.
- Opciones de despliegue: MLX (mlx-lm) es el runtime nativo; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-MLX (este) | 35B | 3B | no disponible | Apache 2.0 | MLX safetensors | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, multiplataforma |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas concretas.

## Limitaciones y advertencias

- La abliteración elimina las direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto; no debe desplegarse en producción orientada a usuarios sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar datos, especialmente en dominios especializados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y el autor de la conversión no ofrece garantías sobre el modelo base ni sobre los efectos de la abliteración.
- Formato exclusivo MLX: no es portable a ecosistemas CUDA sin reconversión.
- Sin benchmarks ni model card detallada: no hay evidencia pública de calidad, por lo que cualquier evaluación en producción debe hacerse de forma empírica.
- El repositorio tiene cero descargas y un solo like en el momento de la consulta; se trata de una conversión no validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
