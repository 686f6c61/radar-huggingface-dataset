# Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.3-BCQ-M es una cuantización en formato propietario BCQ-M (tier medio) del fine-tune sin censura nokeepai/Qwen4-35B-A3B-Unbound v1.3, publicada por el usuario Trecto. El modelo subyacente es un MoE de Qwen4-35B-A3B (35B de parámetros nominales, 3B activos según la nomenclatura A3B), del que el repo del cuantizado suministra 20.480.458.752 parámetros en pesos (metadatos del Hub). El autor del cuantizado no es el autor del modelo: todos los créditos son de nokeep labs.

La particularidad principal es el formato BCQ-M: no es GGUF ni safetensors estándar, sino un formato nativo para la GPU AMD BC-250 que solo funciona en el runtime PreonStar (p36), con un consumo residente declarado de 12,43 GiB de VRAM y decodificación de 99–100 tokens/s (hasta ~140 tokens/s con decodificación especulativa MTP) en ese hardware. Incorpora además una cabeza de salida segmentada (bucketed head), expertos por capa en safetensors con códigos XCOAL y una tabla PLE opcional en Q8_0.

Es relevante porque demuestra una vía alternativa de despliegue de un MoE de 35B en GPUs de gama baja con 16 GB (BC-250), sirve como caso de estudio de cuantización calibrada contra el maestro BF16 y documenta métricas de degradación (KL y top-1) por dominio. Su uso en producción queda condicionado a la licencia Apache 2.0 y a la ausencia total de capa de seguridad del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con componentes attention / GDN / hyper-connection, router, tabla PLE y cabeza MTP para especulación; multimodal (image-text-to-text) mediante mmproj opcional |
| Parametros totales | 35B nominales según nombre (A3B); 20.480.458.752 en los pesos del repo del cuantizado |
| Parametros activos | 3B (según nomenclatura A3B del modelo; no detallado en la información) |
| Longitud de contexto | ~131K con KV Q4/Q4 (MTP off); ~160K con SealKV K4V2; ~214K con K2V2, en una BC-250 de 16 GB |
| Tipos de cuantizacion | Formato nativo BCQ-M (trunk q8r/q6r, expertos en códigos XCOAL con escalas por grupo u8 y super-escalas f16, cabeza 72.700 filas q8r + 175.620 filas nf4b); PLE opcional en Q4 binaria o Q8_0 GGUF; visión mmproj q6r (338 MiB) o q8r (444 MiB) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 (con las condiciones de atribución de la NOTICE de nokeep) |
| Formato de pesos | BCQ-M nativo con safetensors por componente (trunk, head, mtp, experts_00..39) + manifest bcq.json; no compatible con llama.cpp ni GGUF estándar; mmproj de visión en safetensors (GGUF mmproj también aceptado) |

## Arquitectura y entrenamiento

El modelo base es un MoE denso-en-rutas con 40 capas de expertos enrutados (el repo contiene `experts_00..39.safetensors`), tronco con atención, bloques GDN, hyper-connections y router, más una tabla PLE (probablemente embedding de posiciones/lookup per-layer) almacenada aparte y mapeada desde host. La cabeza `lm_head` es propia de Unbound —un arreglo multilingüe de nokeep— y no se reutiliza la de Qwen4 base; se segmenta en 72.700 filas calientes (q8r) y 175.620 frías (nf4b). Se incluye `mtp.safetensors` con los 31 tensores MTP idénticos a los de Qwen publicados el 7 de diciembre de 2026, que habilitan decodificación especulativa con `--mtp-draft 5 --mtp-margin 1.0`.

El entrenamiento del modelo subyacente no se describe en la información disponible (no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO). La cuantización sí está documentada con calibración: evaluación sobre 47.398 tokens de asistente en cuatro dominios (tools, agentic_code, math, chat) contra el maestro BF16 de Unbound v1.3, con resultados de KL de 0,0419 global y top-1 del 94,41 % (frente a 0,1167 de KLD y 89,3 % de top-1 con GPTQ). La cabeza usa los mismos 72.700 IDs calientes que la versión base Qwen4 del cuantizado, seleccionados con el 99,5 % de la masa de eval6 y el 99,5 % de la masa de Wikipedia en 20 idiomas; la verificación multilingüe de la cabeza no se ejecutó en esta compilación.

