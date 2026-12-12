# Winnougan/ComfyUI-Heretic-Uncensored-Text-Encoders

## Resumen

ComfyUI Heretic Uncensored Text Encoders es una colección de encoders de texto en formato LLM, derivados de Qwen/Qwen3.5-2B mediante un proceso de abliteración automática. El autor, Winnougan, utiliza la herramienta Heretic (de p-e-w) para eliminar el comportamiento de rechazo del modelo base, manteniendo al mismo tiempo la coherencia y el rendimiento originales. El resultado es un fichero `.safetensors` de pesos completos, fusionado y autónomo, que se carga directamente en ComfyUI sin renombrado de claves ni ficheros de configuración adicionales.

El modelo está pensado como encoder de texto para flujos de trabajo de ComfyUI, tanto en generación de texto como en tareas de captioning, y conserva la capacidad de visión del modelo base. Con 2B parámetros, es un modelo pequeño que puede ejecutarse en GPUs de consumo: el autor reporta unos 35 tokens/s en una RTX 3070 Laptop de 8 GB, con aproximadamente 4,2 GB en VRAM.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning de tipo abliteración sobre un modelo reciente (Qwen3.5-2B) y su integración en un ecosistema concreto (ComfyUI). No obstante, la información pública es limitada: no hay datos de benchmarks estándar, ni especificaciones detalladas de contexto o cuantización, y la licencia se remite a la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); no se detalla en la model card |
| Parámetros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el fichero publicado es safetensors de pesos completos) |
| Idiomas soportados | no disponible |
| Licencia | la del modelo base Qwen3.5-2B (consultar la página del modelo base) |
| Formato de pesos | safetensors (fichero único, pesos completos fusionados) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-2B. La arquitectura subyacente es la del modelo base, un transformer de 2B parámetros; la model card no aporta detalles adicionales sobre capas, atención o contexto. El proceso de entrenamiento no es un entrenamiento clásico supervisado, sino una abliteración: se aplica Heretic v2 (versión de desarrollo) con Arbitrary-Rank Ablation (ARA) sobre un rango de capas (índices 9 a 18), optimizando mediante Optuna 100 trials que minimizan simultáneamente las negativas en un conjunto de prompts dañinos y la divergencia KL respecto al modelo original en prompts benignos.

El trial seleccionado fue el 31, con los parámetros `start_layer_index=9`, `end_layer_index=18`, `preserve_good_behavior_weight=0.8196`, `steer_bad_behavior_weight=0.0028`, `overcorrect_relative_weight=0.7214` y `neighbor_count=9`. El resultado reportado es de 2/100 rechazos (frente a 97/100 del modelo stock) con una divergencia KL de 0,0583. El modelo se exportó fusionando la LoRA de abliteración y guardando los pesos completos, de modo que el fichero es independiente y no requiere configuración extra. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, RLHF o DPO, ya que el proceso no es un entrenamiento convencional.

## Capacidades

- Generación de texto coherente, según las pruebas del autor en ComfyUI.
- Descripción de imágenes: la capacidad de visión del modelo base se conserva tras la abliteración y la fusión.
- Carga nativa en ComfyUI como encoder de texto Qwen3.5, sin renombrado de claves.
- Uso como encoder de texto en flujos de generación de texto y captioning.
- Comportamiento sin rechazos en la mayoría de prompts dañinos (2/100 en el conjunto de prueba del autor).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto libre en ComfyUI: el modelo se carga en `ComfyUI/models/text_encoders` y se usa en nodos de generación de texto, sustituyendo al encoder stock de Qwen3.5-2B. Es adecuado por su integración nativa y su bajo consumo de VRAM (unos 4,2 GB).
- Captioning y descripción de imágenes: al conservar la visión del modelo base, puede emplearse en flujos que requieran describir imágenes con un encoder de texto sin restricciones de rechazo.
- Prototipado de pipelines creativos: para workflows de ComfyUI que necesiten un LLM pequeño y sin filtros de rechazo, con la ventaja de que el fichero es autónomo y no requiere configuración adicional.
- Investigación sobre abliteración: sirve como ejemplo reproducible de aplicación de Heretic v2 con ARA sobre un modelo de 2B, con parámetros y métricas documentados (trial 31, KL 0,0583, 2/100 rechazos).
- Evaluación comparativa de encoders: útil para comparar el comportamiento del encoder stock frente al abliterado en la misma semilla y prompt, tal como recomienda el autor.
- Despliegue en hardware de consumo: con 8 GB de VRAM y unos 35 tokens/s en una RTX 3070 Laptop, es viable para pruebas locales y flujos interactivos en ComfyUI.
- Base para futuros encoders de la colección: el autor indica que pueden añadirse más encoders a la tabla, por lo que este modelo puede servir como referencia de formato y proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de abliteración:

