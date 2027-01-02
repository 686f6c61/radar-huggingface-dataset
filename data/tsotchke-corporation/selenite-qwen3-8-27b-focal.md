# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal

## Resumen

Selenite-Qwen3.8-27B-Focal es un checkpoint multimodal cuantizado de Qwen/Qwen3.8-27B desarrollado por Tsotchke Corporation mediante su método GeoRefine Focal-E8. Ocupa 7,8548 GiB en disco (8,43 GB) repartidos en dos shards de safetensors, lo que supone una reducción del 84,82 % frente a los 51,75 GiB del padre en BF16 (≈2,43 bits por elemento sobre 27,78B elementos totales, incluyendo visión y cabeza MTP-1).

El checkpoint combina un backbone de lenguaje Focal-E8, 172 LoRAs residuales de rango 32, pesos de visión empaquetados sin pérdida con `GLC-UNI1` (333 tensores, fuente BF16) y una cabeza especulativa MTP-1 preservada. Se distribuye en calidad de research preview, entrenado solo por destilación (fase Round-2 OPD) sin la fase posterior de GRPO, y requiere para su despliegue vLLM 0.35.0 junto con `georefine-runtime` 3.9.1, que aporta los kernels CUDA precompilados para `sm_80`, `sm_86`, `sm_89`, `sm_90` y `sm_120` (solo `sm_120` verificado).

Su relevancia ahora radica en que acerca un multimodal de 27B a un tamaño de pesos inferior a 8 GiB, con 84,46 tok/s de decodificación a `B=1` y contexto de 2k en Blackwell, además de soportar ejecución local vía GGUF con `georefine-llamacpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8, base `Qwen/Qwen3.8-27B`) con backbone de lenguaje cuantizado Focal-E8, encoder de visión y cabeza MTP-1 |
| Parametros totales | 27,78B elementos en el checkpoint (visión y MTP-1 incluidos); 3.730.431.058 parámetros declarados en metadatos del Hub; padre BF16 de 27,36B normalizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; medido a 2k y 8k en las pruebas de servicio |
| Tipos de cuantizacion | Focal-E8 (~2,43 bits/elemento); 8-bit declarado en tags; versión GGUF aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards unificados: 4.500.130.777 B + 3.933.911.639 B, total 8,43 GB); GGUF disponible en release hermana |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen3.8-27B` y conserva su estructura multimodal image-text-to-text, añadiendo una cuantización Focal-E8 sobre el backbone de lenguaje, 172 adaptadores LoRA residuales de rango 32, pesos de visión empaquetados sin pérdida con `GLC-UNI1` a partir de fuente BF16 (333 tensores) y la cabeza especulativa MTP-1 con manifiesto SHA `ee2b2baf1902`. El tamaño en disco es de 7,8548 GiB (8.434.042.416 B), un 84,82 % menor que los 51,75 GiB del padre en BF16.

El entrenamiento se limita a destilación (Round-2 OPD), exportado antes de la fase separada de GRPO de Round-2; por tanto, no hay refuerzo en la versión publicada. El autor lo describe como *lossy*: frente al padre sobre 32.704 tokens, el acuerdo Top-1 es del 84,92 % frente al 75,95 % de Ternary-Bonsai-2.5-27B, y la KL forward renormalizada en caché top-64 es de 0,22919 (0,19914 en bruto). El resto de detalles de dataset y número de tokens de entrenamiento no está disponible.

## Capacidades

- Generación de texto e inferencia conversacional con pipeline `image-text-to-text`.
- Comprensión de imagen y texto combinados (multimodal visión-lenguaje), con pesos de visión en precisión BF16 empaquetados sin pérdida, aunque la salida final pasa por el backbone de lenguaje con pérdida.
- Razonamiento y matemáticas: en las evaluaciones del autor rinde en conjuntos de competición de matemáticas, aunque con más tokens generados y truncamientos frecuentes.
- Razonamiento tipo *thinking*: el panel distingue IFEval thinking y non-thinking; el modelo admite ambos modos.
- Decodificación especulativa mediante la cabeza MTP-1 preservada.
- Integración con tool calling y agentes: no disponible en la documentación publicada (el tag `conversational` está presente, pero no se documenta tool calling).
- Capacidades multilingües: no disponible.
- Servicio con vLLM 0.35.0 y `georefine-runtime` 3.9.1; también existe variante GGUF para `georefine-llamacpp`.

