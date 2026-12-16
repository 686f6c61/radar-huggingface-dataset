# phgrouptechs/viesi-8b

## Resumen

VIESI-8B (checkpoint layerwise 19.530) es un modelo experimental de 8.489.181.184 parámetros desarrollado por phgrouptechs, inicializado a partir de Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) y entrenado como estudiante mediante destilación de estados ocultos capa a capa. Su arquitectura híbrida sustituye el attention estándar por 32 capas Mamba-2 combinadas con MLA (Multi-head Latent Attention) deslizante en los índices 8 y 26 (ventana de 512 tokens) y MLA global en los índices 17 y 35 (ancho latente 512). El tamaño oculto es 4.096, el intermedio SwiGLU 12.288 y el vocabulario 151.936.

El modelo se publica como artefacto de investigación para inspección, reproducibilidad y experimentos con runtime nativo, no como asistente instruido. No ha recibido instruction tuning, alineamiento de seguridad, variantes RH entrenadas ni adaptadores LoRA de dominio. La distribución se realiza mediante un GGUF nativo propio (`viesi-8b-layerwise-step19530-bf16.gguf`, 15,83 GiB) que requiere el runtime VIESI, no siendo cargable directamente por Transformers ni por endpoints gestionados.

Su relevancia es acotada: sirve como evidencia reproducible de un pipeline de destilación layerwise con FSDP2 y DCP sobre 2× H100 SXM 80 GB, y como banco de pruebas para arquitecturas híbridas Mamba-2/MLA. Los resultados de recuperación y tareas matemáticas son nulos (0/15 en NIAH y 0/24 en la suite de teoría de números), por lo que no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 32 capas Mamba-2, MLA deslizante (ventana 512) en índices 8 y 26, MLA global (ancho latente 512) en índices 17 y 35; 36 capas totales |
| Parametros totales | 8.489.181.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con 2.048 tokens por rank; prefill evaluado hasta 1.048.576 tokens sin recall fiable |
| Tipos de cuantizacion | BF16 nativo en GGUF propio; Q4_K_M y Q8_0 no establecidos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF nativo VIESI (`viesi-8b-layerwise-step19530-bf16.gguf`, 16.994.651.168 bytes, 431 tensores) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de 36 capas con hidden size 4.096, intermedio SwiGLU de 12.288 y vocabulario de 151.936 tokens. Treinta y dos capas son Mamba-2 (state space model), dos capas usan MLA deslizante con ventana de 512 (índices 8 y 26) y dos usan MLA global con ancho latente 512 (índices 17 y 35). El modelo se inicializa desde Qwen3-8B y se entrena como estudiante mediante destilación de estados ocultos capa a capa con un profesor congelado, usando FSDP2 y DCP sobre 2× H100 SXM 80 GB con NVLink en BF16 y 2.048 tokens por rank.

El entrenamiento consumió 79.994.880 tokens en total: 47.996.928 de FineWeb-Edu (60%) y 31.997.952 de OpenMathInstruct-2 (40%), con 0 tokens de datos de código dedicados. El checkpoint del optimizador es el 19.530. El throughput en régimen estable fue de 5.513,5 tok/s (p10), 5.914,8 tok/s (mediana) y 6.045,2 tok/s (p90) agregados, con 47,47 GiB de memoria GPU asignada pico por GPU. El último objetivo layerwise registrado fue 657,6166 (no es cross-entropy ni perplejidad). No hubo destilación end-to-end, instruction tuning, alineamiento de seguridad, variantes RH ni adaptadores LoRA de dominio. El SHA-256 del mix de entrenamiento es `7c14dae881551eeff234433e04f2189892bf4140ca50f747be64af701edeba54`.

## Capacidades

- Generación de texto autoregresiva en modo greedy; no es un asistente instruido.
- Razonamiento y matemáticas: el modelo fue expuesto a OpenMathInstruct-2, pero la suite de teoría de números puntuó 0/24 en exact match estricto con decodificación greedy y sin herramientas.
- Recuperación de contexto largo: 0/15 en NIAH a 4K, 32K y 128K (0/5 en cada profundidad 10%, 50% y 90%).
- Código: sin datos de código dedicados en el mix de entrenamiento (0%).
- Tool calling / function calling: no disponible; el autor lo desaconseja explícitamente para uso de herramientas no confiable.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: ninguna documentada (sin modo thinking, visión ni audio).

## Casos de uso

- Investigación de arquitecturas híbridas SSM/attention: el checkpoint permite inspeccionar el comportamiento de capas Mamba-2 intercaladas con MLA deslizante y global, y comparar su asignación de memoria frente a transformers densos.
- Reproducibilidad de pipelines de destilación layerwise: los ficheros de telemetría y evaluación con SHA-256 permiten reproducir el entrenamiento con FSDP2 y DCP sobre 2× H100 SXM 80 GB.
- Experimentos con runtime nativo VIESI: el GGUF propio con tokenizer embebido sirve para validar el flujo de conversión `qwen3_to_viesi.native_gguf` y el comando `verify` sobre CPU x86-64.
- Pruebas de asignación de memoria en prefill: los datos medidos en una H100 80 GB (42,49 GiB estables desde 8.192 hasta 524.288 tokens, 42,50 GiB a 1.048.576 tokens) sirven como referencia para estudiar el escalado de memoria en arquitecturas híbridas.
- Estudio de fallos de recuperación en contexto largo: el resultado 0/15 en NIAH a 4K, 32K y 128K es un caso documentado de procesamiento sin recall fiable, útil para investigar mecanismos de atención deslizante.
- Banco de pruebas de cuantización: el artefacto BF16 de 15,83 GiB permite experimentar con conversiones a Q4_K_M/Q8_0, si bien el autor no ha establecido compatibilidad con llama.cpp ni Ollama.
- Análisis de coste de conversión: las mediciones en CPU x86-64 con 10 hilos (243,42 s de conversión, 92,34 s de recarga en frío más dos tokens greedy, 33,30 GiB de RSS pico) sirven para dimensionar pipelines de conversión de pesos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| NIAH 4K (10% / 50% / 90% profundidad) | 0/5 / 0/5 / 0/5 (total 0/15) |
| NIAH 32K (10% / 50% / 90% profundidad) | 0/5 / 0/5 / 0/5 (total 0/15) |
| NIAH 128K (10% / 50% / 90% profundidad) | 0/5 / 0/5 / 0/5 (total 0/15) |
| Suite de teoría de números: ordenadas de ceros de zeta | 0/8 |
| Suite de teoría de números: conteo de primos | 0/8 |
| Suite de teoría de números: zeta en enteros pares | 0/4 |
| Suite de teoría de números: conteo de ceros triviales | 0/4 |
| Suite de teoría de números: total | 0/24 |
| Pilot NIAH separado | 0/9 |
| Sanity check | 0 passed / 6 failed / 4 manual review / 0 execution errors |
| Pérdida y perplejidad en held-out (WikiText-103) | Desconocidas (falló la descarga de validación) |

