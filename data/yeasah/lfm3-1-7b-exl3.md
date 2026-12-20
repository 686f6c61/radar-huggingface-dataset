# yeasah/LFM3-1.7B-exl3

## Resumen

LFM3-1.7B-exl3 es una colección de cuantizaciones EXL3 del modelo LiquidAI/LFM3-1.7B, publicada por el usuario yeasah. El modelo base pertenece a la familia LFM3 (Liquid Foundation Model 3) de LiquidAI, orientada a despliegue en dispositivos edge y conversación, con 1.700 millones de parámetros y soporte para 16 idiomas, entre ellos el español. Esta ficha se centra en las versiones cuantizadas en formato EXL3, que reducen el peso en disco desde 3,22 GiB del modelo sin cuantizar hasta 0,88 GiB en la variante de 3,50 bits por peso (BPW).

La relevancia de esta publicación reside en su metodología de cuantización: la asignación de bits es por tensor según la sensibilidad medida sobre las respuestas del propio modelo, la calibración cubre documentos, código, diffs y salidas de herramientas en lugar de solo texto web, y el redondeo emplea LDLQ de dos lados con factor de Fisher en la salida (tras YAQA). El autor publica además métricas de degradación (KLD excesivo, delta de perplejidad) y de retención de conocimiento factual (536 preguntas cerradas), lo que permite elegir el nivel de compresión con criterio cuantitativo.

Las cuantizaciones se sirven con exllamav3 (versión 1.6.4 o superior, necesaria porque también se cuantiza la tabla de embeddings) o con vLLM mediante el plugin vllm-exl3-plugin. Cada nivel de bits está disponible como revisión separada del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de la familia LFM3 de LiquidAI; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.7B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 3.50, 4.00, 5.00 y 6.00 BPW; asignación de bits por tensor según sensibilidad medida; redondeo con LDLQ de dos lados y factor de Fisher en la salida (tras YAQA); embeddings también cuantizados |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | EXL3 (requiere exllamav3 1.6.4+ o vLLM con vllm-exl3-plugin) |

## Arquitectura y entrenamiento

La model card de esta publicación no describe la arquitectura del modelo base ni su proceso de entrenamiento; se limita a indicar que deriva del commit f382538c de LiquidAI/LFM3-1.7B y que la relación con el modelo base es de cuantización. Los tags incluyen "liquid", "lfm3", "edge" y "conversational", lo que sitúa al modelo base en la línea de modelos Liquid para edge y uso conversacional, pero no se aportan detalles sobre capas, atención, datos de entrenamiento, número de tokens ni si hubo RLHF o DPO. Toda esa información debe consultarse en la model card del modelo base.

La innovación técnica documentada corresponde al proceso de cuantización. La calibración se realiza de forma amplia sobre lo que los modelos leen y escriben durante el trabajo (documentos y salidas de herramientas en conversaciones, código y diffs, y las propias respuestas del modelo) en lugar de solo texto web. Los bits se asignan por tensor a partir de la sensibilidad medida en las respuestas del propio modelo, manteniendo el mismo tamaño total que una asignación uniforme. El redondeo se hace contra la importancia de cada salida para las predicciones del modelo (LDLQ de dos lados con factor de Fisher en la salida, tras YAQA), lo que cambia solo el redondeo y no el tamaño ni el formato. La tabla publicada por el autor resume el compromiso calidad-tamaño:

| BPW | Tamano en disco | VRAM (vLLM) | KLD excesivo | Delta de perplejidad |
|---|---|---|---|---|
| 3.50 | 0.88 GiB | 0.75 GiB | 0.0332 | +4.32% |
| 4.00 | 0.99 GiB | 0.87 GiB | 0.0172 | +2.38% |
| 5.00 | 1.19 GiB | 1.04 GiB | 0.0047 | +0.51% |
| 6.00 | 1.36 GiB | 1.21 GiB | 0.0015 | +0.21% |
| base | 3.22 GiB | no disponible | — | — |

