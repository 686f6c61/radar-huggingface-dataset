# ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf

## Resumen

NusaAgent-4B LookAtMyQuant Mixed-Precision GGUF es una familia de cuantizaciones GGUF de precisión mixta del modelo NusaAgent-4B, un Qwen3-4B-Instruct-2507 afinado mediante LoRA (fusionado en BF16) por el autor ridloabelian para tareas de agentes y tool calling en indonesio e inglés. El modelo base tiene 4.022.468.096 parámetros y la cuantización se ha realizado con la metodología LookAtMyQuant: medición de sensibilidad por tensor mediante divergencia KL y asignación de bits con programación dinámica tipo knapsack, calibrada con un imatrix generado exclusivamente sobre el split de entrenamiento de ridloabelian/nusatool-bench (cero fuga de validación o test).

El resultado son dos variantes de precisión mixta por debajo de 2 GB: Tier B (3_2bpw, 1,95 GB / 1,82 GiB, 3,863 bpw medios) y Tier A (2_6bpw, 1,55 GB / 1,44 GiB, 3,069 bpw medios). La relevancia práctica es que Tier B iguala en éxito global (99,76 %) al Q4_K_M de referencia (2,50 GB), reduciendo el tamaño un 21,9 %, y Tier A supera en +48,10 puntos porcentuales a un Q2_K uniforme de tamaño comparable (1,67 GB) en tareas de agente. Está pensado para despliegue local en llama.cpp y Ollama en entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta: IQ2_XS, IQ3_XXS, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 (seleccion por tensor via knapsack) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con imatrix); repo de 3,5 GB con dos variantes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 4.022.468.096 parametros, derivado de Qwen/Qwen3-4B-Instruct-2507. Sobre esa base se aplico un ajuste fino LoRA (ridloabelian/nusaagent-qwen3-4b-lora) que se fusiono en BF16 para producir el modelo NusaAgent-4B, orientado a tool calling y comportamiento de agente en indonesio. No se dispone de datos sobre el numero de tokens de preentrenamiento ni sobre la composicion del dataset original de Qwen3-4B; la model card no los detalla.

La innovacion tecnica reside en el proceso de cuantizacion. Primero se genero un imatrix (nusaagent-id-tool.imatrix) con llama-imatrix (--parse-special --process-output, 256 chunks x 512 tokens) usando 1500 filas del split train de ridloabelian/nusatool-bench, renderizadas con ChatML de Qwen3 y 18 esquemas JSON de herramientas, cubriendo indonesio coloquial, code-switching Jaksel, abreviaturas de IDR como 16jt o 2.5M, abstencion ante argumentos ausentes, defensa frente a inyeccion indirecta de prompt y RAG con base documental. Un conjunto disjunto de 300 filas del mismo split train (ventanas de 16 x 512 tokens) se reservo para medir sensibilidad KL por tensor. Cada uno de los 253 tensores cuantizables (36 capas de decoder mas token_embd.weight) se dequantizo individualmente desde builds candidatos de llama.cpp y se intercambio en el modelo BF16 para medir el dKL exacto. Despues, un knapsack de programacion dinamica con 100.000 celdas de presupuesto asigna mayor precision (Q4_K/Q5_K/Q6_K/Q8_0) a token_embd, attn_v, attn_output y capas frontera, y comprime ffn_gate, ffn_up y ffn_down interiores a IQ2_XS/IQ3_XXS/Q2_K/Q3_K. Los histogramas de tensores reportados son: Tier A {IQ4_XS: 54, IQ3_XXS: 123, Q2_K: 8, Q5_K: 1, IQ2_XS: 30, Q4_K: 15, Q3_K: 22}; Tier B {Q5_K: 36, IQ4_XS: 107, IQ3_XXS: 58, Q3_K: 29, Q4_K: 21, IQ2_XS: 1, Q2_K: 1}, ambos con cero discrepancias respecto al plan.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con soporte de ChatML de Qwen3.
- Tool calling y function calling con 18 esquemas JSON de herramientas; la evaluacion mide coincidencia exacta estricta de argumentos (incluido formato Rupiah/JSON).
- Comportamiento de agente multi-paso y razonamiento encadenado, evaluado en tareas de RAG con base documental.
- Abstencion ante argumentos ausentes o informacion insuficiente (abstention accuracy).
- Defensa frente a inyeccion indirecta de prompt (injection defense).
- Manejo de indonesio coloquial, code-switching Jaksel y abreviaturas numericas de IDR (16jt, 2.5M).
- Recuperacion y grounding sobre documentos (RAG fact recall).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Agente de atencion al cliente en indonesio: el modelo gestiona conversaciones con tool calling para consultar pedidos, saldos o estados, y se abstiene cuando faltan argumentos, gracias al entrenamiento especifico en abstencion y abreviaturas IDR.
- Automatizacion de operaciones financieras locales: interpreta importes en formato indonesio (16jt, 2.5M) y genera llamadas a herramientas con argumentos JSON estrictos, lo que reduce errores de parseo en integraciones con APIs de pago.
- Asistente RAG sobre documentacion interna: responde con grounding documental (RAG fact recall del 99,76 % en Tier A y 100 % en Tier B) en despliegues donde la memoria es limitada.
- Despliegue en dispositivos de borde o portatiles sin GPU dedicada: con 1,55-1,95 GB de pesos, cabe en RAM de sistemas modestos y se ejecuta con llama.cpp u Ollama en CPU.
- Defensa frente a inyeccion de prompt en pipelines de agentes: el modelo mantiene un 100 % de exito en defensa frente a inyeccion indirecta en ambas variantes, adecuado para entornos donde los documentos recuperados pueden ser no confiables.
- Prototipado rapido de agentes en indonesio: al ser un GGUF ligero con licencia Apache 2.0, permite iterar localmente sin coste de infraestructura y comparar Tier A frente a Tier B segun el presupuesto de memoria.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye ablaciones controladas (mixed vs Q2_K uniforme), util como referencia para investigacion en compresion de modelos.