## Capacidades

- Generación de texto y conversación multiturno en 8 idiomas declarados más multilingüe.
- Razonamiento y matemáticas (dominio evaluado con PPL 1,792 y KL 0,0394 frente al maestro BF16).
- Código y agentic coding: dominio agentic_code con top-1 del 94,00 % y top-5 del 99,75 % frente al maestro.
- Uso de herramientas (tool calling): dominio tools con top-1 del 97,49 % y KL 0,0159, el mejor de los cuatro dominios evaluados.
- Entrada de imágenes (pipeline image-text-to-text) mediante mmproj BCQ q6r/q8r opcional o GGUF estándar.
- Decodificación especulativa mediante MTP (5 borradores, margen 1,0), que eleva la tasa de ~100 a ~140 tokens/s en BC-250.
- Funcionamiento con contexto largo (131K–214K según el esquema de KV y la memoria).
- Comportamiento "uncensored": sigue instrucciones que el Qwen4 stock rechaza, sin capa de seguridad añadida. La model card original no menciona etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Asistentes de código en pipelines CI/CD: con top-1 del 94 % en agentic_code respecto al maestro BF16, puede ejecutar tareas de edición y llamadas a herramientas en bucles multi-paso sobre un contexto de hasta ~131K tokens, suficiente para árboles de repositorios y trazas de compilación.
- Orquestación de agentes con tool calling: el dominio tools es el de menor degradación (KL 0,0159), por lo que es la carga más fiable para flujos que encadenan funciones y APIs estructuradas.
- Inferencia local en AMD BC-250: único caso de uso donde el formato BCQ-M es directamente ejecutable, con 12,43 GiB residentes y 99–140 tokens/s; encaja en entornos de laboratorio o domésticos con GPU de 16 GB.
- Asistencia técnica de conversación larga: la ventana ampliada con SealKV K4V2 (~160K) o K2V2 (~214K) permite atender hilos de soporte con histórico extenso sin recortar el contexto.
- Procesamiento de documentos con imagen: al soportar image-text-to-text, puede extraer información de capturas, diagramas o PDF rasterizado usando el mmproj q8r (444 MiB) en lugar de un OCR separado.
- Evaluación y auditoría de cuantizaciones: el repo documenta KL y top-1 por dominio contra el maestro BF16, lo que lo convierte en referencia para medir el coste real de cuantizar un MoE a q4/q8 con estructura segmentada.
- Aplicaciones multilingües internas (en, zh, pt, es, ja, ko, ru, ar) donde se necesite un único modelo para todas las lenguas, con la advertencia de que la verificación multilingüe de la cabeza no se ha ejecutado en esta compilación.

## Benchmarks y rendimiento

Evaluación sobre 47.398 tokens de asistente, comparando BCQ-M frente al maestro BF16 de Unbound v1.3 (evaluador `bcq_eval6.py`, sin cuantización de KV):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 | BCQ-S KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Referencia adicional: cuantización GPTQ con KLD 0,1167 y top-1 del 89,3 %. La evaluación eval6 sobre el runtime p36 no se ejecutó en esta compilación (en el modelo base dio 0,0539 frente a 0,0531 en torch).

Rendimiento de decodificación en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 17-12-2026):

| Modo de decodificación | Tokens/s |
|---|---:|
| MTP desactivado | 99,2–100,4 |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9–141,2 |

La comparativa con BCQ-S (146,5–148,4 tokens/s con MTP, 2 reps) proviene de una compilación anterior de PreonStar (`2dd0e50`) y no es directamente comparable.

## Requisitos de hardware

