# tsuza/Jinen-2B-Base

## Resumen

Jinen-2B-Base es el checkpoint base preentrenado y mid-entrenado con ventana de contexto de 32.768 tokens de la familia Jinen, publicada por el desarrollador tsuza. Se trata de un modelo de lenguaje recurrente y disperso (looped-transformer con mezcla de expertos) entrenado desde cero sobre 11,76B de tokens brutos durante 16.231 + 2.140 pasos en 8× H100 SXM, con un coste declarado de 339,16 dólares.

Su interés no reside tanto en la memorizacion factual como en servir de base reproducible para investigar el escalado en profundidad por iteraciones del nucleo recurrente (R ∈ {1, 2, 3}), las caches KV latentes de dos niveles con query-absorption (158,0 MiB a 32k), la memoria de prefijos N-grama descargable a host (CausalEngram v2, 0,699B) y algoritmos de post-entrenamiento. Modeliza japones e ingles.

Los pesos se distribuyen en un unico archivo `jinen-2b-base.pt` (4,1 GiB, bf16 mixto) junto a un tokenizador `DH-MinGram-65k` de 65.536 entradas, y el codigo de inferencia (incluidos kernels Triton) vive en el repositorio GitHub del autor. La licencia declarada es llama3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE: 2 bloques Prelude + 4 bloques compartidos en bucle (× R ∈ {1,2,3}) + 2 bloques Coda; Diff-AttnRes y CausalEngram v2 |
| Parametros totales | 1.970B (1.969.654.582, incluye cabeza Soft-MTP de 3,28M solo para entrenamiento); 1.966B unicos de inferencia |
| Parametros activos | 315,7M (231,9M no-embedding + 83,9M de embedding atado); nucleo residente en GPU 1.267B excluyendo Engram y MTP |
| Longitud de contexto | 32.768 tokens (preentrenamiento en 4.096; mid-training en 32.768) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en `mixed_bf16` con normas y routers en FP32) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | `.pt` PyTorch (`jinen-2b-base.pt`, 4.107.467.811 bytes); tokenizador `tokenizer.json` (DH-MinGram-65k, 65.536 tokens) |

## Arquitectura y entrenamiento

La topologia combina 2 bloques Prelude (Begin, SwiGLU de 3456 dimensiones), 4 bloques centrales MoE compartidos que se ejecutan en bucle R veces y 2 bloques Coda (End, SwiGLU de 3456 dimensiones), con dimension de modelo D=1280. La atencion usa cabeceras asimetricas 5+1 por grupo KV (10 cabeceras de senal y 2 de ruido), H_kv=2, d_h=128 y rope_theta=500.000; incluye Diff-AttnRes a nivel de bloque (1G) y un puente de tokens cruzado aditivo con puerta de rango 256 (AdditiveCrossTokenBridge). El MoE atado en bucle aloja 24 expertos enrutados SwiGLU (Top-2, 2816d, 1.038.090.240 parametros) mas un experto compartido siempre activo (2688d, 41.287.680 parametros), con routers y RMSNorm separados por pasada. El coste por token es de 2,14 / 2,84 GFLOPs a 32k y 1,08 / 1,43 GFLOPs a 4k. La memoria de prefijos CausalEngram v2 (0,699B, 8 hashes de n-gramas 2 y 3, en dos sitios de stem) puede residir en CPU sin ocupar VRAM de tabla.

