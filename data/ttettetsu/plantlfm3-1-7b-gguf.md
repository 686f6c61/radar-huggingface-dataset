# ttettetsu/PlantLFM3-1.7B-GGUF

## Resumen

PlantLFM3-1.7B-GGUF es una colección de cuantizaciones en formato GGUF de PlantLFM3-1.7B, un ajuste fino experimental del modelo base LiquidAI/LFM3-1.7B (1.728.801.600 parámetros) orientado a cultivo de plantas, horticultura, botánica y agricultura. Lo publica el usuario ttettetsu y se distribuye a través de llama.cpp, con seis variantes de cuantización (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) que van de 3,22 GiB a 956 MiB.

El proyecto es independiente y no está afiliado a Liquid AI ni al Ministerio de Agricultura, Silvicultura y Pesca de Japón (MAFF). Su relevancia radica en ofrecer un modelo pequeño (1,7B) especializado en dominio agronómico, ejecutable en hardware de consumo, con benchmarks reproducibles en tres plataformas (Apple Silicon Metal, NVIDIA T4 CUDA y AMD RX 7800 XT Vulkan) y hashes SHA-256 verificables.

El ajuste se realizó mediante LoRA en dos etapas (CPT y SFT) fusionadas en pesos BF16, y el modelo base declara una longitud de contexto de 256K, aunque el autor advierte que no se ha validado a longitud completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM3-1.7B; el autor no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K según especificación del modelo base; validación a longitud completa no realizada |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | en, ja |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (llama.cpp); también existen repositorios BF16 Safetensors y MLX |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la información disponible más allá de que deriva de LiquidAI/LFM3-1.7B, con 1.728.801.600 parámetros. El ajuste fino se hizo con LoRA en dos etapas fusionadas en pesos BF16 sobre Apple M6: una etapa 1 de continued pre-training (CPT) de 160 pasos (1h 39m 12s) y una etapa 2 de SFT de 180 pasos (8m 27s). Los adaptadores y los datos de entrenamiento brutos no se publican; las atribuciones de fuentes están en `DATA_ATTRIBUTIONS.md`.

La conversión y cuantización se realizaron con llama.cpp 1.2.0 (build b13368, commit 7b923e60af99239b876f33c192b736623ab573cf) en Apple Silicon. El autor documenta que BF16 y Q8_0 coinciden byte a byte al recuantizar en x86_64 Linux/CUDA, mientras que los K-quant e IQ-quant difieren ligeramente en SHA-256 por redondeo en coma flotante (diferencia de perplejidad observada ≤ 0,0095 en inglés y ≤ 0,0504 en japonés).

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Conocimiento especializado en cultivo de plantas, horticultura, botánica y agricultura (etiquetas plant-cultivation, horticulture, botany, agriculture).
- Formato de chat compatible con plantillas tipo ChatML (`<|im_start|>` / `<|im_end|>`) y etiquetas think para modo de razonamiento.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidad de respuesta a preguntas taxonómicas y de cultivo (por ejemplo, hábito de crecimiento y duración de *Solanum lycopersicum* según USDA PLANTS).
- No dispone de visión, audio ni otras modalidades: es un modelo solo de texto.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia agronómica en campo: consultas sobre hábitos de crecimiento, ciclos de cultivo y requisitos de especies concretas, ejecutables en portátiles o dispositivos con GPU de consumo gracias a las cuantizaciones de 1 GiB o menos.
- Chatbot de jardinería para aficionados: conversaciones multi-turno en inglés o japonés con un modelo de 1,7B que cabe en 1-2 GB de VRAM, ideal para aplicaciones de bajo coste.
- Integración en herramientas de línea de comandos con llama.cpp: generación de fichas de cultivo o resúmenes de especies mediante `llama-completion` con temperatura baja (0,1) para respuestas deterministas.
- Base para sistemas RAG en agricultura: el autor recomienda emparejarlo con RAG porque la precisión en taxonomía `wikidata_*` no vista fue del 1,8 %; el modelo aporta la generación y el RAG el conocimiento factual.
- Prototipado de asistentes agrícolas en japonés: aunque el corpus fue 99,94 % inglés y 0,04 % japonés, el modelo declara soporte de japonés y puede usarse para experimentación con plantillas SFT concisas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un notebook de benchmark CUDA reproducible y hashes SHA-256, útil para estudios de impacto de cuantización en perplejidad y throughput.
- Despliegue en Raspberry Pi o mini-PC con CPU: la variante IQ4_XS (956 MiB) permite inferencia local sin GPU, aunque el autor no publica métricas de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica benchmarks de rendimiento de llama.cpp con `-p 512 -n 128 -r 3 -ngl 99 -fa 1 -ctk f16 -ctv f16`:

