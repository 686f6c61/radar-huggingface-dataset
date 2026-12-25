# nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4

## Resumen

Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4 es una superposición delta cuantizada del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario nh567 y construida sobre la cuantización AutoRound de Intel (Intel/Qwen3.8-Flash-Next-W4A16-AutoRound). El repositorio no contiene el modelo completo, sino los artefactos modificados que deben combinarse con dos shards BF16 del modelo base; el pipeline declarado es image-text-to-text y la librería de despliegue es vLLM.

La relevancia de esta ficha está en su objetivo de ingeniería: reducir la huella de memoria de un modelo multimodal de gran tamaño para servirlo con 128K de contexto en una única GPU de 80 GB, con 67,80 GiB de VRAM cargados y sin offload de expertos por PCIe. Para ello combina cuantización W4A16 en los expertos de draft MTP (3,47 GiB ahorrados), W8A16 con GPTQ calibrado por Cholesky en las proyecciones de atención GatedDeltaNet y QSA (2,43 GiB ahorrados) y una tabla N-gram de 51.200 millones de parámetros que puede residir en host RAM o en NVMe.

El resultado declarado por el autor es una precisión prácticamente idéntica al W4A16 de Intel sin tocar la atención (86,94 % frente a 86,90 % en 8 benchmarks oficiales, N = 2.343, p = 1,0000) y un rendimiento de 136,5 tok/s con batch 1 y 349,5 tok/s con batch 8 sobre una A100 80GB PCIe. Se trata de un artefacto muy especializado, orientado a operadores que ya tienen el modelo base y necesitan maximizar el contexto servible por GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida multimodal con GatedDeltaNet (state-space) y QSA (atención), más expertos MTP para decodificación especulativa; familia Qwen3.8-Flash-Next |
| Parámetros totales | No disponible (la tabla N-gram incorporada declara 51.200 millones de parámetros) |
| Parámetros activos | No disponible (el modelo base emplea expertos enrutados y expertos draft MTP; el número exacto no se indica) |
| Longitud de contexto | 128.000 tokens (128K), con 0 truncamientos en la evaluación emparejada declarada |
| Tipos de cuantización | W4A16 (grupo 128, simétrico, 25 puntos en rango [-8, +7]) en expertos MTP; W8A16 GPTQ Cholesky (grupo 128, escalas en bfloat16) en proyecciones GatedDeltaNet y QSA; FP8 y NVFP4 opcionales solo para la tabla N-gram; capas visuales, gates, indexer, shared_expert, embed_tokens y lm_head en 16/32 bits |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (delta overlay; requiere el modelo base para su ensamblaje) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer híbrido multimodal de la familia Qwen3.8-Flash-Next: combina capas GatedDeltaNet (atención lineal con compuertas de decaimiento tipo state-space) con capas QSA de atención, e incorpora un módulo de predicción multi-token (MTP) con 512 expertos enrutados que actúa como draft para decodificación especulativa de tres tokens. La ruta visual se mantiene en precisión de 16 bits. El repositorio es un delta: debe ensamblarse con los shards BF16 model-00016-of-00017.safetensors y model-00017-of-00017.safetensors de Intel/Qwen3.8-Flash-Next-W4A16-AutoRound (revisión 4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897, 162,9 GiB en total), lo que ahorra 72,2 GiB respecto a la descarga completa del upstream.