El entrenamiento se estructuro en dos fases: Stage 1 con 16.231 pasos a contexto 4.096, rope_theta=100.000, 10,64B tokens brutos y 8,51B posiciones de avance, usando Turbo-Muon con batching 3D y entropia cruzada hibrida en FP32; Stage 2 con 2.140 pasos adicionales a contexto 32.768, rope_theta=500.000 y 1,12B tokens extra de contexto largo mezclados con un 6% de tokens estructurados de herramientas y codigo. Los datasets citados son fineweb-2, fineweb-edu, wikipedia, swallow-code-v2, swallow-math-v2, finemath, open-web-math y OpenMathInstruct-2. No se menciona RLHF ni DPO en la model card: el checkpoint es base, aunque existe una variante post-entrenada Jinen-2B (V5 Instruct) enlazada por el autor. El autor documenta ademas un head Soft-MTP de entrenamiento, caches KV latentes con absorcion de query (TALA-MLA + FoX) y decodificacion incremental.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje en japones e ingles.
- Complemento base para post-entrenamiento e investigacion: el checkpoint esta pensado como punto de partida para SFT y algoritmos posteriores.
- Soporte de contexto largo hasta 32.768 tokens, con muestras de mid-training de hasta 32k.
- Capacidad de codigo y matemáticas heredada de la mezcla de entrenamiento (swallow-code-v2, swallow-math-v2, finemath, open-web-math, OpenMathInstruct-2) y de tokens estructurados de herramientas.
- Escalado configurable de profundidad por iteraciones del nucleo recurrente (R=1, 2 o 3), con distintos compromisos de calidad y velocidad.
- Cache KV compacta (112–204 MiB segun R) y memoria de prefijos descargable a CPU para reducir VRAM.
- No hay evidencia de soporte de tool calling, function calling, agentes o razonamiento multi-paso en este checkpoint base; dichas capacidades corresponden a la variante Instruct no incluida aqui.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo permite comparar directamente R=1, 2 y 3 dentro del mismo checkpoint para estudiar profundidad efectiva frente a coste, con metricas publicadas de BPB en holdout japones (0,93117 → 0,83870 → 0,83827).
- Laboratorio de eficiencia de memoria: su cache KV de 158,0 MiB a 32k con R=2 frente a 360,0 MiB de un MLA de un solo nivel o 384,0 MiB de un GQA de 12 capas lo hace idoneo para evaluar esquemas de cache latente y descarga a CPU.
- Experimentos de memoria de prefijos: CausalEngram v2 (0,699B, 0 MiB en VRAM cuando se fija en CPU) sirve para probar tecnicas de recuperacion N-grama en documentos largos sin ampliar el estado GPU.
- Fine-tuning en japones para dominios concretos: con 65.536 entradas de vocabulario y 4,70 bytes UTF-8 por token en japones, resulta una base barata para SFT sobre corpus nipones o bilingues con 32k de contexto.
- Evaluacion de calidad en codigo y matemáticas: su mezcla de entrenamiento incluye corpora especificos, por lo que sirve como linea base de ablacion en generacion de codigo completo en zero-shot greedy.
- Prototipado con GPU de consumo: el checkpoint cabe en una RTX 4090 con 4,12–4,26 GiB de VRAM estable a 512 de contexto y R=2, y ofrece 272,3–574,0 tok/s segun configuracion.
- Validacion de kernels Triton personalizados: el repositorio incluye kernels Triton y sesiones de decode incremental, utiles para comprobar optimizaciones de atencion y offload.

## Benchmarks y rendimiento

| Metrica | R=1 (8L) | R=2 (12L) | R=3 (16L) | Notas |
|---|---:|---:|---:|---|
| holdout_ja BPB (NLL) | 0,93117 (3,1429) | 0,83870 (2,8525) | 0,83827 (2,8530) | -0,0925 BPB de R=1 a R=2; R=3 satura antes del post-entrenamiento |
| val_code_tool NLL | 1,0604 | 0,8891 | 0,8883 | Ganancia en decil 10 de alta entropia +0,0055 nats |
| HumanEval (0-shot greedy) | no disponible | 4,9% | no disponible | Completado base sobre 11,8B tokens |
| NIAH bilingue no visto (4k/8k/16k/32k) | no disponible | 90 / 40 / 60 / 20% | no disponible | 5 profundidades × 2 idiomas |

| Rendimiento de decodificacion (RTX 4090) | 512 ctx | 32k rellenado | Cache |
|---|---:|---:|---:|
| R=1 en GPU | 574,0 tok/s | 468,0 tok/s | 112,0 MiB (3.584 B/tok) |
| R=1 con offload CPU | 391,5 tok/s | 408,3 tok/s | 112,0 MiB |
| R=2 en GPU | 365,6 tok/s | 294,8 tok/s | 158,0 MiB (5.056 B/tok) |
| R=2 con offload CPU | 272,3 tok/s | 264,3 tok/s | 158,0 MiB |
| R=3 en GPU | 264,7 tok/s | 214,5 tok/s | 204,0 MiB (6.528 B/tok) |
| R=3 con offload CPU | 214,6 tok/s | 197,7 tok/s | 204,0 MiB |

## Requisitos de hardware