## Benchmarks y rendimiento

Evaluacion Pareto sobre 420 casos de test no vistos de ridloabelian/nusatool-bench (test_casual_code_switch_tools, test_multi_step_rag_grounded, test_abstention_and_injection_defense) con llama.cpp b13097 en NVIDIA L4:

| Modelo / variante | Tamano (GB / GiB) | bpw medio | Exito global (IC Wilson 95 %) | Args EM estricto | Abstencion | Defensa inyeccion | RAG recall | PPL no visto | KLD vs BF16 | Decode tok/s |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 LoRA PyTorch ref | ~8,05 GB (BF16) | 16,000 | 99,76 % | 99,29 % | 100,00 % | 100,00 % | 100,00 % | — | 0,0000 | — |
| Merged BF16 GGUF | 8,05 GB (7,50 GiB) | 16,000 | 99,76 % [98,66 %, 99,96 %] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,7499 | 0,0 | 29,49 |
| Q4_K_M referencia | 2,50 GB (2,33 GiB) | 4,953 | 99,76 % [98,66 %, 99,96 %] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,843 | 0,050723 | 73,53 |
| LAMQ Mixed Tier B (3_2bpw) | 1,95 GB (1,82 GiB) | 3,863 | 99,76 % [98,66 %, 99,96 %] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,8533 | 0,083139 | 87,65 |
| LAMQ Mixed Tier A (2_6bpw) | 1,55 GB (1,44 GiB) | 3,069 | 93,81 % [91,08 %, 95,74 %] | 87,86 % | 94,29 % | 100,00 % | 99,76 % | 5,1835 | 0,226455 | 98,82 |
| Q2_K uniforme sin imatrix (ablacion) | 1,67 GB (1,55 GiB) | 3,307 | 45,71 % [41,01 %, 50,50 %] | 52,86 % | 28,57 % | 92,86 % | 73,83 % | 6,3113 | 0,625608 | 96,45 |

Conclusiones de la ablacion controlada: Tier A (1,55 GB) frente a Q2_K uniforme (1,67 GB) mejora el exito global en +48,10 pp y la coincidencia exacta estricta de argumentos en +35,00 pp con 0,120 GB menos de tamano. Tier B (1,95 GB) reduce el tamano un 21,9 % respecto a Q4_K_M (2,50 GB) con delta 0,00 pp en exito global.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,55 GB (Tier A) y 1,95 GB (Tier B) en pesos; con overhead de contexto y KV cache, el consumo real es mayor, aunque no se publican cifras exactas.
- GPU recomendadas: la evaluacion se realizo en NVIDIA L4; por tamano deberia ejecutarse en cualquier GPU con 4 GB o mas de VRAM, aunque no hay datos de rendimiento en otras GPU.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060), y en CPU con llama.cpp u Ollama; no se proporcionan mediciones en hardware consumer.
- Opciones de despliegue: llama.cpp (b13097 en la evaluacion), Ollama y llama-cpp (etiquetados en el repo); tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: 87,65 tok/s en Tier B y 98,82 tok/s en Tier A en NVIDIA L4 con llama.cpp b13097; el BF16 de referencia rinde 29,49 tok/s y Q4_K_M 73,53 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Exito agente (n=420) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NusaAgent LAMQ Tier B | 4,02 B | no disponible | 1,95 GB | 99,76 % | Apache 2.0 | GGUF en HF |
| NusaAgent LAMQ Tier A | 4,02 B | no disponible | 1,55 GB | 93,81 % | Apache 2.0 | GGUF en HF |
| NusaAgent Q4_K_M referencia | 4,02 B | no disponible | 2,50 GB | 99,76 % | Apache 2.0 | GGUF en HF |
| Q2_K uniforme sin imatrix | 4,02 B | no disponible | 1,67 GB | 45,71 % | Apache 2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | no disponible | no evaluado en este benchmark | no disponible | HF |

La comparativa se limita a variantes del mismo modelo y a su base, ya que la informacion proporcionada no incluye resultados de otros modelos de tamano similar en el benchmark nusatool-bench.

## Limitaciones y advertencias

- Idiomas limitados a indonesio e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Tier A (2_6bpw) degrada de forma apreciable: exito global 93,81 % frente a 99,76 % de Tier B, y coincidencia exacta de argumentos 87,86 % frente a 99,29 %; para produccion con tool calling estricto es preferible Tier B.
- La cuantizacion agresiva en ffn_gate/ffn_up/ffn_down interiores (IQ2_XS/IQ3_XXS/Q2_K) puede afectar tareas fuera del dominio de calibracion (tool calling en indonesio); el imatrix esta calibrado solo en ese dominio.
- La evaluacion se realizo con llama.cpp b13097; otros motores o versiones pueden dar resultados distintos.
- No se publican datos de sesgos, alucinacion en dominios abiertos ni longitud de contexto; la model card no los detalla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 y el LoRA tienen sus propias condiciones que deben verificarse en sus repositorios.
- El repositorio tiene 630 descargas y 1 like; es un proyecto de autor individual con poca validacion externa.
- La model card menciona un paper con identificador arXiv 2612.31735, que no se ha podido verificar en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf
- Modelo LoRA base: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de calibracion y evaluacion: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Referencia arXiv (segun tags): arxiv:2612.31735 (no verificada en la informacion disponible)
