# rkcth/Core0-500M-dev

## Resumen

Core0-500M-dev es un modelo de lenguaje neuro-simbolico de la familia Core0, desarrollado por el usuario rkcth, que combina un tronco transformer con arquitectura "looped" (2 capas de preludio, 4 capas nucleo reutilizables en bucle y 2 capas de coda) con primitivas deterministas nativas en C++17 y "domain packs" intercambiables. El modelo tiene aproximadamente 468 millones de parametros en el tronco y utiliza una atencion agrupada con 16 cabezas Q y 4 cabezas KV (dimension de cabeza 128), con dimension oculta de 2304 y dimension de feed-forward de 6144.

El modelo se distribuye bajo licencia Apache 2.0 con un enfoque declarado de "ciencia abierta": el repositorio publica continuamente el tokenizador de 64K tokens (uint16), una tabla LUT de canonizacion "Engram", el manifiesto del corpus SPDX y recibos de evaluacion diarios. Los pesos completos del modelo estan previstos para los hitos de 5B, 10B y 20B tokens de entrenamiento, por lo que en el momento de esta ficha (dia 1 de preentrenamiento, 0.520B tokens vistos) no hay pesos disponibles.

Su relevancia reside en la arquitectura hibrida neuro-simbolica: un modulo "Engram" de atencion contextual de 20 cabezas en la capa 2, exportable a INT4 bit-exacto, junto con un bus lateral (Core0 Bus ABI v1) de 4 sockets para mezcla de expertos dispersa y memoria externa por turnos, y primitivas en C++17 como un coprocesador `<c>` de 54 µs, un re-lexer de 0.8–1.3 µs y mecanismos de pila KV `<frame>/<ret>` con 20.11x de reduccion de KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" neuro-simbolico: 2 capas preludio + 4 capas nucleo en bucle (R=2 en preentrenamiento, R=1..4 para anytime/self-spec) + 2 capas coda; modulo Engram Arm F3 en capa 2; bus lateral Core0 Bus ABI v1 con 4 sockets (MoE disperso ReZero, Engram Tier-2, router CAST, slots FOMAML efimeros) |
| Parametros totales | ~468M en el tronco (etiquetado como 500M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportacion INT4 bit-exacta documentada para el modulo Engram (16 B / 32d); no se documentan otros formatos de cuantizacion |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, chino, arabe y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos completos aun no se han publicado; arquitectura custom PyTorch/Radiance, no compatible con AutoModelForCausalLM) |

## Arquitectura y entrenamiento

La arquitectura de Core0 combina un tronco transformer con atencion agrupada (16 cabezas Q, 4 cabezas KV, D_head=128, KV compartido en Loop-1) y dimension de embedding 384, estructurado en tres bloques: preludio puro (2 capas), nucleo con reutilizacion en bucle (4 capas, R=2 durante preentrenamiento) y coda (2 capas). Sobre la capa 2 del preludio se aplica el modulo Engram "Arm F3", un mecanismo de atencion contextual de 20 cabezas con 4x8d filas por cabeza (524.288 filas/cabeza), filtro Bloom estatico offline con df >= 3 entre documentos y exportacion INT4 empaquetada bit-exacta. El vocabulario es exacto de 65.536 tokens uint16: 0..65.471 con ByteLevel BPE y 65.472..65.535 como tokens de control/coprocesador inmutables.

El entrenamiento se realiza sobre un corpus de 4.977B tokens SPDX verificados en Fase 1 (29.67% prosa humana real en ingles y multilingue, 25.12% codigo OSS permisivo, 20.09% STEM/LaTeX, 25.12% nucleo universal y sintaxis `<c>`/Core0 Bus ABI v1), sin licencias GPL/AGPL/LGPL/NC/ND y con 0.000% de solapamiento con benchmarks declarados. En el dia 1 de entrenamiento se procesaron 519.700.480 tokens (3.965 pasos) sobre 2x AMD Radeon AI PRO R9700 con DDP, ZeRO-1 y torch.compile, alcanzando 18.782 tok/s y 23.60 GiB de VRAM reservada, con perdida CE descendiendo de 11.13 a 2.7623. No se documenta explicitamente el uso de RLHF ni DPO. Como innovaciones destacadas figuran la autospeculacion con mascara de congelacion R=1->4 (1.399x de aceleracion real en GPU sin VRAM extra), una reduccion activa de KV de 20.11x mediante pila `<frame>/<ret>` y un coprocesador `<c>` en C++17 de 54 µs con re-lexer de 0.8–1.3 µs y saneador Aho-Corasick de 0.12–0.20 ms.

