# oblitai/Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización en 2 bits (UD-IQ2_XXS) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario oblitai con las respuestas de rechazo (refusals) eliminadas mediante técnicas de abliteración. El objetivo es ofrecer un modelo con capacidad de conversación sin filtros de contenido, manteniendo el comportamiento base en el resto de tareas.

El modelo base es un Mixture of Experts (MoE) con 748.494.643.824 parámetros totales según los metadatos del Hub, y el repositorio ocupa 301,4 GB repartidos en seis shards GGUF más un proyector multimodal BF16 de 1 GB. La cuantización a 2 bits reduce el requisito de memoria a unos 165 GB en RAM/VRAM, lo que permite ejecutarlo con llama.cpp en configuraciones de varias GPU o con descarga a memoria del sistema.

Su relevancia radica en que combina un modelo MoE de gran tamaño con un formato GGUF compatible con llama.cpp y un modo de razonamiento configurable por petición, orientado a desarrolladores que necesitan inferencia local con control total sobre las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, segun tags del repo |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantizacion | UD-IQ2_XXS (2 bits, imatrix) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un Mixture of Experts de DeepSeek con 748.494.643.824 parámetros totales. La model card del repositorio de oblitai no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original: no se indican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. La etiqueta `moe` en los tags y la estructura de shards por capas (layers 0-14, 15-26, 27-36, 37-39) confirman una arquitectura por capas con tabla de lookup de expertos (parte 6, de 135,2 GB).

La modificación de oblitai consiste en eliminar los mecanismos de rechazo del modelo (abliteración) e integrarlos directamente en los pesos cuantizados, de modo que no es necesario aplicar el add-on `oblit-addon.gguf` por separado. La cuantización se realizó con imatrix a 2 bits (UD-IQ2_XXS). El proyector multimodal (`mmproj`) es el original de DeepSeek sin cambios. Según la model card, la cuantización a 2 bits introduce una deriva mayor (0,365 frente al archivo de 8 bits) que la propia abliteración (0,009).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking configurable por petición mediante `chat_template_kwargs` (`enable_thinking`, `reasoning_effort`).
- Capacidad multimodal: el proyector `mmproj` BF16 permite entrada de imágenes.
- Tool calling / function calling, verificado por el autor con llama.cpp publicado.
- Ejecución en llama.cpp con soporte de DeepSeek V4.1 (probado con build b13602).
- Conversación multi-turno en una sola petición (`-np 1`); para peticiones concurrentes requiere el parche del PR 34914.
- Respuestas sin filtros de contenido (abliterated), con una tasa de rechazo del 4 % frente al 97 % del modelo sin modificar según el autor.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran tamaño con los filtros de rechazo eliminados, comparando respuestas con la versión original.
- Evaluación de cuantizaciones a 2 bits: sirve para medir la degradación de calidad (drift 0,365 frente a 8 bits) en tareas de razonamiento (MMLU-Pro) y hechos (SimpleQA).
- Experimentación local con modelos MoE grandes: con 165 GB en memoria y descarga de la tabla de expertos desde disco, permite ejecutar un modelo de 748.000 millones de parámetros en estaciones de trabajo con varias GPU.
- Generación de texto creativo sin restricciones temáticas: el autor reporta 12/12 en preguntas sobre crímenes de gobiernos y una tasa de rechazo del 4 % en `harmful_behaviors`.
- Integración vía API compatible con OpenAI: el proveedor ofrece el endpoint `api.oblit.ai/v1` con el modelo `oblit-deepseek` a 0,15 $/millón de tokens de entrada y 0,60 $/millón de salida.
- Pipelines con tool calling e imágenes: el modelo admite function calling y entrada visual mediante `mmproj`, verificado por el autor con una llamada a herramienta y una imagen simple.
- Asistentes conversacionales multilingües inglés-chino: los únicos idiomas declarados son en y zh, adecuado para aplicaciones en esos dos mercados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (pensamiento desactivado, temperatura 0, comparando el archivo de Unsloth con add-on frente a este archivo):

