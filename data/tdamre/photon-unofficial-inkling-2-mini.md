# Tdamre/Photon-Unofficial-Inkling-2-Mini

## Resumen

Photon-Unofficial-Inkling-2-Mini es un sidecar de compresion jerarquica en formato GGUF publicado por el usuario Tdamre bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo: es un adaptador de compresion de 22.161.285 parametros (84,55 MiB en FP32) disenado para acoplarse a thinkingmachines/Inkling-2-Mini, un modelo base de tipo MoE, y reducir el coste de memoria de la cache KV en inferencia de contexto largo. El sidecar se inspira en el trabajo PHOTON presentado en ACL 2026 (arXiv:2512.20687) y en las tecnicas de cuantizacion TurboQuant de Google (arXiv:2504.19874).

El adaptador implementa una jerarquia de dos niveles (L=2) con factores de compresion C1=16 y C2=8, lo que da un stride total B=128, y una anchura de sidecar d=512. Se inicializa mediante SVD de la matriz de embeddings del modelo base (2304 a 512 dimensiones) y se entrena con un objetivo de reconstruccion multinivel combinado con autodestilacion del profesor de la capa 48. El resultado declarado es una compresion de la cache KV de hasta 0,057 bits por elemento a 128K de contexto, con una retencion de calidad del 100% en tareas de recuperacion needle-in-a-haystack.

La relevancia actual del proyecto radica en que permite ejecutar inferencia con 128K de contexto sobre un modelo de 26B parametros en una GPU consumer de 12 GB, combinando el cuantizado IQ3_S del modelo base (10,50 GB) con el sidecar plegado (231,8 MiB) y una cache KV fija en Q4_0 (85,5 MiB), alcanzando 97,3 tok/s de decodificacion y 469 ms de TTFT. Es, sin embargo, un artefacto no oficial, sin publicacion revisada por pares y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de compresion jerarquica (L=2, C1=16, C2=8, B=128, d=512) sobre modelo base MoE |
| Parametros totales | 22.161.285 (sidecar); modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (soportada por el modelo base con el sidecar) |
| Tipos de cuantizacion | FP32 (sidecar); IQ3_S, UD-Q4_K_XL (base); F16, Q5_0, Q4_0 (cache KV) |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tensores FP32) |

## Arquitectura y entrenamiento

El sidecar implementa una compresion jerarquica de dos niveles sobre la representacion de embeddings del modelo base. La capa L0 (2304 dimensiones) se proyecta a L1 con factor C1=16, y L1 se proyecta a L2 con factor C2=8, resultando en un stride total B=128 y una anchura de sidecar d=512. La inicializacion se realiza mediante descomposicion en valores singulares (SVD) de la matriz token_embd.weight normalizada con RMS, reduciendo de 2304 a 512 dimensiones. El objetivo de entrenamiento combina reconstruccion multinivel (con peso alpha_rec=0,35), autodestilacion del profesor profundo de la capa 48 y alineamiento de formas superficiales BPE en ingles y japones.

Los datos de entrenamiento declarados son corpus generales locales (FineWeb-Edu, WikiText-103, FineMath) sin solapamiento con benchmarks. El autor reporta metricas en held-out: L_rec=0,1616, recuperacion Top-1 en L1 sobre 1.024 chunks no vistos del 100,0% y Top-1 L0 en japones a ingles del 88,9%. Ademas, el sidecar integra tecnicas de TurboQuant: Turbo2-MSE (2,12 bpe) con 11,8 veces menos KL que Q2_0 uniforme por bloques de 32, y QJL de 1 bit que reduce el sesgo de contraccion de claves alineadas 14,1 veces (de -10,88% a +0,77%). La composicion de RecGen (16x) con Turbo2-QJL y Turbo1-MSE alcanza 0,074 y 0,039 bpe efectivos con 100,0% de acuerdo de tokens.

## Capacidades