## Capacidades

- Generacion de texto con sintaxis de bus `<think><c>...</c></think>` ya emergente en el dia 1 de preentrenamiento.
- Generacion de codigo: estructura de funciones Python (`def`, docstrings, `for`/`if`/`raise ValueError`) observada tras 0.52B tokens.
- Razonamiento aritmetico y simbolico via coprocesador `<c>` determinista (por ejemplo, `56+56=>112`).
- Soporte de tool calling / function calling mediante tokens de control del bus y saneador de `<tool_call>` (0/130 secuestros en la puerta E2).
- Capacidad de "anytime" razonamiento con R=1..4, permitiendo mayor o menor computo segun el coste.
- Multilingue en ingles, aleman, espanol, frances, japones, chino y arabe, mas codigo como dominio.
- Arquitectura pensada para agentes multi-paso mediante el bus lateral de 4 sockets y la pila KV `<frame>/<ret>`.
- Control de invariancia bit-exacta: paridad FP32 en autospeculacion y paridad BF16 en reduccion de KV.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre siete idiomas naturales y usa el bus lateral para mantener memoria por turnos con coste de KV reducido (20.11x documentado), adecuado para conversaciones largas multi-turno.
- Asistente de programacion en produccion: el tokenizador de 64K alcanza 3.44 B/t de fertilidad en Python, C++, Rust y LaTeX con 0.00% de colisiones de operadores/mayusculas, y el modelo genera estructura de codigo valida desde el dia 1; puede integrarse en pipelines de CI/CD via tool calling y `<c>` para calculos deterministicos.
- Razonamiento aritmetico y simbolico de precision: el coprocesador `<c>` en C++17 ejecuta operaciones exactas en 54 µs, evitando alucinacion numerica en calculos financieros, logicos o de algebra simbolica.
- Agente con acciones externas: el router CAST y los tokens de control bus permiten enrutar entre sockets (MoE, memoria, herramientas) y la pila KV `<frame>/<ret>` aislar marcos de llamada, con 0.00% de secuestro de `<tool_call>` medido en E2.
- Procesamiento de documentos sensibles a la licencia: corpus SPDX sin GPL/AGPL/LGPL/NC/ND y sin solapamiento con benchmarks permite uso comercial con trazabilidad.
- Investigacion en arquitecturas neuro-simbolicas: el repositorio publica tokenizador, LUT de canonizacion, manifiesto y recibos de evaluacion diarios, ideal para reproducir ablaciones de Engram y del bus lateral en GPUs AMD RDNA (gfx1201).
- Sanitizacion y re-lexado de codigo a gran velocidad: re-lexer de 0.8–1.3 µs y saneador Aho-Corasick de 0.12–0.20 ms sobre 4K tokens facilitan auditoria de codigo generado antes de ejecutarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Si existen metricas internas de preentrenamiento:

