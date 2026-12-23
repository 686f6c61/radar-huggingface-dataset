# tuhoiisa/Amuse-Glummer-30B-v1-MLX-6bit

## Resumen

Amuse-Glummer-30B-v1-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal TheDrummer/Amuse-Glummer-30B-v1, orientada a ejecución local en Apple Silicon. El autor de la conversión es tuhoiisa, y el modelo base pertenece a TheDrummer. Se distribuye bajo licencia Apache 2.0 y cubre la tarea image-text-to-text, con soporte declarado para visión, vídeo, agentes, programación y roleplay.

La relevancia de esta ficha radica en que permite desplegar un modelo de 30B parámetros de la familia muse_glimmer en equipos Mac con memoria unificada de 32 GB o más, manteniendo el codificador de visión y el proyector en BF16 completo mientras el modelo de lenguaje se cuantiza con cuantización afín de 6 bits y `group_size=64`. El repositorio ocupa 26,5 GB y contiene 5 shards de safetensors, con un tamaño efectivo de checkpoint de aproximadamente 24,7 GiB.

No se dispone de información sobre la longitud de contexto, los parámetros activos (no se indica que sea MoE), los datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text de la familia muse_glimmer; el codificador de visión y el proyector se mantienen en BF16) |
| Parametros totales | No disponible (el nombre del modelo indica 30B, dato no verificado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afín con `group_size=64` para el modelo de lenguaje; codificador de visión y proyector en BF16 |
| Idiomas soportados | Inglés y multilingüe (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (5 shards, ~24,7 GiB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia muse_glimmer y de su naturaleza multimodal (image-text-to-text). La conversión mantiene el codificador de visión y el proyector en precisión BF16 dentro del propio checkpoint, de modo que no se requiere un archivo `mmproj` separado. El modelo de lenguaje se cuantiza con cuantización afín de 6 bits y tamaño de grupo 64, una configuración que reduce el peso del modelo respecto al original en BF16 a costa de una pérdida de precisión controlada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La conversión se realizó con la herramienta `mlx-vlm`.

## Capacidades

- Generación de texto e interacción conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte declarado de vídeo en las etiquetas del repositorio.
- Capacidades de razonamiento y programación (etiquetas `coding` y `agentic`).
- Uso orientado a agentes y razonamiento multi-paso (etiqueta `agentic`).
- Soporte multilingüe además del inglés.
- Orientación a roleplay y conversación creativa (etiquetas `roleplay`, `rp`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con contexto visual en equipos Apple Silicon con 32 GB o más de memoria unificada, gracias a su formato MLX optimizado para Metal.
- Descripción y análisis de imágenes: usando `mlx_vlm.generate` con la opción `--image`, se puede integrar en flujos de etiquetado automático, accesibilidad o moderación de contenido visual.
- Programación asistida en local: las etiquetas de coding y agentic sugieren su uso en asistentes de código que operan sin conexión, aunque no se han publicado benchmarks que lo confirmen.
- Roleplay y generación creativa: orientado explícitamente a RP, puede emplearse en aplicaciones de personajes conversacionales o narrativa interactiva ejecutadas en local.
- Análisis de vídeo: la etiqueta `video` indica soporte para entradas de vídeo, aplicable a resúmenes o descripciones de clips en entornos de escritorio.
- Prototipado de agentes multimodales: al combinar visión, texto y capacidades agentic, sirve para experimentar con pipelines de agentes que interpretan capturas de pantalla o documentos escaneados.
- Integración en LM Studio u oMLX: el modelo es buscable directamente en estas aplicaciones, lo que facilita su uso por parte de usuarios finales sin línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o más; 48 GB o más para contextos largos, según la model card.
- Tamaño del checkpoint: aproximadamente 24,7 GiB en 5 shards de safetensors.
- Plataforma: Apple Silicon (formato MLX); no está pensado para GPU NVIDIA.
- No cabe en GPU consumer de NVIDIA ni en GPUs con menos de 24 GB de VRAM, dado el tamaño del checkpoint.
- Opciones de despliegue: `mlx-vlm` (línea de comandos y librería), LM Studio (modo MLX) y oMLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-MLX-6bit | No disponible (nombre indica 30B) | No disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | No disponible (nombre indica 30B) | No disponible | Safetensors (BF16 presumible) | Apache 2.0 | Hugging Face |
| Otras conversiones MLX del mismo modelo base | No disponible | No disponible | MLX | Apache 2.0 | No disponible |

La comparativa se limita al modelo base y a la propia conversión, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del rendimiento tras la cuantización a 6 bits.
- La cuantización afín de 6 bits puede introducir degradación en tareas sensibles a la precisión numérica; no se documenta el impacto medido.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con ventanas largas.
- El soporte multilingüe está declarado pero no se detalla qué idiomas ni su calidad; el inglés es el idioma principal.
- El modelo está limitado a Apple Silicon por su formato MLX; no es directamente ejecutable en CUDA.
- Riesgo de alucinación y sesgos: no documentados en la model card.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Amuse-Glummer-30B-v1-MLX-6bit
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Herramienta de conversión: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
- Apoyo al autor de la conversión: https://buymeacoffee.com/tuhoiisa
