# sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags es un modelo derivado de la familia Qwen4 (mezcla de expertos con visión e imagen) publicado por el usuario sss22213 en Hugging Face. Sobre el checkpoint base Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos por token, más 20.000 millones en embeddings de n-gramas y 2.000 millones en la cabeza de predicción multitoken) se aplican sucesivamente una ablación arbitraria de rangos que reduce el comportamiento de rechazo, un LoRA de rol en japonés y, por último, un LoRA de generación de etiquetas Danbooru para Stable Diffusion WebUI, Forge y ComfyUI.

El objetivo práctico del modelo es convertir descripciones de escena en inglés o japonés en una única línea de etiquetas en inglés lista para pegar en un prompt image-to-image, además de mantener conversaciones de rol en japonés. El LoRA de etiquetas se entrenó con 250.810 ejemplos derivados de 6.334.112 publicaciones de Danbooru, con 18.268 cadenas de etiquetas distintas.

Su relevancia actual es de nicho: es un fine-tuning comunitario con etiquetas NSFW explícitas, sin resultados de benchmarks publicados, sin descargas ni likes en el momento de la consulta (0/0), con 113,7 GB de repositorio y una licencia Apache 2.0 que, pese a su texto permisivo, no exime al usuario de las obligaciones legales sobre contenido sexual o perturbador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida (10 capas de atención completa y 30 de atención lineal), más embeddings de n-gramas y cabeza MTP |
| Parametros totales | 35B en el MoE (3B activos por token) + 20B en embeddings de n-gramas + 2B en la cabeza MTP |
| Parametros activos | 3B (más los componentes adicionales de embeddings y MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el autor menciona un GGUF Q4_K_M con MTP en sus ejemplos de uso) |
| Idiomas soportados | ja, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB / 105,8 GiB); GGUF como conversión mencionada |

## Arquitectura y entrenamiento

El checkpoint base es una mezcla de expertos de 35B de parámetros con 3B activos por token, de tipo `Qwen4MoeForConditionalGeneration`, con atención híbrida: 10 capas de atención completa y 30 de atención lineal. Incorpora además 20B de parámetros en embeddings de n-gramas y 2B en una cabeza de predicción multitoken (MTP), junto con un codificador de visión heredado del progenitor. El linaje completo tiene cuatro pasos: Qwen4-35B-A3B, ablación Heretic Arbitrary-Rank (ensayo 451), LoRA de rol japonés entrenado sobre 19.917 conversaciones (19.417 con razonamiento en la respuesta final) fusionado al 100 % y, por último, el LoRA de etiquetas Danbooru fusionado al 25 %.

El entrenamiento del LoRA de etiquetas se hizo con Unsloth y TRL sobre una NVIDIA RTX 5090 de 32 GB, con precisión 4-bit NF4 en expertos enrutados y 16-bit en atención y expertos compartidos; rango 16, alpha 16, dropout 0 y 14.254.080 parámetros entrenables, con longitud de secuencia de 2.048 tokens sin empaquetado, 31.352 pasos optimizador en una época, pérdida media de 0,7324 y 4 h 8 min de ejecución (26,7 GiB de VRAM pico reservada). La fusión con `lora_alpha = 4` y `r = 16` dio una escala efectiva de 0,25 y actualizó 130 matrices de atención en 40 capas de 5 de los 33 shards. Los datos de entrada fueron descripciones `summary_ja` (125.405 ejemplos) y `summary_en` (125.405 ejemplos) del dataset dartags/danbooru-2408-blind-captions, con formato A1111 (guiones bajos sustituidos por espacios y escapes de paréntesis), sin uso de imágenes ni de la lista completa de etiquetas `general`, más 2.554 ejemplos de validación. Las conversaciones de rol provienen de Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted y se usaron en el paso 3.

## Capacidades

- Generación de texto conversacional y de rol en japonés, con soporte multilingüe en inglés y chino.
- Generación de etiquetas Danbooru en inglés a partir de una descripción de escena en japonés o inglés, formateadas para Stable Diffusion WebUI (A1111), Forge y ComfyUI.
- Entrada de imagen y texto (pipeline `image-text-to-text`) heredada del progenitor multimodal, aunque el entrenamiento del LoRA de etiquetas se hizo sin imágenes.
- Modo de razonamiento con etiquetas think en la respuesta final, heredado del LoRA de rol.
- Respuestas sin rechazo por ablación de rangos arbitrarios (Heretic), orientadas a contenido NSFW y roleplay explícito.
- Conversación multiturno mediante plantilla de chat, con cambio de comportamiento entre diálogo de personaje y generación de etiquetas usando un nuevo mensaje de sistema.
- Compatibilidad con endpoints (`endpoints_compatible`) y carga vía `transformers`.