El entrenamiento o ajuste asociado a este delta es de cuantización, no de preentrenamiento. La calibración de las proyecciones de atención se realizó con GPTQ simétrico mediante Cholesky sobre 256 muestras multimodales públicas deduplicadas del split train, con escalas redondeadas a bfloat16 y una SNR media de capa de 50,42 dB en held-out. Los 512 expertos MTP se cuantizaron con búsqueda MSE de 25 puntos y alcanzan 19,23 dB de SNR de pesos y una tasa de aceptación de codificación del 54,0 %. La tabla N-gram de 51.200 millones de parámetros puede servirse en BF16 (95,4 GiB), en FP8 (47,7 GiB) o en NVFP4 (26,8 GiB), o residir en NVMe con disk_offload; el modo FP8 usa el mismo layout F8_E4M3 que Qwen/Qwen3.8-Flash-Next-FP8 (amax/448). Se recomienda ejecutar con mamba-ssm-cache-dtype float32 para los estados SSM.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, con soporte de imágenes y de vídeo (la evaluación incluye la tarea Video MP4 Temporal).
- Razonamiento de largo alcance: evaluado en RULER 32K/64K/112K con 0 truncamientos a 128K de ventana.
- Uso de herramientas y function calling: evaluado en BFCL v4 Live (76 ítems).
- Seguimiento de instrucciones: evaluado en IFBench (50 ítems).
- Razonamiento científico y matemático: GPQA Diamond (40 ítems) y AIME 2026 (30 ítems).
- Generación de código: LiveCodeBench v6 (40 ítems).
- Comprensión de documentos largos: LongBench-v2 short (30 ítems).
- Decodificación especulativa nativa mediante expertos MTP cuantizados a 4 bits (MTP-3, tres tokens por paso de draft).
- Modos de esfuerzo de razonamiento configurables (medium y xhigh en la evaluación declarada).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio multimodal interactivo en una sola A100 80GB: el delta permite cargar 67,80 GiB con 135.971–143.321 tokens de caché KV en GPU, lo que habilita conversaciones multi-turno con imágenes y contexto de hasta 128K sin offload de expertos por PCIe.
- Atención al cliente con documentos e imágenes adjuntas: con 128K de ventana y 0 truncamientos verificados en RULER hasta 112K, el modelo puede analizar contratos, capturas o informes extensos en una única pasada.
- Agentes con function calling en producción: el soporte de BFCL v4 Live y el modo xhigh permiten cadenas de llamadas a herramientas con varios pasos, y el MTP-3 eleva el throughput a 349,5 tok/s con batch 8.
- Asistentes de programación con contexto de repositorio: LiveCodeBench v6 y la ventana de 112K+ lo hacen apto para revisión de código y generación en pipelines de CI/CD con contexto de múltiples ficheros.
- Análisis de vídeo y series temporales visuales: la ruta visual se conserva en 16 bits y la evaluación incluye Video MP4 Temporal, por lo que sirve para inspección de metraje o vigilancia con descripciones temporales.
- Evaluación científica y matemática asistida: GPQA Diamond y AIME 2026 forman parte del conjunto evaluado, lo que lo hace utilizable en tutoría técnica y verificación de derivaciones.
- Despliegue con presupuesto de RAM ajustado: en hosts de 64–96 GiB con NVMe, la tabla N-gram en SSD mantiene exactamente la misma precisión (84,31 % en el subconjunto de 306 ítems) con solo 40,9 GiB de RAM de contenedor.

## Benchmarks y rendimiento

Evaluación emparejada declarada por el autor bajo EvalScope, escala 0–100 %, ventana de 128K y 0 truncamientos:

| Conjunto | Este modelo (GDN8Calib) | Intel W4A16 sin tocar atención | Diferencia | McNemar p |
|---|---:|---:|---:|---:|
| 8 benchmarks oficiales completos (xhigh, N = 2.343) | 86,94 % | 86,90 % | +0,04 pp (IC 95 % [-1,03, +1,12]) | 1,0000 |
| Subconjunto pareado de 306 ítems (BF16) | 258/306 (84,31 %) | — | — | baseline |
| Subconjunto pareado de 306 ítems (FP8) | 251/306 (82,03 %) | — | — | 0,3105 |
| Subconjunto pareado de 306 ítems (NVFP4) | 256/306 (83,66 %) | — | — | 0,8450 |

El subconjunto de 306 ítems cubre BFCL v4 Live (76), IFBench (50), GPQA Diamond (40), LiveCodeBench v6 (40) y AIME 2026 (30) en modo medium, más RULER 32K/64K/112K (36), LongBench-v2 short (30) y Video MP4 Temporal (4) en modo xhigh.

Rendimiento y perplejidad medidos en 1 × NVIDIA A100 80GB PCIe con vLLM v0.35.0 y 0 GiB de offload de expertos:

| Modo de tabla N-gram | RAM de contenedor | Tokens KV en GPU | bs=1 (tok/s) | bs=8 (tok/s) | PPL 80K | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|
| BF16 por defecto (cpu_offload) | 266,6 GiB | 135.971 | 136,5 | 349,5 | 3,5101 | baseline |
| FP8 opcional | 170,2 GiB | 139.646 | 150,0 | 367,4 | 3,5117 | +0,04 % |
| NVFP4 local | 93,5 GiB | 140.871 | 145,1 | 365,8 | 3,5262 | +0,46 % |
| BF16 en SSD (disk_offload) | 40,9 GiB | 143.321 | 131,7 | 340,1 | 3,5101 | 0,00 % |

La PPL de 80K se calcula sobre 191.902 tokens, con 96,18 % de acuerdo top-1 para FP8 y 95,31 % para NVFP4. La latencia media por paso de decodificación es prácticamente idéntica entre BF16 y FP8 (16,48 frente a 16,49 ms/paso con bs=1; 25,58 frente a 25,98 ms/paso con bs=8); las diferencias de tok/s brutos atribuidas a FP8 y NVFP4 proceden de la varianza de aceptación de MTP-3 en ejecuciones individuales (45,4 % a 54,2 % con bs=1). En el lote de 20 prompts medium, con 90–91 % de aceptación, FP8 queda ligeramente por debajo de BF16 (619,9 frente a 635,7 tok/s con bs=8). La compresión de la tabla reduce la RAM de host sin acelerar el paso de decodificación.

