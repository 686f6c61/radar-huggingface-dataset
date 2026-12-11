# ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4

## Resumen

Qwen4-35B-A3B-NVFP4-BF16Top4 es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Se trata de una variante NVFP4 (FP4 de 4 bits) generada con ModelOpt y pensada para su despliegue en motores de inferencia SGLang y vLLM sobre hardware Blackwell. La particularidad de esta version es que mantiene en BF16 sin perdida las cuatro capas MoE mas sensibles a la cuantizacion (capas 0, 2, 7 y 15), mientras que las 36 restantes se cuantizan a NVFP4 con block_size=16 y escalas calibradas en BF16.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B original: 40 capas, atencion completa QSA en las capas iniciales y un total de 41.469.122.416 parametros en pesos. Incluye ademas los pesos MTP (multi-token prediction) sin perdida en BF16 y una tabla PLE de n-gramas en FP8-E4M3 que se mantiene en disco o RAM de host (20,5 GB), de modo que los pesos en VRAM ascienden a 31,0 GB.

Su relevancia practica es doble: por un lado reduce el coste de memoria frente al BF16 de referencia (72,7 GB) manteniendo una divergencia KLD baja; por otro, mejora la fidelidad respecto a otras cuantizaciones NVFP4 del mismo modelo base, con un KLD de codificacion agentica de 0,02677 frente a 0,02920 de la variante RadixArk. Esta pensado para equipos que ya operan sobre GPUs Blackwell y quieren servir el modelo con el minimo compromiso de calidad por bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, atencion QSA |
| Parametros totales | 41.469.122.416 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en 36 capas MoE; BF16 en 4 capas MoE; FP8-E4M3 en tabla PLE; BF16 en pesos MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 62,6 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte del checkpoint Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 40 capas que combina capas de atencion completa QSA con capas MoE y una tabla PLE de n-gramas en FP8. La receta de cuantizacion aplicada por ProCreations se basa en un barrido de sensibilidad KLD capa a capa sobre las 40 capas MoE: las cuatro con mayor impacto en la divergencia (0, 2, 7 y 15, correspondientes a la primera capa, la posterior a PLE y las primeras de atencion completa QSA) se conservan integras en BF16. Las 36 restantes se cuantizan a NVFP4 con `local_hessian` y `fp8_scale_sweep=True`, block_size=16, y escalas de entrada por capa calibradas exactamente en BF16 como `amax / 2688`.

Los pesos MTP se actualizaron el 2026-12-09 a la release MTP de Qwen del 2026-12-07 (commit `e45bb952`) y se mantienen en BF16 sin perdida (31 tensores `mtp.*`). La tabla PLE se distribuye en 128 shards FP8-E4M3 con `weight_scale` de forma `(1,)`. El resultado son 31,0 GB de pesos en VRAM mas 20,5 GB de tabla PLE en disco o RAM de host.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Codificacion y tareas agenticas de codigo, con KLD medido especificamente en dominios de coding y Agentic Coding.
- Razonamiento matematico, con KLD medido en el dominio Math.
- Manejo de contexto largo, con evaluacion especifica a 8K tokens (LongCtx 8K KLD).
- Decodificacion especulativa mediante los pesos MTP incluidos en BF16.
- Compatibilidad con SGLang y vLLM como motores de inferencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de codigo en produccion sobre GPUs Blackwell: el modelo mantiene un KLD de codificacion de 0,02710, lo que permite integrarlo en pipelines de CI/CD y asistentes de IDE con una degradacion medible y acotada frente al BF16.
- Despliegue de agentes de codificacion: el KLD especifico de Agentic Coding (0,02677) es el mas bajo de la familia NVFP4 del mismo autor, adecuado para tareas de edicion multi-archivo y razonamiento sobre repositorios.
- Inferencia con contexto largo: la evaluacion a 8K tokens (KLD 0,01896) respalda su uso en analisis de documentos extensos y resumen de conversaciones largas.
- Razonamiento matematico asistido: con KLD de Math de 0,02387, sirve para resolver problemas paso a paso en entornos educativos o de analisis cuantitativo.
- Serving de alto rendimiento con SGLang o vLLM: al ocupar 31,0 GB de VRAM mas 20,5 GB de tabla PLE en host, encaja en nodos con B200 y permite mayor densidad de instancias que el BF16 de 72,7 GB.
- Decodificacion especulativa acelerada: los pesos MTP en BF16 permiten activar multi-token prediction para reducir latencia en generacion interactiva.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de calidad para equipos que calibran el compromiso entre bits y fidelidad en modelos MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre kernels SGLang reales en Blackwell B200. KLD menor es mejor; precision mayor es mejor.

