# onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Abliterated-GGUF es una reedición en formato GGUF del modelo MoE MiniCPM5-15B-A2.5B de openbmb, publicada por el usuario onemunanoyo bajo licencia Apache-2.0. Se trata de una variante "abliterated": el autor ha editado tensores concretos del modelo base para eliminar la dirección de rechazo aprendida, con el objetivo de reducir negativas automáticas ante peticiones legítimas. Es, por tanto, un modelo derivado y no oficial, pensado para investigación sobre alineación y para entornos donde se quiere un comportamiento menos restrictivo.

El modelo conserva la arquitectura MoE del original: 15.002.556.640 parámetros totales y aproximadamente 2,5 mil millones activos (según el propio nombre de la serie), lo que permite inferencia con coste computacional cercano al de un modelo de 2,5B pese al tamaño total. El repositorio ofrece cuatro variantes de cuantización listas para `llama.cpp` (BF16, Q8_0, Q6_K_XL y Q4_K_M), desde 30,03 GB hasta 9,12 GB, y se ha utilizado `llama-server` con la build BF16 para la evaluación del autor.

Su relevancia práctica radica en la combinación de tamaño manejable vía offload de expertos MoE, formato GGUF y una licencia permisiva; además, el autor documenta explícitamente qué capas y tensores han sido modificados, algo poco frecuente en las publicaciones "abliterated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); tensores editados: `attn_output` y `ffn_down_shexp` en capas `blk.12`–`27` |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2,5B (según la denominación A2.5B; el README no aporta el cifrado exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, Q6_K_XL, Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

Tamaños y checksums SHA-256 publicados por el autor:

| Variante | Tamaño | Notas |
|---|---|---|
| BF16 | 30,03 GB (27,97 GiB) | Referencia sin cuantizar |
| Q8_0 | 15,97 GB (14,87 GiB) | Cuantización uniforme de 8 bits |
| Q6_K_XL | 12,68 GB (11,81 GiB) | `Q8_0` en embeddings, salida, atención, FFN densa de `blk.0` y expertos compartidos; `Q6_K` en expertos MoE enrutados |
| Q4_K_M | 9,12 GB (8,49 GiB) | K-quant estándar de 4 bits |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con capas de atención estándar y bloques FFN compuestos por expertos compartidos (`ffn_down_shexp`) y expertos enrutados, propios de la familia MiniCPM5. Esta estructura permite activar solo una porción de los 15B parámetros por token, de ahí la etiqueta A2.5B. No se dispone de información sobre el número de capas completo, la configuración de atención, la longitud de contexto nativa ni el vocabulario en la documentación proporcionada.

En cuanto al entrenamiento, este modelo **no ha sido entrenado**: es el modelo base `openbmb/MiniCPM5-15B-A2.5B` interviniendo quirúrgicamente. El autor documenta que ha modificado los tensores `attn_output` y `ffn_down_shexp` en las capas `blk.12` a `blk.27` para realizar la "abliteración" (eliminación de la dirección de rechazo), usando los datasets `heretic-org/Semantic-Harmful` y `heretic-org/Semantic-Harmless` como base del procedimiento. Los detalles del proceso (qué pesos o magnitudes se aplicaron por capa) figuran como "Not recorded" en la model card, por lo que no es posible reproducir la intervención exactamente. También se desconoce si la cuantización se aplicó antes o después de la edición de tensores.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline `text-generation`, etiqueta `conversational`), con estructura de mensajes compatible con el modelo base.
- Inferencia compatible con `llama.cpp` (`llama-server`) y otros runtimes que lean GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Modo de razonamiento desactivable: el autor indica que su evaluación se hizo con `enable_thinking=false`, lo que implica que el modelo base incluye etiquetas think para razonamiento interno; esta revisión no documenta si tal modo funciona correctamente tras la edición.
- Ejecución mixta CPU/GPU en `llama.cpp` mediante `-ncmoe` para mantener capas MoE en CPU y descargar a GPU atención y expertos compartidos (evidencia concreta con `-ncmoe 24` en Q6_K_XL).
- Multilingüismo: no disponible (no se publica lista de idiomas).
- Soporte de tool calling o function calling, uso como agente, visión o audio: no disponible en la información del repo.
- Comportamiento esperado en el plano de seguridad: al haber sido "abliterated", se asume mayor tasa de respuestas sin rechazo que en el modelo base; no se aportan métricas comparativas.

## Casos de uso

- **Investigación en alineación y direcciones de rechazo**: el modelo sirve para estudiar cómo varían las tasas de negativa tras editar `attn_output` y `ffn_down_shexp` en capas 12-27. El autor publica el conjunto exacto de capas y tensores afectados, lo que facilita este uso experimental.
- **Asistentes locales en equipos con GPU modesta**: con Q4_K_M (9,12 GB) o Q6_K_XL (12,68 GB) y `-ncmoe` para offload de expertos, el modelo puede correr en GPUs de 8 GB de VRAM manteniendo los 15B parámetros en memoria, adecuado para prototipos de generación conversacional en portátiles.
- **Evaluación comparativa de cuantizaciones**: el repositorio incluye cuatro variantes (BF16, Q8_0, Q6_K_XL, Q4_K_M) con checksums verificables, útil para medir pérdida de calidad por cuantización sobre un mismo modelo de referencia.
- **Despliegues en `llama-server`** con la etiqueta `endpoints_compatible`: para servidores de endpoints de texto compatibles con los runtimes usuales, con MoE permitiendo throughput alto para su tamaño total.
- **Generación de textos creativos sin bloqueos frecuentes**: al reducir la tendencia al rechazo, el modelo puede encajar en pipelines de escritura creativa o generación de guiones donde se quiere menos autofiltrado, siempre con supervisión humana.
- **Discreción en entornos aislados**: al no requerir conexión ni servicios externos y ser Apache-2.0, encaja en instalaciones on-premise para listas de espera largas de experimentación con LLM sin servidores remotos.