El KLD excesivo mide la distancia entre la distribución del siguiente token de la cuantización y la del modelo sin cuantizar, restando el ruido de redondeo propio del modelo original; 0 significaría indistinguible del original. La VRAM de vLLM indica los pesos retenidos en GPU con el plugin (la tabla de embeddings de entrada queda en memoria host por defecto, los encoders se descargan u omiten y no se incluyen capas draft MTP).

## Capacidades

- Generación de texto conversacional, según el tag "conversational" del modelo base.
- Soporte multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Orientado a despliegue en dispositivos edge y entornos con recursos limitados, por el tamaño de 1.7B y las cuantizaciones de menos de 1 GiB.
- Capacidad de retención de conocimiento factual medible: el autor evalúa 536 preguntas cerradas (closed-book) y publica el porcentaje de respuestas correctas conservadas frente al modelo sin cuantizar.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Despliegue en dispositivos edge con memoria muy limitada: la variante de 5.00 BPW ocupa 1,19 GiB en disco y 1,04 GiB de VRAM en vLLM, lo que permite ejecutar el modelo en GPUs de consumo o en equipos integrados con 2-4 GB de memoria dedicada, manteniendo un 95,6% de los hechos correctos del modelo original.
- Asistentes conversacionales multilingües: el modelo cubre 16 idiomas, incluido el español, por lo que puede atender conversaciones en varios idiomas con un único checkpoint de menos de 1,4 GiB.
- Procesamiento de código y diffs en herramientas de desarrollo: la calibración de las cuantizaciones incluye código, diffs y salidas de herramientas, lo que reduce la degradación en tareas de generación y revisión de código respecto a cuantizaciones calibradas solo con texto web.
- Prototipado e investigación con presupuesto de VRAM reducido: las revisiones de 3.50 y 4.00 BPW permiten experimentar con el modelo base en entornos de investigación con GPUs modestas, a cambio de un delta de perplejidad de +4,32% y +2,38% respectivamente.
- Servicio de inferencia con vLLM: el plugin vllm-exl3-plugin permite integrar las cuantizaciones en un servidor vLLM estándar, con los pesos residentes en GPU y la tabla de embeddings en memoria host, lo que facilita el despliegue en entornos de producción ya basados en vLLM.
- Evaluación comparativa de cuantizaciones: los datos publicados (KLD excesivo, delta de perplejidad, hechos retenidos y errores confiados) permiten seleccionar el nivel de compresión según el requisito de fidelidad factual de la aplicación, por ejemplo 6.00 BPW con un 97,0% de hechos retenidos y 0,00% de errores confiados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en cambio, métricas de fidelidad de las cuantizaciones frente al modelo sin cuantizar:

| BPW | Hechos retenidos | Errores confiados |
|---|---|---|
| 3.50 | 70.3% | 4.29% |
| 4.00 | 76.0% | 2.05% |
| 5.00 | 95.6% | 0.19% |
| 6.00 | 97.0% | 0.00% |

Los "hechos retenidos" miden, sobre 536 preguntas cerradas que el modelo sin cuantizar responde correctamente al muestrear, la proporción de respuestas correctas que la cuantización sigue dando, puntuada token a token. Los "errores confiados" son preguntas en las que la cuantización asigna al menos un 70% de probabilidad a un token incorrecto, es decir, afirma algo falso en lugar de dudar. El autor advierte de que esta prueba mide memoria en preguntas factuales cortas, no capacidad general.

El autor señala además que la pérdida no se reparte de forma uniforme: la cuantización conserva lo que el modelo sin cuantizar sabía con seguridad y pierde más lo que apenas conocía. Del conocimiento correcto del modelo original, un 28% se sostiene con seguridad, un 22% con firmeza, un 20% inclinado, un 15% inestable y un 14% apenas. Las diferencias de uno o dos puntos entre niveles consecutivos tienen poco significado, y las conversiones con los mismos ajustes pueden diferir en unos pocos puntos.

## Requisitos de hardware