| Checkpoint | Formato | Pesos VRAM | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Precision 48 prompts | Long. tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 72,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 39,7 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 (W4A4) | 26,4 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 (W4A4) | 26,4 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 31,0 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 | W4A8 NVFP4/FP8 | 26,4 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | 52,08% (25/48) | 0,782x |
| ProCreations EXL3 3,05bpw | EXL3 | 17,3 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3 4,5bpw | EXL3 | 23,3 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3 5,05bpw | EXL3 | 25,4 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3 6,05bpw | EXL3 | 29,4 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

Frente a la variante NVFP4 del mismo autor, esta version reduce el KLD agentico un 4,3% y el de codificacion un 5,1%, a cambio de 4,6 GB adicionales de VRAM y una precision en el conjunto de 48 prompts ligeramente inferior (56,25% frente a 58,33%). No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 31,0 GB (28,9 GiB) de pesos en GPU, mas 20,5 GB (19,1 GiB) de tabla PLE en disco o RAM de host. Total en el sistema: 51,5 GB.
- GPU recomendadas: NVIDIA B200 (Blackwell), unico hardware con kernels NVFP4 validados en los benchmarks del autor.
- Cabe en GPU de consumo: no disponible; NVFP4 requiere soporte de hardware Blackwell y no se ha validado en RTX 4090 ni en generaciones anteriores.
- Opciones de despliegue: SGLang y vLLM, ambos compatibles con NVFP4 segun el autor.
- Latencia y throughput: no disponibles de forma directa; el autor reporta una longitud de tokens de 1,063x respecto a BF16, lo que sugiere una generacion ligeramente mas larga por prompt en la misma tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos VRAM | Formato | Agentic KLD | Licencia |
|---|---|---:|---|---:|---|
| ProCreations NVFP4-BF16Top4 (este) | 41,47B | 31,0 GB | NVFP4 + BF16 mixto | 0,02677 | apache-2.0 |
| ProCreations NVFP4 | 41,47B | 26,4 GB | NVFP4 (W4A4) | 0,02797 | apache-2.0 |
| RadixArk NVFP4 | 41,47B | 26,4 GB | NVFP4 (W4A4) | 0,02920 | no disponible |
| Qwen4-35B-A3B-FP8 | 41,47B | 39,7 GB | FP8 oficial | 0,01487 | no disponible |
| ProCreations EXL3 6,05bpw | 41,47B | 29,4 GB | EXL3 6,05bpw | 0,01018 | apache-2.0 |

La variante EXL3 6,05bpw ofrece mejor fidelidad (KLD agentico 0,01018) con 29,4 GB, pero esta pensada para motores EXL3 y no para SGLang/vLLM con NVFP4. La FP8 oficial mantiene mejor KLD que cualquier NVFP4, a costa de 39,7 GB. Este checkpoint se situa como la opcion NVFP4 de mayor fidelidad de la familia, con un coste de 4,6 GB extra frente a la NVFP4 estandar del mismo autor.

## Limitaciones y advertencias

- Es una cuantizacion: introduce divergencia respecto al BF16 (KLD agentico 0,02677), no es un modelo equivalente al original.
- Requiere hardware Blackwell con soporte NVFP4; no hay validacion en GPUs Ampere, Ada ni en consumer.
- La tabla PLE de 20,5 GB debe residir en disco o RAM de host, lo que anade requisitos de sistema mas alla de la VRAM.
- Precision en el conjunto de 48 prompts del 56,25%, inferior al 58,33% de la NVFP4 estandar y al 60,42% del BF16.
- La longitud de tokens generada es 1,063x la de BF16, lo que puede aumentar el coste por peticion frente a otras variantes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de produccion.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El autor solo publica metricas KLD y de precision sobre 48 prompts; no hay evaluaciones estandar (MMLU, HumanEval) que permitan comparaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-W4A8: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Variante EXL3 3,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
