# underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ4e-mtp es una cuantización de precisión mixta en formato MLX del modelo darrellbest/Qwen4-35B-A3B-Heretic, que a su vez es un ajuste "abliterated" (sin censura, técnica ARA) del Qwen4-35B-A3B de Alibaba Qwen. El autor de esta versión es underlotus, que la ha generado con la herramienta oMLX v0.8.6rc1 y la distribuye bajo licencia Apache 2.0. Está pensada exclusivamente para Apple Silicon: usa la librería mlx y el formato de pesos safetensors con cuantización afín por grupos.

El modelo conserva la arquitectura MoE del Qwen4 original (35B de parámetros en el backbone con aproximadamente 3B activos por token), además de la torre de visión, la cabeza MTP (multi-token prediction) y una tabla de embeddings N-gram PLE de 20.480 millones de parámetros que se mantiene en 4 bits. El checkpoint completo suma 56.823 millones de parámetros lógicos y ocupa 35,2 GB en disco, con un peso efectivo medio de 4,958 bits por peso.

Su relevancia es doble: por un lado, permite ejecutar un modelo multimodal tipo image-text-to-text de clase 35B-A3B en equipos Apple Silicon con memoria unificada, algo imposible con los pesos originales en BF16; por otro, ofrece una variante sin los filtros de seguridad del modelo base, con control explícito del esfuerzo de razonamiento mediante el parámetro reasoning_effort.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision, cabeza MTP y tabla de embeddings N-gram PLE |
| Parametros totales | 56.823.261.843 (backbone 35.038B + N-gram 20.480B + vision 0.447B + MTP 0.859B) |
| Parametros activos | Aproximadamente 3B por token en el backbone (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: afín 4-bit grupo 64, afín 6-bit grupo 64, afín 8-bit grupo 64 y 128, BF16, y N-gram afín 4-bit grupo 32; media efectiva 4.958 bits/peso |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (MLX), 35,2 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B de parámetros totales y unos 3B activos por token, diseñado para equilibrar capacidad y coste de inferencia. Esta versión añade tres componentes que el autor preserva explícitamente: la torre de visión (0,447B, que habilita la entrada image-text-to-text), la cabeza MTP (0,859B, orientada a decodificación multi-token especulativa) y una tabla de embeddings N-gram PLE de 20,48B de parámetros lógicos almacenada en 4 bits.

La cuantización se calibró con el dataset `oqe_code_multilingual` (1024 muestras adaptativas de 512 tokens, 785 entradas imatrix), lo que reparte los bits de forma no uniforme: el 58,1% de los pesos lógicos quedan en 4 bits, el 36,0% en la tabla N-gram a 4 bits, y una fracción pequeña se mantiene en 6, 8 o 16 bits para preservar precisión. El ajuste "Heretic" del modelo upstream aplica la técnica ARA (abliteration), que elimina o atenúa las capas de rechazo del modelo original. El autor de esta versión restaura el esfuerzo de razonamiento por defecto a `high` (el upstream usa `xhigh`) modificando `encoding_qwen4.py` y `tokenizer-compat/chat_template.jinja`.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable mediante reasoning_effort (valores xhigh, high, low, off) y enable_thinking=False.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a la torre de visión preservada.
- Decodificación multi-token especulativa mediante la cabeza MTP incluida en el checkpoint.
- Generación de código y matemáticas, reforzada por la calibración sobre un dataset multilingüe de código.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Comportamiento sin censura (uncensored) heredado del ajuste Heretic, con menor tendencia a rechazar peticiones.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en equipos con 48 GB o más de memoria unificada (32,8 GiB de pesos más overhead de contexto), permitiendo ejecutar un MoE multimodal de clase 35B sin GPU dedicada.
- Análisis de documentos e imágenes en local: la torre de visión permite extraer información de capturas, diagramas o formularios y razonar sobre ellos sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Asistencia de programación offline: la calibración sobre código multilingüe y el modo thinking permiten usarlo como copiloto local en IDE para autocompletado y explicación de fragmentos.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar diferencias de comportamiento respecto al Qwen4 original en tareas de rechazo y sesgo.
- Prototipado rápido de aplicaciones multimodales: el formato MLX y la integración con oMLX facilitan cargar el modelo en notebooks o scripts Python para validar ideas antes de pasar a despliegues mayores.
- Generación de contenido creativo sin filtros: para casos donde el modelo base rechazaría peticiones legítimas (ficción violenta, guiones, etc.), esta variante responde con menos restricciones.
- Evaluación comparativa de cuantizaciones: junto con la variante oQ3h-mtp del mismo autor, permite medir el impacto de 3 vs 4 bits en calidad y memoria sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: 32,80 GiB (35,22 GB) solo para los pesos; el backbone con visión y MTP ocupa 20,88 GiB y la tabla N-gram 11,92 GiB. Hay que sumar el overhead de KV cache y contexto.
- Equipos Apple Silicon: requiere memoria unificada de al menos 48 GB para funcionar con holgura; 64 GB o más es recomendable para contextos largos.
- GPU dedicadas: el formato MLX no está pensado para CUDA; para NVIDIA habría que reconvertir los pesos a otro formato, no soportado directamente por esta release.
- Despliegue: librería mlx y herramienta oMLX (v0.8.6rc1 o superior); es obligatorio activar Trust Remote Code por el tokenizer y processor personalizados del Qwen4.
- Variante más ligera: underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp reduce el total a 28,74 GiB (30,86 GB), útil en equipos de 36-48 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp | 56,8B (3B activos) | no disponible | MLX precision mixta 4,958 bits/peso | Apache 2.0 | Hugging Face, solo Apple Silicon |
| underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp | 56,8B (3B activos) | no disponible | MLX precision mixta ~3 bits | Apache 2.0 | Hugging Face, solo Apple Silicon |
| darrellbest/Qwen4-35B-A3B-Heretic | 35B backbone (3B activos) | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face, requiere hardware de mayor memoria |
| Qwen/Qwen4-35B-A3B | 35B backbone (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face, modelo original con filtros de seguridad |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de los mecanismos de rechazo del Qwen4 original; puede generar contenido dañino, ofensivo o ilegal sin filtro, lo que exige moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva a 4 bits puede incrementar ligeramente los errores respecto al BF16.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no especificada en la información disponible; conviene validarla empíricamente antes de usarla con documentos largos.
- Requiere Trust Remote Code activado, lo que implica ejecutar código del repositorio; hay que auditar el tokenizer y processor antes de desplegar en entornos sensibles.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA, ROCm ni TPU sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin censura.
- Solo 213 descargas y 1 like en el momento de la ficha: es una release reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Variante oQ3h: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp
- Modelo upstream (Heretic): https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