- VRAM estimada para inferencia con vLLM y vllm-exl3-plugin: 0,75 GiB (3.50 BPW), 0,87 GiB (4.00 BPW), 1,04 GiB (5.00 BPW) y 1,21 GiB (6.00 BPW). La tabla de embeddings de entrada queda en memoria host por defecto; los encoders se descargan u omiten y no se incluyen capas draft MTP.
- Tamaño en disco del checkpoint: entre 0,88 GiB (3.50 BPW) y 1,36 GiB (6.00 BPW), frente a 3,22 GiB del modelo sin cuantizar. El repositorio completo ocupa 5,7 GB porque agrupa todas las revisiones.
- Cabe en cualquier GPU de consumo con 2 GB o más de VRAM dedicada; no se dispone de datos específicos de rendimiento por modelo de GPU (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: exllamav3 (versión 1.6.4 o superior, obligatoria porque los embeddings están cuantizados) o vLLM mediante vllm-exl3-plugin.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yeasah/LFM3-1.7B-exl3 (esta ficha) | 1.7B | no disponible | EXL3 (3.50-6.00 BPW) | lfm1.0 | Cuantización calibrada en documentos, código y salidas de herramientas; métricas de retención factual publicadas |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | no disponible | lfm1.0 | Modelo sin cuantizar, 3,22 GiB; referencia de calidad |
| bartowski/LFM3-1.7B-GGUF | 1.7B | no disponible | GGUF | lfm1.0 | Cuantización GGUF del mismo modelo base, evaluada por llama.cpp en los mismos evals y dibujada en la misma gráfica de calidad-tamaño |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de la misma categoría. El autor incluye bartowski/LFM3-1.7B-GGUF en la misma gráfica de KLD excesivo frente a tamaño, evaluado con llama.cpp, lo que permite comparar directamente ambas familias de cuantización.

## Limitaciones y advertencias

- La cuantización puede dejar un modelo fluido pero incorrecto en hechos que el KLD no muestra; por eso el autor publica la prueba de 536 preguntas cerradas. En 3.50 BPW se pierde cerca del 30% de los hechos correctos y un 4,29% de las respuestas son errores confiados.
- La pérdida de conocimiento no es uniforme: se conserva mejor lo que el modelo original sabía con seguridad y se pierde más lo que apenas conocía.
- Las diferencias de uno o dos puntos entre niveles consecutivos de BPW tienen poco significado; las conversiones con los mismos ajustes pueden diferir en unos pocos puntos, por lo que conviene leer los resultados como grupo.
- La prueba de hechos mide memoria en preguntas factuales cortas, no capacidad general del modelo; no sustituye a benchmarks estándar, que no están disponibles.
- La licencia lfm1.0 (etiquetada como "other" en Hugging Face) debe revisarse antes de cualquier uso comercial; no se detallan en la información disponible las restricciones concretas.
- Requiere exllamav3 1.6.4 o superior (o vLLM con el plugin vllm-exl3-plugin); no es compatible con llama.cpp ni con Ollama en formato EXL3.
- No se dispone de información sobre sesgos, longitud de contexto, riesgo de alucinación del modelo base ni capacidades de tool calling o agentes.
- El repositorio tiene 27 descargas y 0 likes en el momento de la consulta, y la publicación es de un usuario individual, no de LiquidAI; conviene verificar la procedencia y reproducibilidad de las cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yeasah/LFM3-1.7B-exl3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Commit del modelo base usado: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- exllamav3: https://github.com/turboderp-org/exllamav3
- Plugin vLLM para EXL3: https://github.com/yeasah/vllm-exl3-plugin
- Cuantización GGUF comparada: https://huggingface.co/bartowski/LFM3-1.7B-GGUF
- Documentación técnica de las cuantizaciones: ./TECHNICAL.md (en el repositorio)
- Revisión 3.50 BPW: https://huggingface.co/yeasah/LFM3-1.7B-exl3/tree/3.50bpw-H5
- Revisión 4.00 BPW: https://huggingface.co/yeasah/LFM3-1.7B-exl3/tree/4.00bpw
- Revisión 5.00 BPW: https://huggingface.co/yeasah/LFM3-1.7B-exl3/tree/5.00bpw
- Revisión 6.00 BPW: https://huggingface.co/yeasah/LFM3-1.7B-exl3/tree/6.00bpw
