# Trecto/Inkling-2-Mini-BCQ

## Resumen

Inkling-2-Mini-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo MoE con bucle Inkling-2-Mini de Thinking Machines, publicada por el usuario Trecto. El paquete combina los pesos cuantizados a Q4–Q6 del modelo base con el sidecar Period-3 Orbit-2 de rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini, que habilita escalado adaptativo de profundidad (de T=3 a T=6, pasando de 48 a 84 capas efectivas). El modelo base es un MoE con 24 capas físicas en bucle y aproximadamente 25.000 millones de parámetros totales.

Su relevancia radica en que demuestra que un modelo de ese tamaño puede ejecutarse íntegramente en una GPU de consumo poco convencional, la AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), reservando 11,63 GiB para pesos en GPU y dejando unos 3,7 GiB de margen para KV cache, lo que permite contextos de hasta 65.536 tokens. No obstante, el formato BCQ no es GGUF y solo funciona en el runtime PreonStar (p36), lo que limita enormemente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (inkling2_loop), 24 capas fisicas, 48 capas efectivas en T=3 |
| Parametros totales | ~25B (aproximado, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens (con KV Q4_1 en BC-250) |
| Tipos de cuantizacion | BCQ Q4–Q6: codecs nf4b (4,125 bpw), q6r (6,125 bpw), pv3 (3,125 bpw), q8r; eff_bpw = 3,820 en expertos enrutados |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout XCOAL (manifest bcq.json), no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con bucle: 24 capas físicas que se recorren varias veces (T=3 por defecto, 48 capas efectivas), con 128 expertos enrutados por capa. El sidecar Adaptive-Harmonic Period-3 Orbit-2 permite modos de profundidad adaptativa (phase_latch, adaptive_bal, fixed_t6) que en T=6 alcanzan 84 capas efectivas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO al modelo base.

La cuantización se construyó con la herramienta bcq-quant (bcq_inkling2.py) siguiendo un proceso de varias fases: extracción de logits top-64 y estadísticas de activación/enrutamiento del profesor, asignación de presupuesto P3 (eff_bpw = 3,82, priorizando el núcleo en bucle L06–L17), GPTQ en bucle de 3 pasadas sobre L00–L23 y empaquetado XCOAL final. El tronco de atención densa usa q6r sin rotar, el lm_head está bucketeado por frecuencia (65.536 filas calientes en q8r y 135.488 frías en nf4b) y los expertos enrutados están permutados de caliente a frío con rotación WHT-32.

## Capacidades

- Generación de texto y razonamiento en inglés y multilingüe.
- Arquitectura MoE con enrutamiento de 128 expertos por capa.
- Escalado adaptativo de profundidad mediante el sidecar Adaptive-Harmonic (modos phase_latch, adaptive_bal y fixed_t6).
- Contexto largo de hasta 65.536 tokens en el runtime PreonStar.
- Capacidad de ejecución en memoria unificada de AMD BC-250 con 15,34 GiB.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Inferencia local en hardware AMD BC-250: el modelo está optimizado específicamente para esta GPU con RADV GFX1013, permitiendo ejecutar un MoE de ~25B en 15,34 GiB de memoria unificada con 11,63 GiB de pesos residentes en GPU.
- Procesamiento de documentos largos: la ventana de 65.536 tokens con KV Q4_1 permite analizar contratos, informes o código extenso en una sola pasada, manteniendo el contexto completo sin truncamiento.
- Experimentación con profundidad adaptativa: los modos Adaptive-Harmonic permiten ajustar el coste computacional (T=3 frente a T=6) según la complejidad de la tarea, útil en entornos de investigación con presupuesto de cómputo limitado.
- Servidor HTTP local de generación: el binario p36-server expone el modelo en el puerto 8080 con contexto configurable, adecuado para prototipos de aplicaciones que necesiten un endpoint de texto en red local.
- Comparación de fidelidad de cuantización: el pack incluye métricas de KLD (0,02832) y acuerdo top-1 (95,92 %) frente al profesor, lo que lo hace útil como referencia para estudiar el impacto de cuantizaciones Q4–Q6 en modelos MoE con bucle.
- Evaluación multilingüe en inglés y otros idiomas: aunque el foco es el inglés, la etiqueta multilingüe permite pruebas de generación en varios idiomas dentro de un entorno de investigación controlado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD en held-out (top-64, 24.576 tokens, tronco q8r) | 0,02832 |
| Acuerdo top-1 de token | 95,92 % |
| RMSE relativo de atención densa q6r (144 matrices vs BF16) | 0,0299 de media (0,0447 max) |

Rendimiento en AMD BC-250 (p36-bench, ctx=2048, 128 tokens generados):

| Modo | Prefill (t/s) | Decode (t/s) | Capas efectivas |
|---|---:|---:|---:|
| Por defecto (stock_t3, T=3) | 863,8 | 77,3 (81,1 en contexto corto) | 48 |
| Harmonic fixed_t6 (T=6) | 398,7 | 43,8 | 84 |
| Referencia: GGUF NanoPlus (Q3/IQ3/Q4, 9,8 GiB) | 806,2 | 82,6 | 48 |

El prefill es un 7,1 % más rápido que el pack GGUF de referencia gracias a la GEMM MoE con BM=64 y LDS tiling, mientras que el decode mueve un 26,5 % más de bytes por token para mantener la fidelidad Q4–Q6.

## Requisitos de hardware

- VRAM estimada: 11,63 GiB de pesos residentes en GPU (10,88 GiB en expertos enrutados, 470,3 MiB de tronco de atención, 300,5 MiB de lm_head), más 883,4 MiB de embed_tokens en host-mmap BF16 y 3,95 MiB del sidecar Adaptive-Harmonic.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). No se documenta compatibilidad con GPUs NVIDIA ni con otras AMD.
- Margen de memoria: ~3,7 GiB libres en BC-250, suficientes para KV Q4_1 a 65.536 tokens (13,05 GiB totales en modo Harmonic T=6).
- Opciones de despliegue: exclusivamente PreonStar (p36) en el commit 022569d o posterior. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 863,8 t/s de prefill y 77,3 t/s de decode en T=3; 398,7 t/s de prefill y 43,8 t/s de decode en T=6 (ctx=2048, 128 tokens generados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-BCQ | ~25B | 65.536 | BCQ (safetensors XCOAL) | Apache-2.0 | Solo PreonStar (p36) |
| thinkingmachines/Inkling-2-Mini | ~25B | no disponible | safetensors (NVFP4/MXFP8/BF16) | Apache-2.0 | Runtime estándar de safetensors |
| rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini | ~25B | no disponible | safetensors + sidecar | Apache-2.0 | Runtime MLX / PreonStar |
| GGUF NanoPlus (Q3/IQ3/Q4) | ~25B | no disponible | GGUF | no disponible | llama.cpp y compatibles |

La ventaja de BCQ frente al pack GGUF de referencia es una mayor fidelidad de pesos (Q4–Q6 frente a Q3/IQ3) con un prefill ligeramente superior, a costa de un decode más lento y de un encierro total en PreonStar.

## Limitaciones y advertencias

- El formato BCQ no es GGUF: solo funciona en PreonStar (p36) commit 022569d o posterior, lo que descarta cualquier otro runtime estándar.
- Hardware objetivo muy concreto (AMD BC-250); no hay evidencia de funcionamiento en GPUs NVIDIA, AMD de escritorio o Apple Silicon.
- El modelo base es un MoE con bucle; no se documentan los parámetros activos, lo que dificulta estimar el coste real de inferencia fuera del entorno BC-250.
- Riesgo de alucinación propio de modelos de lenguaje de ~25B; no se publican evaluaciones de sesgo ni de seguridad.
- El idioma principal es el inglés; aunque se etiqueta como multilingüe, no hay métricas de calidad por idioma.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime PreonStar (cuyo código y licencia no se detallan en la información disponible) debe verificarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes y se creó el 14 de diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en aplicaciones que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Inkling-2-Mini-BCQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sidecar Adaptive-Harmonic: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantización bcq-quant: https://github.com/Trecto34/bcq-quant
