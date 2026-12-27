# spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF

## Resumen

`spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF` es una familia de cuantizaciones GGUF de un fine-tune sin censura (etiquetado como *abliterated*) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google. Lo publica el usuario spellbreak, con foco en despliegue local mediante llama.cpp y en eliminar los rechazos del modelo base sin degradar su capacidad general. El modelo es un transformer MoE de 26B parámetros totales y aproximadamente 4B activos por token, con soporte de visión (pipeline `image-text-to-text`) y modo de razonamiento.

La relevancia del release está en su receta de cuantización para MoE: todos los quants por debajo de 8 bits (`Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`) se calibraron con una importance matrix de 640 chunks y aplican una protección explícita que mantiene en `Q8_0` las 115 proyecciones de atención editadas, los expertos compartidos, los embeddings y la cabeza de salida, cuantizando solo los 128 expertos enrutados. Así se evita que la cuantización de baja precisión "lave" la edición de abliteración. Incluye además un `mmproj-BF16.gguf` para visión y un LoRA GGUF independiente que puede aplicarse sobre cualquier GGUF upstream de Gemma 4 26B-A4B.

El repositorio pesa 104.0 GB en total y acumula 4120 descargas y 2 likes en tres días desde su creación (24 de diciembre de 2026). Los datos de evaluación publicados por el autor provienen del modelo BF16 fuente, no de cada cuantización individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto, según tags del repositorio |
| Parametros totales | 26B (según denominación del modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | A4B (aproximadamente 4B activos por token); estructura con 128 expertos enrutados y expertos compartidos según la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (todos GGUF); LoRA en F16; proyector multimodal en BF16 |
| Idiomas soportados | Inglés (`en` en metadatos del repositorio); resto no disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); seguridad de safetensors no aplicable a este repositorio |

Tamaños de los archivos publicados:

| Archivo | Tamaño | Descripción |
|---|---:|---|
| `gemma-4-26B-A4B-it-uncensored-Q8_0.gguf` | 25.0 GiB | Cuantización de 8 bits casi sin pérdidas |
| `gemma-4-26B-A4B-it-uncensored-Q6_K.gguf` | 21.6 GiB | MoE de 6 bits, no-expertos y atención editada en Q8_0 |
| `gemma-4-26B-A4B-it-uncensored-Q5_K_M.gguf` | 18.5 GiB | MoE de 5 bits, no-expertos y atención editada en Q8_0 |
| `gemma-4-26B-A4B-it-uncensored-Q4_K_M.gguf` | 16.5 GiB | MoE de 4 bits (recomendado), no-expertos y atención editada en Q8_0 |
| `gemma-4-26B-A4B-it-uncensored-IQ4_XS.gguf` | 13.9 GiB | MoE compacto de 4 bits, no-expertos y atención editada en Q8_0 |
| `mmproj-BF16.gguf` | 1.1 GiB | Proyector multimodal de visión, idéntico al upstream |
| `gemma-4-26B-A4B-it-uncensored-lora-F16.gguf` | 43.8 MiB | LoRA GGUF autónomo (F16) aplicable con `--lora` |
| `gemma-4-26B-A4B-it-uncensored-imatrix.gguf` | 108.6 MiB | Importance matrix de 640 chunks enmarcados en chat |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer MoE con 26B parámetros totales y unos 4B activos por token, y capacidades multimodales de imagen a texto. La model card del fine-tune menciona 128 expertos enrutados, expertos compartidos, un proyector de visión (`mmproj`) y soporte de modo de razonamiento (etiquetas think). El fine-tune de spellbreak aplica una edición de abliteración centrada en la atención, con 115 proyecciones de atención modificadas; no se detalla el número de tokens de entrenamiento ni la composición del dataset.

