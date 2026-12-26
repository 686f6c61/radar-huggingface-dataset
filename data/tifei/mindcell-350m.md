# Tifei/MindCell-350M

## Resumen

MindCell-350M es un modelo de lenguaje autorregresivo de 352,6 millones de parámetros únicos desarrollado por Tifei, publicado bajo licencia MIT y entrenado sobre 1.000 millones de tokens únicos en inglés (FineWeb-Edu, Cosmopedia, FineMath y Code) con tokenizador GPT-2 BPE de vocabulario 50.304. Su propuesta central es arquitectónica: un único subbloque residual homogéneo sobre la esfera unitaria L2 que unifica atención local de ventana deslizante y memoria asociativa, eliminando el subbloque FFN separado, las convoluciones cortas y las no linealidades estándar del núcleo de mezcla.

La innovación clave es un estado de inferencia constante de O(1): 9,09 MiB por secuencia a 350M, independiente de la longitud de contexto desde 2K hasta 64K tokens, lo que permite streaming hasta 64K tokens en una GPU de consumo de 8 GB (RTX 4060) a 46,8 tokens/s. El repositorio incluye también un checkpoint chat-SFT de 123,8M parámetros (Val PPL 7,85 tras SFT sobre el modelo base de 1.000 millones de tokens).

El modelo es relevante para la investigación en alternativas eficientes a la atención completa: demuestra que la memoria asociativa tipo delta-rule en un espacio de Householder puede aportar ganancia causal medible en contexto largo (ablaciones quirúrgicas de memoria a 8K con DiD de +17,49 mnat/tok frente a Gated DeltaNet), aunque a costa de un modelo entrenado con una sola semilla y muy por debajo de la escala óptima Chinchilla (2,85 tokens por parámetro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de un solo subbloque (single-sublayer) con atención local de ventana deslizante W=32 y memoria asociativa Householder WY-Delta con QK atados (shift=1) |
| Parametros totales | 352,6M únicos (L=24, d=1024, r=1184, W=32, H_a=8, d_k=128, d_v=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2K en entrenamiento (T=2048); inferencia en streaming hasta 64K verificada |
| Tipos de cuantizacion | no disponible (sin archivos de cuantización publicados; los checkpoints son .pt en PyTorch, evaluados en BF16/FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); 1,9 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

MindCell elimina el subbloque FFN independiente (sin SwiGLU ni MLP): la mezcla de canales ocurre dentro de una actualización unificada con mezcla trilineal cúbica `u ⊙ v ⊙ (1 + d_g)` y sin ReLU, GELU ni SiLU en el núcleo de mezcla. Tampoco usa ShortConv1d. Cada actualización combina una ventana de atención local deslizante de W=32 con una memoria asociativa delta-rule de Householder con query-key atados en modo read-before-write y shift=1, todo sobre la esfera unitaria L2. El estado persistente por secuencia es constante (9,09 MiB a 350M; 2,67 MiB a 125M) independientemente de la longitud de contexto.

El entrenamiento se realizó sobre 1.000 millones de tokens únicos con tokenizador GPT-2 BPE (V=50.304) y secuencia T=2048, en una mezcla de FineWeb-Edu, Cosmopedia, FineMath y Code, con semilla única (seed=2026) y ~2,85 tokens por parámetro. El checkpoint de 125M recibió además un SFT ligero de instrucciones en inglés, reduciendo la perplejidad de validación de 9,65 a 7,85. El repositorio incluye ablation emparejada iso-parámetro de 5 vías (MindCell frente a Gated DeltaNet puro, nGPT-Llama completo, Modern Llama completo y Gated DeltaNet+SWA en paralelo) con el mismo tokenizador y flujo de tokens, así como estudios mecanísticos del valle en V de transición a un paso (shift=0/1/2).

## Capacidades

- Generación de texto autoregresiva en inglés, tanto en prefill como en streaming continuo hasta 64K tokens con estado constante.
- Memoria asociativa de contexto largo identificada causalmente: ablación quirúrgica a 8K muestra degradación de +22,89/+24,18 mnat/tok al resetear S frente a +5,41/+7,96 en Gated DeltaNet puro.
- Checkpoint de 125M con SFT de instrucciones en inglés para chat ligero (Val PPL 7,85).
- Implementación en Triton con kernels propios; cargable directamente desde PyTorch vía `load_mindcell_checkpoint`.
- Esquema `prefill(x)` que devuelve logits y caché de estado persistente medible con `cache_bytes`.
- No consta tool calling, function calling, agentes, visión, audio, modo de razonamiento reasoning explícito ni capacidades multilingües: el alcance documentado es modelado de lenguaje autoregresivo en inglés.
- No se indica soporte nativo de contextos superiores a 64K ni estado variable por secuencia.

## Casos de uso

- Generación de texto en streaming con contexto largo: el modelo procesa hasta 64K tokens con estado constante (9,09 MiB) en una RTX 4060, lo que permite sumarización incremental de documentos largos o book-length sin OOM.
- Investigación de arquitecturas eficientes: punto de comparación emparejado y reproducible (mismo tokenizador, mismo flujo de 1B tokens, misma semilla) frente a Gated DeltaNet, nGPT-Llama y Modern Llama, útil para validar hipótesis sobre memoria asociativa.
- Estudios de eficiencia de memoria en inferencia: el estado O(1) por secuencia permite batching elevado en un mismo dispositivo comparado con KV cache de atención completa, cuantificable directamente con `cache_bytes`.
- Prototipado de asistentes conversacionales ligeros en inglés: con el checkpoint de 125M chat-SFT (Val PPL 7,85) se puede levantar un asistente mínimo en GPU de consumo sin infraestructura adicional.
- Evaluación causal de memoria: los scripts incluidos permiten reproducir ablaciones quirúrgicas del estado S y comparar contra modelos igualados, escenario típico en laboratorios de interpretabilidad.
- Formación y benchmarking interno: servir como línea base de 350M con licencia MIT para evaluar nuevos micro-diseños (mezcla trilineal, shift=1) en tareas de perplejidad y LAMBADA.
- Experimentación con kernels Triton: el código incluye kernels propios y script `smoke_repro.py` con verificación `strict=True`, útil para probar optimizaciones en la actualización Householder WY-Delta.

## Benchmarks y rendimiento

Datos tomados de la comparativa iso-parámetro de 5 vías (mismo tokenizador, mismo caudal de 1,00B tokens, seed=2026, T=2048; rango de parámetros únicos 352,6M–353,1M, diferencia <0,14 %):

| Modelo 350M | Val4 orig ↓ | Indep 4-Dom (444/410 strict) ↓ | Indep 8K (28 docs) ↓ | lm-eval Mix8/Acc8/Norm8 ↑ | LAMBADA ↑ | Estado 64K / decode RTX 4060 |
|---|---:|---:|---:|---:|---:|---:|
| MindCell (1 subbloque) | 8,537 | 10,353 / 10,264 | 26,645 (#1) | 47,75 / 45,30 / 46,03 | 19,00 % | 9,09 MiB / 46,8 tok/s |
| Gated DeltaNet puro | 8,494 | 10,390 / 10,284 | 27,577 | 47,90 / 45,46 / 45,90 | 19,27 % | 6,35 MiB / 65,6 tok/s |
| nGPT-Llama local (atención completa) | 8,326 | 10,068 / 9,967 | 34,139 (2K: 26,312) | 47,84 / 45,47 / 45,61 | 21,99 % | OOM @ 64K (1,5 GiB @ 16K) |
| Modern Llama (atención completa) | 8,779 | 10,584 / 10,446 | 40,919 | 46,76 / 44,76 / 44,73 | 20,92 % | OOM @ 64K (1,5 GiB @ 16K) |
| Gated DeltaNet + SWA (paralelo) | 8,909 | 10,926 / 10,810 | 29,330 | 47,16 / 44,69 / 45,26 | 17,87 % | 9,35 MiB / 30,6 tok/s |

Hallazgos mecanísticos reportados:

| Experimento | Resultado |
|---|---|
| Valle en V shift=0 | 47,80 ± 0,78 (+44,5 %, p=0,00095) |
| Valle en V shift=1 (por defecto) | 33,09 ± 0,23 |
| Valle en V shift=2 | 42,79 ± 1,33 (+29,3 %, p=0,00468) |
| Reset de S en 8K (Val-40 / Clean-28) | +22,89 / +24,18 mnat/tok vs GDN puro +5,41 / +7,96 (DiD +17,49 / +16,22) |
| Trasplante de S de otro documento | +34,68 / +36,29 vs GDN puro +15,12 / +15,01 (DiD +19,56 / +21,28) |
| Reset de k_prev | efecto nulo (−0,10 / +0,19 mnat/tok) |

## Requisitos de hardware

- VRAM para inferencia: checkpoint de 350M en BF16/FP32; el estado persistente por secuencia es de solo 9,09 MiB a cualquier longitud entre 2K y 64K. El repositorio pesa 1,9 GB.
- Cabe en GPU de consumo: sí, validado en RTX 4060 de 8 GB con streaming a 64K tokens (46,8 tok/s de decodificación). Los modelos de atención completa comparables hacen OOM a 64K (1,5 GiB solo a 16K).
- El checkpoint de 125M (2,67 MiB de estado) es aún más ligero y debería caber en cualquier GPU de gama media o baja con cuantización ad-hoc.
- GPU recomendadas: RTX 4060 como referencia oficial; cualquier GPU NVIDIA con soporte Triton y al menos 8 GB es operativa para 350M.
- Opciones de despliegue: kernel y código propios en Triton sobre PyTorch (`mindcell.load_mindcell_checkpoint`, `model.prefill`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni archivos GGUF.
- Latencia/throughput: 46,8 tok/s en RTX 4060 para el 350M a 64K; el comparador Gated DeltaNet puro alcanza 65,6 tok/s con 6,35 MiB de estado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindCell 350M | 352,6M (1 subbloque) | 64K streaming, estado 9,09 MiB | Indep 8K 26,645; LM-eval Mix8 47,75; LAMBADA 19,00 % | MIT | Hugging Face, código en GitHub |
| Gated DeltaNet puro (matched kernel) | ~353M | 64K streaming, estado 6,35 MiB | Indep 8K 27,577; LM-eval Mix8 47,90; LAMBADA 19,27 % | no disponible | Comparador interno del repositorio |
| nGPT-Llama local (atención completa) | ~353M | 16K cabe (1,5 GiB), 64K OOM en 8 GB | Val 8,326; Indep 8K 34,139; LAMBADA 21,99 % | no disponible | Comparador interno |
| Modern Llama (atención completa) | ~353M | 16K cabe, 64K OOM en 8 GB | Val 8,779; Indep 8K 40,919; LAMBADA 20,92 % | no disponible | Comparador interno |
| Gated DeltaNet + SWA (paralelo) | ~353M | 64K streaming, estado 9,35 MiB | Indep 8K 29,330; Adv 19,00 %-combate 47,16; LATENCIA 30,6 tok/s | no disponible | Comparador interno |

## Limitaciones y advertencias

- Escala y presupuesto: 350M parámetros sobre 1.000 millones de tokens únicos (~2,85 tokens/parámetro), muy por debajo de Chinchilla; el entrenamiento a escala multi-miles de millones queda como trabajo futuro y solo hay una semilla a 350M.
- Brecha en contexto corto frente a atención completa: dentro de ≤2K, nGPT-Llama supera a MindCell en PPL (10,07 vs 10,35) y LAMBADA (21,99 % vs 19,00 %); truncado a los últimos 2K tokens, nGPT-Llama iguala estadísticamente a MindCell en 8K (26,31 vs 26,65).
- Recall literal de claves aleatorias: la model card reconoce un déficit en recall de passkeys de 4 dígitos no repetidas (sección truncada en la información disponible); no usar para recuperación exacta de cadenas arbitrarias.
- Idiomas: solo inglés; no se documenta cobertura multilingüe.
- Licencia MIT: permiso comercial y de modificación sin restricciones efectivas; no hay restricciones de uso adicionales documentadas, aunque el modelo no se ha probado en producción.
- Requisito de entorno: inferencia depende de kernels Triton y PyTorch; no hay formatos alternativos (GGUF/safetensors) ni soporte documentado en servidores de inferencia estándar como vLLM u Ollama, lo que complica el despliegue sin el repositorio de código.
- Alucinación: sin datos de benchmarks de alucinación ni de seguridad; el tamaño y los datos de entrenamiento sugieren riesgo estándar de modelos de 350M.
- Carcasa de producción: no hay evidencia de pruebas a largo plazo; los benchmarks son auto-reportados por el autor en una única comparativa emparejada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tifei/MindCell-350M
- Repositorio de código: https://github.com/DaGouzi007-dst/MindCell
- Checkpoints citados: `p23_350m_mindcell_v72_tok1000M_s2026.pt` (350M) y `mindcell_v72_125m_chat_sft.pt` (125M) en el mismo repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponible en la información proporcionada
