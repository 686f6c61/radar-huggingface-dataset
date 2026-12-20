# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-SafeRL de Qwen, adaptada por Xylolabs para su ejecucion en hardware Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo base Qwen3-4B-SafeRL es un modelo de lenguaje de 4.000 millones de parametros alineado en seguridad mediante aprendizaje por refuerzo con una recompensa hibrida que combina maximizacion de seguridad, maximizacion de utilidad y minimizacion de rechazos innecesarios.

Esta ficha cubre la variante cuantizada publicada por Xylolabs, que ofrece los pesos en dos formatos de bloque flotante propios de Tensix: `bfloat4_b` (4 bits, carpeta `bfp4-packed/`) y `bfloat8_b` (8 bits, carpeta `bfp8-packed/`), almacenados como tiles de Tensix. El modelo esta pensado para inferencia en aceleradores Tenstorrent mediante el runtime `tensix-runner`, y no para GPU convencionales.

La relevancia actual radica en que demuestra un flujo de cuantizacion especifico para hardware no-GPU (Tenstorrent Blackhole) con perdida de calidad medida (KL frente a BF16 de 0,067 para BFP4 y 0,0011 para BFP8) y rendimiento reportado en tokens por segundo y julios por token, lo que resulta util para evaluar despliegues de bajo consumo energetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), cuantizado a tiles Tensix bfloat4_b / bfloat8_b |
| Parametros totales | 4B (modelo base Qwen3-4B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8), block floating point en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 7,5 GB (packed: 3,612 GB BFP4; 5,428 GB BFP8) |
| Modelo base | Qwen/Qwen3-4B-SafeRL |
| Libreria | transformers (tags), runtime tensix-runner |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B original: un transformer decoder-only de 4.000 millones de parametros. Sobre esa base, Qwen aplico un proceso de alineamiento por refuerzo (RL) con una funcion de recompensa hibrida que optimiza tres objetivos simultaneos: penalizar contenido inseguro detectado por Qwen3Guard-Gen-4B, recompensar respuestas utiles evaluadas por WorldPM-HelpSteer2 y penalizar rechazos innecesarios tambien identificados por Qwen3Guard-Gen-4B. Este esquema busca evitar el comportamiento de rechazo sistematico tipico de algunos modelos alineados.

La contribucion de Xylolabs es la cuantizacion a formatos de bloque flotante propios de Tenstorrent Tensix (`bfloat4_b` y `bfloat8_b`), con los tensores del decoder en el formato cuantizado y el resto en BF16, empaquetados como tiles. La perdida de calidad se mide como divergencia KL frente a BF16 sobre 16.240 posiciones en ingles y coreano (plantilla normal y de chat): 0,067216 para BFP4 y 0,001148 para BFP8. En decodificacion greedy, BFP8 coincide con Transformers en 32/32 casos (1, 2 y 4 chips, PCC minimo por capa >= 0,999975) y BFP4 en 31+1/32. No se proporcionan detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento en modo "think" y modo no-think (heredado de Qwen3-4B-SafeRL; la model card menciona etiquetas think).
- Capacidades de codigo y matematicas (evaluadas con AIME25, LCB-v6 y GPQA en el modelo base).
- Alineamiento de seguridad reforzado: reduce respuestas inseguras y rechazos innecesarios frente al Qwen3-4B base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Ejecucion en hardware Tenstorrent Blackhole mediante `tensix-runner` y decodificacion trazada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, con rendimiento reportado de hasta 170,65 tokens/s en modo steady con 2 chips en BFP4.
- Inferencia de bajo consumo energetico: el formato BFP4 alcanza 0,622 J/token en 1 chip, adecuado para entornos con restricciones de potencia (74,5 W medidos).
- Asistentes conversacionales con filtros de seguridad: el alineamiento RL con Qwen3Guard-Gen reduce contenido inseguro (tasa de seguridad 86,5 frente a 47,5 del base en Qwen3-235B como evaluador), util en atencion al cliente o moderacion.
- Evaluacion de cuantizacion en produccion: los datos de KL y coincidencia greedy permiten comparar BFP4 frente a BFP8 para decidir el equilibrio calidad/tamano (3,612 GB frente a 5,428 GB).
- Prototipado en investigacion de hardware: sirve como banco de pruebas para estudiar el impacto de block floating point en modelos de 4B en arquitecturas no-GPU.
- Generacion de texto multilingue ingles-coreano: el modelo soporta ambos idiomas y se evaluo en 16.240 posiciones de ambos, adecuado para aplicaciones bilingues en esos idiomas.
- Razonamiento y matematicas en modo think: el modelo base reporta 65,6 en AIME25 (Pass@1) en modo think, util para tareas de razonamiento estructurado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| bfp4-packed | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| bfp4-packed | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| bfp8-packed | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| bfp8-packed | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| bfp8-packed | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

Calidad de cuantizacion:

| Carpeta | Formato decoder | Tamano (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| bfp4-packed | bfloat4_b | 3,612 | 0,067216 |
| bfp8-packed | bfloat8_b | 5,428 | 0,001148 |

Benchmarks del modelo base Qwen3-4B-SafeRL (no del cuantizado) segun la model card:

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | no disponible (dato truncado en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta disenado para Tenstorrent Tensix, no para GPU. En memoria del acelerador, el paquete BFP4 ocupa 3,612 GB y el BFP8 5,428 GB.
- GPU recomendadas: no disponible (el runtime es `tensix-runner` sobre Tenstorrent Blackhole).
- Cabe en consumer GPU: no disponible; los pesos estan en formato de tiles Tensix y requieren desempaquetado a BF16 (`tensix_bfp.packed unpack`) para su uso en otros entornos.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) sobre Tenstorrent Blackhole; `python -m tensix_bfp.packed unpack` para convertir a BF16; vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa segun la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (hasta 170,65 tokens/s en steady con 2 chips en BFP4; 0,622 J/token en 1 chip BFP4).
- Configuracion de chips: 1, 2 o 4 chips Blackhole p300c; TP2/TP4 con `FABRIC_1D_RING`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 | 4B | no disponible | Apache 2.0 | Tenstorrent Blackhole | Cuantizado BFP4/BFP8 en tiles Tensix |
| Qwen3-4B-SafeRL | 4B | no disponible | Apache 2.0 | GPU/CPU (BF16) | Modelo base sin cuantizar |
| Qwen3-4B | 4B | no disponible | Apache 2.0 | GPU/CPU | Base sin alineamiento RL de seguridad |

## Limitaciones y advertencias

- El modelo esta empaquetado en formato de tiles Tensix; no se puede cargar directamente con transformers estandar sin desempaquetar a BF16.
- Solo soporta ingles y coreano segun los metadatos; no se garantiza calidad en otros idiomas.
- La cuantizacion BFP4 introduce una divergencia KL de 0,067 frente a BF16 y una coincidencia greedy de 31+1/32, lo que supone una perdida de calidad no despreciable frente a BFP8 (KL 0,0011).
- Riesgo de alucinacion: no se han publicado tasas especificas para esta variante cuantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card referencia un paper (arxiv:2510.14276) no detallado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Paper (referencia): arxiv:2510.14276
