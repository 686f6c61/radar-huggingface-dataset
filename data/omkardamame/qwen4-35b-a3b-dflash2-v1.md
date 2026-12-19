# omkardamame/Qwen4-35B-A3B-DFlash2-v1

## Resumen

Qwen4-35B-A3B-DFlash2-v1 es un drafter especulativo de tipo bloque DFlash 2 (block_size=8, 754 MB en BF16) para el modelo objetivo Qwen/Qwen4-35B-A3B, publicado por el usuario omkardamame. No es un modelo generativo autonomo: es un componente auxiliar que propone bloques de tokens que el modelo objetivo verifica token a token, de modo que la decodificacion especulativa resultante es sin perdida (100% lossless) en calidad y precision de tool calling.

El drafter esta ajustado on-policy para agentes de codigo, tool calling y edicion de codigo, y se distribuye como safetensors compatible con transformers y con el runtime Basalt (con soporte declarado para SGLang). Su relevancia actual radica en que acelera la decodificacion de un MoE de 35B totales y 3B activos en GPUs de consumo de 16 GB (RTX 5070 Ti), con tasas de aceptacion del 71-86% segun carga de trabajo.

El repositorio ocupa 0,8 GB y los metadatos del Hub reportan 395.158.784 parametros de pesos completos. El autor indica que existe una version posterior (DFlash2-v3) con mejoras adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash 2 por bloques (block_size=8) con capas transformer/convolucionales, selector de candidatos y taps de hidden states del modelo objetivo en las capas [19, 23, 27, 31, 35] |
| Parametros totales | 395.158.784 (metadatos del Hub); 754 MB en BF16 segun la model card |
| Parametros activos | No aplica (es un drafter, no un MoE; el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos) |
| Longitud de contexto | No disponible de forma autonoma; depende del modelo objetivo. El autor reporta pruebas con 128K, 256K y 549K tokens y un flag recomendado de --max-context 884736 |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor menciona QAT NVFP4_PLANES en la version v3, no en v1 |
| Idiomas soportados | No disponible |
| Licencia | other (modelo base Qwen/Qwen4-35B-A3B bajo Apache-2.0) |
| Formato de pesos | safetensors (libreria transformers); integrable en packs .basalt |

## Arquitectura y entrenamiento

El drafter emplea la arquitectura DFlash 2 de decodificacion especulativa por bloques con block_size=8: propone bloques de hasta 8 tokens que el modelo objetivo Qwen4-35B-A3B verifica en paralelo, garantizando equivalencia exacta con la inferencia sin drafter. Incluye capas transformer/convolucionales, un selector de candidatos y capas de proyeccion de caracteristicas que consumen hidden states del objetivo en las capas 19, 23, 27, 31 y 35.

El entrenamiento consta de dos fases. Primero, un warm-start mediante merge TIES en cuatro componentes: las capas de proyeccion y el selector se inicializaron con una mezcla 85%/15% de dari-ai/Qwen4-35B-A3B-DFlash2-Agent e incoai/Qwen4-35B-A3B-DFlash2, y las cinco capas transformer/convolucionales se fusionaron con TIES (55% dari-ai + 25% quant-mind/Uncensored-Agent + 20% Blackfrost-AI/Cyber-Frost-35B-DFlash2, trim=25%) sobre la base RadixArk. Despues, destilacion on-policy en BF16 con Qwen/Qwen4-35B-A3B como profesor en A100-SXM4-80GB, sobre 2,46M tokens de transcripciones de agentes de codigo multi-turno mas rollouts del profesor (50% greedy / 50% muestreado) en tool calling, edicion de codigo y prompts de contexto largo.

La funcion objetivo es destilacion forward-KL (kl_temp=0.95, top-32 logits del profesor) ponderada por probabilidad de supervivencia de prefijo, con penalizacion replace-miss y scheduled sampling del 15% en el selector. Para estabilidad se congelaron fc.weight y hidden_norm.weight (alineacion con los taps del objetivo), se usaron learning rates diferenciales (3.0e-5 backbone / 1.2e-4 conv + selector), regularizacion L2-SP (0.15) y aumento por desplazamiento de posiciones RoPE entre 16K y 350K. El blend final interpola 0.50 backbone / 0.95 conv + selector con el warm-start TIES.

