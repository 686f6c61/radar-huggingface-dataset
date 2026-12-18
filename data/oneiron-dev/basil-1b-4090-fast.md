# oneiron-dev/Basil-1B-4090-Fast

## Resumen

Basil-1B-4090-Fast es un runtime de inferencia en FP8 para GPUs Ada Lovelace (SM89), concretamente la NVIDIA RTX 4090, desarrollado por oneiron-dev sobre los modelos `Rhine-AI/basil-1b` y `Rhine-AI/basil-1b-tsd` de Rhine AI Lab. No contiene pesos propios: el CLI descarga el repositorio elegido de Hugging Face en la primera ejecución y cuantiza las capas lineales a FP8 en tiempo de carga sobre la GPU del usuario.

El modelo base Basil-1B emplea una arquitectura de transformer en bucle (looped transformer) con decodificación por difusión de bloques: un núcleo de cinco capas se itera hasta cuatro veces por cada paso de difusión de bloque, reutilizando proyecciones invariantes al bucle. El runtime añade tres optimizaciones para SM89: tensor cores FP8 nativos vía `torch._scaled_mm`, elevación de cómputo invariante al bucle con CUDA Graphs estáticos, y profundidad de bucle dinámica (`early_R2_late_R4`) sobre una única caché KV.

Su relevancia radica en que el camino FP8 de servicio upstream restringe la ejecución FP8 a GPUs Hopper y Blackwell (SM90+), dejando a los usuarios de RTX 4090 en BF16. Este runtime reporta 819,40 tok/s agregados frente a 514,91 tok/s en BF16 (ratio 1,591x) con 1,94 GiB de VRAM pico en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con difusión de bloques (núcleo de 5 capas iterado hasta 4 veces por paso) |
| Parametros totales | 1B (según nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (SM89 W8A8) en tiempo de carga; BF16 como baseline |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (runtime); pesos base sin licencia declarada en el Hub |
| Formato de pesos | No incluidos en el repo; descarga dinámica desde Rhine-AI/basil-1b y Rhine-AI/basil-1b-tsd |

## Arquitectura y entrenamiento

Basil-1B es un transformer en bucle: un núcleo de cinco capas se ejecuta hasta cuatro veces por cada paso de difusión de bloque de 32 tokens, reutilizando proyecciones de preludio (`DiagonalWrite`) y términos de modulación `adaLN_modulation` invariantes al bucle. La decodificación es por difusión de bloques, con una caché KV limpia compartida entre las cuatro iteraciones.

El runtime de oneiron-dev no entrena el modelo, sino que implementa tres optimizaciones para Ada SM89: tensor cores FP8 nativos mediante `torch._scaled_mm` con bias BF16 fusionado y acumulación rápida (0,0314 ms frente a 0,0596 ms en BF16 en la proyección MLP del benchmark, 1,90x de aceleración de kernel, coseno 0,9993); elevación de cómputo invariante al bucle (tablas rotatorias precalculadas, proyecciones de preludio y modulación fuera de las iteraciones) con captura de CUDA Graphs estáticos por bucket activo y profundidad de bucle; y profundidad de bucle dinámica `early_R2_late_R4`, que usa dos pasadas de núcleo en la primera mitad de cada bloque de 32 tokens y cuatro en la segunda, reduciendo la profundidad media efectiva (`R_eff`) de 4,00 a 2,80 en `basil-1b-tsd` (2,81 en `basil-1b`) sin reentrenamiento.

## Capacidades

- Generación de texto mediante decodificación por difusión de bloques con transformer en bucle.
- Razonamiento y matemáticas: el benchmark publicado evalúa GSM8K (64 problemas sellados de test), con 44/64 (0,6875) de precisión en el brazo de mayor throughput.
- Inferencia FP8 nativa en GPUs Ada Lovelace (SM89), en particular RTX 4090.
- Profundidad de bucle dinámica configurable (`early_R2_late_R4` o `fixed`) sobre una única caché KV.
- Modos de ejecución `gated_of` y precisión `sm89_w8a8_fp8`.
- Soporte de CUDA Graphs estáticos por bucket activo y profundidad de bucle.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de texto de baja latencia en RTX 4090: el runtime alcanza 819,40 tok/s agregados y 3,86 ms por forward con 3,17 tokens por forward, adecuado para aplicaciones interactivas en una única GPU de consumo.
- Evaluación de modelos looped y de difusión de bloques: permite a investigadores probar `basil-1b` y `basil-1b-tsd` en FP8 sobre hardware Ada sin acceso a Hopper o Blackwell.
- Despliegue con presupuesto de VRAM ajustado: el pico de 1,94 GiB permite co-alojar el modelo con otros servicios en una RTX 4090 de 24 GB.
- Benchmarking reproducible de políticas de bucle: la comparación entre `early_R2_late_R4` y `fixed` sobre GSM8K permite medir el compromiso entre throughput y precisión (44/64 en ambos brazos citados).
- Investigación en cuantización FP8 para SM89: el runtime sirve como referencia de implementación con `torch._scaled_mm`, bias fusionado y verificación de paridad numérica BF16.
- Prototipado de pipelines de decodificación por difusión de bloques: la caché KV compartida entre iteraciones y la elevación de cómputo invariante son patrones reutilizables en otros modelos con bucle.

## Benchmarks y rendimiento

Comparaciones contra el baseline BF16 `gated_of` del propio runtime (elevado y con CUDA Graphs), sobre 64 problemas sellados de GSM8K, una ronda cada uno:

| Configuracion | tok/s agregado | tok/s medio | Ratio agregado | Ratio medio pareado | R_eff | Precision GSM8K | VRAM pico |
|---|---|---|---|---|---|---|---|
| `basil-1b-tsd`, FP8 SM89, `early_R2_late_R4` | 819,40 | 925,22 | 1,591x | 1,673x (IC 1,627-1,718) | 2,80 | 44/64 (0,6875) | 1,94 GiB |
| `basil-1b-tsd`, FP8 SM89, `fixed` | 796,20 | 848,84 | 1,546x | 1,534x | 4,00 | 44/64 (0,6875) | no disponible |
| `basil-1b-tsd`, BF16 `gated_of` (baseline) | 514,91 | 553,18 | 1,000x | 1,000x | no disponible | no disponible | no disponible |

Datos adicionales del brazo `early_R2_late_R4`: 3,17 tokens por forward, 3,86 ms por forward, 12.248 tokens generados en 14,948 s de decodificación total, frente a 11.537 tokens en 14,490 s del brazo `fixed`. El mayor tok/s proviene de generar más tokens en 1,032x más tiempo de pared, no de terminar antes los 64 problemas; otros cuatro brazos FP8 SM89 terminaron en menos tiempo total de decodificación (13,147 s, 13,176 s, 14,352 s y 14,490 s).

Paridad numérica BF16: el motor BF16 extremo a extremo frente a SDPA + softmax de PyTorch obtiene `logit_cosine` 0,999835, `max_logit_diff` 0,39, `top1_agree` 0,9375, `max_score_diff` 0,0295 y `max_ent_diff` 0,1299. El kernel aislado Split-V top-1/entropía frente a softmax de PyTorch obtiene `top1_op_agree` 1,0, `max_score_op_diff` 2,38e-07 y `max_ent_op_diff` 6,20e-06.

Kernel MLP de referencia: 0,0314 ms en FP8 frente a 0,0596 ms en BF16 (1,90x, coseno 0,9993).

## Requisitos de hardware

- VRAM estimada: 1,94 GiB pico medido en el brazo `early_R2_late_R4` sobre `basil-1b-tsd`.
- GPU objetivo: NVIDIA RTX 4090 (Ada Lovelace, SM89); el runtime está escrito específicamente para SM89.
- GPUs Hopper y Blackwell (SM90+): no es el objetivo de este runtime, que existe precisamente porque el camino FP8 upstream las requiere.
- Cabe en GPU de consumo: sí, en RTX 4090; no hay datos para otras GPUs de consumo.
- Despliegue: CLI propio del repositorio que descarga los pesos de Hugging Face y cuantiza a FP8 en carga; usa `torch._scaled_mm`, Triton y CUDA Graphs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,86 ms por forward, 3,17 tokens por forward, 819,40 tok/s agregados y 925,22 tok/s medios en el brazo de mayor throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FP8 en SM89 | Licencia runtime | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B-4090-Fast (este) | 1B | no disponible | Sí, nativo | Apache-2.0 | Runtime en HF; pesos descargados de Rhine-AI |
| Rhine-AI/basil-1b (upstream) | 1B | no disponible | No (FP8 restringido a SM90+) | Sin licencia declarada en el Hub | Pesos en HF |
| Rhine-AI/basil-1b-tsd (upstream) | 1B | no disponible | No (FP8 restringido a SM90+) | Sin licencia declarada en el Hub | Pesos en HF |

No se dispone de datos de benchmarks de los modelos upstream frente a alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos; la licencia de los pesos base (`Rhine-AI/basil-1b` y `Rhine-AI/basil-1b-tsd`) no está declarada en el Hub, lo que condiciona el uso comercial aunque el runtime sea Apache-2.0.
- El motor BF16 extremo a extremo no es sin pérdidas frente a SDPA de PyTorch: `top1_agree` 0,9375 y `max_logit_diff` 0,39 por diferencias en el orden de reducción de la atención a través de los bloques en bucle.
- El brazo `early_R2_late_R4` no termina los 64 problemas de GSM8K antes que el brazo `fixed`: genera más tokens en más tiempo de pared, por lo que el mayor tok/s no implica menor latencia total por tarea.
- La evaluación se limita a 64 problemas de GSM8K en una sola ronda, sin ronda de repetición; no hay datos de otros benchmarks ni de idiomas distintos del inglés.
- El runtime está especializado en SM89 (RTX 4090); no hay datos de funcionamiento en otras GPUs.
- No se han medido comparaciones contra el camino de servicio FP8 de upstream, solo contra el baseline BF16 del propio runtime.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide evaluar su idoneidad para tareas de contexto largo o multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Basil-1B-4090-Fast
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b
- Modelo base TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Página del proyecto Basil: https://basil.rhinelab.ai
- Código upstream: https://github.com/Rhine-AI-Lab/basil