| Modelo / Cuant | Tamano | Apple M6 Metal PP512 / TG128 | NVIDIA T4 CUDA PP512 / TG128 | AMD RX 7800 XT Vulkan PP512 / TG128 |
|---|---:|---|---|---|
| Base Q8_0 | 1,71 GiB | 3992,61 ± 2,83 / 80,11 ± 0,02 | 4801,22 ± 330,48 / 111,83 ± 0,47 | 9013,95 ± 131,29 / 226,49 ± 0,37 |
| BF16 | 3,22 GiB | 3665,13 ± 4,15 / 45,21 ± 0,07 | 1370,07 ± 5,52 / 70,64 ± 0,07 | 2764,67 ± 11,36 / 123,63 ± 0,08 |
| Q8_0 | 1,71 GiB | 4006,17 ± 2,89 / 80,04 ± 0,04 | 5031,31 ± 133,02 / 110,53 ± 0,33 | 8927,58 ± 139,98 / 227,02 ± 0,27 |
| Q6_K | 1,32 GiB | 3806,22 ± 4,00 / 97,81 ± 0,11 | 4417,95 ± 392,68 / 119,04 ± 0,75 | 7390,70 ± 167,80 / 258,13 ± 0,60 |
| Q5_K_M | 1,16 GiB | 3670,27 ± 0,92 / 111,19 ± 0,04 | 4431,65 ± 623,63 / 132,31 ± 0,80 | 6990,17 ± 203,80 / 277,77 ± 0,22 |
| Q4_K_M | 1,02 GiB | 3821,38 ± 7,50 / 123,91 ± 0,16 | 4413,90 ± 832,91 / 143,94 ± 1,10 | 7071,94 ± 168,23 / 306,04 ± 0,88 |
| IQ4_XS | 956 MiB | 3967,74 ± 2,73 / 131,62 ± 0,12 | 4805,70 ± 375,84 / 149,60 ± 0,76 | 8216,00 ± 118,03 / 296,40 ± 0,23 |

Notas del autor: la T4 (`sm_75`) carece de Tensor Cores BF16 nativos; el backend AMD solo se validó con Vulkan 1.4.359 (`GGML_VK_VISIBLE_DEVICES=1`) y ROCm/HIP no está verificado; la diferencia máxima de perplejidad entre plataformas (`llama-perplexity -c 512`) fue 0,0121 (0,092 %) en inglés y 0,1260 (0,270 %) en japonés.

## Requisitos de hardware

- VRAM estimada: entre 956 MiB (IQ4_XS) y 3,22 GiB (BF16) solo para pesos; añadir overhead de contexto KV (con `-ctk f16 -ctv f16`).
- GPU validadas: NVIDIA T4 (CUDA `sm_75`), AMD RX 7800 XT (Vulkan 1.4.359) y Apple M6 (Metal). No se han publicado resultados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, cualquier GPU con 2-4 GB de VRAM libre puede ejecutar las cuantizaciones Q4_K_M o IQ4_XS; Q8_0 y BF16 requieren más margen.
- Opciones de despliegue: llama.cpp (validado, build b13368); también existen repositorios BF16 Safetensors y MLX para Apple Silicon. vLLM, TGI y Ollama no están documentados en la información disponible.
- Throughput observado (TG128): hasta 131,62 tok/s en Apple M6 con IQ4_XS, 149,60 tok/s en NVIDIA T4 con IQ4_XS, y 306,04 tok/s en AMD RX 7800 XT con Q4_K_M.
- Prefill (PP512): entre 1370,07 tok/s (BF16 en T4) y 9013,95 tok/s (base Q8_0 en RX 7800 XT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlantLFM3-1.7B-GGUF | 1,7B | 256K (no validado a longitud completa) | Benchmarks de throughput en 3 plataformas; sin benchmarks de calidad | lfm1.0 (uso comercial < 10 M USD de ingresos anuales) | Hugging Face (GGUF, BF16, MLX) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 256K | No disponible en la información | lfm1.0 | Hugging Face |
| Modelos especializados en agricultura de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento fue 99,94 % inglés y 0,04 % japonés; el soporte de japonés es limitado y las plantillas SFT concisas comprimen el estilo libre en japonés.
- La precisión en taxonomía `wikidata_*` no vista fue del 1,8 %; el autor recomienda emparejarlo con RAG para consultas factuales.
- Modelo solo de texto: sin visión, audio ni otras modalidades.
- La longitud de contexto de 256K es una especificación del modelo base y no se ha validado a longitud completa en PlantLFM3-1.7B.
- Riesgo de alucinación en preguntas agronómicas específicas no cubiertas por el corpus de ajuste; usar temperatura baja (0,1) y RAG.
- Licencia lfm1.0: uso comercial permitido solo por debajo de 10 000 000 USD de ingresos anuales; revisar `LICENSE` y `NOTICE`.
- Proyecto experimental e independiente, no afiliado ni respaldado por Liquid AI ni por el MAFF de Japón.
- Los adaptadores LoRA y los datos de entrenamiento brutos no se publican, lo que limita la reproducibilidad del ajuste.
- ROCm/HIP no está verificado en AMD; solo Vulkan 1.4.359.
- Los archivos K-quant e IQ-quant recuantizados en x86_64 difieren en SHA-256 respecto a los canónicos de Apple Silicon (diferencias de perplejidad ≤ 0,0095 EN / 0,0504 JA).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ttettetsu/PlantLFM3-1.7B-GGUF
- Repositorio BF16 Safetensors: ttettetsu/PlantLFM3-1.7B (referenciado en la model card)
- Repositorio MLX: ttettetsu/PlantLFM3-1.7B-MLX (referenciado en la model card)
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Notebook de benchmark CUDA: `PlantLFM3_1.7B_CUDA_Benchmark.ipynb` (incluido en el repositorio)
- Atribuciones de datos: `DATA_ATTRIBUTIONS.md` (incluido en el repositorio)
- Licencia: `LICENSE` y `NOTICE` (incluidos en el repositorio)
