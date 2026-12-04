# OsaurusAI/Qwen4-35B-A3B-JANGHT2.3

## Resumen

OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 es una cuantización de precisión mixta para Apple Silicon del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La ficha corresponde a una distribución empaquetada por OsaurusAI orientada al runtime propietario Osaurus (versión 1.0.17 o superior) sobre chips Apple M-series, con pesos en formato MLX safetensors.

El modelo base combina una arquitectura híbrida Gated DeltaNet (atención lineal) con bloques QSA de atención dispersa por bloques, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, una torre de visión de alta precisión y una ventana de contexto nativa de 1 millón de tokens. Incluye además Multi-Token Prediction (MTP) nativo y un drafter DFlash2 empaquetado para decodificación especulativa.

La relevancia de esta variante concreta reside en su estrategia de memoria: mantiene en RAM unificada unos 9,86 GiB (el núcleo más la torre de visión y la capa MTP) y deja en SSD una tabla PLE/Engram de 20.500 millones de parámetros (11,92 GiB) que se lee bajo demanda mediante `pread`, lo que permite ejecutar un modelo de gran tamaño en Macs de 16 GB o más. La fidelidad declarada frente al original BF16 es de un 84,25 % de acuerdo top-1 y una divergencia KL mediana de 0,03967 sobre 90.600 posiciones retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + QSA (atención dispersa por bloques), con torre de visión y capa MTP |
| Parametros totales | 26.419.461.779 (según safetensors); el modelo base se describe como 35B-A3B con tabla PLE/Engram de 20,5B |
| Parametros activos | No disponible con cifra exacta; el nombre del modelo base indica ~3B activos (A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, según la model card) |
| Tipos de cuantizacion | Precisión mixta JANGHT: 2,314 bpw global, 1,781 bpw en expertos enrutados, 8-bit GPTQ (g64) en trunk no-experto, 6-bit GPTQ (g64) en GDN y experto compartido, 4-bit (g64) en embeddings, visión q8/g64 + BF16, tabla PLE en q4/g32 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards alineados a 4 KiB; tabla PLE en shards SSD separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques QSA de atención dispersa por bloques, lo que permite manejar contextos de hasta 1 millón de tokens con un coste de atención reducido. Dispone de 256 expertos enrutados con activación top-8 más un experto compartido, e incorpora una tabla PLE/Engram de n-gramas de 20.500 millones de parámetros que actúa como memoria léxica externa. La torre de visión procesa entradas image-text-to-text. El modelo incluye Multi-Token Prediction nativo con una cabeza de propuesta calibrada en 4 bits, y un drafter DFlash2 (RadixArk, BF16 sin pérdida, `block_size=8`, capas objetivo 19, 23, 27, 31 y 35).

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se proporciona información en la documentación disponible. La cuantización JANGHT aplica Hadamard-128 con trellis y un codebook odd-cubic Hadamard-32 para los expertos, GPTQ con Hessian completa en las capas GDN y el experto compartido, y deja la tabla PLE en shards q4/g32 alineados a 4 KiB que se transmiten desde SSD. La verificación de fidelidad se realizó sobre 112 secuencias estrictamente disjuntas (90.600 posiciones), incluyendo prompts de visión-lenguaje y contextos QSA de más de 2.048 tokens.

## Capacidades

- Generación de texto y razonamiento con esfuerzo variable: modos `off`, `low`, `high` y `xhigh`, más `preserve_thinking` (etiquetas think).
- Generación de código y tareas de ciberseguridad, con buen acuerdo top-1 en dominios de coding (84,48 %) y cyber (81,80 %).
- Comprensión de imágenes (image-text-to-text) mediante torre de visión en q8/g64 y BF16.
- Tool calling y function calling con parser XML `tool_parser="qwen"`.
- Flujos agénticos y razonamiento multi-paso, con parser de razonamiento `reasoning_parser="qwen3"`.
- Contexto largo nativo de 1M tokens para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante MTP nativo (aceptación de profundidad 1 del 69,82 %) y drafter DFlash2 opcional.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede integrarse en editores o CLIs en Apple Silicon aprovechando el soporte de tool calling y el modo de razonamiento `high` para tareas de refactorización y generación de tests, con un consumo en RAM de unos 9,86 GiB.
- Análisis de repositorios completos: con 1M tokens de contexto se pueden cargar árboles de proyecto enteros y realizar preguntas cruzadas entre ficheros sin trocear el código.
- Agentes autónomos multi-paso: el parser de herramientas y el modo `xhigh` permiten cadenas de razonamiento largas con llamadas a funciones, adecuadas para orquestación de tareas en local.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas y PDFs escaneados en flujos image-text-to-text.
- Asistencia en ciberseguridad defensiva: análisis de logs y revisión de configuraciones, aprovechando el dominio `cyber` verificado en la evaluación de fidelidad.
- Prototipado y experimentación en investigación: al ser una cuantización de 2,314 bpw con licencia Apache 2.0, permite evaluar el comportamiento del modelo base en hardware de consumo antes de desplegarlo en infraestructura mayor.
- Inferencia con latencia reducida: el drafter DFlash2 y el MTP nativo aceleran la decodificación en sesiones interactivas, con un coste adicional de 1,00 GiB en SSD y 0,74 GiB en RAM cuando se activa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al original BF16:

