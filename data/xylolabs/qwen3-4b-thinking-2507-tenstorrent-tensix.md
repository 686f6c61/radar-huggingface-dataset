# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para aceleradores NPU Tenstorrent Tensix (arquitectura Blackhole, placas TT-QuietBox 2). El modelo original es un transformer causal de 4.000 millones de parametros con modo de razonamiento extendido y una ventana de contexto de hasta 256K tokens. Xylolabs publica los pesos en dos formatos de bloque flotante (BFP4 y BFP8) empaquetados como tiles de Tensix, listos para ejecutarse con la herramienta tensix-runner sobre el stack TT-Metal/TT-NN.

La relevancia de esta ficha radica en que no es un checkpoint convencional para GPU: los pesos estan almacenados en un formato propietario (tiles Tensix con cuantizacion block-floating-point) que requiere herramientas especificas para cargar o desempaquetar a bf16. La licencia Apache 2.0 del modelo base se mantiene. El repo ocupa 7,5 GB e incluye las carpetas `bfp4-packed/` (3,612 GB) y `bfp8-packed/` (5,428 GB), con divergencia KL media respecto a BF16 de 0,04599 y 0,00087 respectivamente sobre 16.256 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3, modelo base); cuantizacion block-floating-point para Tensix |
| Parametros totales | 4B (segun modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP, resto bf16) y BFP8 (`bfloat8_b` en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible explicitamente; KL evaluada sobre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de 4B parametros entrenado por Qwen (Alibaba) en dos fases: pretraining y post-training, con enfasis en capacidades de razonamiento extendido (thinking mode). La version 2507 incrementa la longitud de razonamiento y mejora el rendimiento en tareas logicas, matematicas, cientificas, de codigo y de comprension de contexto largo (256K tokens). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La adaptacion de Xylolabs aplica cuantizacion block-floating-point con GPTQ (segun el nombre del repositorio `tensix-bfp-gptq`) sobre las capas de atencion y MLP, manteniendo el resto en bf16. Los pesos se almacenan como tiles Tensix (formato nativo de TT-NN) y se cargan mediante tensix-runner o se desempaquetan a bf16 con `tensix_bfp.packed`. La precision se valida con divergencia KL frente a BF16 y con comparacion greedy de 32 tokens frente a transformers, con PCC de al menos 0,99994 en las capas 0, 18 y 35.

## Capacidades

- Generacion de texto y razonamiento extendido (thinking mode con etiquetas think).
- Razonamiento logico, matematicas, ciencia y codigo academico.
- Seguimiento de instrucciones y alineacion con preferencias humanas.
- Uso de herramientas (tool calling) y generacion de texto general.
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues (el modelo base Qwen3 soporta multiples idiomas; la evaluacion KL de esta version cubre ingles y coreano).
- Ejecucion en hardware Tenstorrent Blackhole via tensix-runner.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: despliegue del modelo en placas TT-QuietBox 2 aprovechando los formatos BFP4/BFP8 para reducir huella de memoria (3,6 GB en BFP4) y obtener 40,2 tok/s de decodificacion con 54,2 W de consumo.
- Razonamiento matematico y cientifico en entornos con contexto largo: el modelo puede resolver problemas complejos con cadenas de razonamiento extensas gracias a la ventana de 256K tokens y al modo thinking.
- Generacion de codigo asistida: el modelo base soporta tool calling y puede integrarse en pipelines de generacion de codigo, aunque esta version esta orientada a ejecucion en Tensix y no a GPU convencional.
- Evaluacion de hardware Tenstorrent: util para benchmarking de rendimiento y precision de cuantizacion BFP4/BFP8 frente a BF16 en cargas de razonamiento.
- Procesamiento de documentos largos: analisis de textos extensos (hasta 256K tokens) en ingles o coreano con el modelo cuantizado en BFP8 para mayor fidelidad (KL 0,00087).
- Investigacion en cuantizacion block-floating-point: el repo sirve como referencia para estudiar el impacto de BFP4/BFP8 en modelos de razonamiento de 4B parametros.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, sin MTP, relojes de stock, media de 3 ejecuciones con tensix-runner):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 7.288 | 70,3 | 40,2 | 37,1 | 54,2 |
| BFP8 `bfp8-packed/` | 7.190 | 71,2 | 38,3 | 35,6 | 56,9 |

Precision frente a BF16 (KL media sobre 16.256 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 3,612 | 0,04599 |
| BFP8 | 5,428 | 0,00087 |

No se han publicado en la informacion proporcionada resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (placa p300c / TT-QuietBox 2). No esta pensado para GPU convencional en su formato empaquetado.
- Memoria: 3,612 GB en BFP4 y 5,428 GB en BFP8 (tamano de carpeta empaquetada); el repo completo ocupa 7,5 GB.
- GPU recomendadas: no aplica en formato Tensix; para el modelo base Qwen3-4B-Thinking-2507 en GPU se requeriria hardware con al menos ~8 GB de VRAM en bf16, pero esta version no esta empaquetada para ello.
- Cabe en consumer GPU: no en su formato actual; tras desempaquetar a bf16 con `tensix_bfp.packed` podria cargarse en GPUs con ~8 GB o mas, aunque no es el proposito del repo.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0); desempaquetado a bf16 para transformers mediante `tensix_bfp.packed`.
- Latencia y throughput: prefill 7.288 tok/s (BFP4) y 7.190 tok/s (BFP8); primer token 70,3 ms y 71,2 ms respectivamente; decode 40,2 y 38,3 tok/s a batch 1; decode a profundidad 4096 de 37,1 y 35,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (este) | 4B | 256K | Tiles Tensix BFP4/BFP8, Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 256K | safetensors bf16, GPU/NPU genericos | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 (anterior) | 4B | 256K | Tiles Tensix BFP4 | Apache 2.0 | Fusionado en este repo (2026-11-27) |
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP8 (anterior) | 4B | 256K | Tiles Tensix BFP8 | Apache 2.0 | Fusionado en este repo (2026-11-27) |

No se dispone de comparativas con otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan en formato propietario de tiles Tensix; no se pueden cargar directamente con transformers, vLLM ni llama.cpp sin desempaquetar a bf16.
- Requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones anteriores pueden no ser compatibles.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04599 frente a BF16, notablemente mayor que BFP8 (0,00087); para tareas sensibles a precision se recomienda BFP8.
- La evaluacion de precision KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta verificado en la informacion disponible.
- El modelo base tiene un modo de razonamiento con cadenas extensas, lo que incrementa la latencia y el consumo de tokens en tareas simples.
- Riesgo de alucinacion inherente a modelos de 4B parametros, especialmente en contextos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y las notas del archivo NOTICE.
- El rendimiento medido corresponde a un unico chip Blackhole p300c con relojes de stock y batch 1; no se garantizan las mismas cifras en otras configuraciones.
- El repo ha sufrido reorganizaciones recientes (fusion de BFP4 y BFP8, eliminacion de carpetas desempaquetadas); verificar la estructura antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
