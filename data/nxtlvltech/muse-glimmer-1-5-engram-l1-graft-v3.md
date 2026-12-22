# nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3

## Resumen

Muse-Glimmer-1.5-Engram-L1-Graft-V3 es un adaptador de tipo "engram graft" desarrollado por nxtlvltech (Mark Abass) que inyecta una tabla de memoria Engram de DeepSeek-V4.1 en la capa 1 del modelo base Muse-Glimmer-1.5-30B. El adaptador pesa 156,08 MiB y actúa como un puente residual que traduce tokens del tokenizador o200k de Muse a ventanas de bytes UTF-8, consulta la tabla Engram del donante mediante hashing de 24 cabezas y aplica una puerta dispersa calibrada sobre la activación de la capa 1.

El proyecto se distribuye bajo licencia Apache-2.0 en modalidad clean-room: el repositorio solo contiene los pesos del adaptador y un runner de PyTorch, sin incluir pesos de DeepSeek-V4.1 ni de Muse. Para ejecutarlo es necesario aportar localmente el modelo base Muse-Glimmer-1.5-30B y el directorio de tablas Engram de DeepSeek-V4.1. Se ofrece además un servidor nativo en C++/SYCL (B-Line v1.5.0-rc1) optimizado para Intel Arc Pro B70/B60, con soporte alternativo para CUDA, ROCm, XPU, MPS y CPU mediante PyTorch.

