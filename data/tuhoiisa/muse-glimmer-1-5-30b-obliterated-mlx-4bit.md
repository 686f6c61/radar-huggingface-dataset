# tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit es una conversión a cuantización de 4 bits en formato MLX (Apple Silicon) del modelo multimodal OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, publicada por el usuario tuhoiisa. El modelo original es un vision-language de 30.000 millones de parámetros de la familia Muse-Glimmer, orientado a razonamiento multimodal (image-text-to-text) y con capacidad de conversación.

La variante "OBLITERATED" corresponde a un ajuste o edición de tipo abliteration/uncensoring, es decir, un modelo con las capas de rechazo suavizadas para investigación en seguridad de IA y red-teaming, etiquetado explícitamente por su autor como material de "ai-safety-research". La versión de este repositorio está converteda a MLX con precisión de 4 bits, para inferencia en hardware Apple (macOS con silicio unificado), y el repo ocupa 19,5 GB en safetensors.

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de 30B en equipos Apple con MLX, sin GPU dedicada, y porque los modelos abliterados se usan para estudiar comportamientos y fallos de seguridad en entornos controlados. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo vision-language; procesa image-text-to-text; no se detalla en la model card) |
| Parámetros totales | 30.000 millones (según el identificador del modelo; recuento no verificado por el autor) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (formato MLX cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en librería MLX (cuantización 4-bit) |
| Pipeline | image-text-to-text |
| Librería / runtime | MLX (Apple Silicon) |
| Modelo base | OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (finetune) |
| Tamaño del repositorio | 19,5 GB |
| Descargas / likes | 0 / 0 |
| Creado | 2026-12-23 |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, composición del dataset ni proceso de entrenamiento en la información publicada. Las etiquetas indican que es un modelo vision-language orientado a razonamiento (reasoning) y conversación multimodal, con pipeline image-text-to-text. El identificador apunta a una familia denominada Muse-Glimmer en su versión 1.5 y a un tamaño de 30B de parámetros.

La variante base OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED es un finetune del modelo Muse-Glimmer-1.5-30B con edición de tipo abliteration, cuya finalidad declarada en las tags es investigación en seguridad de IA, red-teaming y uso sin restricciones de filtro ("uncensored"). Esta versión del repositorio es una cuantización 4-bit en MLX de ese modelo, orientada a ejecución local en Apple Silicon. No se documenta si hubo RLHF/DPO, decodificación especulativa ni técnicas de atención eficiente.

## Capacidades

- Generación de texto y razonamiento (tag `reasoning`).
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`): recepción de imágenes y texto para generar respuestas.
- Conversación multi-turno (tag `conversational`).
- Uso en investigación de seguridad y red-teaming como modelo sin filtro de rechazo (abliterated/uncensored).
- Ejecución local en Apple Silicon mediante MLX con pesos cuantizados a 4 bits.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado en la model card (solo etiqueta genérica de reasoning).
- Idiomas: no disponibles.
- Modo "thinking" / etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: se puede usar el modelo abliterado para generar respuestas sin filtros de rechazo en entornos controlados y estudiar el comportamiento del sistema, detectar modos de fallo y construir conjuntos de evaluación de seguridad.
- Auditoría de alineamiento: comparar las respuestas del modelo base frente a la variante OBLITERATED en un set de prompts sensibles para cuantificar el efecto de la edición de abliteration.
- Prototipado multimodal en local en Mac: ejecutar un modelo image-text-to-text en un equipo Apple Silicon mediante MLX con 4 bits, sin necesidad de GPU dedicada, para experimentos de laboratorio o demos internas.
- Análisis de contenido visual interno: descripción y etiquetado de imágenes en procesos internos de investigación (no producción pública) aprovechando la entrada de imagen y texto.
- Evaluación de cuantización: comparar la calidad de las respuestas del modelo de 30B en 4 bits MLX frente a otras precisiones o runtimes (llama.cpp, vLLM), midiendo degradación de rendimiento.
- Desarrollo de pipelines de conversación multimodal: integrar el modelo como backend de chat con imágenes en aplicaciones experimentales sobre macOS, usando la API de MLX.
- Generación de conjuntos de datos sintéticos: crear pares imagen-texto o conversaciones de investigación para entrenamiento de otros modelos, sin las restricciones de rechazo del modelo original.
- Investigación reproducibilidad: el repo tiene etiquetas y base_model explícitos, lo que permite reproducir el proceso de cuantización en otros modelos de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,5 GB en safetensors en 4 bits; la inferencia en MLX requiere memoria unificada al menos comparable a ese tamaño (estimación orientativa; el autor no publica cifras). No se puede inferir memoria exacta a partir del recuento de parámetros no verificado.
- GPU recomendadas: chips Apple Silicon con memoria unificada suficiente (Mac con 24 GB o más de memoria unificada; para 32 GB o superior es más holgado). No se recomienda GPU NVIDIA con este formato, ya que MLX está pensado para Apple.
- Caben en consumer GPU: el formato es MLX (Apple Unified Memory), no CUDA; la ejecución en GPU de consumo NVIDIA requeriría reconvertir el modelo a GGUF u otro formato, lo que no está disponible en el repo.
- Opciones de despliegue: MLX (runtime nativo de Apple) y `mlx_lm`/`mlx-vlm`; no se proporcionan instrucciones de despliegue en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit | 30B (no verificado) | No disponible | Sin benchmarks | Apache 2.0 | Repo HF con 0 descargas |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (base) | 30B | No disponible | Sin benchmarks | Apache 2.0 | Repo HF del modelo base |
| Otros modelos multimodal de ~30B cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks ni de información comparativa adicional en la fuente; la referencia más directa es el modelo base OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED del que este repo es un finetune/cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterated/uncensored, el modelo probablemente reproduce contenido sin filtros de seguridad; no se han publicado análisis de sesgos.
- Riesgo de alucinación: no evaluado ni documentado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial según los términos, pero el modelo está etiquetado como material de investigación de seguridad y red-team; debe considerarse el contexto de uso responsable.
- Caveats de producción: el modelo no debe usarse en producción sin evaluar comportamientos de rechazo/salida; es un modelo de investigación. El recuento de parámetros figura como no verificado. La cuantización 4-bit puede degradar la calidad frente al original en precisión completa.
- Dependencia de runtime: solo distribución MLX; requiere Apple Silicon y no es portable directamente a GPUs NVIDIA sin conversión.
- Repositorio recién creado (0 descargas, 0 likes) sin validación de la comunidad, lo que reduce la fiabilidad de la reproducibilidad.
- No hay información sobre tool calling, agentes ni refresco por decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