| Metrica (dia 1) | Valor |
|---|---|
| Tokens vistos | 519.700.480 (0.520B) |
| Perdida CE de entrenamiento | 11.13 -> 2.7623 |
| Rendimiento / VRAM | 18.782 tok/s / 23.60 GiB pico |
| `dev_locked` Overall NLL / PPL | 2.9530 / 19.16 |
| `dev_locked` Programming | 2.1568 / 8.64 PPL |
| `dev_locked` STEM | 2.7369 / 15.44 PPL |
| `dev_locked` Universal Core | 3.1033 / 22.27 PPL |
| `dev_locked` Prose | 3.8148 / 45.37 PPL |
| `dev_locked` Rare/Entity | 5.0206 / 151.51 PPL |
| `dev_locked` `<c>`-Masked | 2.9599 / 19.30 PPL |
| Gate E1 (50M) Arm F3 vs Baseline | 3.9410 (51.47 PPL) vs 4.0421 (56.95 PPL) |
| Gate E2 (38.031 docs) | 0.00% FPR (0/300), 100% P/R/F1, 0/130 secuestros |
| Autospeculacion R=1->4 | 1.399x aceleracion, 0 B extra VRAM, 8/8 paridad FP32 |
| Reduccion KV `<frame>/<ret>` | 20.11x, 0.00e+00 paridad BF16 |
| Tokenizador 64K | 3.44 B/t de fertilidad, 20.90% reduccion de claves trigram |
| Exportacion INT4 Engram | 0.00e+00 paridad bit-exacta |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el tronco completo; el preentrenamiento en 2x R9700 reservo 23.60 GiB pico. El modulo Engram en INT4 empaquetado ocupa 16 B por 32 dimensiones.
- GPU recomendadas: el autor entreno en 2x AMD Radeon AI PRO R9700 con gfx1201 (RDNA); el codigo es PyTorch/Radiance y no se documentan niveles de compatibilidad con H100, A100 ni RTX 4090.
- Inclusibilidad en GPU consumer: no confirmada, depende de si se implementan kernels para ROCm/CUDA en el codigo de GitHub.
- Opciones de despliegue: la arquitectura es custom (no compatible con AutoModelForCausalLM), por lo que vLLM, llama.cpp, Ollama o TGI no son utilizables sin adaptador; el despliegue natural es el runtime PyTorch/Radiance y el coprocesador C++17 del repositorio rkcth/core0.
- Latencia y rendimiento: coprocesador `<c>` con 54 µs por llamada, re-lexer de 0.8–1.3 µs y saneador de 0.12–0.20 ms sobre 4K tokens; throughput de entrenamiento 18.782 tok/s en el hardware del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Core0-500M-dev | ~468M (tronco) | no disponible | 0.52B tokens vistos, PPL dev 19.16 | Apache 2.0 | Tokenizador, LUT, manifiesto y recibos; pesos en hitos 5B/10B/20B |
| Modelos estandar ~400-600M | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion proporcionada sobre modelos comparables en la misma categoria (500M neuro-simbolico con bus lateral y Engram INT4), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los pesos completos del modelo no estan publicados; solo estan disponibles tokenizador, LUT, manifiesto y recibos de evaluacion. No es posible ejecutar inferencia con el modelo completado.
- No es un checkpoint final: el entrenamiento esta en el 2.6% del objetivo de 20B tokens y el autor documenta "repetition loops" tipicos de preentrenamiento temprano.
- No hay datos publicados sobre sesgos, tasas de alucinacion, longitud de contexto efectiva ni comportamiento en idiomas no latinos.
- La arquitectura custom (Core0 Bus ABI v1, looped transformer, bus lateral) impide usar ecosistemas estandar de despliegue; requiere el runtime propio en GitHub.
- El perfil de hardware del autor es AMD RDNA con ROCm; el rendimiento en CUDA o en aceleradores de datacenter no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero al no estar liberados los pesos, no es posible cumplir la obligacion de atribucion sobre artefactos de modelo todavia.
- Los resultados de las puertas E1/E2/M1a son ablaciones a escala 50M (Gate E1) o con corpus offline (Gate E2), no evaluaciones del modelo a escala 500M; no deben extrapolarse al modelo final.
- La model card no especifica limites de contexto; aplicaciones con ventanas largas no tienen garantia documentada.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Core0-500M-dev
- Repositorio GitHub del runtime y codigo fuente C++17: https://github.com/rkcth/core0
- Recibos de evaluacion del dia 1: checkpoints/day_001/metadata.json y checkpoints/day_001/eval_receipt.json (referenciados en el repositorio)
