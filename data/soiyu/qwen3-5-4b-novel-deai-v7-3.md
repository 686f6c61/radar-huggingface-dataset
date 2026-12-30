# soiyu/Qwen3.5-4B-Novel-DeAI-v7.3

## Resumen

Qwen3.5-4B-Novel-DeAI-v7.3 es un modelo derivado de Qwen/Qwen3.5-4B por el proyecto改笔 (Gaibi, usuario soiyu) orientado a una tarea muy concreta: reescribir texto narrativo en chino generado por IA para eliminar el llamado "sabor a IA" (套话, frases hechas, ritmo excesivamente pulido) y devolverle una voz más humana, manteniendo intactos los elementos factuales de la historia.

Se distribuye con licencia Apache-2.0, solo idioma chino, y tres formatos de pesos: BF16 completo (~9,32 GB), LoRA PEFT (247,76 MB) y un LoRA en GGUF F16 (129,9 MB) que se monta sobre un Qwen3.5-4B-Q4_K_M comunitario para correr en GPU de 6 GB de VRAM. La model card reporta 86,52 % de tasa de humanización por capítulo completo y 50/50 de retención de entidades en un conjunto propio de 10 capítulos de 2.128 a 3.815 caracteres.

Es relevante porque es una de las pocas alternativas abiertas, con licencia permisiva y despliegue local, al mercado de "humanizadores" cerrados: un modelo pequeño (4B) que puede integrarse en un pipeline de edición novelística en lugar de enviar manuscritos a una API de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de Qwen3.5 (bloques Attention, Gated DeltaNet y SwiGLU, según la model card); fine-tuning LoRA sobre todas las capas de proyección, r=32, alpha=64 |
| Parametros totales | No verificado (el identificador del modelo indica 4B; la model card no publica recuento exacto) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; los ejemplos de despliegue usan `--max-model-len 4096` |
| Tipos de cuantizacion | No se publican cuantizaciones propias; se distribuye BF16 y LoRA PEFT F16, y se recomienda convertir a Q4_K_M / Q8_0 GGUF o montar el LoRA FF16 sobre Qwen3.5-4B-Q4_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 completo y LoRA PEFT) y GGUF (LoRA F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un backbone híbrido que combina capas de atención con Gated DeltaNet y bloques SwiGLU. El autor aplica LoRA (r=32, alpha=64) sobre las 12 clases de módulos de proyección, incluyendo los correspondientes a Attention, Gated DeltaNet y SwiGLU, y después fusiona los pesos en Float32 antes de exportar el checkpoint final en BF16.

El entrenamiento sigue tres fases: un SFT de "alta recristalización" (高重铸 SFT) para reescribir la estructura del texto, un primer ORPO anti-paráfrasis (反照抄 ORPO) para penalizar la copia literal de frases del prompt, y un segundo ORPO de fidelidad y destilación on-policy que corresponde a la versión v7.3. La model card no indica el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales. Como innovación de proceso destaca la pipelines de fragmentación Clean-Chunk (`clean_chunk.py`, `deai_novel.py`) en el repositorio de GitHub, que corta capítulos largos en bloques de 280-350 caracteres para evitar que un modelo de 4B "se canse" y copie la segunda mitad del texto.

## Capacidades

- Reescritura estilística de narrativa en chino: sustituye fórmulas típicas de modelo (construcciones "no A, sino B", "como si...", cierres aforísticos de párrafo, adverbios de estado interno) por acción, gesto y voz de personaje.
- Conservación de entidades: nombres, lugares, cifras, habilidades y elementos de trama, con una tasa declarada de 50/50 en el benchmark del autor.
- Reescritura a nivel de diálogo: reconstruye el carácter de cada personaje (muletillas, pausas, interrupciones) en vez de hacer parafraseo por sinónimos.
- Soporte de la plantilla conversacional de Qwen3.5 vía `apply_chat_template`, con `enable_thinking=False` obligatorio.
- Compatible con los ecosistemas transformers, vLLM y llama.cpp (incluyendo SGLang según la model card).
- No se documentan capacidades de visión, audio, tool calling ni uso como agente; aunque la etiqueta de pipeline del repositorio sea `image-text-to-text`, la model card y el propio modelo se presentan exclusivamente como text-generation.
- No está entrenado para razonamiento explícito: la model card indica que el entrenamiento se hizo sin modo thinking y que activar la cadena de pensamiento degrada el resultado.

## Casos de uso

- Edición de novelas web generadas con IA: alimentar párrafos de 280-350 caracteres con el system prompt del autor y obtener versiones reescritas manteniendo personajes y arcos de trama, útil en plataformas de webnovel donde la "IA-detectabilidad" es un problema de producto.
- Reescritura de diálogos de guion corto: al rehacer el turno de habla de cada personaje se puede aplicar a guiones de短剧 (short drama) producidos con IA para darles registros diferenciados sin alterar la línea argumental.
- Puesta a punto de textos de ficción en pipeline offline: al ser Apache-2.0 y ejecutable en 6 GB de VRAM, encaja en un flujo de publicación propio sin enviar los manuscritos a APIs comerciales.
- Detección previa y reescritura conjunta: combinado con el "4B-JEV Checker" del autor para puntuar el "sabor a IA" de un capítulo y volver a pasar por el reescribidor los fragmentos penalizados.
- Pase editorial a coste marginal bajo: al necesitar solo un LoRA de 129,9 MB sobre un GGUF Q4_K_M, un ordenador con RTX 2060 puede procesar capítulos completos a 43-50 tok/s sin comprar la GPU dedicada.
- Filtrado de calidad en datasets de entrenamiento: reescribir textos sintéticos antes de mezclarlos con datos humanos reduce la contaminación de estilo en corpus de fine-tuning posteriores.
- Esta orientado a un caso editorial en chino; no se recomienda para generación de contenido nuevo ni para traducción.

## Benchmarks y rendimiento

| Metrica | Resultado | Metodologia (según el autor) |
|---|---|---|
| Tasa de humanización por capítulo completo | 86,52 % | 10 capítulos completos de 2.128 a 3.815 caracteres en 10 géneros (policíaco, xianxia, contemporáneo, intriga, ciencia ficción, renacimiento, fantasía, histórico, sobrenatural, postapocalíptico), medido con la API de Tencent Zhuque (腾讯朱雀) |
| Retención de entidades clave | 50/50 (100 %) | Mismo conjunto de 10 capítulos, con recuento manual de entidades |
| Throughput local | 43-50 tok/s | llama.cpp con LoRA GGUF F16 sobre Qwen3.5-4B-Q4_K_M, RTX 2060 (6 GB VRAM) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores son todas auto-declaradas por el autor del modelo.

## Requisitos de hardware

- VRAM para inferencia: el autor indica que la combinación GGUF Q4_K_M + LoRA F16 cabe en 6 GB de VRAM; el checkpoint BF16 completo (~9,32 GB) requiere más memoria y no encaja en GPUs consumer de menos de 12 GB.
- GPU recomendadas: RTX 2060 (6 GB) es el mínimo confirmado por el autor; para el BF16 completo son necesarias GPUs de centro de datos como A100 o H100, o GPUs consumer de 24 GB o más.
- Existen opciones de despliegue documentadas con transformers, vLLM (con `--max-model-len 4096`, dtype bfloat16) y llama.cpp (con `llama-server` y `--reasoning off --reasoning-budget 0`). El autor menciona también SGLang sin aportar comandos.
- Latencia y throughput: solo se conoce el dato de 43-50 tok/s en RTX 2060 con llama.cpp y Q4_K_M + LoRA F16.
- No se proporcionan requisitos de disco, aunque el repo ocupa 9,7 GB (predominantemente los pesos BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Novel-DeAI-v7.3 | ~4B (no verificado) | no disponible (ejemplos con 4096) | Apache-2.0 | Humanización de narrativa en chino vía LoRA | HF (adaptador + LoRA GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache-2.0 (base) | Modelo generalista de texto y visión, sin especialización en reescritura humana | HF |
| Humanizadores cerrados tipo "AI humanizer" comerciales | No disponible | No disponible | Propietaria | Reescritura de texto para reducir detección de IA | API/SaaS |
| Modelos de redacción china abiertos (por ejemplo, Qwen2.5/Qwen3 con fine-tunes comunitarios de escritura) | 7B-14B | Variable | Mixta (Apache-2.0 en la mayoría) | Estilo literario general, no específicamente anti-IA | HF |

Los humanizadores cerrados y los fine-tunes chinos de escritura comparables no ofrecen fichas públicas con cifras verificables; la comparación cuantitativa no está disponible y las cifras del propio modelo son auto-declaradas.

## Limitaciones y advertencias

- Solo chino: no está entrenado ni evaluado para otros idiomas, ni para tareas de generación desde cero, traducción, código o matemáticas.
- El modo thinking debe permanecer desactivado; activarlo degrada la salida, según el autor.
- Con entradas muy largas (por ejemplo 3.000 caracteres de una vez) el autor advierte de "pereza" del modelo: reutiliza el texto original en la segunda mitad. La práctica recomendada es trocear en bloques de 280-350 caracteres con la pipeline Clean-Chunk.
- La "tasa de humanización" del 86,52 % procede de un detector comercial (Tencent Zhuque) y de un conjunto propio de 10 capítulos; no es una métrica objetiva ni replicada de forma independiente.
- Sesgos y riesgos de alucinación: el propio system prompt exige no inventar contenido nuevo ni personajes; sin ese prompt, un modelo de 4B sin modo thinking puede deformar detalles de la trama en reescrituras largas.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el autor recomienda la versión online 27B de su "Gaibi Studio" para textos con Markdown, encabezados, negritas o emoji; la versión 4B no tiene esa preservación de formato documentada.
- Requiere `trust_remote_code=True` en transformers; no se ha auditado el código remoto.
- No se publican datos de composición del dataset de entrenamiento, lo que impide evaluar sesgos de género, violencia o temática heredados del backbone.
- Los requisitos de hardware solo están verificados por el autor en RTX 2060; el rendimiento en otras GPUs no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soiyu/Qwen3.5-4B-Novel-DeAI-v7.3
- Repositorio de herramientas Clean-Chunk: https://github.com/soiyu/Qwen3.5-Novel-DeAI
- Editor online 27B del autor (Gaibi Studio): https://no.aishownow.cn/
- Detector gratuito de "sabor a IA" en chino: https://no.aishownow.cn/checker.html
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
