# pvxdev/Qwen4-35B-A3B-Qwark4-GGUF

## Resumen

Qwark 4 (`Qwark4-35B-A3B`) es una cuantización GGUF de precisión mixta en 4 bits, con post-entrenamiento orientado a razonamiento, construida por el equipo Qwark (pvxdev) sobre el modelo base `Qwen/Qwen4-35B-A3B`. El modelo original, en BF16 de 16 bits, ocupa aproximadamente 114 GB (35B de MoE más 20B de Per-Layer Engram) y exige servidores multi-GPU; esta versión lo comprime hasta 35,78 GiB (un factor de 3,2×), manteniendo 3B de parámetros activos por token.

La propuesta central es revertir el compromiso habitual de la cuantización a 4 bits: según la model card, el modelo cuantizado supera al BF16 original en 4 de 5 benchmarks externos y también a la versión Q4_K_M de Qwen4 en HMMT Feb 2025 y RuMMLU. Incluye además un proyector de visión `mmproj-BF16.gguf` para entrada imagen-texto, control nativo de `reasoning_effort` y soporte de conversación en inglés y ruso.

Es relevante ahora porque demuestra que un modelo MoE de razonamiento de ~35B totales puede ejecutarse en una sola GPU de 48 GB (o en GPUs de consumo de 24-32 GB con descarga parcial a RAM del Engram) con rendimiento superior al original sin comprimir, lo que reduce de forma drástica el coste de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Per-Layer Engram; transformer multimodal (image-text-to-text) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); la model card describe 35B MoE + 20B Per-Layer Engram |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible de forma explícita; los benchmarks se evalúan con ventanas de 16K, 64K y 96K |
| Tipos de cuantizacion | GGUF Q4_K_M de precisión mixta (35,78 GiB); proyector de visión `mmproj-BF16.gguf` en BF16 |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`), más `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 3B de parámetros activos por token y una tabla adicional de Per-Layer Engram de 20B, lo que eleva el total a unos 55,5B según los metadatos del Hub (la model card lo denomina "35B MoE + 20B Per-Layer Engram"). La variante Qwark 4 añade un post-entrenamiento específico orientado a razonamiento sobre el modelo base `Qwen/Qwen4-35B-A3B`, junto con una cuantización GGUF de precisión mixta en 4 bits que asigna distinto número de bits a distintas capas y tensores.

La model card menciona el uso de `imatrix` (matriz de importancia) para guiar la cuantización, lo que permite preservar con más fidelidad las capas más sensibles al razonamiento y al código. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el post-entrenamiento; esos datos no están disponibles en la información proporcionada. Tampoco se especifica el mecanismo de atención ni si la arquitectura incorpora decodificación especulativa u optimizaciones de atención lineal.

## Capacidades

