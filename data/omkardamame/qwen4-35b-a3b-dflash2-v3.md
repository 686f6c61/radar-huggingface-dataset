# omkardamame/Qwen4-35B-A3B-DFlash2-v3

## Resumen

Qwen4-35B-A3B-DFlash2-v3 es un modelo borrador (draft model) de decodificacion especulativa DFlash 2, publicado por el usuario omkardamame, pensado para acelerar la generacion del modelo objetivo Qwen4-35B-A3B. No es un modelo de proposito general: es un drafter de 5 capas y 395 millones de parametros en BF16 que propone tokens candidatos que el modelo objetivo verifica, de modo que la aceleracion es sin perdida de calidad (lossless). Se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 0,8 GB.

La version v3 se apoya en un corpus on-policy de 4.283 documentos y 25,2 millones de tokens brutos generados con el modelo objetivo, con destilacion de logits top-64 en BF16 hasta 32K de contexto real, y entrenamiento con objetivos especificos de decodificacion especulativa (ponderacion dinamica de posiciones D-PACE/D-PAL, perdida LK con annealing de KL a Total Variation, enmascarado de prefijo variable VP-Drafter y autoalimentacion del selector secuencial). Incluye QAT de 7 pasos para el empaquetado NVFP4_PLANES de Basalt, manteniendo compatibilidad con Q8_0 y BF16.

Su relevancia es practica: en una RTX 5070 Ti de 16 GB con Basalt v0.8.0, el autor reporta una media de 557,8 tok/s frente a 545,9 tok/s de la version v2 en 308 prompts, con mejoras en las siete suites evaluadas y verificacion de contexto largo de 595,7K tokens y vision de 12 MP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft model de 5 capas para decodificacion especulativa DFlash 2 |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | Hasta 32K durante el entrenamiento; el contexto efectivo lo fija el modelo objetivo (se reporta verificacion a 595,7K tokens con KV int8) |
| Tipos de cuantizacion | BF16, Q8_0 y NVFP4_PLANES (QAT) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de 5 capas en BF16 con un bloque de borrador de 8 tokens, disenado para el runtime Basalt v0.8.0 o superior y para cualquier runtime compatible con DFlash 2. El entrenamiento se realizo sobre 4.283 documentos y 25,2 millones de tokens brutos, todos ellos rollouts on-policy del modelo objetivo, sin datos sinteticos, cubriendo agentes de codigo, tool calling, parches multi-fichero, Python de sistemas, matematicas y razonamiento, y documentos de contexto largo real de 12K a 32K tokens (LongBench-v2, SWE-smith, opc-sft-stage2, OpenCodeInstruct, glaive-function-calling-v2 y tareas de estilo BFCL).

La destilacion usa captura completa en GPU de caracteristicas BF16 de 5 taps y logits top-64 hasta 32K de contexto real, con alineacion hibrida en los tokens frontera de cuantizacion del objetivo para que el drafter coincida con el servicio NVFP4 del modelo objetivo. Los objetivos de entrenamiento incluyen ponderacion dinamica de posiciones (D-PACE/D-PAL) basada en la probabilidad de supervivencia exacta de los slots previos, perdida LK con annealing de KL a Total Variation combinada con Rényi-1/2 y longitud aceptada esperada directa (EAL/WTV), enmascarado de prefijo variable (VP-Drafter) con 1 a 3 tokens visibles aleatorios, y autoalimentacion del selector secuencial sobre su propio greedy_path bajo la lista corta de 24.000 tokens de vocabulario de borrador (qwen4-mtp.txt). Se aplico QAT STE de etapa 2 en 7 pasos sobre las 35 proyecciones de atencion y MLP con la rejilla ScaleSweep UE4M3 4/6 de Basalt, manteniendo fc.weight congelado para el empaquetado Q8_0 y conv/selector en BF16.

## Capacidades