- VRAM residente: 12,43 GiB en BC-250 con BCQ-M.
- Memoria de host adicional: la tabla PLE en Q8_0 ocupa 20,27 GiB mapeados desde host; la alternativa Q4 evita ese consumo, a costa de precisión.
- GPU objetivo: AMD BC-250 (16 GB) mediante Vulkan; es el único hardware probado en la información disponible.
- En consumer GPU NVIDIA: no hay datos de compatibilidad, ya que el formato BCQ-M solo lo ejecuta PreonStar; no se han publicado resultados en RTX 4090 ni similares.
- Comunicación de ruta: PreonStar commit `4882b3d` o superior para la cabeza segmentada; `9c7d94e` o superior para PLE Q8_0; el soporte de visión BCQ requiere una compilación con esa capacidad (el mmproj GGUF sigue funcionando).
- Opciones de despliegue: binario `p36-server` con `--vulkan`; vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato BCQ-M.
- Visión: banco de visión compartido entre repos BCQ/BCQ-M de Qwen4; descargar una sola vez (`mmproj-...-q6r.safetensors` o `q8r.safetensors`) y reutilizar con `P36_VISION_KEEP_CACHE=1`.
- Contexto máximo practico: ~214K con K2V2, ~160K con K4V2, ~131K con Q4/Q4 y MTP desactivado, siempre sobre BC-250 de 16 GB.
- Tamaño del repo: 48,1 GiB; descarga recomendada con `--revision v1.0` y excluyendo `vision/*` o `ple/*` según se necesite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M | 35B nominales / 3B activos; 20,48B en pesos | ~131K–214K según KV en BC-250 16 GB | KL 0,0419, top-1 94,41 %, 99–141 t/s en BC-250 | Apache 2.0 | Hugging Face, ejecutable solo en PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-M | 35B nominales (base Qwen4) | no disponible en la información | Comparte cabeza con 72.700 IDs calientes; sin métricas propias detalladas | Apache 2.0 | Hugging Face |
| BCQ-S v3.0 (mencionado como referencia; 58.969 filas calientes) | no disponible | no disponible | KL por dominio superiores a BCQ-M (0,0513 global); 146,5–148,4 t/s con MTP en compilación anterior | no disponible | no disponible |
| nokeepai/Qwen4-35B-A3B-Unbound (maestro BF16) | 35B nominales / 3B activos | no disponible | PPL 2,278 global en eval6 | Apache 2.0 (según el cuantizado) | Hugging Face |

No se dispone de comparación con modelos de terceros (por ejemplo, reuniones de 30B–40B MoE convencionales en GGUF) porque el cuantizado no se ejecuta en runtimes estándar.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente a un modelo de lenguaje; la PPL de chat del maestro es 3,157, la más alta de los cuatro dominios evaluados, y su KL es también el mayor (0,0566).
- Licencia Apache 2.0 con condiciones de atribución de la NOTICE de nokeep que deben respetarse; conviene revisar el texto completo antes de un uso comercial.
- Compatibilidad muy restringida: el formato BCQ-M no es ni GGUF ni safetensors estándar; solo PreonStar lo ejecuta, y con versiones mínimas (`4882b3d`, `9c7d94e` según función).
- La verificación multilingüe de la cabeza segmentada no se ha ejecutado en esta compilación.
- eval6 no se midió sobre el runtime p36 en esta build; las métricas de calidad son de torch.
- La comparación de velocidad con BCQ-S v3.0 no es directa por cambios de compilación de PreonStar.
- El PLE en Q8_0 exige 20,27 GiB de memoria de host mapeada, lo que puede no caber en máquinas modestas; la vía Q4 reduce esa exigencia cuantizando un componente adicional.
- La tabla PLE en Q8_0 requiere sustituir `bcq.json` por `bcq.q8_0.json`; hacerlo mal invalida la carga del modelo.
- Los archivos `ple/*` son idénticos entre releases: se pueden enlazar duro, pero descargarlos para cada versión desperdicia unos 20 GiB.
- No hay datos de funcionamiento en GPU NVIDIA u otras marcas; no se presupone compatibilidad.
- Sin historial de uso (0 likes, 365 descargas en la fecha de consulta), la fiabilidad en entornos reales distintos de la BC-250 no está validada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizado de referencia con la misma cabeza: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Sitio del autor del modelo: https://nokeep.ai
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Archivo de visión compartido: `vision/mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) y `vision/mmproj-Qwen4-35B-A3B-q8r.safetensors` (444 MiB) en el repositorio del cuantizado.