## Benchmarks y rendimiento

El repo menciona la existencia de una página `EVALUATION.md` con tablas de evaluación realizadas con `llama.cpp`/`llama-server` sobre la build BF16 y `enable_thinking=false`, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante. Con Q4_K_M (9,12 GB) se necesita aproximadamente 9-10 GB de memoria total; con Q6_K_XL (12,68 GB), unos 12-13 GB; con Q8_0 (15,97 GB), unos 16-17 GB; con BF16 (30,03 GB), en torno a 30 GB. Estas cifras son orientativas para el fichero en memoria, no incluyen el KV-cache ni sobrecoste del runtime, y el autor recuerda explícitamente que los tamaños del repo no equivalen a requisitos de RAM/VRAM.
- GPU recomendadas: en BF16, GPU con 32 GB o más (A100 40/80 GB, H100, RTX 6000 Ada, etc.); en Q8_0, GPU de 24 GB como RTX 3090/4090 o A10G con margen; en Q6_K_XL y Q4_K_M, GPU de 12-16 GB como RTX 4070 Ti, RTX 4080 o L4.
- Cabe en GPU de consumo: sí. En GPUs de 24 GB cabe Q8_0 con margen razonable; Q4_K_M cabe en GPUs de 10-12 GB. Con 8 GB de VRAM el autor documenta el procedimiento `-ncmoe 24` (con Q6_K_XL) para delegar capas MoE a CPU y descargar atención y expertos compartidos a GPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`) es el único runtime verificado en la model card; en la práctica, cualquier runtime basado en GGUF (por ejemplo Ollama o llama-cpp-python) debería ser compatible, aunque no está documentado en el repo. vLLM/TGI no están mencionados y su soporte para este GGUF no puede confirmarse.
- Latencia y throughput estimados: no disponibles. Al activar ~2,5B parámetros por token, el coste por token es inferior al de un modelo denso de 15B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Abliterated-GGUF (este) | 15,0B | ~2,5B | No disponible | GGUF | Apache-2.0 | Hugging Face, 4 cuantizaciones |
| openbmb/MiniCPM5-15B-A2.5B (base oficial) | 15,0B | ~2,5B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Reediciones "abliterated" GGUF de otros modelos MoE (por ejemplo variantes community de Qwen3 MoE) | Varía | Varía | Varía | GGUF | Varía según autor | Hugging Face |

No hay datos de benchmarks ni de contexto publicados en la información disponible para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- **Modelo derivado no oficial**: no está publicado por openbmb; la calidad y el comportamiento pueden divergir del modelo base. En producción conviene comparar contra el original.
- **Edición de pesos no reproducible**: la model card indica "Not recorded" en los campos de peso/capas sin cambio numérico; solo se conoce el conjunto de tensores editados, no cómo, lo que impide auditar el impacto exacto.
- **Riesgo de alucinación**: no se publican evaluaciones de fidelidad; uno espera al menos el riesgo típico de un modelo de 15B con ~2,5B activos.
- **Riesgo asociado a "abliterated"**: la reducción de la dirección de rechazo se asocia habitualmente a un aumento de salidas inapropiadas o inseguras; se recomienda moderación adicional en generación no supervisada y no usarla como asistente orientada al público sin filtros.
- **Idiomas**: no disponibles. El modelo base no detalla idiomas en este repo; si se planifica uso en castellano, debe validarse empíricamente.
- **Contexto**: no disponible; no planifique escenarios de contexto largo sin verificar antes el límite y la degradación.
- **Licencia**: Apache-2.0 permite uso comercial, pero al ser una modificación del modelo base, conviene revisar la licencia del repositorio original por si impone términos adicionales sobre redistribución.
- **Dependencia de runtime**: la compatibilidad declarada se limita a `llama.cpp`/`llama-server`; otros runtimes no están garantizados.
- **Documentación incompleta**: no se aportan datos de números de capas, contexto, idiomas ni rendimiento en benchmarks; cualquier decisión debe hacerse con pruebas propias.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF
- Modelo base oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Fichero BF16: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/MiniCPM5-15B-A2.5B-Abliterated-BF16.gguf
- Fichero Q8_0: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/MiniCPM5-15B-A2.5B-Abliterated-Q8_0.gguf
- Fichero Q6_K_XL: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/MiniCPM5-15B-A2.5B-Abliterated-Q6_K_XL.gguf
- Fichero Q4_K_M: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/MiniCPM5-15B-A2.5B-Abliterated-Q4_K_M.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto del artefacto: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/MANIFEST.json
- Instrucciones de uso: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/USAGE.md
- Tablas de evaluación del autor: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF/blob/main/EVALUATION.md
- Dataset Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- Dataset Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