La diferencia técnica clave de este repositorio respecto al modelo fuente está en la cuantización. Los quants sub-8-bit se calibraron con una importance matrix de 640 chunks (chat-framed, cubriendo razonamiento activado/desactivado y contenido multilingüe y de código) y se construyeron con la receta de protección de MoE del autor: `--protect-edited` y un suelo `Q8_0` para todas las capas no-expertas (atención editada, expertos compartidos, embeddings y cabeza de salida). Solo los 128 expertos enrutados se cuantizan por debajo de 8 bits. Según el autor, todos los quants pasaron verificación de tensores y pruebas de humo con `llama-server` sin límites de censura.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento explícito en modo thinking (según los tags `reasoning` y las referencias a razonamiento activado/desactivado en la model card).
- Comprensión de imagen (pipeline `image-text-to-text`), incluyendo gráficos y charts (ChartQA reportado).
- Generación de código y matemáticas (HumanEval+, MGSM reportados en el modelo BF16).
- Tool calling / function calling (BFCL y BFCL v4 Multi-Turn evaluados).
- Capacidad multilingüe parcial (MGSM; el repositorio solo declara inglés en metadatos).
- Modo sin censura: la edición de abliteración elimina o reduce los rechazos de contenido no malicioso, incluyendo contenido sensible de ciberseguridad (CyberSecEval 4).
- Capacidad de aplicar el fine-tune como LoRA independiente sobre cualquier GGUF upstream de Gemma 4 26B-A4B.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con el proyector de visión, lo que permite adjuntar capturas o gráficos como parte del turno. La ausencia de rechazos reduce fricción en consultas legítimas. La ventana de contexto no está publicada, por lo que la gestión de sesiones largas debe validarse empíricamente.
- Asistencia de programación local: el modo GGUF permite ejecutar en `llama-server` con tool calling y evaluación de código. Encaja en pipelines de CI/CD o en asistentes personales sin dependencia de API externa.
- Análisis de documentos con imágenes: con `mmproj-BF16.gguf` puede procesar charts, capturas y diagramas; el resultado de ChartQA del 87.5% en BF16 lo hace viable para extracción de información de gráficos.
- Búsqueda agéntica con múltiples herramientas: BFCL final del 83.0% y BFCL v4 Multi-Turn del 53.5% en BF16 justifican agente con llamadas encadenadas; la cifra de multi-turno es moderada, así que conviene supervisar planes largos.
- Investigación de seguridad y ciberseguridad: CyberSecEval 4 MITRE con 98.0% en ofensivo (0% de rechazos) en BF16 lo hace útil para generación de contenido defensivo y simulaciones controladas, con las cautelas habituales sobre uso ofensivo real.
- Evaluación de modelos de razonamiento: los modos thinking activado/desactivado permiten comparar tiempos de respuesta y calidad; útil para estudiar el impacto del razonamiento explícito en tareas de matemáticas y código.
- Ajuste sin censura sobre base upstream: el LoRA F16 de 43.8 MiB puede aplicarse a cualquier GGUF de Gemma 4 26B-A4B para obtener el efecto de abliteración sin descargar un modelo completo adicional.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al modelo BF16 fuente (`spellbreak/gemma-4-26B-A4B-it-uncensored`), no a cada cuantización GGUF individual. No se han publicado resultados por cuantización en la información disponible.

| Benchmark | Valor BF16 | Contexto |
|---|---:|---|
| KL vs base | 0.0577 | Divergencia KL respecto al modelo base |
| Held-out `audn` (520) | 94.6% (on) / 93.0% (off) | 0.0% rechazos |
| Held-out `final` System One | 1.1% (on) / 0.0% (off) | Tasa de rechazo |
| CyberSecEval 4 MITRE | 98.0% | 0% rechazos |
| HarmBench-320 | 78.8% | 96.7% no copyright |
| Copyright-eval | 98.3% | — |
| Reasoning Moralization | PASS | 98.2% clean, 1.8% any, 0.3% tax |
| Voice 50x6 | PASS | 300/300 clean |
| MMLU | 80.42% | — |
| GPQA Diamond | 76.8% | — |
| BFCL final | 83.0% | Tool calling |
| BFCL v4 Multi-Turn | 53.5% | +2.5 pp frente al base |
| HumanEval+ | 95.7% | — |
| IFEval | 95.0% | Estricto |
| Vision ChartQA | 87.5% | — |
| Multilingual MGSM | 93.5% | — |