## Requisitos de hardware

- VRAM: 67,80 GiB cargados en el arranque, de los cuales 7,10–7,33 GiB corresponden a 135.971–143.321 tokens de caché KV en GPU; encaja en una A100 80GB con 79,25 GiB de VRAM utilizable sin overflow.
- GPU recomendadas: NVIDIA A100 80GB PCIe es la plataforma de referencia medida. No se indica compatibilidad probada con H100, H200 ni GPUs consumer en el material proporcionado.
- GPU de consumo: no disponible; con 67,80 GiB de VRAM cargada y una tabla N-gram de 51.200 millones de parámetros, no cabe en tarjetas de 24–48 GB en la configuración declarada.
- Host RAM: cuatro niveles verificados, 40,9 GiB (tabla BF16 en NVMe con disk_offload y lazy), 93,5 GiB (tabla NVFP4), 170,2 GiB (tabla FP8) y 266,6 GiB (tabla BF16 + 128 GiB de KV en host). La tabla de precisión de 2.725 evaluaciones se declaró con un mínimo de 262 GiB de RAM de host o 64–96 GiB de NVMe.
- Almacenamiento: 122,4 GB para este delta, más los shards BF16 del modelo base salvo los dos shards incluidos en el delta; descarga total de 162,9 GiB si se parte del upstream completo.
- Opciones de despliegue: vLLM (v0.35.0 en las mediciones), con Marlin para los kernels W4A16 y mamba-ssm-cache-dtype float32; soporte de cuantización AutoRound/GPTQ. No se mencionan llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia y throughput: 16,48 ms por paso de decodificación con bs=1 y 25,58 ms con bs=8; 136,5 tok/s con bs=1 y 349,5 tok/s con bs=8 en el modo BF16 con tabla en host RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión declarada | Licencia | Notas de disponibilidad |
|---|---|---|---|---|---|
| nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4 | No disponible (tabla N-gram de 51,2 B) | 128K | 86,94 % en 8 benchmarks oficiales (N = 2.343) | qwen-community-1.0 | Delta de 122,4 GB; requiere el modelo base de Intel |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | No disponible | 128K | 86,90 % en el mismo conjunto (baseline) | qwen-community-1.0 | Modelo base completo, 162,9 GiB |
| Qwen/Qwen3.8-Flash-Next-FP8 | No disponible | No disponible | No disponible | qwen-community-1.0 | Referenciado por el layout F8_E4M3 de la tabla N-gram |
| Qwen/Qwen3.8-Flash-Next (BF16) | No disponible | No disponible | No disponible en esta ficha | qwen-community-1.0 | Modelo de referencia de la familia |

No se dispone de datos de benchmark públicos de las variantes FP8 ni BF16 en la información proporcionada, por lo que la comparación de rendimiento se limita al par evaluado por el autor.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: es un delta de cuantización que depende de los shards BF16 concretos de Intel/Qwen3.8-Flash-Next-W4A16-AutoRound en la revisión 4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897; usar otra revisión puede romper el ensamblaje.
- La licencia qwen-community-1.0 es una licencia comunitaria con condiciones propias distintas de Apache 2.0 o MIT; el uso comercial y la redistribución están sujetos al texto de la licencia enlazado en el modelo base.
- El requisito de memoria de host es elevado: 266,6 GiB con tabla BF16 o 170,2 GiB con la tabla FP8 opcional; con 40,9 GiB de RAM solo es viable mediante disk_offload sobre NVMe, con el rendimiento asociado (131,7 tok/s con bs=1).
- La tabla N-gram comprimida a NVFP4 incrementa la perplejidad un 0,46 % y reduce el acierto en el subconjunto de 306 ítems un 0,65 pp (256 frente a 258 correctos); la variante FP8 baja 2,28 pp (251 correctos), aunque con p = 0,3105 no significativa.
- Las ganancias de tok/s con FP8 y NVFP4 no se sostienen en lotes mayores (619,9 frente a 635,7 tok/s con bs=8 en el lote medium de 20 prompts) y proceden en parte de la varianza de aceptación de MTP-3.
- No hay información sobre idiomas soportados; no debe asumirse cobertura multilingüe más allá de los datos de evaluación disponibles.
- Riesgo de alucinación no medido: no hay evaluación de factualidad ni de tasas de error en los datos proporcionados.
- La evaluación de precisión es autoinformada por el autor del repositorio y se centra en comparar contra el W4A16 de Intel, no contra el modelo BF16 completo; no es una evaluación independiente.
- Compatibilidad de hardware no declarada fuera de la A100 80GB PCIe con vLLM v0.35.0; en particular, no se especifican otros modelos de GPU ni versiones anteriores de vLLM.

## Enlaces

- https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
- https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- https://github.com/walle2077/qwen38-flash-quant
- https://modelscope.cn/models/QoHpKY/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
