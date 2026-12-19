# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw es una cuantización de precisión mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario precisit. El modelo original es un vision-language de 29,78B parámetros con arquitectura transformer densa, ventana de contexto de 1M tokens y un codificador visual ViT-G/14 de 50 capas. Esta variante comprime el checkpoint BF16 de 55,46 GiB hasta 12,50 GiB en disco (3,61 bits por peso efectivos) mediante el método SegKGB, que combina asignación affine híbrida con MXFP4/MXFP8 guiada por sensibilidad Fisher.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con visión y contexto largo en Macs de 16 GB de memoria unificada, algo imposible con el checkpoint original. El autor reporta 38,27 tok/s en Apple M5 Max y 11,90 tok/s en Apple M6 base, con 14,58 GiB de pico de RAM a 1K de contexto. La licencia es Apache 2.0 y los pesos están en formato safetensors para la librería MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LM + ViT-G/14 de 50 capas) |
| Parámetros totales | 29,78B (modelo base, BF16) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (verificado con needle retrieval a 64K en Q8 KV) |
| Tipos de cuantización | Precisión mixta SegKGB: affine 2/3/4/5/6/8 bits y MXFP4/MXFP8; 3,61 bpw efectivos |
| Idiomas soportados | Inglés y multilingüe (sueco evaluado en benchmarks); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parámetros con un codificador visual ViT-G/14 de 50 capas y ventana de contexto de 1M tokens. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento con SegKGB, un método determinista de sensibilidad Fisher multi-eje (calibrado con datos de inglés, código y matemáticas, β = 1,0) seguido de una asignación minimax rate-distortion sobre una escalera de 12 niveles que mezcla affine y MXFP4/MXFP8. Se calibraron 418 matrices del LM con un pico de RAM inferior a 7 GiB en un Mac de 32 GB.

La asignación de bits protege las 104 matrices más sensibles de atención, salida y proyección a 6-8 bits (7 matrices a 8@64, 97 a 6@64, 1 a 5@64), asigna mxfp4@32 a 25 matrices con outliers, 4@64 a 11 (incluida embed_tokens), 4@128 a 54 (incluida lm_head), 3@64 a 20, 3@128 a 188 y solo 15 matrices MLP menos sensibles a 2 bits. La torre visual mantiene sus 303 lineales a 4@64 affine. El modelo soporta decodificación especulativa mediante un modelo asistente DFlash-2 (assistant-MLX-4bit) que acelera la generación entre 1,59× y 2,55× según hardware. No se dispone de datos sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Comprensión de imágenes mediante ViT-G/14 de 50 capas, con 4/4 sondas deterministas superadas.
- Razonamiento matemático (GSM8K-100: 98,0%) y generación de código (HumanEval-64: 92,2%).
- Soporte de tool calling / function calling, según las etiquetas del modelo.
- Capacidades conversacionales multi-turno y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens, con recuperación verificada a 64K en modo Q8 KV.
- Modo de razonamiento configurable (reasoning_effort="low" en las evaluaciones).
- Decodificación especulativa con modelo asistente DFlash-2.
- Multilingüe (inglés y otros idiomas; sueco evaluado en perplejidad).

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 12,50 GiB en disco y pica a 14,58 GiB a 1K de contexto, permitiendo inferencia multimodal sin GPU dedicada en Apple Silicon.
- Análisis de documentos e imágenes en contexto largo: con 1M tokens de ventana y recuperación verificada a 64K, puede procesar informes extensos con figuras y tablas en una sola pasada.
- Generación de código asistida en local: con 92,2% en HumanEval-64 y soporte de tool calling, es adecuado para autocompletado y refactorización en entornos sin conexión.
- Resolución de problemas matemáticos paso a paso: el 98,0% en GSM8K-100 lo hace viable para tutores o validadores de razonamiento aritmético.
- Pipelines de agentes con herramientas: el soporte de function calling y razonamiento multi-paso permite orquestar llamadas a APIs en flujos automatizados.
- Atención al cliente multimodal: conversaciones multi-turno con entrada de imagen y contexto largo para historiales extensos.
- Prototipado de aplicaciones de visión por computador: el codificador ViT-G/14 completo permite clasificación, descripción y VQA sin infraestructura cloud.
- Evaluación de cuantizaciones en investigación: al ser una variante documentada con benchmarks de perplejidad y KL frente a BF16, sirve como referencia para estudios de compresión.

## Benchmarks y rendimiento

Perplejidad y KL en 32.768 tokens (frente a BF16 de 55,46 GiB):