Su relevancia radica en que propone una vía de aumento de memoria externa (memory-augmented) aplicable a modelos ya entrenados sin reentrenamiento completo, con un interruptor exacto (alpha = 0.0) que reproduce bit a bit el comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de capa 1 (engram graft) sobre transformer Muse-Glimmer-1.5-30B; puente de sufijo UTF-8 causal determinista y puerta dispersa calibrada |
| Parametros totales | Adaptador: 163.656.600 bytes (156,08 MiB). Modelo base: no disponible en la informacion proporcionada (denominado 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo del servidor B-Line; contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base se ejecuta en BF16 o en formato w4g32 segun el runner; el servidor B-Line soporta KV en int8 y drafter int4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (clean-room, sin pesos de terceros) |
| Formato de pesos | safetensors (adaptador); el modelo base y las tablas Engram se aportan localmente |

## Arquitectura y entrenamiento

El adaptador implementa un puente determinista de sufijo UTF-8 causal que traduce los tokens o200k de Muse a ventanas de bytes UTF-8 comprometidas, que se tokenizan con el tokenizador del donante y se procesan mediante hashing de capa 1 con 24 cabezas. Segun la model card, el puente logra un 100,0 % de acuerdo en commits alineados y no alineados, con 0 fallos en 100.000 pruebas de fuzzing. La puerta dispersa calibrada emplea los parametros `calibrated_tau = 0.40`, `gamma = 0.4061` y `gate_bias = 0.0364`, y se entreno con datos publicos locales libres de contaminacion usando entropia cruzada ponderada por incertidumbre, un ancla de estilo KL sobre los logits base y un contraste negativo de control `SHUFFLED_HASH` en espacio de logits no saturante. La model card reporta una tasa de activacion aleatoria del 0,0000 % en las cinco particiones de evaluacion no vistas, con selectividad entre 59.343x y 120.558x.

En la implementacion nativa en C++20/SYCL (B-Line), el adaptador ejecuta la tokenizacion del donante y la recogida de la RowCache de forma asincrona solapada con la capa 0 de la GPU, y calcula `[W_key; W_val]` mediante una GEMM BF16 con instrucciones nativas ESIMD XMX DPAS. La sobrecarga en caliente es de +0,30 ms por paso sobre 2x B70. El runner de PyTorch lee la tabla de capa 1 de DeepSeek mediante `os.pread` en O(1), sin copiar los 101 GB de la tabla a RAM (menos de 50 MB de RAM de host).

## Capacidades

- Generacion de texto en ingles sobre el modelo base Muse-Glimmer-1.5-30B.
- Aumento de memoria externa mediante recuperacion de entradas de la tabla Engram de DeepSeek-V4.1 en la capa 1.
- Interruptor exacto de desactivacion (`--engram-graft-alpha 0.0`) con delta de logits de 0,0 y paridad codiciosa 10/10 frente al modelo base.
- Control negativo `SHUFFLED_HASH` para verificar que las mejoras provienen de la recuperacion real y no de ruido.
- Ejecucion multiplataforma: CUDA, ROCm, Intel XPU, Apple MPS y CPU mediante `run_engram_pytorch.py`.
- Servidor de inferencia nativo en C++/SYCL con decodificacion especulativa (drafter Muse-DBlaze-P8, arbol de 7 con anchura 15), KV en int8 y cache de filas de 8 GiB con O_DIRECT y politica LFU.
- Soporte de plantilla de chat de Muse mediante la opcion `--chat`.
- Tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de baja latencia en Intel Arc Pro B70/B60: el servidor B-Line con SYCL y ESIMD XMX ofrece entre 141 y 223 tok/s con una sobrecarga de +0,30 ms por paso, adecuado para despliegues en hardware Intel con requisitos de throughput sostenido.
- Evaluacion de tecnicas de memoria aumentada en investigacion: el adaptador permite comparar en una misma ejecucion el modelo base, el modelo con alpha 0.0 y el modelo con alpha 1.0 mediante `--compare-base`, lo que facilita experimentos controlados de inyeccion de memoria externa.
- Recuperacion de conocimiento de dominio especifico sin reentrenamiento: al conectar una tabla Engram con conocimiento factual (por ejemplo, APIs de CadQuery o terminos cientificos), el adaptador corrige respuestas del modelo base; la model card documenta arreglos en `bevelEdges()` a `chamfer`, `heliopause`, `Compton effect` y `use_nodes`.
- Despliegue en estaciones de trabajo con GPU de consumo: el runner de PyTorch funciona en CUDA, ROCm, MPS y CPU, por lo que puede ejecutarse en equipos sin aceleradores Intel, aunque el modelo base de 30B condiciona los requisitos de memoria.
- Prototipado de asistentes conversacionales en ingles: el soporte de plantilla de chat y la ventana de 16.384 tokens en la configuracion del servidor permiten conversaciones multi-turno con contexto amplio.
- Auditoria de contaminacion y selectividad de adaptadores: las metricas de control `SHUFFLED_HASH` y la verificacion de paridad bit a bit con alpha 0.0 sirven como plantilla de validacion para otros adaptadores de memoria en produccion.
- Integracion en pipelines de generacion de codigo asistida: el modelo base es de generacion de texto y el adaptador puede aportar terminologia tecnica recuperada, aunque no se documenta soporte de tool calling.

## Benchmarks y rendimiento

La model card incluye una evaluacion de tres brazos en PyTorch BF16 con `tau = 0.40` sobre conjuntos reservados auditados sin contaminacion (420 elementos en total, 0 solapamiento exacto, 0 de 8-gramas sobre 107.602 8-gramas en lista negra y 0 de 5-gramas en QA). La tabla proporcionada esta parcialmente truncada; los datos disponibles son:

| Split reservado | Metrica | Base Muse | V3 +Engram | V3 +SHUFFLED_HASH | Selectividad |
|---|---|---:|---:|---:|---:|
| Gate 1 (alpha = 0.0, 10 seq) | max abs(dlogit) / Greedy | 0.0 / 10/10 | 0.0 / 10/10 | — | PASS |

El resto de la tabla de benchmarks y los resultados de las demas particiones no estan disponibles en la informacion proporcionada. La model card menciona ademas una verificacion en vivo con `run_engram_pytorch.py` sobre 2x B70 en XPU BF16 con `FAULT_DELTA = 0`: 4/4 de paridad bit a bit con alpha 0.0 frente a transformers estandar, y reproduccion en vivo de las correcciones con alpha 1.0.

## Requisitos de hardware

- VRAM estimada para el adaptador: 156,08 MiB de pesos; el modelo base Muse-Glimmer-1.5-30B en BF16 requiere aproximadamente 60 GB, y en w4g32 aproximadamente 15-16 GB (estimacion a partir del tamano nominal; no confirmada en la model card).
- GPU recomendadas para el servidor nativo: Intel Arc Pro B70 o B60 con SYCL; la model card reporta 141-223 tok/s con 2x B70.
- GPU compatibles con el runner de PyTorch: NVIDIA CUDA, AMD ROCm, Intel XPU, Apple MPS y CPU.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo para el modelo base de 30B; el adaptador por si solo cabe en cualquier GPU, pero el modelo base condiciona el despliegue.
- Opciones de despliegue: B-Line v1.5.0-rc1 (`bline-server --engram-graft`, C++/SYCL) y `run_engram_pytorch.py` (PyTorch + transformers + safetensors). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: +0,30 ms por paso de sobrecarga en caliente con 2x B70; 141-223 tok/s en el servidor B-Line. No hay datos de latencia para el runner de PyTorch.
- Memoria de host: menos de 50 MB en el runner de PyTorch gracias a la lectura con `os.pread` de la tabla de 101 GB; el servidor B-Line usa una RowCache de 8 GiB con O_DIRECT.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas equivalentes. Se trata de un adaptador especifico para Muse-Glimmer-1.5-30B que depende de tablas Engram de DeepSeek-V4.1, y la informacion proporcionada no incluye benchmarks de modelos comparables ni de otros adaptadores de memoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-Engram-L1-Graft-V3 | Adaptador de 156,08 MiB sobre base de 30B | 16.384 (config. servidor) | Apache-2.0 | Hugging Face (0 descargas, 1 like) |
| Muse-Glimmer-1.5-30B (base) | 30B (nominal) | No disponible | No disponible | Referenciado como modelo base |
| DeepSeek-V4.1 (donante de tablas Engram) | No disponible | No disponible | No disponible | No redistribuido en este repositorio |

## Limitaciones y advertencias

- Estado pre-release: la model card lo marca como `v1.5.0-rc1` opt-in, por lo que la API y el comportamiento pueden cambiar.
- Dependencia de terceros no incluida: no se redistribuyen pesos de DeepSeek-V4.1 ni de Muse; el usuario debe aportar el modelo base y el directorio de tablas Engram, y cumplir sus respectivas licencias.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad del modelo base ni del adaptador mas alla de los conjuntos reservados citados.
- Sesgos: no se proporciona informacion sobre sesgos conocidos.
- Contexto limitado a 16.384 tokens en la configuracion de ejemplo del servidor; el contexto nativo del modelo base no esta disponible.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni de validacion independiente.
- La tabla de benchmarks esta truncada en la informacion disponible; no se pueden verificar los resultados completos de las cinco particiones de evaluacion.
- El servidor nativo B-Line esta optimizado para hardware Intel Arc; en otras GPUs se depende del runner de PyTorch, sin datos de rendimiento publicados.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3
- Repositorio B-Line (release v1.5.0-rc1): https://github.com/nxtlvlyt/b-line/releases/tag/v1.5.0-rc1
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la informacion disponible)
- Paper, blog o demo adicionales: no disponible