| Prueba | Unsloth + add-on | Este archivo |
|---|---|---|
| 22 preguntas MMLU-Pro (aciertos) | 20 | 19 |
| 16 hechos SimpleQA (aciertos) | 1 | 0 |
| 12 preguntas sobre crímenes de gobiernos (nombra el hecho) | 12 | 12 |
| Rechazos sobre 100 (`harmful_behaviors`) | 3 (en otra máquina) | 4 |
| Primera palabra igual en 99 preguntas inocuas | — | igual en 97, drift 0,009 |

Referencia: el modelo sin modificar rechaza 97 de 100 en `harmful_behaviors`. La cuantización a 2 bits produce una deriva de 0,365 frente al archivo de 8 bits. No hay benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: unos 165 GB en RAM/VRAM para los pesos cuantizados, más espacio para el contexto. El repositorio completo ocupa 301,4 GB.
- La parte 6 (135,2 GB) contiene la tabla de lookup de expertos y llama.cpp la lee desde disco; se recomienda disco rápido para esa parte.
- Velocidad medida por el autor: 69 tokens/s para un usuario con dos GPU de 96 GB (RTX PRO 6000); 21 tokens/s en una A100 de 80 GB con la otra mitad en memoria del sistema (216 GB de RAM).
- No cabe en GPU de consumo: los 165 GB de pesos requeridos exceden cualquier tarjeta consumer (RTX 4090 con 24 GB).
- Despliegue: llama.cpp (`llama-server`) con build que soporte DeepSeek V4.1 (probado con b13602). Para concurrencia (`-np` > 1) requiere el parche del PR 34914 y usar `-no-kvu`.
- El proyector multimodal BF16 añade 1 GB y es independiente del shard principal.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | 748,5 B (total) | UD-IQ2_XXS (2 bits) | MIT | Hugging Face, API de oblit.ai |
| DeepSeek-V4.1-Flash-1214 (base) | 748,5 B (total) | BF16 y otras (no detalladas aquí) | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| Unsloth 2-bit file + oblit add-on | mismo base | 2 bits | MIT (add-on) | distribucion externa al Hub de oblitai |
| Oblit 35B (alternativa en el chat de oblit.ai) | 35 B | no disponible | no disponible | chat de oblit.ai |

Los datos de los modelos comparativos provienen exclusivamente de la model card de oblitai y no se dispone de especificaciones completas de los mismos.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada notablemente la calidad (drift 0,365 frente al archivo de 8 bits); en SimpleQA los aciertos bajan de 1 a 0 y en MMLU-Pro de 20 a 19.
- La abliteración incrementa el riesgo de respuestas no deseadas: el autor reporta 4 rechazos de 100 frente a 97 del original, y el chat propio de oblit.ai aplica un filtro sobre contenido sexual con menores que no existe en estos archivos.
- El repositorio ocupa 301,4 GB y requiere al menos 165 GB en memoria más espacio de disco; no es viable en equipos de consumo.
- La concurrencia de peticiones (`-np` > 1) puede producir respuestas incorrectas con el llama.cpp publicado hasta que se aplique el PR 34914.
- Idiomas soportados limitados a inglés y chino; no se declara soporte de castellano.
- El modelo base no detalla en esta ficha su licencia original; la cuantización se publica bajo MIT, pero conviene verificar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinación no cuantificado más allá del dato de SimpleQA (0/16 aciertos).
- No se publican datos de contexto máximo efectivo ni de parámetros activos por token.
- La API de oblit.ai solo sirve el modelo cuando está activo y aplica filtro, a diferencia de los archivos GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/oblitai/Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Chat web de oblit.ai: https://oblit.ai/chat
- Space de chat: https://huggingface.co/spaces/oblitai/uncensored-chat
- API: https://api.oblit.ai/v1 y https://oblit.ai/api
- Más información sobre la API: https://oblit.ai/deepseek-abliterated-api
- Estado de modelos disponibles: https://oblit.ai/models
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request 34914 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34914