## Capacidades

- Aceleracion de decodificacion sin perdida para Qwen4-35B-A3B mediante verificacion token a token del modelo objetivo.
- Especializacion en agentes de codigo multi-turno y esquemas de tool calling (86% de aceptacion, 5,1 tokens aceptados por paso en la carga multi-tool).
- Edicion de codigo (83% de aceptacion, 3,6 tokens por paso).
- Razonamiento mixto con codigo (71% de aceptacion, 2,2 tokens por paso).
- Recuperacion en contexto largo: 128K, 256K y prueba needle con 549K tokens superada sin OOM.
- Integracion con el runtime Basalt (flags --spec 8 --suffix-draft 2) y compatibilidad declarada con SGLang.
- No es un modelo de proposito general: no genera respuestas por si mismo, solo borradores para el objetivo.

## Casos de uso

- Agentes de codigo multi-herramienta en produccion: acoplar el drafter a Qwen4-35B-A3B en Basalt con --spec 8 --suffix-draft 2 eleva el throughput a 407,9 tok/s en RTX 5070 Ti 16 GB frente a 303,5 tok/s del drafter stock, manteniendo identica precision de tool calling.
- Edicion de codigo asistida en IDE: con 448,2 tok/s y 83% de aceptacion, reduce la latencia percibida en tareas de parcheo y refactorizacion sobre repositorios.
- Pipelines de CI/CD con llamadas a funciones: la prueba BFCL v4 (95/120, 79,2% de aprobacion a 534,1 tok/s) lo hace adecuado para validacion automatizada de esquemas de herramientas sin degradar la tasa de acierto del objetivo.
- Analisis de repositorios con contexto largo: la recuperacion a 128K (339,8 tok/s) y la prueba needle a 549K permiten tareas de QA sobre codebases extensos en GPUs de 16 GB con KV cache int8.
- Despliegue en estaciones de trabajo con GPU de consumo: el drafter (754 MB BF16) mas el objetivo cuantizado en un pack .basalt con KV int8 y reserva de 192 MiB cabe en 16 GB, habilitando inferencia local de un MoE de 35B.
- Servicio de razonamiento y codigo mixto: 311,3 tok/s en cargas que combinan razonamiento y generacion de codigo, util para asistentes tecnicos interactivos.
- Evaluacion comparativa de drafters: sirve como referencia reproducible (A/B/A intercalado, deriva 0,00%) para medir acceptance rate y tokens por paso de otros drafters DFlash 2.

## Benchmarks y rendimiento

Medidos en una NVIDIA RTX 5070 Ti 16 GB (CUDA 13.5.1, Basalt v0.6.2+QoL-073, KV int8, reserva de 192 MiB, --spec 8 --suffix-draft 2), con pruebas A/B/A intercaladas:

| Drafter | Multi-Tool Agent (acept. / long. borrador) | Python Networking | Code Editing | Mixed Coding & Reasoning | 128K | 256K | Media 6 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-DFlash2-v1 (este repo) | 407,9 (86% / 5,1) | 388,9 (73% / 3,0) | 448,2 (83% / 3,6) | 311,3 (71% / 2,2) | 339,8 | 320,1 | 369,4 |
| 4-Way TIES Merge (baseline warm-start) | 385,0 (78% / 4,8) | 402,8 | 402,7 | 297,9 | 327,6 | 345,0 | 360,2 |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 383,9 (79% / 4,8) | 378,9 | 454,6 | 288,5 | 320,8 | 312,4 | 356,5 |
| RadixArk/Qwen4-35B-A3B-Dflash2 (stock) | 303,5 (62% / 2,9) | 368,1 | 433,6 | 309,5 | 319,4 | 312,7 | 339,8 |

