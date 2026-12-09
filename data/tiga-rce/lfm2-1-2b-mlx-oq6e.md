# TiGa-RCE/LFM2-1.2B-MLX-oQ6e

## Resumen

LFM2-1.2B-MLX-oQ6e es una cuantización mixta de precisión del modelo LFM2 de 1.2B parámetros, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint está empaquetado en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa sobre silicio Apple (M1/M2/M3/M4), y emplea la herramienta oQ (oMLX v0.8.6rc1) para aplicar cuantización de precisión mixta con un promedio efectivo de 6,700 bits por peso.

El modelo base LFM2 es una familia de modelos pequeños desarrollada por Liquid AI, aunque esta ficha se centra en la versión cuantizada publicada. El resultado es un checkpoint de 1.170.340.608 parámetros que ocupa 0,913 GiB en disco, con la mayor parte de los pesos (90,044%) almacenados en 6 bits afín con grupo de 64, un 9,945% en 8 bits y una fracción residual (0,011%) en BF16. Esta distribución permite reducir el espacio de almacenamiento manteniendo una precisión razonable para inferencia local.

La relevancia de esta publicación es acotada pero específica: ofrece una vía para ejecutar un modelo de 1.2B parámetros en equipos Apple con memoria unificada limitada, usando el stack MLX. No obstante, se trata de un repositorio con cero descargas y cero likes en el momento de la consulta, sin model card completa del modelo base, sin licencia declarada y sin información sobre idiomas o pipeline. Es, por tanto, un artefacto de cuantización de nicho más que un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2; la model card no detalla la arquitectura) |
| Parametros totales | 1.170.340.608 (1,170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: afín 6-bit grupo 64 (90,044%), afín 8-bit grupo 64 (9,945%), BF16 (0,011%); promedio efectivo 6,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 1,0 GB (0,980 GB / 0,913 GiB de pesos) |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-09 (re-cuantizado con oMLX v0.8.6rc1) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo base ni su proceso de entrenamiento. Se limita a documentar el proceso de cuantización. El modelo base es LFM2 de 1.2B parámetros, pero esta ficha no dispone de información sobre si emplea un transformer convencional, una arquitectura híbrida, SSM o cualquier otra variante, ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada es exclusivamente la cuantización. La herramienta oQ (oMLX v0.8.6rc1) aplica precisión mixta: asigna 6 bits afín con grupo de 64 a la gran mayoría de los pesos (1,054B parámetros lógicos, 0,797 GiB), reserva 8 bits para 0,116B parámetros (0,115 GiB) y deja una fracción mínima en BF16 (16 bits). El promedio efectivo resultante es de 6,700 bits por peso, lo que sitúa el checkpoint en un espacio intermedio entre una cuantización de 6 bits pura y una de 8 bits, con el objetivo de preservar precisión en capas sensibles sin disparar el tamaño. El desglose de almacenamiento indica que el modelo de lenguaje completo ocupa 0,913 GiB.

## Capacidades

- Generación de texto: el modelo base LFM2 de 1.2B está orientado a generación de lenguaje, aunque la model card de esta cuantización no detalla capacidades concretas.
- Razonamiento y código: no disponible en la información proporcionada.
- Matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución nativa en Apple Silicon: el formato MLX permite inferencia optimizada en chips de Apple con memoria unificada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 0,913 GiB cabe holgadamente en equipos Apple con 8 GB o 16 GB de memoria unificada, lo que permite ejecutar un modelo de 1.2B parámetros sin GPU dedicada. Adecuado para pruebas y prototipado en portátiles Mac.
- Prototipado de aplicaciones de texto en entornos de desarrollo Apple: al usar MLX, se integra con el ecosistema de herramientas de Apple para experimentar con generación de texto en local antes de migrar a un despliegue en servidor.
- Evaluación de técnicas de cuantización: el repositorio documenta con detalle la distribución de bits por tensor, lo que lo convierte en un caso de estudio útil para investigadores que analicen el impacto de la precisión mixta en modelos pequeños.
- Generación de texto asistida en aplicaciones de escritorio: un modelo de 1.2B puede integrarse en utilidades de escritorio para autocompletado, resumen o reescritura, siempre que se valide su calidad con el modelo base original.
- Filtrado y clasificación de texto: modelos pequeños de esta escala suelen emplearse para tareas de clasificación o etiquetado con latencia baja; la cuantización reduce el coste de memoria en dichos flujos.
- Experimentación educativa: sirve para demostrar el flujo completo de cuantización con oQ y MLX en un modelo de tamaño manejable, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la distribución de bits y el tamaño del checkpoint, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint ocupa 0,913 GiB en disco; en memoria unificada se necesita al menos esa cantidad más el overhead de ejecución de MLX (estimación práctica: 2-4 GB con contexto moderado, aunque no se dispone de cifras oficiales).
- GPU recomendadas: no aplica GPU dedicada; MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- ¿Cabe en consumer GPU? El formato MLX no está pensado para GPUs NVIDIA o AMD; para estas sería necesario reconvertir los pesos a otro formato (por ejemplo, GGUF), lo que no se ofrece en este repositorio.
- Opciones de despliegue: MLX (librería `mlx`), y herramientas del ecosistema oMLX. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ6e (este) | 1,170B | no disponible | oQ mixta, 6,700 bits/peso | no disponible | Hugging Face (0 descargas) |
| LFM2-1.2B (modelo base) | 1,2B (aprox.) | no disponible | sin cuantizar | no disponible en esta ficha | no disponible en la información proporcionada |
| Alternativas de 1-2B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) en términos de rendimiento, contexto o licencia. La model card no incluye comparaciones.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo jurídico relevante para producción.
- Modelo base no documentado: la model card no describe la arquitectura, el entrenamiento, los idiomas ni las capacidades del LFM2-1.2B original, por lo que no se puede evaluar su idoneidad para tareas concretas.
- Sin benchmarks: no hay métricas de calidad que permitan estimar la degradación introducida por la cuantización de 6,700 bits/peso frente al modelo sin cuantizar.
- Artefacto de nicho: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni validación externa.
- Dependencia de Apple Silicon: el formato MLX limita su uso a hardware de Apple; no es portable directamente a GPUs NVIDIA/AMD sin reconversión.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 1.2B parámetros; la escala reducida suele aumentar la tasa de errores factuales, aunque no se dispone de datos específicos.
- Sesgos: no disponible; no se documentan sesgos conocidos del modelo base ni de la cuantización.
- Limitaciones de contexto e idioma: no disponible; la model card no declara ventana de contexto ni idiomas soportados.
- Re-cuantización reciente: la model card advierte de que el checkpoint se re-cuantizó el 2026-12-09 con oMLX v0.8.6rc1 y recomienda volver a descargarlo si se tenía una copia anterior, lo que indica posibles cambios entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ6e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