| Dominio | Posiciones | KL mediana | KL media | Acuerdo top-1 | ΔNLL medio |
|---|---:|---:|---:|---:|---:|
| agentic | 6.587 | 0,02611 | 0,15091 | 87,79 % | +0,10744 |
| coding | 35.853 | 0,04769 | 0,19274 | 84,48 % | +0,11160 |
| cyber | 11.757 | 0,06689 | 0,34974 | 81,80 % | +0,31858 |
| longctx | 15.216 | 0,10429 | 0,54397 | 77,98 % | +0,15541 |
| reasoning | 20.855 | 0,00257 | 0,18795 | 88,69 % | +0,11751 |
| vision | 332 | 0,02370 | 0,42628 | 84,34 % | -0,08048 |
| **Global** | **90.600** | **0,03967** | **0,26881** | **84,25 %** | **+0,14617** |

Por esfuerzo de razonamiento: `off` (89,29 % top-1, KL mediana 0,00120), `low` (84,47 %, 0,02964), `high` (83,24 %, 0,04076) y `xhigh` (84,17 %, 0,04546). La aceptación de profundidad 1 del MTP nativo es del 69,82 % con la cabeza q8 y del 69,67 % con la sidecar q4 calibrada.

## Requisitos de hardware

- RAM unificada: 9,86 GiB para el núcleo más visión y MTP (9,29 GiB en sesiones solo texto sin visión; 10,59 GiB con el drafter DFlash2 activo). Recomendado Mac Apple Silicon de 16 GB o más, más espacio para la caché KV.
- Almacenamiento: 22,78 GiB de descarga total en SSD, de los cuales 11,92 GiB corresponden a la tabla PLE/Engram que nunca se carga en RAM y se lee bajo demanda con `pread`.
- GPU: exclusivamente Apple Silicon M-series; no se contemplan GPUs NVIDIA (A100, H100, RTX 4090) en esta distribución.
- Cabe en GPUs de consumo Apple: sí, en Macs de 16 GB o más; no está pensado para GPUs de consumo NVIDIA en este formato.
- Despliegue: runtime Osaurus v1.0.17 o superior (obligatorio según `osaurus.json`); los pesos son MLX safetensors y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo aporta las tasas de aceptación del MTP y del drafter, no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OsaurusAI/Qwen4-35B-A3B-JANGHT2.3 | 26,4B (safetensors); base 35B-A3B | 1M | Apache 2.0 | Hugging Face, runtime Osaurus | Cuantización MLX 2,314 bpw con PLE en SSD |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | 1M | Apache 2.0 | Hugging Face | Pesos BF16 de referencia; requiere mucha más memoria |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | Hugging Face | Drafter especulativo empaquetado con esta cuantización |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones del mismo modelo base ni con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Osaurus (v1.0.17 o superior): los pesos no son utilizables directamente en vLLM, llama.cpp u otros motores sin conversión, que no está documentada.
- Exclusivo para Apple Silicon: no hay soporte para GPUs NVIDIA ni para CPU x86 en esta distribución.
- La cuantización introduce degradación medible: 84,25 % de acuerdo top-1 global y pérdida de fidelidad notable en contextos largos (77,98 % top-1, KL mediana 0,10429) y en ciberseguridad (81,80 %, KL media 0,34974).
- El rendimiento depende del SSD: la tabla PLE de 11,92 GiB se lee bajo demanda, por lo que la latencia puede verse afectada por la velocidad del almacenamiento NVMe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de veracidad.
- Sesgos conocidos: no disponibles en la documentación.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de lo que herede del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del drafter RadixArk, cuyos términos no se detallan.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT2.3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Osaurus: https://osaurus.ai
