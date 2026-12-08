# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8-block es un modelo borrador (draft model) de decodificación especulativa, no un modelo generativo autónomo. Lo publica RedHatAI como una edición cuantizada en FP8 por bloques del borrador BF16 Inkling-2-Mini-speculator.dflash2, y está diseñado para emparejarse con el verificador thinkingmachines/Inkling-2-Mini. Su función es proponer tokens candidatos que el verificador valida en paralelo, acelerando la inferencia sin alterar la distribución de salida del modelo grande.

Técnicamente es una red pequeña de 385.836.132 parámetros (unos 386 millones) con tres capas decodificadoras y atención deslizante de 1.024 tokens. Emplea la técnica DFlash2 con bloques de borrador de tamaño 8 y muestreo por ancla. La cuantización FP8 E4M3 en bloques de 128×128 reduce el archivo de pesos a 497.445.368 bytes, un 35,5 % menos que la versión BF16.

Su relevancia es operativa: permite desplegar decodificación especulativa con un borrador que ocupa muy poca VRAM y mantiene una longitud de aceptación prácticamente idéntica a la del borrador BF16 (3,234 frente a 3,226 en SPEED-Bench), lo que se traduce en mejoras de throughput de hasta 2,8× frente al verificador sin borrador en concurrencia 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con 3 capas y atención deslizante de 1.024 tokens (borrador de decodificación especulativa DFlash2) |
| Parametros totales | 385.836.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atención deslizante de 1.024 tokens en el borrador; el contexto efectivo lo determina el verificador (hasta 32.768 tokens en la configuración de servicio) |
| Tipos de cuantizacion | FP8 E4M3 en bloques de 128×128 con grupos de activación FP8 dinámicos de 128; componentes en BF16: selector de candidatos, proyecciones de convolución y normalización |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; el código de configuración de Speculators incluido se rige por Apache 2.0 |
| Formato de pesos | safetensors (archivo de 497.445.368 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador de tres capas decodificadoras con atención deslizante de 1.024 tokens. Captura estados ocultos del verificador en los identificadores `[0, 41, 42, 47, 48]` y genera propuestas en bloques de tamaño 8 mediante muestreo por ancla. La cuantización aplica FP8 E4M3 a los pesos en bloques de 128×128 y FP8 dinámico a las activaciones en grupos de 128, afectando a las proyecciones de atención, MLP y a la proyección de entrada de estados ocultos del verificador. El selector de candidatos, las proyecciones de convolución y las normalizaciones permanecen en BF16.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la propia integración DFlash2: el borrador propone varios tokens por paso y el verificador los acepta o rechaza con muestreo de rechazo estándar, permitiendo verificación adaptativa (desactivada en las evaluaciones reportadas). El repositorio incluye un manifiesto de cuantización con los hashes del checkpoint y los nombres de los tensores FP8.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa; no genera texto de forma autónoma.
- Aceleración de inferencia del verificador Inkling-2-Mini en tareas de código, matemáticas, razonamiento, QA, RAG, resumen, escritura, roleplay, multilingüe y STEM.
- Soporte de contexto largo: evaluado en peticiones MRCR de 8 agujas desde 4K hasta más de 1M de tokens, con longitud de aceptación agrupada de 4,521.
- Compatibilidad con vLLM mediante el método `dflash` y cuantización `compressed-tensors`.
- Muestreo probabilístico del borrador y muestreo de rechazo estándar configurables.
- Soporte de verificación adaptativa (parámetro `enable_adaptive_verification`), aunque desactivada en las pruebas publicadas.
- No dispone de tool calling, visión, audio ni modo de razonamiento propios; esas capacidades residen en el verificador.

## Casos de uso

- Servicio de inferencia de alto throughput: desplegar Inkling-2-Mini con este borrador en vLLM permite multiplicar por hasta 2,8× el throughput frente al verificador solo en concurrencia 1 y por 1,7-1,9× en concurrencias de 32 a 128, según los datos de AIPerf.
- Reducción de latencia interactiva: en aplicaciones de chat con salidas de 2.048 tokens, la decodificación especulativa recorta el tiempo por token percibido por el usuario sin cambiar la distribución de salida del verificador.
- Procesamiento de documentos largos: con longitudes de aceptación superiores a 4,5 en prompts de 64K a más de 1M tokens (MRCR), es adecuado para resumen y RAG sobre corpus extensos servidos con el verificador.
- Generación de código en pipelines: las categorías de coding y HumanEval muestran aceptación de 3,951 y throughput estable, útil en asistentes de código y generación de tests automatizados.
- Razonamiento matemático por lotes: con aceptación de 4,870 en matemáticas (SPEED-Bench) y curvas GSM8K/Math500 publicadas, encaja en servicios de resolución de problemas matemáticos a gran escala.
- Optimización de costes en clústeres H100: al ocupar menos de 0,5 GB de pesos, el borrador deja prácticamente intacta la VRAM disponible para el verificador y el KV cache, permitiendo mayor `max-num-seqs`.
- Evaluación comparativa de borradores: sirve como referencia para medir el impacto de la cuantización FP8 en la longitud de aceptación frente al borrador BF16 en entornos de investigación.

## Benchmarks y rendimiento

Longitud de aceptación agrupada en SPEED-Bench (930 peticiones emparejadas, 8 propuestas, temperatura 1,0, esfuerzo de razonamiento máximo, tope de 4.096 tokens de salida):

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
| **Overall** | 930 | 3,226 | 3,234 |

Longitud de aceptación agrupada en MRCR de 8 agujas (800 peticiones emparejadas, tensor parallel 4 en H100):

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
| Above 1M | 27 | 4,520 | 4,606 |
| **Overall** | 800 | 4,481 | 4,521 |

Ratios de throughput agregado (media geométrica sobre seis datasets, salidas fijas de 2.048 tokens, una H100, 7 propuestas por paso):

| Concurrencia | FP8-block vs BF16 DFlash2 | FP8-block vs solo verificador |
|---|---:|---:|
| 1 | 1,055× | 2,817× |
| 8 | 0,949× | 2,108× |
| 16 | 0,939× | 1,950× |
| 32 | 1,046× | 1,894× |
| 64 | 0,991× | 1,694× |
| 128 | 1,026× | 1,767× |

## Requisitos de hardware

- VRAM para el borrador: aproximadamente 0,5 GB de pesos en FP8; el consumo real incluye estados de activación y buffers del motor de decodificación especulativa.
- El grueso de la VRAM lo consume el verificador Inkling-2-Mini; la configuración de referencia usa `--gpu-memory-utilization 0.88` sobre una H100.
- GPU validadas: NVIDIA H100 (una GPU para throughput e interactividad; tensor parallel 4 para contexto largo).
- No se han publicado pruebas en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue: vLLM con soporte de Inkling-2-Mini, DFlash2 y FP8 por bloques de compressed-tensors. Versión evaluada: `0.34.1rc1.dev58+gba4b266df`, con AIPerf `0.13.0`.
- Configuración de servicio recomendada: `--max-model-len 32768`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `num_speculative_tokens` 7 (throughput) u 8 (aceptación), `draft_sample_method` probabilístico y `rejection_sample_method` estándar.
- Latencia y throughput: los ratios frente al verificador solo van de 1,694× a 2,817× según concurrencia; el borrador FP8 no supera de forma consistente al BF16 (ratios entre 0,939× y 1,055×).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto del borrador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2-FP8-block (este) | 385,8 M | FP8 E4M3 por bloques | atención deslizante 1.024 | no disponible | Hugging Face, 0 descargas |
| Inkling-2-Mini-speculator.dflash2 (BF16) | no disponible | BF16 | atención deslizante 1.024 | no disponible | Hugging Face |
| Verificador Inkling-2-Mini (thinkingmachines) | no disponible | no disponible | 32.768 en configuración de servicio | no disponible | Hugging Face |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma ni produce respuestas válidas sin el verificador Inkling-2-Mini.
- Requiere una build de vLLM con soporte específico de Inkling-2-Mini, DFlash2 y FP8 por bloques de compressed-tensors; otras versiones o motores (llama.cpp, Ollama, TGI) no están soportados según la información disponible.
- La cuantización FP8 degrada ligeramente la aceptación en matemáticas (5,144 a 4,870) y QA (3,146 a 3,056), y no aporta mejoras de throughput claras frente al BF16 en concurrencias de 8 y 16 (0,949× y 0,939×).
- La licencia no está declarada en la model card; solo el código de configuración de Speculators se cubre con Apache 2.0. Verificar condiciones antes de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados; al heredar el comportamiento del verificador, los sesgos de este se trasladan a la salida final.
- El rendimiento reportado se midió con ajustes concretos (verificación adaptativa y prefix caching desactivados); variaciones en estos parámetros pueden alterar la longitud de aceptación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block
- Borrador base BF16: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Manifiesto de cuantización: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/quantization-manifest.json
- Licencia Apache 2.0 de Speculators: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/licenses/Speculators-Apache-2.0.txt
- Gráficas de throughput: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/tree/main/eval
- CSV de throughput: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block/blob/main/eval/throughput-2048.csv
