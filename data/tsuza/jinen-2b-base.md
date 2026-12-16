# tsuza/Jinen-2B-Base

## Resumen

Jinen-2B-Base (自然, "jinen") es un modelo de lenguaje base de tipo transformer recurrente con mezcla de expertos (MoE) desarrollado por tsuza, entrenado desde cero sobre 11,76 mil millones de tokens brutos (9,63 mil millones de posiciones forward) en 8 GPU H100 SXM con un coste declarado de 339,16 dólares. Su arquitectura combina un preludio de 2 capas, un nucleo compartido de 4 bloques MoE que se ejecuta de forma iterativa R veces (R en {1, 2, 3}) y una coda de 2 capas, con una dimension de modelo D=1280, 10 cabezas de consulta, 2 cabezas KV y rope_theta de 500.000.

El modelo tiene 1.969.654.582 parametros unicos (1,970B), de los cuales 1.270.604.086 (1,271B) residen en GPU y 699.050.496 (0,699B) corresponden a tablas de prefijos N-grama CausalEngram v2 que pueden descargarse a CPU. Con 315,7 millones de parametros activos por pasada (~0,32B), el modelo esta disenado como una base reproducible para estudiar escalado de profundidad por bucle, caches KV latentes de dos niveles con consulta absorbida (158,0 MiB a 32k de contexto) y algoritmos de post-entrenamiento.

Es relevante ahora porque propone una alternativa de bajo coste computacional al escalado tradicional de parametros: en lugar de entrenar modelos de 10T-28T de tokens, explora la profundidad recurrente y la memoria de prefijos descargable a host, con una ventana de contexto de 32.768 tokens y soporte para japones e ingles. Es un checkpoint base, no instruido, pensado para investigacion y post-entrenamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con MoE (2 capas Prelude + 4 bloques MoE compartidos en bucle R en {1,2,3} + 2 capas Coda), D=1280, H_q=10, H_kv=2, d_h=128, rope_theta=500.000 |
| Parametros totales | 1.969.654.582 (1,970B) |
| Parametros activos | 315,7M (~0,32B por pasada); 24 expertos SwiGLU enrutados Top-2 (1120d) + 1 experto compartido |
| Longitud de contexto | 32.768 tokens (entrenamiento en dos fases: 4.096 y 32.768) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en `mixed_bf16` con normas y routers en FP32) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | llama3.1 (pesos); codigo Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, `mixed_bf16`); tokenizer en `tokenizer.json` (DH-MinGram-65k, vocabulario de 65.536 tokens, 4,70 UTF-8 B/tok en JA) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente con mezcla de expertos: 2 capas de preludio, 4 bloques MoE compartidos que se ejecutan en bucle R veces (R=1, 2 o 3) y 2 capas de coda. El nucleo MoE tiene 24 expertos SwiGLU enrutados con Top-2 y un experto compartido, con routers y RMSNorm sin atar por pasada (menos del 0,5% de los parametros). Incluye un modulo CausalEngram v2 de 0,699B de parametros con tablas de prefijos 2-grama y 3-grama con doble hash, descargable a CPU sin ocupar VRAM. La cache de estado de trabajo usa Wide-128 Gated TALA-MLA + FoX, con 112,0 MiB a 32k para R=1, 158,0 MiB para R=2 (2,43 veces menor que una GQA de 12 capas equivalente de 384,0 MiB) y 204,0 MiB para R=3.

El entrenamiento se dividio en dos fases. La fase 1 (pretraining a 4k) ejecuto 16.231 pasos con contexto de 4.096, rope_theta=100.000 y 10,64B de tokens brutos (8,51B de posiciones forward con early sandwiching TST v2 seguro para EOS), usando 3D-Batched Turbo-Muon y Auto-Hybrid FP32 CE. La fase 2 (mid-training a 32k) anadio 2.140 pasos con contexto de 32.768, rope_theta=500.000, 1,12B adicionales de contexto largo y un 6% de tokens estructurados de herramientas y codigo. Los datasets citados incluyen fineweb-2, fineweb-edu, Wikipedia, swallow-code-v2, swallow-math-v2, finemath, open-web-math y OpenMathInstruct-2.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles, con ventana de contexto de 32.768 tokens.
- Modelo base (no instruido): no tiene alineacion RLHF/DPO ni modo de razonamiento explicito; esta pensado para completar texto y como punto de partida para post-entrenamiento.
- Razonamiento y matematicas basicas derivadas de los datos de entrenamiento (finemath, open-web-math, OpenMathInstruct-2, swallow-math-v2).
- Generacion y completado de codigo, con datos de swallow-code-v2 y un 6% de tokens de codigo/herramientas en la fase 2.
- Soporte de contexto largo mediante la cache TALA-MLA y el modulo CausalEngram v2 de prefijos N-grama.
- Escalado de profundidad configurable en inferencia (R=1, 2 o 3) sin cambiar los pesos.
- Capacidades multilingues limitadas a japones e ingles.
- No dispone de tool calling nativo, vision, audio ni modo de pensamiento, al ser un checkpoint base.

## Casos de uso

