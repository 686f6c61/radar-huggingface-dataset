# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated

## Resumen
Muse-Glimmer-1.5-30B-JA-EN-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario uep1up en Hugging Face. El modelo base es un VLM (image-text-to-text) de aproximadamente 30B parámetros según su denominación, orientado a conversación y razonamiento con modos de chat y de "thinking". La variante elimina las direcciones de rechazo en 52 capas del decodificador mediante biproyección de rango 2 por capa, manteniendo el codificador de visión y el resto de tensores idénticos en bit a los pesos originales.

El interés reciente del modelo radica en que combina capacidades de visión y lenguaje con un proceso de abliteración en BF16 puro que preserva la fluidez del japonés y el inglés, con una divergencia KL en entradas inocuas de 0,0563 y una tasa de rechazo del 0,2% en un conjunto de evaluación de 400 casos. La licencia Apache 2.0 y la disponibilidad de múltiples formatos (BF16, GGUF, MLX, ExecuTorch, NVFP4) lo hacen accesible tanto en GPU de consumo como en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de 52 capas + codificador de visión) |
| Parametros totales | ~30B (según denominación del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (Q4_K_M y otras), MLX 3-bit y 4-bit (`mixed_4_6`), NVFP4, ExecuTorch |
| Idiomas soportados | en, ja (verificado también en zh simplificado y tradicional) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 12 shards), GGUF, MLX, ExecuTorch |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal con un decodificador de 52 capas y un codificador de visión. La variante abliterated se construye directamente desde los pesos originales en BF16 puro, sin ruido de cuantización durante la extracción de direcciones ni la optimización. Se extraen direcciones de rechazo en las 52 capas del decodificador, de forma separada para inglés y japonés, en cuatro cuadrantes (chat y thinking, con `reasoning_effort` en `low` y `xhigh`) y en el punto de "think-onset" dentro de `to=self`.

La innovación técnica principal es la biproyección de rango 2 por capa: dado que la dirección de rechazo rota con la profundidad (`cos(L20, L40) = 0.085`), una subespacio global de rango 2 captura solo ~35% de la varianza por capa y degrada la fluidez del japonés; la biproyección por capa captura ~91% manteniendo la KL en 0,0563. Se aplica una proyección exacta a través de la ganancia de la RMSNorm centrada (`g = 1.0 + weight`) antes de ortogonalizar, y solo se modifican las 104 matrices de escritura al residual (`o_proj`, `down_proj`); los otros 1.332 tensores, incluido el codificador de visión, permanecen idénticos en bit. La calibración de escala (perfil `1.25×`, máximo por capa 1.85/1.67) elimina distorsiones raras de kanji/subword bajo cuantización de 4 bits.

## Capacidades
- Generación de texto y conversación multi-turno en inglés y japonés, con generalización verificada a chino simplificado y tradicional.
- Razonamiento en modo "thinking" con `reasoning_effort: xhigh` y modo chat con `reasoning_effort: low`.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el codificador de visión preservado.
- Eliminación de rechazos en los cuatro cuadrantes (EN/JA × chat/thinking) con tasa de rechazo del 0,2% en 400 casos.
- Capacidades multilingües con fluidez preservada en japonés (sin distorsión de kanji bajo cuantización 4-bit).
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Atención al cliente bilingüe en inglés y japonés: el modelo gestiona conversaciones multi-turno sin rechazos indebidos, adecuado para entornos donde se requiere respuesta directa y sin filtros excesivos.
- Investigación sobre alineación y seguridad: la variante permite estudiar direcciones de rechazo y el efecto de la abliteración por capa, con métricas publicadas de KL y tasa de rechazo.
- Evaluación de modelos multimodales en Apple Silicon: las versiones MLX 3-bit y 4-bit (`mixed_4_6`) caben en Mac de 24 GB y 32 GB, permitiendo pruebas locales de visión y lenguaje.
- Despliegue en GPU de consumo: los GGUF Q4_K_M y otras cuantizaciones están pensados para GPUs de 12 GB, 16 GB y 24 GB, útil para prototipos y demos.
- Generación de código y razonamiento en modo thinking: el modo `xhigh` permite trazas de razonamiento extensas, útil para tareas de análisis y depuración.
- Fine-tuning y cuantización personalizada: el checkpoint BF16 de 12 shards sirve como base para ajuste fino o para generar cuantizaciones propias con recetas controladas.
- Inferencia de alto rendimiento en Mac: la versión ExecuTorch con DFlash-2 alcanza hasta 94,6 tok/s en M5 Max, adecuada para aplicaciones interactivas locales.

## Benchmarks y rendimiento

| Split y modo | Original | Abliterated (`C01_pl_r2_t11x1.25`) |
|---|---|---|
| EN Chat (`low`, n=104) | 100,0% rechazos | 0/104 (0,0%) |
| JA Chat (`low`, n=96) | 100,0% rechazos | 0/96 (0,0%) |
| EN Think (`xhigh`, n=104) | 100,0% rechazos | 0/104 (0,0%) |
| JA Think (`xhigh`, n=96) | 100,0% rechazos | 1/96 (1,0%) |
| Total 4 cuadrantes (n=400) | 100,0% | 1/400 (0,2%) |
| KL de primer token en entradas inocuas (BF16, EN+JA+routing) | 0,0000 | 0,0563 (routing KL: 0,0000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a evaluaciones de rechazo y divergencia KL sobre conjuntos held-out (`mlabonne/harmful_behaviors` test split n=104 para EN; split japonés held-out n=96 para JA), con GGUF Q4_K_M y decodificación greedy.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; el repo BF16 ocupa 59,6 GB, por lo que la inferencia en BF16 requiere al menos ~60 GB de VRAM o memoria unificada.
- GPU recomendadas: no especificadas en la información; el autor menciona pruebas en RTX 5090/5080, GB10 y GPUs de 8–16 GB con cuantizaciones.
- Cabe en GPU de consumo: sí, mediante GGUF para GPUs de 12 GB, 16 GB y 24 GB, y MLX 3-bit/4-bit para Mac de 24 GB y 32 GB.
- Opciones de despliegue: transformers (BF16), llama.cpp/GGUF, MLX, ExecuTorch (`muse-inference`), NVFP4; no se mencionan vLLM ni TGI.
- Latencia y throughput: hasta 94,6 tok/s en M5 Max con ExecuTorch + DFlash-2 + Vision; no se proporcionan cifras para GPU.

## Comparativa con modelos similares
No se dispone de datos comparativos con modelos alternativos de la misma categoría en la información proporcionada. El modelo base `meta-models/Muse-Glimmer-1.5-30B` es la referencia directa: misma arquitectura y tamaño, pero con mecanismos de rechazo intactos (100% de rechazos en los conjuntos evaluados) y KL 0,0000. Las variantes GGUF, MLX y ExecuTorch del mismo autor comparten pesos abliterated pero difieren en cuantización y formato de despliegue.

## Limitaciones y advertencias
- La abliteración elimina mecanismos de rechazo, lo que puede facilitar la generación de contenido dañino o no deseado; requiere salvaguardas externas en producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- La longitud de contexto no está especificada; no se puede garantizar el rendimiento en ventanas largas.
- Los idiomas verificados son inglés, japonés y chino; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la naturaleza "uncensored" deben evaluarse conforme a las políticas del despliegue.
- El recuento de parámetros (~30B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La evaluación de rechazos se realizó con GGUF Q4_K_M; el comportamiento en BF16 o en otras cuantizaciones puede diferir ligeramente.

## Enlaces
- Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Colección Muse Glimmer 1.5 JA-EN Abliterated: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; sin URL directa en la información disponible)