- Compresion de cache KV para contexto largo: reduce la huella de memoria de la cache KV de 384,0 MiB (F16) a 85,5 MiB (Q4_0 SWA) en 128K de contexto.
- Recuperacion needle-in-a-haystack: 7/7 en tareas de 32K+60K y 100% en recuperacion de clave unica de 4K a 32K.
- Desambiguacion de informacion similar: 6/6 (100%) frente a 3/6 (50%) del transformer con contexto completo.
- Sintesis entre entidades: 3/3 (100%) en tareas de sintesis cross-entity.
- Capacidades multilingues limitadas a ingles y japones (alineamiento BPE EN/JA).
- Generacion de codigo y matematicas de forma corta: 6/8 en pruebas cortas de codigo, matematicas y japones.
- Compatibilidad zero-shot con el cuantizado IQ3_S de ISTA-DASLab, con retencion del 99,2% del modelo base.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia de contexto largo en GPU consumer de 12 GB: combinando el base IQ3_S (10,50 GB) con el sidecar plegado (231,8 MiB) y KV en Q4_0 (85,5 MiB), se ejecuta un modelo de 26B con 128K de contexto en aproximadamente 10,82 GB de VRAM total, con 97,3 tok/s de decodificacion y 469 ms de TTFT. Adecuado para desarrolladores con RTX 3060 de 12 GB o similares.
- Analisis de documentos extensos: la recuperacion needle-in-a-haystack al 100% en ventanas de 4K a 32K permite procesar contratos, informes o articulos largos y localizar pasajes concretos sin perder precision por la compresion.
- Desambiguacion de entidades en corpus densos: la puntuacion 6/6 en similar-info disambiguation frente al 50% del transformer completo lo hace util para tareas donde varias entidades comparten atributos parecidos, como resumenes financieros o expedientes legales.
- Sintesis cross-entity: con 3/3 en tareas de sintesis entre entidades, sirve para generar informes que integran informacion dispersa en un mismo documento largo, por ejemplo fichas de producto con especificaciones repartidas.
- Procesamiento bilingue ingles-japones: el alineamiento BPE EN/JA y el 88,9% de Top-1 en traduccion L0 JA a EN permiten tareas de recuperacion y resumen en corpus mixtos de ambos idiomas.
- Evaluacion e investigacion de compresion KV: el codigo y los benchmarks publicados en el repositorio permiten reproducir las mediciones de bpe efectivo, KL y sesgo QJL para estudiar tecnicas de cuantizacion sub-bit en atencion con valores atipicos de cola pesada.
- Despliegue en pipelines de CI/CD para pruebas de regresion de contexto largo: el sidecar se puede plegar en el modelo base y comparar la calidad frente al transformer completo con un coste de memoria reducido, integrandolo en suites de evaluacion automatizadas.

## Benchmarks y rendimiento

| Configuracion | Base (GB) | KV fijo CUDA | Sidecar+plegado (MiB) | Prefill 64K (tok/s) | Prefill 128K (tok/s) | Decode (tok/s) | Score 32K+60K |
|---|---:|---:|---:|---:|---:|---:|---:|
| UD-Q4_K_XL + PHOTON (F16, fa=0) | 16,42 | 264,0 MiB | 231,8 | 66,1K | 132,8K | 53,9 | 7/7 |
| UD-Q4_K_XL + PHOTON (F16, fa=1) | 16,42 | 384,0 MiB | 231,8 | 105,4K | 212,6K | 55,2 | 7/7 |
| UD-Q4_K_XL + PHOTON (Q5_0, fa=1) | 16,42 | 132,0 MiB | 231,8 | 98,2K | — | 51,7 | 7/7 |
| UD-Q4_K_XL + PHOTON (Q4_0 SWA, fa=1) | 16,42 | 85,5 MiB (0,057 bpe@128K) | 231,8 | 102,4K | — | 51,2 | 7/7 |
| IQ3_S zero-shot + PHOTON (F16) | 10,50 | 304,0 MiB | 231,8 | 140,0K | 272,8K | 100,9 | 7/7 |
| IQ3_S zero-shot + PHOTON (Q4_0) | 10,50 | 85,5 MiB (~10,82 GB total) | 231,8 | 135,3K | 273,0K | 97,3 | 7/7 |

Evaluacion de calidad sobre 39 casos:

| Categoria | Transformer contexto completo | PHOTON no oficial |
|---|---:|---:|
| Codigo/matematicas/JA cortos (8) | 6/8 | 6/8 |
| Recuperacion de clave unica 4K-32K (9) | 9/9 | 9/9 |
| Recuperacion multi-clave 4K-32K (3) | 3/3 | 3/3 |
| Desambiguacion de informacion similar (6) | 3/6 (50%) | 6/6 (100%) |
| Sintesis cross-entity (3) | 3/3 | 3/3 (100%) |
| Resumen 4K-32K (3) | 1/3 | 0/3 |
| Dominios no vistos sin solapamiento (6) | — | 6/6 (100%) |