- Investigacion en escalado de profundidad recurrente: permite comparar R=1, R=2 y R=3 sobre el mismo checkpoint para estudiar el efecto del bucle en BPB y NLL sin reentrenar.
- Post-entrenamiento y fine-tuning: al ser un base limpio y reproducible, sirve como punto de partida para SFT, DPO o RLHF en japones e ingles.
- Experimentos de memoria de contexto largo: su cache de 158,0 MiB a 32k y el modulo CausalEngram descargable a CPU facilitan probar tecnicas de atencion latente y prefijos N-grama en hardware modesto.
- Generacion de codigo en prototipos: con datos de swallow-code-v2 y un 6% de tokens de herramientas, puede usarse para completado de codigo en pipelines de investigacion, aunque su HumanEval 0-shot es del 4,9%.
- Procesamiento de documentos largos en japones: la ventana de 32k y el tokenizador DH-MinGram-65k (4,70 UTF-8 B/tok en JA) permiten tareas de resumen o extraccion sobre textos extensos.
- Docencia y reproduccion de arquitecturas MoE: el coste declarado de 339,16 dólares y los kernels Triton publicados permiten replicar el entrenamiento en un entorno academico.
- Evaluacion de tecnicas de decodificacion incremental: la clase `IncrementalDecodeSession` del repositorio facilita medir latencia y throughput con distintas configuraciones de bucle.

## Benchmarks y rendimiento

| Metrica | R=1 (8L) | R=2 (12L) | R=3 (16L) | Notas |
|---|---|---|---|---|
| holdout_ja BPB (NLL) | 0,93117 (3,1429) | 0,83870 (2,8525) | 0,83827 (2,8530) | Mejora de -0,0925 BPB de R=1 a R=2; R=3 satura antes del post-entrenamiento V5 |
| val_code_tool NLL | 1,0604 | 0,8891 | 0,8883 | Ganancia en decil 10 de alta entropia: +0,0055 nats |
| HumanEval (0-shot greedy) | no disponible | 4,9% | no disponible | Completado de codigo base con 11,8B tokens |
| NIAH bilingue no visto (4k/8k/16k/32k) | no disponible | 90 / 40 / 60 / 20% | no disponible | Inspirado en RULER, 5 profundidades x 2 idiomas |

## Requisitos de hardware

- VRAM estimada para inferencia: el nucleo en GPU ocupa 1,271B de parametros; en `mixed_bf16` el checkpoint pesa 4,1 GB. Con R=2 el estado estable en GPU es de 2,81 GiB con offload de CPU y 4,12 GiB sin offload.
- GPU recomendadas: el entrenamiento se realizo en 8x H100 SXM; para inferencia se reportan mediciones en 1x RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090 con 24 GB de VRAM, con margen amplio gracias al offload del modulo CausalEngram a CPU.
- Opciones de despliegue: el repositorio oficial usa PyTorch con kernels Triton (`pip install -e .` desde github.com/tsuzakiii/jinen). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: a 32k de contexto en 1x RTX 4090, 574,0 tok/s con R=1 en GPU y 391,5 tok/s con offload a CPU; 365,6 tok/s con R=2 en GPU y 272,3 tok/s con offload a CPU. Coste computacional de 2,23 GFLOPs/tok con R=2 y 2,84 GFLOPs/tok con R=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jinen-2B-Base | 1,970B totales / 0,32B activos | 32.768 | llama3.1 | Hugging Face (tsuza/Jinen-2B-Base) |
| Jinen-2B (V5 Instruct) | misma familia | 32.768 | llama3.1 | Hugging Face (tsuza/Jinen-2B) |
| Alternativas de ~2B densos | ~2B | variable | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparacion mas directa es con la variante instruida de la misma familia, Jinen-2B (V5 Instruct), que anade post-entrenamiento sobre este checkpoint base.

## Limitaciones y advertencias

- Es un modelo base sin alineacion: puede generar contenido sesgado, ofensivo o factualmente incorrecto; no debe usarse directamente en produccion sin post-entrenamiento.
- Riesgo de alulcinacion alto en conocimiento factual: el entrenamiento con 11,76B de tokens es muy inferior a los 10T-28T de modelos comerciales, por lo que la memorizacion factual es limitada.
- Rendimiento en codigo bajo: HumanEval 0-shot del 4,9% en R=2, insuficiente para tareas de programacion en produccion.
- Contexto largo con rendimiento degradado: NIAH bilingue cae al 20% a 32k y al 40% a 8k, por lo que la ventana de 32k no garantiza recuperacion fiable de informacion en todos los casos.
- Idiomas limitados a japones e ingles; no hay soporte declarado para castellano.
- Licencia llama3.1 para los pesos: impone restricciones de uso comercial y requiere revision de los terminos de la licencia Llama 3.1 antes de cualquier despliegue.
- El codigo es Apache-2.0, pero los pesos siguen la licencia llama3.1; hay que respetar ambas.
- No hay integraciones estandar de despliegue (vLLM, llama.cpp, Ollama, TGI); requiere el repositorio oficial y kernels Triton.
- El checkpoint se publica en `mixed_bf16` con normas y routers en FP32; no se ofrecen versiones cuantizadas oficiales.
- El modelo se creo en diciembre de 2026 segun los metadatos; verificar la vigencia de los enlaces y del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tsuza/Jinen-2B-Base
- Variante instruida: https://huggingface.co/tsuza/Jinen-2B
- GitHub y kernels Triton: https://github.com/tsuzakiii/jinen
- Technical Report (PDF): https://github.com/tsuzakiii/jinen/blob/main/paper/Jinen_Technical_Report.pdf
- Datasets citados: HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, wikimedia/wikipedia, tokyotech-llm/swallow-code-v2, tokyotech-llm/swallow-math-v2, HuggingFaceTB/finemath, open-web-math/open-web-math, nvidia/OpenMathInstruct-2
