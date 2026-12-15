# OpenSiOQ/Qwen4-35B-A3B

## Resumen

OpenSiOQ/Qwen4-35B-A3B es una publicacion de cuantizacion del modelo base Qwen/Qwen4-35B-A3B, distribuida por el usuario OpenSiOQ bajo el formato propietario SIOQ0001 v0.9.3. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos, segun se deduce del sufijo A3B del identificador. La publicacion no contiene pesos en formato estandar, sino contenedores canonicos "Universal Canonical" (layout_abi = 16) disenados para cargarse sin copia en GPUs Blackwell (sm_12x) y Volta (sm_70).

El repositorio ocupa 0,8 GB e incluye tres paquetes: uno de 31,8 GiB en receta NVFP4 mixta (4/6 SoScale NVFP4 + FP6_E2M3), otro de 39,2 GiB en FP6_E2M3 con dense MXFP8 y lm_head en BF16 sin perdida, y un borrador especulativo DFlash2-L0 de 754 MiB. La relevancia de esta ficha es limitada: se trata de una publicacion de cuantizacion de un modelo de terceros, con 0 descargas y 0 likes en el momento de la consulta, y cuya ejecucion depende de un runtime externo (gilby/TensorFold) no estandar.

La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni capacidades del modelo base mas alla del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), segun el sufijo A3B del identificador; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (3B, segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4/6 SoScale), FP6_E2M3, MXFP8 (capa dense), BF16 (lm_head), BF16 (referencia ground-truth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores SIOQ0001 v0.9.3 (layout_abi = 16), no safetensors ni GGUF estandar; runtime gilby/TensorFold |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token. Esta publicacion no reentrena el modelo: parte de los pesos BF16 originales (ground-truth) y aplica recetas de cuantizacion SIOQ0001 v0.9.3 con contenedores canonicos que almacenan las recetas una sola vez y permiten carga zero-copy en Blackwell (sm_12x) y Volta (sm_70).

La receta 7.6bpw-NVFP4 combina cuantizacion 4/6 SoScale NVFP4 con FP6_E2M3 optimizado en L2. La receta 9.1bpw-FP6 usa FP6_E2M3 para las capas MoE, MXFP8 para las capas dense y mantiene el lm_head en BF16 sin perdida. Se incluye ademas un borrador especulativo DFlash2-L0 de 754 MiB para decodificacion especulativa. No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento, segun se infiere del modelo base Qwen4-35B-A3B; no se detallan capacidades concretas en la informacion disponible.
- Codigo: la model card reporta una puntuacion de 97,4 en la metrica "code" sobre el pack 7.6bpw-NVFP4 en V100, sin especificar el benchmark.
- Matematicas: se reporta 144,9 en "math MTP" en GB10 y 99/100 en GSM8K para el pack 9.1bpw-FP6.
- Decodificacion especulativa mediante el borrador DFlash2-L0 incluido en el repositorio.
- Carga zero-copy en Blackwell y Volta con el runtime gilby/TensorFold.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de cuantizacion NVFP4 y FP6_E2M3 sobre un MoE de 35B: el repositorio permite comparar dos recetas (7.6bpw y 9.1bpw) sobre el mismo modelo base con una suite de calidad de 228 items.
- Despliegue en GPUs Blackwell (sm_12x) con carga zero-copy: los contenedores canonicos evitan duplicacion de pesos y reducen el coste de carga en entornos con multiples instancias del modelo.
- Despliegue en GPUs Volta (sm_70) como V100: la model card reporta 196/228 (86,0%) en la suite de calidad y 146,5 tokens/s con concurrencia 4, lo que permite reutilizar hardware Volta para inferencia de un MoE de 35B.
- Decodificacion especulativa con DFlash2-L0: el borrador de 754 MiB se puede acoplar al modelo principal para reducir latencia en generacion autoregresiva, siempre que el runtime TensorFold lo soporte.
- Investigacion en formatos de cuantizacion: el repositorio documenta recetas SoScale NVFP4, FP6_E2M3 y MXFP8, util como referencia para estudiar efectos de cuantizacion en capas MoE frente a capas dense.
- Reproduccion de benchmarks de calidad: la suite de 228 items y las puntuaciones reportadas (GB10: 202/228; V100: 196/228) permiten verificar el comportamiento del modelo tras la cuantizacion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (suite de calidad de 228 items y metricas especificas):

| Pack | Hardware | Suite calidad (228 items) | Math MTP | Code | Concurrencia c=4 |
|---|---|---|---|---|---|
| 7.6bpw-NVFP4 | GB10 (Blackwell) | 202/228 (88,6%) | 144,9 | no disponible | 215,5 (4/4 parity) |
| 7.6bpw-NVFP4 | V100 (Volta) | 196/228 (86,0%) | no disponible | 97,4 | 146,5 (4/4 parity) |
| 9.1bpw-FP6 | GB10 (Blackwell) | 194/228 (85,1%) | 106,7 | no disponible | 161,8 (4/4 parity) |

La model card indica que el pack 7.6bpw-NVFP4 quedo primero en un "6-format shootout" y reporta 99/100 en GSM8K para el pack 9.1bpw-FP6 en GB10. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 31,8 GiB para el pack 7.6bpw-NVFP4 y 39,2 GiB para el pack 9.1bpw-FP6, mas overhead del runtime TensorFold y del contexto KV.
- GPUs soportadas: Blackwell (sm_12x, por ejemplo GB10) y Volta (sm_70, por ejemplo V100). No se menciona soporte para Ampere, Ada ni Hopper.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB en los packs actuales; la model card anuncia packs futuros de 3,0bpw para GPUs de 24 GB (v0.9.5, no disponibles aun).
- Opciones de despliegue: exclusivamente el runtime gilby/TensorFold (rama sioq), mediante `hf download` y carga zero-copy. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 215,5 tokens/s con c=4 en GB10 (7.6bpw-NVFP4) y 146,5 tokens/s con c=4 en V100 (7.6bpw-NVFP4). Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSiOQ/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | SIOQ0001 v0.9.3 (no estandar) | Apache 2.0 | 0 descargas, runtime propietario |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (presumible) | Apache 2.0 | modelo base oficial |
| Otros MoE de ~30-40B (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible en esta ficha | safetensors, GGUF | Apache 2.0 | ampliamente disponible |

La comparativa se limita al modelo base y a la categoria generica de MoE de ~30-40B con ~3B activos. No se dispone de datos de benchmarks comparativos entre esta publicacion y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos no estan en safetensors ni GGUF, sino en contenedores SIOQ0001 v0.9.3 que requieren el runtime gilby/TensorFold; no son utilizables con vLLM, llama.cpp, Ollama ni TGI.
- Soporte de hardware restringido a Blackwell (sm_12x) y Volta (sm_70); no se documenta compatibilidad con Ampere, Ada ni Hopper.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Repositorio de 0,8 GB que no contiene los pesos completos (los packs de 31,8 y 39,2 GiB se descargan por separado con `--include`).
- Los benchmarks reportados (suite de 228 items, "math MTP", "code") son metricas internas del autor, no benchmarks estandar verificables.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los terminos del modelo Qwen original antes de uso comercial.
- Los packs de 3,0bpw para GPUs de 24 GB estan anunciados como futuros (v0.9.5) y no estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSiOQ/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