Otros resultados reportados: BFCL v4 (N=120) con 95/120 (79,2%) de aprobacion a 534,1 tok/s de media (frente a 400,4 tok/s del stock RadixArk); prueba needle a 549K tokens superada en 83,1 s sin OOM. La version v3 reporta 106/120 a 547,4 tok/s en BFCL v4.

## Requisitos de hardware

- VRAM del drafter: 754 MB en BF16; el consumo total depende del modelo objetivo Qwen4-35B-A3B (MoE de 35B totales / 3B activos) y de la cuantizacion elegida.
- Configuracion de referencia validada: RTX 5070 Ti 16 GB con KV cache int8, reserva de 192 MiB y flags --spec 8 --suffix-draft 2; el autor reporta 0 OOM en la prueba de 549K tokens.
- GPUs de datacenter: el entrenamiento se realizo en A100-SXM4-80GB; no se publican cifras de inferencia en A100/H100.
- GPU de consumo: si, la RTX 5070 Ti 16 GB es la plataforma de medida de todos los benchmarks.
- Despliegue: Basalt (repos omkardamame/basalt-062-qol-072 o jesdga95/basalt) mediante dflash2_attach.py sobre un pack .basalt; compatibilidad declarada con SGLang y transformers. No se mencionan llama.cpp, Ollama ni TGI para este drafter.
- Throughput: 369,4 tok/s de media en 6 cargas; pico de 448,2 tok/s en edicion de codigo; 534,1 tok/s en BFCL v4. Latencia por token no publicada de forma directa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (media 6 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-v1 | Drafter DFlash 2 | 395.158.784 | Depende del objetivo (probado hasta 549K) | 369,4 tok/s | other | Hugging Face (191 descargas) |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | Drafter DFlash 2 | No disponible | No disponible | 356,5 tok/s | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 (stock) | No disponible | No disponible | 339,8 tok/s | No disponible | Hugging Face |
| 4-Way TIES Merge (baseline del autor) | Drafter DFlash 2 | No disponible | No disponible | 360,2 tok/s | No disponible | No disponible como repo independiente |

Compromiso declarado por el autor: frente al baseline TIES, v1 cede 3,4% en Python boilerplate (388,9 vs 402,8 tok/s) y 7,2% a 256K (320,1 vs 345,0 tok/s) a cambio de +6,0% a +11,3% en agente, edicion, razonamiento mixto y 128K.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen4-35B-A3B y un runtime compatible (Basalt o SGLang); no puede usarse suelto para generar texto.
- Especializacion: rinde peor que el baseline TIES en Python boilerplate puro (-3,4%) y en contexto de 256K (-7,2%); no es optimo para cargas fuera de agentes de codigo, tool calling y edicion.
- Licencia "other": las condiciones exactas no se detallan en la informacion disponible; el modelo base es Apache-2.0, pero la licencia del drafter y de los componentes del merge (dari-ai, incoai, quant-mind, Blackfrost-AI) debe verificarse antes de uso comercial.
- El warm-start mezcla pesos de terceros con licencias no especificadas en la informacion proporcionada; riesgo de obligaciones de atribucion adicionales.
- Los benchmarks provienen de una unica GPU (RTX 5070 Ti 16 GB) y de un runtime concreto (Basalt v0.6.2+QoL-073); el rendimiento en otras GPU o backends no esta verificado.
- Existe una version posterior, DFlash2-v3, con mejoras reportadas (+11,9 tok/s de media en 308 prompts); v1 puede quedar obsoleta.
- Idiomas soportados no disponibles: la cobertura multilingue depende integramente del modelo objetivo.
- Riesgo de alucinacion: no aplica de forma directa porque la verificacion del objetivo garantiza salida identica a la inferencia sin drafter.
- El repo tiene 191 descargas y 0 likes; validacion externa limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v1
- Version posterior (v3): https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter stock de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter comparado: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Componente del merge: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Runtime Basalt (repo del autor): https://github.com/omkardamame/basalt-062-qol-072
- Runtime Basalt (repo alternativo): https://github.com/jesdga95/basalt