## Casos de uso

- Asistentes visuales de investigación en local: análisis de diagramas, capturas y documentación técnica en escritorio Linux con GPU Blackwell, aprovechando la reducción de peso a 8,43 GB en disco.
- Prototipado de pipelines imagen-texto con vLLM: servir preguntas sobre imágenes mediante el pipeline `image-text-to-text` y beneficio de la decodificación especulativa MTP-1 para latencias bajas a `B=1` (84,46 tok/s a 2k).
- Distilación y evaluación de compresión: uso como sujeto de estudio de fidelidad frente al padre Qwen3.8-27B en experimentos de cuantización (el autor publica el estudio `BONSAI25_FOCAL.md`).
- Despliegue en entornos sin acceso a modelos cerrados y con latencia controlada: vía GGUF en Apple Silicon mediante `georefine-llamacpp`, con variante `std VLM` de 8,677 GiB.
- Razonamiento de competición y matemáticas offline: para pruebas de investigación de agentes matemáticos, sabiendo que el modelo genera más tokens y trunca con más frecuencia.
- Servicio de QA multimodal a escala moderada: con `B=8` medido por el autor en Blackwell (TTFT y escalado en el grid de 6 celdas del README) y licencia Apache 2.0 que facilita el uso comercial.
- Investigación sobre capas de características raras (SAE): útil para estudios de interpretabilidad comparados con modelos ternarios, aunque ninguno supera la puerta 0,975 del autor.

## Benchmarks y rendimiento

Tabla comparativa con los datos del autor (semilla única, `n=1`) frente a Ternary-Bonsai-2.5-27B:

| Metrica | Focal | Bonsai 2.5 | Diferencia |
|---|---|---|---|
| Acuerdo Top-1 con el padre (32.704 tokens) | 84,92 % | 75,95 % | +8,97 pp |
| KL forward (top-64 en caché, renormalizada) | 0,22919 | no disponible | no comparable |
| KL forward (top-64 bruta) | 0,19914 | no disponible | no comparable |
| KL viva vocabulario completo | no disponible | 0,52967 | estimadores distintos |
| ChartQA-200 | +5 ítems, +2,50 pp | base | adelante (dentro de varianza semilla única) |
| IFEval non-thinking | +18 prompts, +3,33 pp | base | adelante |
| IFEval thinking | −3 prompts | base | detrás |
| MMLU-570 | −10 | base | detrás |
| GPQA Diamond | −10 | base | detrás |
| Matemáticas de competición | −3 a −8 por conjunto | base | detrás |
| SAE puerta 0,975 | 0/63 capas | 0/63 capas | ambos fallan |
| SAE mediana | 0,78686 | 0,78673 | empate |
| SAE media | 0,78134 | 0,79822 | peor |
| SAE mínimo | 0,60717 | 0,69666 | peor |
| SAE L64 | 0,44424 | 0,55186 | peor |
| Capas ganadas SAE | 23 de 63 | 40 de 63 | peor |

Rendimiento de servicio medido en RTX PRO 6000 Blackwell (96 GB), vLLM 0.35.0 stock con MTP-1 activado:

| Configuracion | Rendimiento |
|---|---|
| `B=1` decode, 2k, embed por defecto (10,65 GiB de pesos) | 84,46 tok/s |
| `B=1` decode, 2k, `GEOREFINE_COMPRESSED_EMBED=1` (8,87 GiB) | 79,54 tok/s |
| Mejor VRAM simulada en Blackwell, 8k | 14,54 GiB |
| Grid completo de 6 celdas | TTFT y escalado `B=8` publicados en el README, no reproducidos aquí |

## Requisitos de hardware