Datos de TurboQuant: Turbo2-MSE (2,12 bpe) logra KL de 0,437 frente a 5,141 de Q2_0 uniforme por bloques de 32 (11,8 veces menor). QJL de 1 bit reduce el sesgo de contraccion de claves alineadas de -10,88% a +0,77% (14,1 veces). La composicion RecGen 16x con Turbo2-QJL y Turbo1-MSE alcanza 0,074 bpe efectivos (215,6x) y 0,039 bpe efectivos (409,6x) con 100,0% de acuerdo de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,82 GB en la configuracion mas ajustada (IQ3_S base de 10,50 GB + sidecar plegado de 231,8 MiB + KV Q4_0 de 85,5 MiB); 16,42 GB + 231,8 MiB + KV en la configuracion UD-Q4_K_XL.
- GPU recomendadas: RTX 4090 (mediciones realizadas), A100 y H100 para mayor throughput; RTX 3060 de 12 GB o RTX 4070 Ti para la configuracion IQ3_S de 10,82 GB.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con el cuantizado IQ3_S; en tarjetas de 24 GB con UD-Q4_K_XL.
- Opciones de despliegue: llama.cpp con soporte GGUF y el motor TurboQuant incluido en el repositorio del autor; vLLM, TGI y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput medidos en RTX 4090: TTFT de 469 ms a 128K con IQ3_S + Q4_0; 591 ms a 64K con UD-Q4_K_XL + Q4_0 SWA; decodificacion de 97,3 a 100,9 tok/s con IQ3_S y de 51,2 a 55,2 tok/s con UD-Q4_K_XL. Compresion del sidecar: 7,01 ms para 64K tokens (9,13M tok/s) con tablas de lookup FP16 plegadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photon-Unofficial-Inkling-2-Mini | 22,16 M (sidecar) | 128K | Compresion KV jerarquica + TurboQuant | Apache 2.0 | GGUF en HF; 0 descargas |
| Inkling-2-Mini (base) | no disponible (MoE, 26B segun el autor) | 128K con sidecar | Transformer MoE | no disponible | HF (thinkingmachines) |
| Inkling-2-Mini-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | 128K con sidecar | Cuantizado IQ3_S del base | no disponible | HF; compatible zero-shot |
| PHOTON original (Fujitsu, ACL 2026) | no disponible | no disponible | Compresion jerarquica de referencia | no disponible | Paper arXiv:2512.20687 |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoria mas alla de los ya incluidos en la tabla de rendimiento.

## Limitaciones y advertencias

- Proyecto no oficial: no esta avalado por thinkingmachines ni por ISTA-DASLab; el autor es un tercero (Tdamre) y el artefacto tiene 0 descargas y 0 likes, sin validacion externa.
- Sin revision por pares: las metricas proceden de la model card y del repositorio del autor; no se han verificado de forma independiente.
- Rendimiento en resumen degradado: 0/3 en resumen 4K-32K frente a 1/3 del transformer completo, lo que desaconseja su uso para tareas de sintesis extractiva de documentos largos.
- Idiomas limitados a ingles y japones; no hay soporte declarado de castellano ni de otros idiomas.
- Dependencia del modelo base: el sidecar no funciona de forma autonoma y requiere Inkling-2-Mini o su cuantizado IQ3_S; la calidad final depende de la retencion del 99,2% declarada para IQ3_S.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las pruebas se centran en recuperacion y desambiguacion, no en generacion abierta.
- Sesgos conocidos: no documentados; los corpus de entrenamiento (FineWeb-Edu, WikiText-103, FineMath) pueden introducir sesgos de dominio no analizados.
- Restricciones de licencia: Apache 2.0 permite uso comercial del sidecar, pero la licencia del modelo base debe verificarse por separado y no se detalla en la informacion disponible.
- Caveat de produccion: el motor de inferencia con soporte TurboQuant es propio del autor; la integracion con stacks estandar (vLLM, TGI, Ollama) no esta documentada.
- Fecha de creacion del repositorio (2026-12-06) y referencias a un paper de ACL 2026: verificar la vigencia y disponibilidad de los enlaces antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Photon-Unofficial-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizado compatible: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Repositorio del autor: https://github.com/adybag14-cyber/Photon-unofficial
- Paper no oficial: paper/PHOTON_Unofficial_Paper.md y paper/PHOTON_Unofficial_Paper.tex (en el repositorio)
- Paper PHOTON (Fujitsu, ACL 2026): https://arxiv.org/abs/2512.20687
- Paper TurboQuant (Google): https://arxiv.org/abs/2504.19874