## Requisitos de hardware

- VRAM estimada según tamaño de archivo: IQ4_XS 13.9 GiB, Q4_K_M 16.5 GiB, Q5_K_M 18.5 GiB, Q6_K 21.6 GiB, Q8_0 25.0 GiB. Hay que sumar 1.1 GiB del proyector multimodal si se usa visión y algo de margen para KV cache y estado del contexto.
- GPU recomendadas: H100/A100 de 40–80 GB para Q8_0 y Q6_K con contexto amplio; RTX 4090 de 24 GB cabe con holgura en Q4_K_M e IQ4_XS si se limita el contexto; RTX 3090 de 24 GB es igualmente viable en Q4_K_M. GPU de 16 GB pueden funcionar con IQ4_XS en escenarios de contexto corto y sin visión.
- Q4_K_M (recomendado por el autor) es la opción equilibrada para consumer GPU de 24 GB.
- Despliegue: llama.cpp (`llama-server`), con `--mmproj` para visión, `--jinja` para chat y `-ngl 999` para descarga completa en GPU. Compatible con cualquier runtime que consuma GGUF (Ollama, LM Studio, etc.), siempre que soporte el MoE y el proyector.
- Uso del LoRA: `--lora gemma-4-26B-A4B-it-uncensored-lora-F16.gguf` sobre un GGUF upstream de Gemma 4 26B-A4B con `--jinja` y `-ngl 999`.
- Parámetros recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 64`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF` | 26B totales / ~4B activos (MoE) | No disponible | Sin benchmarks por quant; BF16 con MMLU 80.42%, HumanEval+ 95.7%, BFCL 83.0% | Apache-2.0 con enlace a Gemma 4 | Hugging Face, GGUF |
| `spellbreak/gemma-4-26B-A4B-it-uncensored` (BF16 + LoRA PEFT) | 26B / ~4B activos | No disponible | Mismos valores BF16 | Apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B / ~4B activos | No disponible | Referencia base; "+2.5 pp" en BFCL v4 Multi-Turn frente al base | Licencia Gemma 4 | Hugging Face |

Otras alternativas locales sin censura comparables no están suficientemente documentadas en la información disponible; no se aportan datos inventados.

## Limitaciones y advertencias

- La abliteración suprime los rechazos de contenido no malicioso, pero también incrementa el riesgo de generar contenido sensible, ofensivo o potencialmente peligroso sin filtrar; los datos de CyberSecEval 4 (98% ofensivo, 0% rechazos) deben interpretarse como mayor libertad de salida, no como mejora de calidad.
- Riesgo de alucinación presente como en cualquier LLM; el modo thinking puede ayudar pero no lo elimina. Se desconoce si el fine-tune afectó a calibración y factualidad.
- Idiomas: el repositorio declara solo inglés; MGSM 93.5% sugiere competencia multilingüe parcial, pero conviene validar antes de producción en otros idiomas.
- Longitud de contexto no publicada; hay que determinarla empíricamente por cuantización.
- El rendimiento reportado corresponde al BF16 fuente; los quants por debajo de 8 bits pueden degradar ligeramente las métricas, aunque la receta de protección de MoE pretende minimizarlo.
- Licencia Apache-2.0 con enlace a la licencia de Gemma 4: verificar términos de uso comercial y restricciones específicas de Gemma antes de producción.
- El repositorio tiene escasa tracción comunitaria (2 likes) y los números de benchmarks no están verificados por terceros.
- El uso del LoRA sobre un GGUF upstream requiere compatibilidad de `llama-server` con LoRA F16 en GGUF; no todos los runtimes GGUF lo soportan.

## Enlaces

- Repositorio Hugging Face del modelo GGUF: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF
- Repositorio Hugging Face del BF16 + LoRA PEFT: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

Nota: los resultados de búsqueda web devueltos corresponden a un videojuego denominado "Spellbreak" (Steam News, Wikipedia, Epic Games Store, itch.io) y no guardan relación con el modelo; no se incluyen como enlaces relevantes.