- VRAM mínima medida: 14,54 GiB con contexto de 8k bajo límite de memoria simulado en Blackwell; el tamaño en disco (7,8548 GiB) no equivale al consumo en GPU.
- GPU verificada: NVIDIA RTX PRO 6000 Blackwell (96 GB, driver 580.196.07, CUDA 13). Las RTX 3090, 4090 y 5090 de 12–24 GB no están validadas de extremo a extremo.
- Kernels CUDA precompilados para `sm_80`, `sm_86`, `sm_89`, `sm_90` y `sm_120`; solo `sm_120` probado en este release.
- Despliegue: `vLLM 0.35.0` + `georefine-runtime==3.9.1` (rueda Linux x86-64 ELF binaria) en Linux x86-64 con Python 3.12.3; para macOS/Apple Silicon, la variante GGUF (7,634 GiB base / 8,677 GiB std VLM) con `georefine-llamacpp`.
- Throughput verificado: 84,46 tok/s a `B=1` y 2k; no hay cifras publicadas de latencia TTFT en el fragmento disponible.
- Tamaño del repositorio en el Hub: 16,8 GB (incluye más que los dos shards de pesos).

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Focal | ~27,78B elementos (3,73B en metadatos Hub) | 7,8548 GiB (2 shards, safetensors) | no disponible; medido a 2k–8k | Apache 2.0 | Focal-E8, destilación sin RL, MTP-1, visión `GLC-UNI1` |
| Ternary-Bonsai-2.5-27B (`PTQ1_0-mtp` / `Q2_0`) | 27B | 6,39 GiB (`PTQ1_0`, ≤32k) / 7,15 GiB (`Q2_0` texto, 63,5k) | ≤32k o 63,5k según variante | no disponible | Referencia del autor; Top-1 75,95 %, KL 0,52967 |
| Selenite-Qwen3.8-27B-Abliterated-Focal | 27B | 7,8910 GiB | no disponible | Apache 2.0 | Variante hermana con SVD rank-16 MPOA de 5 etapas |
| Qwen/Qwen3.8-27B (padre BF16) | 27B | 51,75 GiB | no disponible | Apache 2.0 (según base) | Referencia de fidelidad; sin cuantizar |

## Limitaciones y advertencias

- Cuantización con pérdida (*lossy*): la fidelidad Top-1 frente al padre es del 84,92 %; el backbone de lenguaje comprimido afecta también a las salidas multimodales pese a que los pesos de visión estén empaquetados sin pérdida.
- Entrenado solo por destilación (Round-2 OPD), sin fase de RL (GRPO); la precisión en razonamiento y matemáticas queda por detrás de la referencia ternaria en MMLU-570, GPQA Diamond y matemáticas de competición.
- En tareas matemáticas duras genera cerca del doble de tokens, alcanza los límites de finalización con más frecuencia y algunas trazas truncadas terminan en bucles de repetición; en el arnés de evaluación no se fijó `presence_penalty`.
- Todos los resultados comparativos son de semilla única (`n=1`); las diferencias positivas en ChartQA-200 e IFEval non-thinking caen dentro de la varianza esperada.
- Riesgo de alucinación no cuantificado en la documentación; no hay datos de idiomas soportados ni de sesgos conocidos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo se publica como research preview y sin garantías de estabilidad.
- Requiere kernel propietario `georefine-runtime` 3.9.1 (rueda binaria); no funciona con vLLM ni llama.cpp estándar sin ese runtime. Solo `sm_120` está validado.
- El consumo real de VRAM (14,54 GiB a 8k) excede el tamaño en disco (7,8548 GiB); las GPUs consumer de 12–24 GB no están verificadas.
- Idiomas: no disponibles en la ficha, por lo que el soporte multilingüe real es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección Selenite-Qwen3.8-27B-Focal: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-focal-6b3813e4127ebc96c61b6a05
- Hermano Abliterated-Focal: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Focal
- Hermano GGUF: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal-GGUF
- Sitio de Tsotchke Corporation: https://tsotchke.org
- Estudio de fidelidad Bonsai: https://github.com/Tsotchke-Corporation/bonsai-fidelity-study/blob/main/BONSAI25_FOCAL.md
- Repo GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
- Repo georefine-llamacpp: https://github.com/Tsotchke-Corporation/georefine-llamacpp