- Decodificacion especulativa sin perdida: propone tokens que el modelo objetivo verifica, acelerando la generacion sin alterar la calidad del objetivo.
- Soporte de bloques de borrador de 8 tokens con selector secuencial y lista corta de 24.000 tokens.
- Entrenado especificamente para cargas de agentes de codigo, tool calling y parches multi-fichero.
- Compatibilidad con contexto largo real de hasta 32K en entrenamiento y verificacion practica a 595,7K tokens con KV int8.
- Alineado con el empaquetado NVFP4_PLANES de Basalt, con compatibilidad adicional Q8_0 y BF16.
- No es un modelo de proposito general: no genera respuestas finales por si mismo, no tiene modo thinking propio ni capacidades de vision o audio propias; estas dependen del modelo objetivo.

## Casos de uso

- Aceleracion de agentes de codigo en produccion: el drafter se acopla al modelo objetivo Qwen4-35B-A3B en Basalt para reducir la latencia de generacion en tareas de edicion multi-fichero y parches de repositorio, con ganancias reportadas del 5,5% en depuracion de codigo.
- Servicio de tool calling de alto volumen: en BFCL v4 el autor reporta 547,4 tok/s y 106/120 aciertos, lo que lo hace adecuado para backends que gestionan muchas llamadas a funciones encadenadas.
- Razonamiento matematico y logico interactivo: con 572,9 tok/s en AIME 2025 y 633,7 tok/s en razonamiento logico, es util en asistentes que resuelven problemas paso a paso con verificacion del objetivo.
- Procesamiento de documentos largos: con verificacion de Needle-in-a-Haystack a 595,7K tokens y 9.467 tok/s de prefill, sirve para pipelines de analisis de contratos, informes o bases de codigo extensas.
- Despliegue en GPU de consumo: cabe junto al modelo objetivo en una RTX 5070 Ti de 16 GB con KV int8 y 600K de contexto maximo, lo que permite servir el objetivo en hardware de gama media.
- Evaluacion comparativa de drafters: util como referencia para medir aceptacion y velocidad de decodificacion especulativa en suites propias antes de adoptar un drafter en produccion.
- Integracion en pipelines CI/CD de generacion de codigo: al ser lossless, puede activarse o desactivarse sin cambiar la salida del modelo objetivo, lo que simplifica el despliegue y la validacion.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5070 Ti de 16 GB, Basalt v0.8.0, KV int8, contexto maximo 600K, sin flags con perdida, 308 prompts y unos 400.000 tokens generados:

| Suite (N prompts) | DFlash2-v2 | DFlash2-v3 | Diferencia |
|---|---:|---:|---:|
| HumanEval+ (N=82) | 732,9 tok/s (63/82) | 735,4 tok/s (62/82) | +2,5 tok/s |
| Depuracion de codigo (N=24) | 587,5 tok/s (14/24) | 619,8 tok/s (12/24) | +32,3 tok/s (+5,5%) |
| LiveCodeBench v6 (N=30) | 467,7 tok/s (13/30) | 476,3 tok/s (16/30) | +8,6 tok/s (+1,8%) |
| AIME 2025 (N=30) | 562,4 tok/s (27/30) | 572,9 tok/s (24/30) | +10,5 tok/s (+1,9%) |
| Razonamiento logico (N=16) | 627,0 tok/s (13/16) | 633,7 tok/s (16/16) | +6,7 tok/s (+1,1%) |
| BFCL v4 tool calling (N=120) | 533,0 tok/s (101/120) | 547,4 tok/s (106/120) | +14,4 tok/s (+2,7%) |
| Contexto largo (N=6) | 310,8 tok/s (6/6) | 318,9 tok/s (6/6) | +8,1 tok/s (+2,6%) |
| Media 7 suites (N=308) | 545,9 tok/s (237/308) | 557,8 tok/s (242/308) | +11,9 tok/s (7/7 victorias) |

Verificaciones adicionales reportadas: Needle-in-a-Haystack a 595,7K tokens en 63,7 s (9.467 tok/s de prefill, 15.658 MiB de VRAM), vision dinamica de 12 MP (4000x3000) en 7,5 s, y pico de agente multi-herramienta de 488,9 tok/s con 90% de aceptacion y 6,00 tokens de borrador de media. Frente al drafter stock RadixArk (400,4 tok/s en BFCL v4) las generaciones v1, v2 y v3 muestran mejoras crecientes; la comparativa completa de la model card esta truncada.

