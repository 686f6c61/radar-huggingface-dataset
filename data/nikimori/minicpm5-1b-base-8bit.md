# nikimori/MiniCPM5-1B-Base-8bit

## Resumen

MiniCPM5-1B-Base-8bit es una conversión a formato MLX de 8 bits del modelo base openbmb/MiniCPM5-1B-Base, publicada por el usuario nikimori. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización post-entrenamiento de los pesos originales de OpenBMB, realizada con `mlx_lm.convert` (mlx-lm 0.31.3, cuantización afín de 8 bits con grupo de 64). El objetivo es ofrecer una versión más ligera y rápida para inferencia en dispositivos Apple Silicon, manteniendo la licencia Apache-2.0 del modelo original.

El modelo conserva la arquitectura y los pesos del MiniCPM5-1B-Base, con 1.080.632.832 parámetros totales (aproximadamente 1,08 mil millones). Está pensado para generación de texto y completado, y su caso de uso declarado es Pretype, una herramienta de autocompletado en local para macOS. La conversión reduce el tamaño del repositorio a 1,1 GB frente a los 2,0 GB de los pesos bf16, con una pérdida de calidad prácticamente nula según el autor.

Su relevancia radica en que demuestra que un modelo de ~1B puede ejecutarse en local con un coste de memoria muy bajo y una latencia reducida, lo que lo hace útil para tareas de autocompletado, generación asistida y prototipado en entornos sin GPU dedicada. La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks formales ni composición del dataset del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM, segun tags del modelo base) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, grupo de 64, afín (MLX) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión del MiniCPM5-1B-Base de OpenBMB, que emplea una arquitectura transformer densa (no MoE) con aproximadamente 1,08 mil millones de parámetros. La model card no proporciona detalles sobre el número de capas, dimensiones ocultas, mecanismos de atención ni sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). Tampoco se documentan innovaciones técnicas específicas del modelo original más allá de las etiquetas genéricas de la familia MiniCPM.

La aportación de esta ficha concreta es la cuantización: se aplicó `mlx_lm.convert -q --q-bits 8 --q-group-size 64` con mlx-lm 0.31.3 en modo afín, sin modificar los pesos más allá de la cuantización. El resultado es un checkpoint MLX de 8 bits con grupo de 64, que reduce el tamaño de 2,0 GB a 1,1 GB y, según el autor, disminuye el tiempo por sugerencia en torno a un 30 % respecto a los pesos bf16, manteniendo una calidad equivalente en su conjunto de evaluación de autocompletado.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Completado de texto y autocompletado en local (caso de uso declarado: Pretype para macOS).
- Conversación y generación asistida (tag conversational en el modelo base).
- Inferencia en dispositivos Apple Silicon mediante la librería MLX.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- Capacidades multilingües limitadas a en y zh según la model card.

## Casos de uso

- Autocompletado en local para editores de código o texto: el modelo está optimizado para esta tarea (es el motor de Pretype) y su tamaño de 1,1 GB permite mantenerlo residente en memoria en un Mac sin GPU dedicada.
- Prototipado rápido de aplicaciones de generación de texto en macOS: al cargarse con `mlx_lm.load`, sirve para validar prompts y flujos antes de migrar a un modelo mayor.
- Generación de texto en inglés y chino en entornos con recursos limitados: útil para demos, pruebas de concepto y herramientas internas donde no se dispone de GPU.
- Asistencia de escritura en local: borradores, reescritura y sugerencias de continuación con baja latencia gracias a la cuantización de 8 bits.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de 8 bits frente a bf16 en tareas de completado.
- Filtrado y etiquetado ligero de texto: clasificación o generación de respuestas cortas en pipelines donde el coste por inferencia debe ser mínimo.
- Educación y experimentación: modelo pequeño y con licencia permisiva para estudiar el comportamiento de modelos ~1B y su cuantización en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta una evaluación interna en el conjunto de autocompletado de Pretype (5.649 filas, 17 idiomas):

| Metrica | bf16 (original) | 8-bit MLX |
|---|---|---|
| Acierto en primera palabra (todas las filas) | 15 % | 15 % |
| Filas discordantes | 21 | 14 |
| Acierto en primera palabra (ingles) | 28 % | 28 % |
| Tamano de pesos | 2,0 GB | 1,1 GB |
| Tiempo por sugerencia | referencia | ~30 % menos |

Estos datos son los únicos publicados y provienen de la evaluación del autor, no de un benchmark estandarizado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 1,1 GB para los pesos en 8 bits, más overhead de tokenizador y activaciones; cómodo en equipos con 8 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx_lm` (load/generate) y el ecosistema MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica aproximadamente un 30 % menos de tiempo por sugerencia que los pesos bf16, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nikimori/MiniCPM5-1B-Base-8bit | 1,08 B | no disponible | Apache-2.0 | MLX safetensors 8-bit | Conversion MLX, enfocada a Apple Silicon |
| openbmb/MiniCPM5-1B-Base | 1,08 B | no disponible | Apache-2.0 | safetensors bf16 | Modelo original, mayor tamano (2,0 GB) |
| Otros modelos ~1B (p. ej. Qwen, Llama) | ~1 B | variable | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino según la model card; el rendimiento en castellano no está documentado.
- Es un modelo base, no ajustado para instrucciones ni seguridad; puede generar contenido sesgado o inapropiado.
- Riesgo de alucinación inherente a modelos de ~1B, especialmente en tareas de conocimiento factual.
- La longitud de contexto no está documentada, lo que limita su uso en tareas de contexto largo.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.
- La evaluación de calidad se limita a un conjunto interno de autocompletado; no hay benchmarks estándar que respalden el rendimiento general.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El repositorio tiene muy pocas descargas (83) y un solo like; la comunidad de validación es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikimori/MiniCPM5-1B-Base-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Proyecto Pretype: https://github.com/nikiomori/Pretype
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