| Dominio | PPL BF16 | PPL 3.61bpw | Delta |
|---|---:|---:|---:|
| Inglés (en) | 9,562 | 11,221 | +1,659 |
| Sueco (sv) | 5,865 | 6,700 | +0,835 |
| Código (code) | 3,253 | 3,678 | +0,425 |
| Recent-2026 | 4,978 | 5,865 | +0,887 |
| Overall KL / Top-1 | 0,00000 / 100% | 0,17730 / 84,35% | Top-1 código: 89,38% |

Capacidades (reasoning_effort="low", temp=0,0):

| Benchmark | 3.61bpw | BF16 | Delta |
|---|---:|---:|---:|
| GSM8K-100 | 98,0% (98/100) | 98,0% | 0,0 pp |
| HumanEval-64 | 92,2% (59/64) | 95,3% | -3,1 pp |
| Vision (4 sondas ViT-G/14) | 4/4 | 4/4 | — |
| Needle 64K Q8-KV | PASS | — | — |

Velocidad y memoria (mlx-vlm PR #3022, mlx 0.33.0):

| Hardware | Contexto y KV | Prompt (tok/s) | Decode (tok/s) | Pico RAM (GiB) |
|---|---|---:|---:|---:|
| Apple M5 Max (128 GB) | 1K, BF16 KV | 1.063,4 | 38,27 | 14,58 |
| Apple M5 Max (128 GB) | 1K, DFlash-2 | — | 61,02 | 16,40 |
| Apple M5 Max (128 GB) | 16K, Q8 KV | 985,2 | 36,20 | 17,13 |
| Apple M5 Max (128 GB) | 64K, Q8 KV | 716,2 | 31,96 | 24,62 |
| Apple M6 (32 GB) | 1K, BF16 KV | 277,7 | 11,90 | 14,38 |
| Apple M6 (32 GB) | 1K, DFlash-2 | — | 20,80 | 16,21 |

## Requisitos de hardware

- VRAM/RAM estimada: 12,50 GiB en disco; pico de 14,58 GiB a 1K de contexto en M5 Max y 14,38 GiB en M6 (memoria unificada).
- GPU recomendadas: Apple Silicon (M5 Max, M6); no está pensado para GPUs NVIDIA, al ser formato MLX.
- Cabe en Mac de 16 GB a 1K de contexto; para 16K conviene KV en Q8 (17,13 GiB, requiere 24 GB); para 64K Q8 KV requiere 24,62 GiB (Mac de 32 GB).
- Opciones de despliegue: mlx-vlm (stock, PR #3022), librería mlx; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,27 tok/s en M5 Max a 1K; 61,02 tok/s con DFlash-2 (1,59×); 11,90 tok/s en M6 base, 20,80 tok/s con DFlash-2 (1,75×). Prompt a 1.063,4 tok/s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Disco (GiB) | bpw | GSM8K-100 | HumanEval-64 | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| BF16 (upstream) | 29,78B | 1M | 55,46 | 16,00 | 98,0% | 95,3% | Apache 2.0 |
| Uniform 4-bit (4@64) | 29,78B | 1M | 16,50 | 4,76 | 98,0% | 95,3% | Apache 2.0 |
| Mixed 6.35bpw | 29,78B | 1M | 22,00 | 6,35 | 97,0% | 96,9% | Apache 2.0 |
| Mixed 4.67bpw | 29,78B | 1M | 16,20 | 4,67 | 99,0% | 98,4% | Apache 2.0 |
| **Mixed 3.61bpw (esta)** | 29,78B | 1M | 12,50 | 3,61 | 98,0% | 92,2% | Apache 2.0 |

Frente a la variante 4.67bpw, esta ficha sacrifica 3,7 GiB de disco y unos 6 puntos en HumanEval a cambio de caber en 16 GB; la 6.35bpw ofrece mejor fidelidad (KL 0,00465) pero exige 32 GB.

## Limitaciones y advertencias

- La cuantización a 3,61 bpw degrada la fidelidad: KL de 0,17730 y Top-1 de 84,35% frente a BF16, con caída de 3,1 pp en HumanEval.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validar en tareas críticas.
- El contexto de 1M no es práctico en Macs de 16 GB: a 16K ya se acerca al límite (15,28 GiB) y a 64K requiere 24,62 GiB.
- Soporte multilingüe limitado y poco documentado; solo inglés y sueco aparecen en los benchmarks.
- Dependencia exclusiva de Apple Silicon y mlx-vlm; no hay soporte documentado para CUDA ni otros runtimes.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El número de descargas y likes es 0 en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.
- Licencia Apache 2.0 permite uso comercial, pero se incluye USAGE_POLICY.md del upstream que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 6.35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 4.67bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualizador de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Paper referenciado: arxiv:2504.13181
- Paper referenciado: arxiv:2609.19969