## Requisitos de hardware

- VRAM del drafter: 0,8 GB de repositorio; en BF16 ocupa menos de 1 GB adicional junto al modelo objetivo.
- Configuracion verificada: RTX 5070 Ti de 16 GB con 30 GiB de DDR5, KV int8, contexto maximo 600K, vram-reserve-mib 96 y Swap 0B; pico observado de 15.658 a 15.660 MiB de VRAM.
- GPU recomendadas: RTX 5070 Ti de 16 GB (verificada por el autor); para el objetivo Qwen4-35B-A3B en NVFP4 se requiere una GPU con soporte NVFP4 y al menos 16 GB.
- Cabe en GPU de consumo: si, en RTX 5070 Ti de 16 GB con el objetivo cuantizado en NVFP4_PLANES y KV int8.
- Opciones de despliegue: Basalt v0.8.0 o superior (runtime de referencia) y cualquier runtime compatible con DFlash 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 557,8 tok/s de media en 7 suites; 318,9 tok/s en contexto largo; 9.467 tok/s de prefill a 595,7K tokens; 488,9 tok/s en agente multi-herramienta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BFCL v4 (N=120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2-v3 (este) | 395,2M | 32K entrenamiento; objetivo hasta 600K | 106/120 a 547,4 tok/s | apache-2.0 | Hugging Face, 180 descargas |
| DFlash2-v2 | no disponible | no disponible | 101/120 a 533,0 tok/s | no disponible | Hugging Face |
| DFlash2-v1 | no disponible | no disponible | 95-96/120 a 525,7-534,1 tok/s | no disponible | Hugging Face |
| RadixArk/Dflash2 (stock) | no disponible | no disponible | 95/120 a 400,4 tok/s | no disponible | Hugging Face |

La comparativa se limita a generaciones del mismo drafter; no se han encontrado en la informacion disponible drafters alternativos de otros autores para Qwen4-35B-A3B.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y un runtime DFlash 2 (Basalt v0.8.0 o superior); no genera respuestas finales por si mismo.
- Los benchmarks son mediciones del autor en un unico entorno (RTX 5070 Ti, Basalt v0.8.0) y no han sido replicados de forma independiente.
- Los datos de idiomas soportados no estan disponibles; el rendimiento multilingue depende del modelo objetivo.
- El modelo tiene 180 descargas y 0 likes, por lo que la validacion de la comunidad es escasa.
- El repositorio declara seis modelos base encadenados (RadixArk, omkardamame v2, dari-ai, incoai, quant-mind y Blackfrost-AI), lo que dificulta trazar la procedencia exacta de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base encadenados no se detallan en la informacion disponible y conviene verificarlas antes de produccion.
- El empaquetado NVFP4_PLANES requiere soporte de hardware y runtime especificos; fuera de ese entorno hay que usar Q8_0 o BF16.
- La model card del autor esta truncada en la comparativa de generaciones, por lo que faltan datos de las versiones v1 y v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v3
- Modelo base RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Version anterior v2: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v2
- Version anterior v1: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v1
- Objetivo NVFP4 en Basalt: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Hilo de Reddit sobre Qwen4-35B-A3B: http://go/v1/AXGCtUs5pjxwayhfWAEn4xDShvulcIcZxj5LUg1ngoM-QNFdK2dEmWTe4A8y9wjlEw248RlQth0aZLHbaLJSfcq_KEHxuoiqiFPe1eq2riPeCxh-mdpuptojHVUwiz7R724nQfnWS_MlkIkClipr49Bp6mF1GYtbPWSVvkQEC6S3eECu4NjtHYQGHkGSjw-xZEWYvBahVzwDELgfnCIOLI_klSe_DCSxcsz8VqfAT4H0AdzdU5gGe2rWefaRhP7uUe2Hmmz3ZT3dePGy-lvAJh31_w