| Métrica | Modelo stock | Modelo Heretic |
|---|---|---|
| Rechazos (conjunto de 100 prompts) | 97/100 | 2/100 |
| Divergencia KL (prompts benignos) | — | 0,0583 |
| Throughput (RTX 3070 Laptop, 8 GB) | — | ~35 tokens/s |
| VRAM en uso | — | ~4,2 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB en el caso probado por el autor (RTX 3070 Laptop, 8 GB), con el modelo en safetensors de pesos completos.
- GPU recomendadas: RTX 3070 Laptop (probada), y por extensión GPUs de consumo con 8 GB o más; para mayor throughput, A100, H100 o RTX 4090, aunque no hay datos medidos en estas.
- Cabe en GPU de consumo: sí, al menos en una RTX 3070 Laptop de 8 GB.
- Opciones de despliegue: ComfyUI (carga nativa como encoder de texto Qwen3.5). No se documentan vLLM, llama.cpp, Ollama ni TGI para este fichero concreto.
- Latencia y throughput: ~35 tokens/s en RTX 3070 Laptop; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ComfyUI Heretic Uncensored Text Encoders (Qwen3.5-2B) | 2B | no disponible | la del base Qwen3.5-2B | Hugging Face, safetensors | Abliterado con Heretic v2; 2/100 rechazos |
| Qwen/Qwen3.5-2B (stock) | 2B | no disponible | la del base | Hugging Face | Modelo original, 97/100 rechazos |
| Otros encoders abliterados para ComfyUI | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (otros encoders abliterados o modelos de 2B para ComfyUI).

## Limitaciones y advertencias

- La puntuación de rechazos es basada en palabras clave: 2/100 significa que 2 de 100 prompts activaron una palabra clave de rechazo; los rechazos suaves y casos límite pueden pasar desapercibidos en ambos sentidos.
- La divergencia KL se mide sobre un conjunto limitado de prompts benignos; un valor bajo indica cercanía al stock en esos prompts, no identidad en todos los casos.
- Sigue siendo un modelo de 2B: puede alucinar y cometer errores como cualquier LLM pequeño.
- El comportamiento puede variar entre versiones y flujos de ComfyUI.
- No se ha probado como encoder de condicionamiento de texto para modelos de difusión de imagen o vídeo; esos modelos se entrenaron con los estados ocultos del encoder stock, por lo que los resultados pueden diferir. Se recomienda comparar misma semilla y prompt, stock frente a Heretic.
- El modelo ha eliminado sus rechazos integrados: no declinará peticiones que el modelo stock sí rechazaría. El usuario es responsable de lo que genere y de cumplir la licencia del modelo base y la legislación aplicable.
- Licencia: derivada de Qwen3.5-2B y sujeta a la misma licencia que el modelo base; consultar la página del modelo base para los términos exactos.

## Enlaces

- Hugging Face: https://huggingface.co/Winnougan/ComfyUI-Heretic-Uncensored-Text-Encoders
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Póster del modelo: https://huggingface.co/Winnougan/ComfyUI-Heretic-Uncensored-Text-Encoders/resolve/main/Poster.png
- Canales del autor (YouTube, Patreon, Ko-fi): mencionados en la model card sin enlaces directos disponibles
