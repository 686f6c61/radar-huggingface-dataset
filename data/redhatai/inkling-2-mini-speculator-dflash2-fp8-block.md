# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block

## Resumen

Inkling 2 Mini DFlash2 FP8-block es un modelo borrador (drafter) para decodificación especulativa, publicado por RedHatAI como una edición cuantizada del Inkling 2 Mini BF16 DFlash2. No es un modelo de lenguaje autónomo: se acopla como proponente al verificador Inkling 2 Mini de Thinking Machines y acelera la generación al proponer bloques de tokens que el verificador acepta o rechaza. Con 385,8 millones de parámetros y un archivo de pesos de 497.445.368 bytes, su función es reducir el coste por token generado sin alterar la distribución de salida del modelo verificado.

La arquitectura del borrador consta de tres capas decoder con atención deslizante de 1.024 tokens y un bloque de borrador de tamaño 8 con muestreo de ancla (anchor sampling). Captura los estados ocultos del verificador en los índices `[0, 41, 42, 47, 48]`, que alimentan una proyección de entrada específica. La cuantización aplica FP8 E4M3 a los pesos en bloques de 128×128 y grupos dinámicos de activación FP8 de 128, mientras que el selector de candidatos, las proyecciones de convolución y las normalizaciones permanecen en BF16.

La relevancia de esta ficha es práctica: es una pieza de infraestructura para servir Inkling 2 Mini con vLLM, con soporte de compressed-tensors block FP8, y la model card documenta métricas de aceptación y throughput sobre H100. El resultado declarado es una reducción del 35,5 % en tamaño de pesos frente a BF16 con una longitud de aceptación agregada prácticamente idéntica (3,234 frente a 3,226 en SPEED-Bench).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash2: 3 capas decoder con atención deslizante de 1.024 tokens |
| Parámetros totales | 385.836.132 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el verificador se sirve con `--max-model-len 32768` en el ejemplo de la model card |
| Tipos de cuantización | FP8 E4M3 en bloques 128×128 (pesos), activaciones FP8 dinámicas en grupos de 128; componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en los metadatos del repositorio; el código de configuración de Speculators incluido se rige por Apache 2.0 |
| Formato de pesos | safetensors (archivo de 497.445.368 bytes) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa, no un transformer generativo completo. Su diseño DFlash2 emplea tres capas decoder con atención deslizante limitada a 1.024 tokens, lo que mantiene bajo el coste por paso de borrador. Propone bloques de 8 tokens mediante muestreo de ancla y consume los estados ocultos del verificador en los índices `[0, 41, 42, 47, 48]` a través de una proyección de entrada cuantizada en FP8. La selección de candidatos, las proyecciones de convolución y las normalizaciones se mantienen en BF16 para preservar estabilidad numérica.

La cuantización es de tipo block FP8: pesos E4M3 en bloques de 128×128 y activaciones FP8 con grupos dinámicos de 128, aplicada a las proyecciones de atención, MLP y a la proyección de entrada de estados ocultos del verificador. El repositorio incluye un manifiesto de cuantización con hashes del checkpoint y nombres de tensores FP8. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el borrador.

## Capacidades

- Generación de propuestas especulativas de tokens para el verificador Inkling 2 Mini, con bloques de tamaño 8 y muestreo de ancla.
- Muestreo probabilístico del borrador (`draft_sample_method: probabilistic`) y rechazo estándar (`rejection_sample_method: standard`).
- Compatibilidad con verificación adaptativa, desactivada en la configuración de referencia (`enable_adaptive_verification: false`).
- Integración con vLLM mediante compressed-tensors block FP8 y el método `dflash` de decodificación especulativa.
- Métricas por petición de decodificación especulativa (`--per-request-spec-decode-metrics summary`).
- No es un modelo conversacional ni soporta tool calling, agentes o visión por sí mismo; hereda las capacidades del verificador al que acompaña.

## Casos de uso

- Servicio de Inkling 2 Mini en producción con vLLM: el borrador se configura en `--speculative-config` junto al verificador para reducir el coste por token en despliegues de chat e inferencia general.
- Aceleración de cargas de razonamiento: en SPEED-Bench, la categoría Reasoning con 190 peticiones alcanza una longitud de aceptación de 3,321, lo que indica que el borrador propone secuencias que el verificador acepta con frecuencia en tareas de cadena de pensamiento.
- Generación de código en pipelines: la categoría Coding (89 peticiones) registra 3,951 de aceptación, adecuada para asistentes de código donde se prioriza el throughput con salidas de 2.048 tokens.
- Procesamiento de documentos largos y RAG: la aceptación en RAG (3,721 en 105 peticiones) y en contextos de 512K a 1M tokens (4,583) permite servir recuperación aumentada con ventanas extensas sin penalización apreciable frente a BF16.
- Reducción de huella de memoria en GPUs: el archivo de pesos es un 35,5 % menor que BF16, lo que libera VRAM para el verificador o para el KV cache en el mismo dispositivo.
- Evaluación comparativa de cuantizaciones: el manifiesto de cuantización y las tablas de aceptación permiten reproducir la comparación BF16 frente a FP8-block en entornos de investigación.
- Despliegue multi-GPU con tensor parallelism: la model card reporta 800 peticiones MRCR de 8 agujas con tensor parallel size 4 en H100 sin errores, útil para servir contextos de hasta más de 1M tokens.