- VRAM estimada en bf16: nucleo residente en GPU de 1.267B parametros (1.270B con MTP); en la medicion del autor con R=2 se observan 4,12–4,26 GiB estables y 2,81–2,95 GiB con prefill troceado.
- Pico de prefill de un solo disparo a 32k: 10,32 GiB.
- GPU recomendadas para produccion: A100, H100 o tarjetas con al menos 12–16 GiB; el propio entrenamiento se hizo en 8× H100 SXM.
- GPU de consumo: cabe en RTX 4090 en todas las profundidades; R=2 consume 4,12–4,26 GiB y R=3 anade 46,0 MiB de cache respecto a R=2.
- Opciones de despliegue: codigo propio `diff_loop_llm` instalado desde GitHub (`pip install -e .`), con kernels Triton y `IncrementalDecodeSession`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput en RTX 4090: entre 214,5 y 574,0 tok/s segun R, longitud de contexto y offload; la cache de estado de trabajo reduce el coste a 3.584–6.528 B/token segun R.
- Offload: CausalEngram v2 puede fijarse en CPU con 0 MiB de VRAM en tablas; la cache de trabajo admite offload parcial manteniendo tasas de 197,7–408,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y disponibilidad | Licencia |
|---|---|---|---|---|
| Jinen-2B-Base | 1,966B unicos; 315,7M activos | 32.768 | `.pt` propio en Hugging Face; requiere `diff_loop_llm` | llama3.1 |
| Jinen-2B (V5 Instruct) | Misma base, post-entrenada | 32k (heredado) | Enlace del autor, datos no disponibles | llama3.1 |
| Modelos densos de ~2B con 32k | ~2B, sin MoE | 32.768 | safetensors/GGUF habituales | no disponible |

No se han publicado en la informacion disponible comparaciones con modelos equivalentes de terceros; el autor posiciona el modelo frente a SLMs comerciales entrenados con 10T–28T de tokens, sin caer en la memorizacion factual.

## Limitaciones y advertencias

- Es un checkpoint base: no ha recibido RLHF ni DPO, por lo que el seguimiento de instrucciones y la seguridad de salida no estan garantizados.
- HumanEval zero-shot de 4,9% indica capacidad de codigo limitada en la base pese a la mezcla de datos.
- NIAH bilingue cae a 20% a 32k y 40% a 8k en la evaluacion RULER-inspired, con degradacion apreciable en el extremo de la ventana.
- Entrenamiento de solo 11,76B de tokens brutos: el conocimiento factual sera inferior al de modelos entrenados con ordenes de magnitud mas de tokens.
- Idiomas limitados a japones e ingles; no se documenta cobertura de castellano ni otros idiomas.
- Riesgo de alucinacion propio de un modelo base sin post-entrenamiento; requiere SFT o validacion externa antes de uso de cara al usuario.
- Licencia llama3.1: debe revisarse el texto de la licencia y sus condiciones de atribucion y uso comercial antes de desplegar.
- Dependencia de codigo propio y kernels Triton; no hay integraciones estandar (vLLM, llama.cpp, TGI) documentadas, lo que complica el despliegue en entornos productivos.
- El pico de prefill de un solo disparo a 32k (10,32 GiB) puede agotar GPUs de 12 GiB; conviene usar prefill troceado.
- Pros y contras de R: R=3 mejora marginalmente el BPB sobre R=2 (0,83827 frente a 0,83870) pero reduce el throughput de 365,6 a 264,7 tok/s a 512 de contexto.
- El checkpoint incluye pesos de la cabeza Soft-MTP (3,28M) que no se usan en inferencia; conviene excluirlos al cargar.
- Autor con 0 descargas y 0 likes en el repositorio: modelo reciente (creado el 2026-12-16) sin validacion independiente publicada.

## Enlaces

- [Hugging Face: tsuza/Jinen-2B-Base](https://huggingface.co/tsuza/Jinen-2B-Base)
- [Hugging Face: tsuza/Jinen-2B (V5 Instruct)](https://huggingface.co/tsuza/Jinen-2B)
- [Repositorio GitHub con kernels Triton](https://github.com/tsuzakiii/jinen)
- [Informe tecnico (PDF)](https://github.com/tsuzakiii/jinen/blob/main/paper/Jinen_Technical_Report.pdf)
- [HuggingFaceFW/fineweb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2)
- [HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [tokyotech-llm/swallow-code-v2](https://huggingface.co/datasets/tokyotech-llm/swallow-code-v2)
- [tokyotech-llm/swallow-math-v2](https://huggingface.co/datasets/tokyotech-llm/swallow-math-v2)
- [HuggingFaceTB/finemath](https://huggingface.co/datasets/HuggingFaceTB/finemath)
- [nvidia/OpenMathInstruct-2](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2)