Prefill en una H100 80 GB (BF16, batch 1, chunks de 8.192 tokens, memoria asignada pico):

| Contexto (tokens) | VRAM pico (GiB) | Prefill (s) |
|---|---|---|
| 512 | 16,05 | 0,657 |
| 2.048 | 17,68 | 0,094 |
| 8.192 | 42,49 | 0,547 |
| 32.768 | 42,49 | 4,400 |
| 131.072 | 42,49 | 44,726 |
| 262.144 | 42,49 | 170,923 |
| 524.288 | 42,49 | 667,518 |
| 1.048.576 | 42,50 | 2.646,755 |

El primer intento a 1M agotó el tiempo; un reintento separado se completó. El autor advierte que el resultado no establece una asignación plana para otras formas de carga ni recall significativo a 1M. No se midió la tasa de aprobación de pruebas Lean, ni evaluaciones en cinco dominios, ni A/B controlado de RH.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF BF16 ocupa 15,83 GiB en disco; el prefill medido en una H100 80 GB alcanza 42,49 GiB de memoria asignada pico desde 8.192 tokens de contexto.
- GPU recomendadas: el entrenamiento se realizó en 2× H100 SXM 80 GB con NVLink; la evaluación de prefill se hizo en una H100 80 GB.
- GPU de consumo: los resultados históricos en RTX 4090 corresponden a un modelo v0.3.6 distinto y no caracterizan este checkpoint; no hay datos de encaje en GPU de consumo.
- Opciones de despliegue: runtime nativo VIESI (repositorio `hoang0650/viesi`) con Python 3.12, PyTorch 2.8 CPU, `gguf==0.19.0` y `transformers==4.57.6`. Compatibilidad con llama.cpp y Ollama no establecida. No se puede cargar directamente con Transformers ni con endpoints gestionados.
- Latencia y throughput: en CPU x86-64 con 10 hilos, la conversión tardó 243,42 s y la recarga en frío más dos tokens greedy 92,34 s (RSS pico combinado 33,30 GiB); son mediciones de humo, no throughput sostenido. En entrenamiento, 5.513,5 / 5.914,8 / 6.045,2 tok/s (p10 / mediana / p90) agregados en 2× H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIESI-8B (este checkpoint) | 8,49 B | Entrenado a 2.048; prefill hasta 1M sin recall | NIAH 0/15; teoría de números 0/24 | No disponible | GGUF nativo VIESI en Hugging Face |
| Qwen3-8B (profesor) | Aproximadamente 8 B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (`Qwen/Qwen3-8B`) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el profesor Qwen3-8B, del que este checkpoint deriva por destilación layerwise; no se han proporcionado métricas del profesor para comparar directamente. No hay otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Checkpoint no alineado: no es un asistente instruido; no ha recibido instruction tuning ni alineamiento de seguridad.
- No validado para despliegue, decisiones de alto riesgo, uso de herramientas no confiable, recuperación fiable en contexto largo ni demostraciones matemáticas.
- Recall nulo en contexto largo: 0/15 en NIAH a 4K, 32K y 128K; entradas más largas se procesan sin recuerdo preciso.
- Rendimiento matemático nulo en la suite evaluada: 0/24 en teoría de números con exact match estricto y decodificación greedy sin herramientas.
- Sanity check con 6 fallos sobre 10 casos (0 passed / 6 failed / 4 manual review / 0 execution errors).
- Pérdida y perplejidad en held-out desconocidas por fallo de descarga de WikiText-103.
- Sin datos de código en el mix de entrenamiento (0%), lo que limita cualquier uso en generación de código.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Compatibilidad de despliegue restringida: el GGUF es nativo de VIESI y no se ha establecido compatibilidad con llama.cpp, Ollama, Q4_K_M ni Q8_0; un repositorio de Hugging Face es distribución, no una garantía de carga por Transformers o endpoints gestionados.
- Los resultados históricos en RTX 4090 pertenecen a un modelo v0.3.6 distinto y no caracterizan este checkpoint.
- El resultado de prefill a 1M no establece una asignación de memoria plana para otras formas de carga ni recall significativo.
- La evidencia de reanudación indica que el entrenamiento continuó tras reanudar en el paso 6, pero no es una afirmación de paridad bit-exacta en H100.
- No se midieron A/B controlado de RH, puertas espectrales aprendidas, tasa de aprobación de pruebas Lean ni evaluaciones en cinco dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phgrouptechs/viesi-8b
- Repositorio fuente VIESI: https://github.com/hoang0650/viesi
- Modelo profesor Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