## Casos de uso

- Generación de prompts para Stable Diffusion: el modelo transforma un párrafo descriptivo en japonés o inglés en una línea de etiquetas en inglés con el formato de A1111, evitando el trabajo manual de normalizar guiones bajos y paréntesis.
- Flujos de ilustración asistida en ComfyUI o Forge: se integra como nodo de texto que alimenta el prompt positivo con etiquetas derivadas de la escena conversada, útil en pipelines de generación de ilustraciones por lotes.
- Escritura de rol en japonés: mantiene diálogos de personaje con modo de razonamiento y estilo conversacional nativo japonés, adecuado para personajes consistentes con descripción de escenario.
- Etiquetado retroactivo de textos de guion: dada una escena escrita en un guion o novela ligera, el modelo produce la línea de etiquetas para previsualizar o prototipar una ilustración asociada.
- Traducción de vocabulario visual entre japonés e inglés: normaliza descripciones japonesas de personajes y vestuario al conjunto de etiquetas estándar de Danbooru, útil para paridad de estilos en bases de ilustración.
- Prototipado de datasets de prompts: al cubrir 18.268 etiquetas distintas, sirve para generar pares descripción-etiquetas sintéticos y ampliar datasets propios de prompts antes de entrenar un LoRA de imagen.
- Investigación sobre alineación y rechazo: al ser un checkpoint con ablación Heretic documentada y linaje reproducible, permite estudiar el efecto de la reducción de refusals en modelos MoE multimodales.
- Demos conversacionales de contenido para adultos: con control de acceso por adultos, se puede desplegar en un entorno cerrado para pruebas de experiencia de usuario en herramientas de ficción interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el checkpoint completo ocupa 113,65 GB (105,8 GiB) en disco, por lo que no cabe en una GPU de consumo en precisión completa; requiere al menos dos GPUs de 80 GB o segmentación por capas.
- VRAM estimada en cuantización Q4_K_M: no disponible en la model card; con 37B de parámetros del MoE más los módulos adicionales, es previsible que se sitúe por encima de los 20 GB, pero el dato no está verificado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16; el autor entrenó el LoRA en una RTX 5090 de 32 GB y probó un Q4_K_M en Ollama 0.40.25.
- Cabe en GPU de consumo: no en bf16; en Q4_K_M no hay confirmación de generación en GPUs de 24 GB.
- Opciones de despliegue: `transformers` (librería declarada), Ollama (usada por el autor con GGUF Q4_K_M y MTP), y cualquier backend compatible con GGUF o safetensors; `endpoints_compatible` está marcado en los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | sin benchmarks publicados | apache-2.0 | 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | no disponible en la informacion | no disponible en la informacion | modelo base oficial |
| sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | sin benchmarks publicados | apache-2.0 | checkpoint padre, acepta LoRA de rol |
| sss22213/Qwen4-35B-A3B-Heretic-NoRefusal | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | sin benchmarks publicados | no disponible en la informacion | paso 2 del linaje |

## Limitaciones y advertencias

- Contenido para adultos: el modelo puede generar contenido sexualmente explícito o perturbador; la model card exige acceso restringido a adultos que consientan.
- Modelo abliterado: la ablación Heretic elimina o reduce mecanismos de rechazo, lo que incrementa el riesgo de respuestas no seguras fuera del caso de uso previsto.
- Riesgo de alucinación en etiquetas: al generar etiquetas Danbooru a partir de descripciones, puede inventar etiquetas inexistentes o mal formateadas; no se han publicado métricas de precisión sobre el conjunto de validación de 2.554 ejemplos.
- Cobertura de idiomas limitada a japonés, inglés y chino; el resto de idiomas no están soportados de forma declarada.
- Longitud de contexto no documentada: el LoRA se entrenó con secuencias de 2.048 tokens sin empaquetado, por lo que el comportamiento más allá de esa longitud no está verificado.
- Sin benchmarks ni evaluaciones de seguridad publicadas, y sin descargas ni likes en el momento de la consulta, lo que impide validar la calidad en producción.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial del código y los pesos, pero no exime de las obligaciones legales sobre contenido sexual, difamación o menores; se recomienda revisión legal antes de cualquier despliegue público.
- El nombre y los tags del modelo están asociados a contenido NSFW y a etiquetas de Danbooru con posibles implicaciones de propiedad intelectual sobre personajes y obras referenciadas en las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
- Paso 2 del linaje: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Dataset de etiquetas: https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions
- Dataset de rol: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Herramienta de entrenamiento: https://github.com/sss22213/llm_lora_train_webui_unsloth
- Herramienta de fusión: https://github.com/sss22213/Heretic-WebUI
- Unsloth: https://github.com/unslothai/unsloth
