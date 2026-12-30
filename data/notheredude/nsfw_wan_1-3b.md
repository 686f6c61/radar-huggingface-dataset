# NotHereDude/NSFW_Wan_1.3b

## Resumen

NSFW_Wan_1.3b es un ajuste fino (*fine-tune*) del modelo text-to-video Wan2.1-T2V-1.3B de Wan-AI, publicado por el usuario NotHereDude en Hugging Face. Se trata de un modelo generativo de video de 1.300 millones de parámetros especializado en contenido para adultos (NSFW), pensado como herramienta de investigación y creación dentro del dominio del contenido explícito. El modelo base, Wan2.1-T2V-1.3B, es un transformer de generación de vídeo a partir de texto de código abierto que Wan-AI publicó con 1.3B parámetros.

El repositorio incluye dos series de checkpoints: la serie original (épocas 1-20) entrenada en dos fases (imagen y después vídeo), y una serie experimental (épocas 1-14) entrenada con una metodología revisada para corregir los artefactos de "body horror" y la degradación de calidad detectados en la primera. El propio autor recomienda el checkpoint `wan_1.3B_exp_e14.safetensors` como opción por defecto.

La relevancia de este modelo se limita al nicho de investigación en generación de vídeo NSFW de código abierto con licencia CreativeML OpenRAIL-M, una categoría escasamente cubierta por modelos públicos. El repositorio ocupa 105,4 GB y no registra descargas ni likes en el momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer text-to-video (T2V) |
| Parámetros totales | 1,3 mil millones (1.3B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura text-to-video transformer del Wan2.1-T2V-1.3B de Wan-AI, con 1.300 millones de parámetros densos. No se dispone de detalles de capas, dimensiones ocultas ni mecanismo de atención en la información proporcionada.

El ajuste fino se realizó en dos fases originales: las épocas 1-10 entrenaron principalmente sobre un gran conjunto de imágenes NSFW (estilo y detalle, con poca capacidad de movimiento nativo) y las épocas 11-20 sobre un conjunto de vídeos para dotar al modelo de coherencia temporal. La serie original presenta degradación de calidad tras la época 3 por "olvido catastrófico" de la anatomía coherente. La serie experimental corrige esto entrenando de forma concurrente con un conjunto mixto de 30.000 clips de vídeo y 20.000 imágenes fijas, con tasa de aprendizaje más conservadora, batch más pequeños y una planificación de entrenamiento más corta. El conjunto de datos procede de las 1.000 publicaciones principales de unas 1.250 subreddits NSFW distintas, con captions basados en las convenciones de etiquetado de esas comunidades. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en clips cortos.
- Generación de contenido para adultos (NSFW) dentro de un amplio espectro de temas, estilos y acciones descritos en lenguaje natural.
- Coherencia temporal y movimiento nativo en los checkpoints de la serie de vídeo y experimental, sin necesidad de LoRAs auxiliares según la model card.
- Comprensión de prompts basados en etiquetas y convenciones de comunidades tipo subreddit, guiados por el archivo `prompting-guide.json`.
- Ajuste adicional mediante LoRA: el autor recomienda el checkpoint `exp_e14` también como base para entrenar LoRAs.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Investigación en modelos generativos de vídeo: serviría como referencia para estudiar la degradación de calidad y el olvido catastrófico en ajustes finos de modelos text-to-video. La comparativa entre la serie original y la experimental (entrenamiento en fases frente a entrenamiento mixto concurrente) es un caso de estudio concreto.
- Generación de clips para adultos con fines creativos: creadores de contenido NSFW pueden invocar el modelo con prompts en lenguaje natural para producir vídeos cortos con movimiento coherente, usando el `prompting-guide.json` para ajustar el vocabulario de las etiquetas.
- Entrenamiento de LoRAs específicos: el checkpoint `exp_e14` se ofrece como base para ajustes LoRA posteriores sobre estilos o personajes concretos, al mantener mejor la coherencia anatómica.
- Estudio de sesgos y contenido dañino: el modelo permite analizar cómo los modelos de generación de vídeo procesan temáticas sensibles y qué tipo de artefactos producen, útil para trabajos de seguridad y alineación.
- Evaluación de pipelines de difusión para vídeo: el modelo puede servir para probar cuantizaciones, schedulers o frameworks de inferencia (vLLM/llama.cpp no aplican a este tipo de modelo; se usarían frameworks de difusión) en un modelo de 1.3B parámetros accesible en GPUs de consumo.
- Banco de pruebas de prompts: el archivo de guía de prompting permite comparar la respuesta del modelo a distintas formulaciones de lenguajes naturales y etiquetas de comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1.3B parámetros en safetensors, el checkpoint pesa aproximadamente 2,6 GB en fp16, pero el repositorio ocupa 105,4 GB por los múltiples checkpoints y optimizadores; el consumo real de VRAM con el pipeline de difusión completo no está documentado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el tamaño de 1.3B sugiere que puede caber en GPUs de consumo con suficiente VRAM, pero no hay confirmación en la model card).
- Opciones de despliegue: no disponible. El formato es safetensors, propio de pipelines de difusión, no compatible directamente con llama.cpp, Ollama ni vLLM (que atienden modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NSFW_Wan_1.3b | 1.3B | no disponible | CreativeML OpenRAIL-M | Hugging Face (0 descargas) |
| Wan2.1-T2V-1.3B (base) | 1.3B | no disponible | no disponible | Hugging Face (Wan-AI) |
| Alternativas NSFW text-to-video | no disponible | no disponible | no disponible | no disponible |

El único comparable directo documentado es el modelo base Wan-AI/Wan2.1-T2V-1.3B, del que este ajuste parte. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo genera contenido para adultos explícito; la propia model card advierte de que el conjunto de entrenamiento contiene contenido sexual explícito.
- La serie original de checkpoints (e1-e20) presenta degradación de calidad y artefactos de "body horror" tras la época 3; solo la serie experimental está recomendada por el autor.
- Riesgo de alucinación y artefactos en la generación de anatomía coherente y movimiento; el autor reconoce explícitamente estos problemas en la serie original.
- Los prompts se basan en las convenciones de etiquetado de subreddits, lo que puede limitar el control con prompts en otras convenciones o idiomas.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso: es una licencia de código abierto con cláusulas de uso aceptable e incluye restricciones sobre determinados usos, por lo que conviene revisar sus términos antes de un uso comercial o en producción.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia pública de validación por la comunidad.
- No se indica el idioma de los prompts soportados ni la longitud máxima de los prompts.
- El tamaño del repositorio (105,4 GB) obliga a descargar múltiples checkpoints; conviene descargar solo el checkpoint recomendado (`wan_1.3B_exp_e14.safetensors`) para producción.

## Enlaces

- Hugging Face: https://huggingface.co/NotHereDude/NSFW_Wan_1.3b
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
