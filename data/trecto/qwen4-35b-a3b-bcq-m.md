# Trecto/Qwen4-35B-A3B-BCQ-M

## Resumen

Qwen4-35B-A3B-BCQ-M es una cuantizacion de tipo BCQ-M (nivel medio) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Trecto. Se trata de un formato de pesos nativo denominado BCQ (no GGUF) disenado especificamente para ejecutarse en la GPU AMD BC-250 de 16 GB mediante el runtime PreonStar (`p36`). El modelo conserva la naturaleza MoE (mixture of experts) y las capacidades multimodales (image-text-to-text) del modelo original, con soporte para llamadas a herramientas, razonamiento tipo agente y modo de pensamiento.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano efectivo en hardware de gama baja con 12,43 GiB de memoria residente y velocidades de decodificacion de 103,1 t/s (sin MTP) y 192,3 t/s (con MTP), manteniendo una divergencia baja frente al modelo BF16 de referencia (KL de 0,0477 sobre tokens del asistente en la evaluacion eval6). El repositorio ocupa 61,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformador, heredada de Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 segun metadatos del Hub (denominacion comercial 35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | Contexto seguro medido en BC-250 de 16 GB: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con cuantizacion Q4/Q4 (MTP desactivado) |
| Tipos de cuantizacion | BCQ-M nivel medio (formato nativo BCQ v4 por defecto; v3 en rama `v3`); opcional PLE en Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ-M nativo (no GGUF), con safetensors por capa en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`; vision opcional en safetensors q6r/q8r; PLE en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, que emplea una arquitectura Mixture of Experts. La cuantizacion BCQ-M se ha ajustado para reducir la divergencia frente al modelo BF16 en un conjunto de evaluacion denominado eval6 (47.398 tokens del asistente) y en una prueba de pensamiento (thinking test). No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO) en la informacion proporcionada.

La innovacion tecnica destacable es el formato BCQ (que en su version v4 mantiene el mismo tamano que v3 pero se acerca mas al BF16), junto con el uso de MTP (multi-token prediction) para acelerar la decodificacion, y opciones de contexto como SealKV (K4V2, K2V2) que permiten ampliar la ventana de contexto segura en una BC-250 de 16 GB. El repo incluye tambien un modulo de vision opcional en precision q6r (338 MiB) o q8r (444 MiB), identico entre los repos BCQ/BCQ-M de Qwen4.

## Capacidades

- Generacion de texto y conversacion multiturno.
- Razonamiento y modo de pensamiento (thinking mode, con etiquetas think).
- Generacion de codigo y tareas agenticas de programacion (dominio `agentic_code` evaluado).
- Matematicas (dominio `math` evaluado).
- Llamadas a herramientas y function calling (dominio `tools` evaluado).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, con modulo de vision opcional).
- Soporte multilingue en al menos ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Decodificacion acelerada mediante MTP con borrador (`--mtp-draft 5`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto largo (hasta ~214K tokens con K2V2 en BC-250) y soporta varios idiomas, lo que permite atender usuarios en ocho lenguas sin cambiar de modelo.
- Generacion de codigo en produccion: el dominio `agentic_code` evaluado (KL 0,0445 en v4) y el soporte de tool calling lo hacen apto para integrarse en pipelines que invocan herramientas y ejecutan pasos de codigo.
- Asistentes de razonamiento con modo thinking: el modelo puede activar el modo de pensamiento para tareas de matematicas y resolucion de problemas, con una KL de 0,0556 en el dominio `math` de v4.
- Analisis de imagenes en local: con el modulo de vision q6r (338 MiB) o q8r (444 MiB), puede procesar entradas de imagen y texto en una BC-250 de 16 GB, sin necesidad de GPU de gama alta.
- Despliegue en hardware economico: al requerir solo 12,43 GiB residentes y ejecutarse en Vulkan con PreonStar, permite montar un servidor de inferencia local en una unica AMD BC-250.
- Evaluacion comparativa de cuantizaciones: el repo publica tablas de KL, top-1 y top-5 frente a BF16 y frente a BCQ-S, lo que facilita estudios de perdida de calidad por cuantizacion en dominios concretos (tools, math, chat, agentic_code).
- Desarrollo de agentes multiturno: la combinacion de tool calling, contexto extendido y MTP on (192,3 t/s) permite ciclos de agentes con multiples pasos y llamadas a herramientas en tiempo interactivo.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones de calidad de cuantizacion (eval6, tokens del asistente, top-4096, profesor BF16) en el runtime `p36` sobre BC-250. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Dominio (eval6, v4) | Tokens | PPL BF16 | PPL v4 | KL | Top-1 | Top-5 | KL v3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,449 | 0,0239 | 97,72 % | 100,00 % | 0,0252 |
| agentic_code | 10.013 | 2,382 | 2,424 | 0,0445 | 93,42 % | 99,72 % | 0,0474 |
| math | 14.916 | 1,846 | 1,858 | 0,0556 | 95,51 % | 99,90 % | 0,0607 |
| chat | 17.080 | 3,048 | 3,049 | 0,0501 | 92,24 % | 99,82 % | 0,0608 |
| Todos los tokens del asistente | 47.398 | 2,268 | 2,284 | 0,0477 | 94,14 % | 99,85 % | 0,0539 |

Datos adicionales de v4 frente a v3:

| Metrica | v3 | v4 |
|---|---:|---:|
| KL vs BF16 (eval6, tokens del asistente) | 0,0539 | 0,0477 |
| KL en thinking test (PC) | 0,1042 | 0,0753 |
| Decodificacion, contexto 2K, MTP off | 106,9 t/s | 103,1 t/s |
| Decodificacion, contexto 2K, MTP on | 179,5 t/s | 192,3 t/s |

La mejora de v4 sobre v3 en eval6 es de 0,0062 (intervalo del 95 %: 0,0044 a 0,0080); en el thinking test es de 0,0289 (intervalo del 95 %: 0,0211 a 0,0377). No se midio para v4 el contexto seguro (se asume igual que v3 por tamano identico) ni la calidad en idiomas distintos de ingles y portugues.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,43 GiB residentes (identico en v3 y v4).
- GPU recomendada: AMD BC-250 de 16 GB, unica plataforma objetivo declarada; requiere Vulkan.
- Cabe en GPU de consumo: si, especificamente en la BC-250 de 16 GB; en el caso de `--cuda` se debe usar la version v3 porque v4 no carga en CUDA.
- Opciones de despliegue: exclusivamente PreonStar (`p36`) en Vulkan; se dispone de un tarball Linux x86-64 para v2026.12.30. No es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia y throughput estimados: 103,1 t/s con MTP desactivado y 192,3 t/s con MTP activado, medidos en contexto 2K sobre BC-250 (media de 2 ejecuciones con un prompt; la velocidad con MTP depende del texto).
- Memoria de sistema: el PLE opcional Q8_0 requiere un mmap de host de 20,27 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ-M (este) | 20.480.458.752 (metadatos) | ~131K–214K segun configuracion en BC-250 | KL 0,0477 vs BF16 en eval6 (v4); 103,1 t/s MTP off / 192,3 t/s MTP on | Apache 2.0 | BCQ-M nativo, solo PreonStar (Vulkan) |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion proporcionada | no disponible | Referencia BF16 (PPL 2,268 en eval6) | no disponible en la informacion proporcionada | Safetensors (modelo base) |
| Qwen4-35B-A3B-BCQ-S (referencia de cuantizacion en el mismo repo) | no disponible | no disponible | KL 0,0631 en eval6 (peor que BCQ-M) | Apache 2.0 (mismo repo) | BCQ-S nativo |
| Alternativas de formato GGUF para BC-250 | no disponible | no disponible | no disponible | no disponible | GGUF (mmproj compatible solo para vision) |

## Limitaciones y advertencias

- Compatibilidad muy restringida: el formato BCQ-M no es GGUF y solo se ejecuta en PreonStar (`p36`); no funciona con llama.cpp, Ollama, vLLM o TGI.
- La version v4 no carga con `--cuda`; para CUDA hay que usar la rama v3 o revision `v3`.
- La version v4 requiere PreonStar v2026.12.30 o superior; con versiones anteriores aparece el error `unsupported format_version 2`.
- La calidad en idiomas distintos de ingles y portugues no se ha medido para los expertos nuevos de v4.
- El contexto seguro para v4 no se ha medido directamente (se asume igual que v3 por tamano identico).
- La velocidad con MTP depende del texto generado; las cifras publicadas son medias de dos ejecuciones con un solo prompt.
- La evaluacion de calidad es de tipo cuantizacion (KL, PPL, top-1, top-5) frente al modelo BF16, no una bateria de benchmarks estandar; por tanto no hay garantia de rendimiento en tareas concretas como MMLU o HumanEval.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano, no mitigado por la cuantizacion; conviene validar las salidas en produccion.
- La distribucion repositoria ocupa 61,1 GB, y el uso con PLE Q8_0 anade 20,27 GiB de memoria de host.
- No se especifica el numero de parametros activos ni datos de entrenamiento del modelo base en la informacion disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Rama v4: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M/tree/v4
- Rama v3: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M/tree/v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (repositorio): https://github.com/Trecto34/PreonStar
- Release de PreonStar v2026.12.30: https://github.com/Trecto34/PreonStar/releases/tag/v2026.12.30