- Generación de texto y razonamiento matemático de alto nivel (AIME, HMMT), con modo de pensamiento activable y control de esfuerzo mediante `reasoning_effort` (`low`, `high`, `xhigh`) y modo sin razonamiento instantáneo.
- Generación de código y resolución de problemas de programación (HumanEval+).
- Conocimiento general y profesional (MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de visión: entrada imagen-texto mediante el proyector `mmproj-BF16.gguf` incluido.
- Conversación multi-turno en inglés y ruso, con mejoras declaradas en calidad de chat, síntesis de investigación multi-fuente y estructura de respuestas.
- Compatibilidad con `llama.cpp` y runners basados en `llama.cpp`; etiquetas think para modo de razonamiento.
- Soporte de tool calling / function calling: no se indica de forma explícita en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente, aunque el modo de razonamiento y la ventana de hasta 96K en evaluación lo hacen viable.

## Casos de uso

- Razonamiento matemático en producción: el modelo obtiene 100,0% en AIME 2025 y 96,7% en HMMT Feb 2025 en Q4_K_M, por lo que es adecuado para sistemas de resolución de problemas matemáticos y verificación simbólica con ventanas de 64K.
- Asistente de código en pipelines de CI/CD: con 87,2% en HumanEval+ y compatibilidad con `llama.cpp`, puede integrarse como generador de parches o revisión de código en un runner con GPU única.
- Atención al cliente multilingüe en ruso e inglés: la model card destaca mejoras en chat natural y ausencia de fuga de tokens entre alfabetos, útil para conversaciones multi-turno con clientes rusohablantes.
- Investigación y síntesis documental: con ventanas de hasta 96K en evaluación y mejoras declaradas en síntesis multi-fuente, sirve para resumir y cruzar informes extensos.
- Análisis de documentos con imágenes: el proyector de visión permite procesar capturas, diagramas o PDFs escaneados junto con texto en un mismo flujo.
- Despliegue en una sola GPU de 48 GB: con 35,78 GiB de pesos y ~238 tok/s en RTX PRO 5000, es viable para servicios de inferencia de baja latencia sin cluster multi-GPU.
- Evaluación comparativa de modelos rusos: al superar a GigaChat 3.5 Ultra Reasoning (432B-A28B) en 6 de 6 benchmarks compartidos según la model card, puede usarse como alternativa ligera en entornos con requisitos de soberanía lingüística rusa.
- Prototipado en GPU de consumo: con 24-32 GB de VRAM y descarga del Engram a RAM del sistema, es posible ejecutar el modelo en estaciones de trabajo locales.

## Benchmarks y rendimiento

Los datos provienen de la model card y se evalúan en Q4_K_M (35,78 GiB) con `llama.cpp` (`--reasoning-format deepseek --jinja`, `pass@1`, sin herramientas externas). La columna de Qwen4-35B-A3B usa BF16 completo (114 GB) en AIME 2025/2026, GPQA Diamond, MMLU-Pro y HumanEval+, y Q4_K_M local en HMMT Feb 2025 y RuMMLU.

| Benchmark | Protocolo | Ctx | Qwark 4 (Q4_K_M) | Qwen4-35B-A3B (BF16*) | Reducción de errores vs base | GigaChat 3.5 (432B-A28B) | DeepSeek-V4.1 Flash (552B) | Gemini 3.1 Pro | GPT-5.4-mini |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AIME 2025 | Full 30, pass@1 | 64K | 100,0% | 96,9% (BF16) | −100% vs BF16 | 89,0% (mean@32) | 99,0% | 93,3% | 85,3% |
| AIME 2026 | Full 30, pass@1 | 96K | 96,7% | 94,0% (BF16) | −45% vs BF16 | 92,0% (mean@32) | 100,0% | 98,1% | — |
| HMMT Feb 2025 | Full 30, SymPy | 64K | 96,7% | 93,3% (Q4*) | −50% vs Q4* | 83,1% (mean@8) | 91,9% | 94,7% | — |
| GPQA Diamond | Full 197, pass@1 | 64K | 84,3% | 86,9% (BF16) | BF16 +2,6 | 82,3% | 90,9% | 94,3% | 86,9% |
| MMLU-Pro | 200 strat., pass@1 | 16K | 87,0% | 84,9% (BF16) | −14% vs BF16 | 75,7% | 74,1% | 91,0% | — |
| HumanEval+ | Full 164, pass@1 | 16K | 87,2% | 86,0% (BF16) | −9% vs BF16 | 75,6% | 79,4% (HE) | 90,5% | — |
| RuMMLU | Full 100, pass@1 | 16K | 87,0% | 86,0% (Q4*) | −7% vs Q4* | — | — | — | — |

Según la model card, Qwark 4 supera a GigaChat 3.5 Ultra Reasoning (432B-A28B) en 6 de 6 benchmarks compartidos, con una media de 92,0% frente a 83,0% (−53% de errores) usando 9× menos parámetros activos y 12× menos parámetros totales. En GPQA Diamond es el único benchmark donde el BF16 original supera a la versión cuantizada (86,9% frente a 84,3%).

## Requisitos de hardware

- VRAM estimada: 35,78 GiB para los pesos Q4_K_M en GPU, más el proyector de visión `mmproj-BF16.gguf` y la caché KV (los benchmarks usan KV en Q8_0 con flash attention).
- GPU recomendadas: una sola GPU de 48 GB (RTX PRO 5000, según la model card, con ~238 tok/s en flujo único); A100 40/80 GB, H100 o L40S son aptas por capacidad.
- GPU de consumo: posible en GPUs de 24-32 GB descargando la tabla de 20B Per-Layer Engram a RAM del sistema; no se detalla el impacto en latencia de esa configuración.
- Opciones de despliegue: `llama.cpp` y runners basados en `llama.cpp` (compatible con `--reasoning-format deepseek --jinja`, KV Q8_0 y flash attention). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~238 tok/s en flujo único medido en RTX PRO 5000 con `llama.cpp`, KV Q8_0 y flash attention. No se publican datos de latencia por petición ni throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---:|---|---|
| Qwark 4 (Q4_K_M) | ~55,5B (35B MoE + 20B Engram) | 3B | hasta 96K en evaluación | Apache 2.0 | AIME 2025 100,0%; MMLU-Pro 87,0%; HumanEval+ 87,2% | GGUF en Hugging Face (pvxdev) |
| Qwen4-35B-A3B (BF16) | ~55,5B | 3B | hasta 96K en evaluación | Apache 2.0 | AIME 2025 96,9%; MMLU-Pro 84,9%; HumanEval+ 86,0% | Hugging Face (Qwen) |
| GigaChat 3.5 Ultra Reasoning | 432B | 28B | no disponible | no disponible | AIME 2025 89,0% (mean@32); MMLU-Pro 75,7%; HumanEval+ 75,6% | Modelo propietario ruso |
| DeepSeek-V4.1 Flash | 552B | no disponible | no disponible | no disponible | AIME 2026 100,0%; GPQA Diamond 90,9%; HumanEval 79,4% | no disponible |

Frente al Qwen4-35B-A3B original, Qwark 4 reduce el peso de 114 GB a 35,78 GiB y mejora en AIME 2025, AIME 2026, MMLU-Pro y HumanEval+, aunque cede 2,6 puntos en GPQA Diamond. Frente a GigaChat 3.5 Ultra Reasoning, gana en los 6 benchmarks compartidos con 12× menos parámetros totales. Frente a DeepSeek-V4.1 Flash y Gemini 3.1 Pro, queda por debajo en GPQA Diamond y en algunos benchmarks de matemáticas, pero con un tamaño y unos requisitos de hardware mucho menores.

## Limitaciones y advertencias

- El modelo está entrenado y optimizado para inglés y ruso; el rendimiento en castellano u otros idiomas no está documentado y podría degradarse.
- La cuantización a 4 bits implica pérdida de precisión en algunas tareas: en GPQA Diamond el BF16 original obtiene 2,6 puntos más que la versión Q4_K_M.
- La model card está escrita por el autor del modelo y los resultados de benchmarks son autoinformados; no se han verificado de forma independiente en la información disponible.
- Riesgo de alucinación inherente a los modelos de razonamiento; la model card menciona "stalls" en etiquetas think con prompts analíticos densos, aunque afirma haberlos reducido.
- El requisito de VRAM de 35,78 GiB más caché KV y proyector de visión limita el despliegue en GPUs de consumo a configuraciones con descarga parcial a RAM, cuyo impacto en latencia no se cuantifica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen4-35B-A3B` debe cumplir también su propia licencia; no se detallan restricciones adicionales del autor.
- No se especifican datos de entrenamiento, composición del dataset ni método de alineación, lo que dificulta evaluar sesgos y robustez.
- El modelo se publicó en diciembre de 2026 según los metadatos del Hub; los benchmarks de modelos comparables (Gemini 3.1 Pro, GPT-5.4-mini, DeepSeek-V4.1 Flash) proceden de fichas de proveedor y pueden no ser directamente comparables por diferencias de protocolo.

## Enlaces

- Hugging Face: https://huggingface.co/pvxdev/Qwen4-35B-A3B-Qwark4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Telegram del equipo Qwark: https://t.me/qwarkai
- Aplicación web: https://askqwark.com