## Benchmarks y rendimiento

Longitud de aceptación agrupada en SPEED-Bench (930 peticiones emparejadas, 8 propuestas, temperatura 1,0, sin verificación adaptativa ni prefix caching):

| Categoría | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| Coding | 89 | 3,959 | 3,951 |
| Humanities | 16 | 2,682 | 2,678 |
| Math | 36 | 5,144 | 4,870 |
| Multilingual | 80 | 3,244 | 3,239 |
| QA | 80 | 3,146 | 3,056 |
| RAG | 105 | 3,710 | 3,721 |
| Reasoning | 190 | 3,291 | 3,321 |
| Roleplay | 158 | 2,690 | 2,685 |
| STEM | 12 | 2,921 | 2,911 |
| Summarization | 80 | 3,805 | 3,854 |
| Writing | 84 | 2,882 | 2,928 |
| **Total** | 930 | 3,226 | 3,234 |

Longitud de aceptación en contexto largo (MRCR, 8 agujas, 800 peticiones emparejadas, tensor parallel 4):

| Longitud de prompt | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K–8K | 89 | 4,225 | 4,190 |
| 8K–16K | 89 | 4,225 | 4,224 |
| 16K–32K | 101 | 4,279 | 4,185 |
| 32K–64K | 97 | 4,475 | 4,519 |
| 64K–128K | 109 | 4,671 | 4,663 |
| 128K–256K | 98 | 4,748 | 4,839 |
| 256K–512K | 98 | 4,558 | 4,828 |
| 512K–1M | 92 | 4,530 | 4,583 |
| Más de 1M | 27 | 4,520 | 4,606 |
| **Total** | 800 | 4,481 | 4,521 |

La model card incluye además gráficas de throughput e interactividad para SPEED-Bench Coding, MT-Bench, GSM8K, HumanEval, MBPP y Math500, con salidas fijas de 2.048 tokens y siete propuestas por paso en una única H100, pero no se ofrecen los valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: el archivo de pesos ocupa 497.445.368 bytes (aproximadamente 0,46 GB), por lo que en FP8-block el borrador cabe holgadamente en cualquier GPU moderna; el grueso de la VRAM lo consume el verificador Inkling 2 Mini.
- GPU de referencia en la model card: NVIDIA H100, con tensor parallel size 1 para throughput y tensor parallel size 4 para las pruebas de contexto largo.
- GPU de consumo: el borrador por sí solo cabría en GPUs consumer, pero el verificador Inkling 2 Mini condiciona el requisito real; no se dispone de datos de despliegue en consumer para el conjunto.
- Despliegue: vLLM con soporte de Inkling 2 Mini, DFlash2 y compressed-tensors block FP8; versión evaluada `0.34.1rc1.dev58+gba4b266df` con AIPerf `0.13.0`.
- Parámetros de servicio del ejemplo: `--tensor-parallel-size 1`, `--max-model-len 32768`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.88`, `num_speculative_tokens` 7 para throughput y 8 para aceptación.
- Throughput y latencia: no se publican cifras numéricas en el texto disponible; solo gráficas enlazadas y un CSV de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block | 385,8 M | no disponible (atención deslizante de 1.024 tokens) | FP8 block + BF16 parcial | no disponible | Hugging Face, 611 descargas |
| RedHatAI/Inkling-2-Mini-speculator.dflash2 (BF16) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini (verificador) | no disponible | 32.768 en el ejemplo de servicio | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros borradores especulativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el verificador Inkling 2 Mini y una build de vLLM con soporte de DFlash2 y compressed-tensors block FP8; sin ellos no produce salidas utilizables.
- La licencia no está declarada en los metadatos del repositorio; solo el código de configuración de Speculators incluido se declara bajo Apache 2.0. Verificar la licencia antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación del borrador; la calidad final depende del verificador.
- La cuantización FP8 introduce una ligera pérdida de aceptación en algunas categorías: Math baja de 5,144 a 4,870 y QA de 3,146 a 3,056, aunque la media agregada mejora ligeramente.
- Las métricas de throughput solo están disponibles como gráficas y CSV enlazados, sin cifras textuales en la model card.
- La configuración de referencia desactiva la verificación adaptativa y el prefix caching, lo que puede no reflejar el rendimiento en despliegues con caché activada.
- El tamaño de bloque de 8 propuestas y el límite de atención deslizante de 1.024 tokens condicionan el comportamiento en secuencias muy largas; las pruebas de contexto largo usan tensor parallel 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block
- Modelo base BF16: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Manifiesto de cuantización: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/quantization-manifest.json
- Licencia Apache 2.0 de Speculators: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/licenses/Speculators-Apache-2.0.txt
- Gráficas de throughput: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/tree/main/eval
- CSV de throughput: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/eval/throughput-2048.csv
- Gráficas interactivas AIPerf: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/eval/throughput-2048-aiperf.html
