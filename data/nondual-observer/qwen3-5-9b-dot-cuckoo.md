# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Qwen3.5-9B-DOT-Cuckoo es una cuantizacion de 4 bits del modelo hibrido de razonamiento Qwen3.5-9B (Apache-2.0), empaquetada por Nondual-Observer (Igor M. Zhuk) en un unico contenedor esferico de 5,61 GB con formato propietario `qwen35-9b-cuckoo-v2_1-sgne-s4.sph`. La cuantizacion se ha realizado sin corpus de calibracion externos y sin ajuste fino, aplicando proteccion de 8 y 6 bits en proyecciones criticas, puertas recurrentes en FP32 y 114 rotaciones exactas que preservan la norma en las capas superiores. El objetivo es reducir el peso a un 29 % del checkpoint de 16 bits manteniendo la fidelidad de logits.

El modelo se ejecuta unicamente sobre Cuckoo Runtime v0.2.0, un motor que soporta CUDA, Apple Metal y CPU (AVX-512 VNNI y ARM64 NEON), e incluye un modulo borrador de Multi-Token Prediction (MTP) embebido de 15 tensores, asi como caché KV esferica de 4 bits con soporte de hasta 262.144 tokens de contexto. La propuesta es relevante porque permite inferencia long-context en hardware de consumo (Apple M1 Max, 8,51 GB de memoria minima a 262K) con aceleracion MTP, algo fuera del alcance de las cuantizaciones 4-bit habituales con caché KV en FP16.

La licencia es Cuckoo Non-Commercial Research License v1.0, con patentes pendientes en Rusia (FIPS, numeros 2026137954, 2026137952, 2026138012, 2026138010, 2026138007 y 2026138397) y sin concesion de licencia de patentes para uso comercial. El autor publica ademas una teoria propia, Distinction Observable Theory (DOT), en dos articulos y un DOI de Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (recurrente lineal) y Multi-Token Prediction (MTP); base Qwen3.5-9B |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 262.144 tokens (caché KV esferica de 4 bits) |
| Tipos de cuantizacion | 4 bits (contenedor esferico `.sph`), con proteccion de 8 y 6 bits en proyecciones criticas, puertas recurrentes FP32 y 114 rotaciones exactas preservadoras de norma |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | cuckoo-non-commercial-research-1.0 (solo investigacion no comercial; sin licencia de patentes para uso comercial) |
| Formato de pesos | `.sph` propietario (`qwen35-9b-cuckoo-v2_1-sgne-s4.sph`) + `tokenizer.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Qwen/Qwen3.5-9B, cuya arquitectura hibrida combina capas de atencion con Gated DeltaNet, un mecanismo recurrente lineal que reduce el coste de memoria frente a la atencion cuadratica clasica. Sobre esta base, Cuckoo aplica cuantizacion 4-bit sin datos de calibracion externos: el autor indica "zero external calibration corpora and zero fine-tuning". Las innovaciones tecnicas del contenedor incluyen el empaquetado en un espacio esferico 4-bit, proteccion de precision (8 y 6 bits) en proyecciones criticas para preservar la coherencia del razonamiento, puertas recurrentes en FP32, 114 rotaciones exactas que preservan la norma en capas superiores, y una caché KV esferica de 4 bits que comprime los buffers de contexto (de 8,59 GB a 3,09 GB a 262.144 tokens, factor 2,78x).

El contenedor integra un modulo borrador MTP de 15 tensores para decodificacion especulativa. No se ha llevado a cabo entrenamiento nuevo ni RLHF/DPO adicional: el ajuste post-entrenamiento del modelo base Qwen3.5-9B se hereda tal cual, segun la informacion disponible. El runtime Cuckoo v0.2.0 gestiona la ejecucion en CUDA, Apple Metal y CPU, con paridad bit-exacta 128/128 tokens entre las rutas MTP y CPU frente a la ruta Metal base en Apple M1 Max.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (modo razonamiento con etiquetas think y perfil unico a temperatura 0,6 y presencia 0,75).
- Generacion de codigo en multiples lenguajes (evaluado en 48 tareas MultiPL-E con compilador en vivo).
- Matematicas (GSM8K, AIME 2026) y resolucion de problemas de conocimiento (ARC-Challenge).
- Seguimiento de instrucciones estrictas (AllenAI IFBench, 100 items).
- Tool calling y uso de agentes: supera 12/12 escenarios de agentes Pi con llamadas a herramientas a 262K en Apple Metal.
- Contexto largo real de hasta 262.144 tokens con caché KV comprimida.
- Multilingue en ingles, ruso y chino.
- Decodificacion especulativa con MTP embebido (hasta 42,4 tok/s en prompts CLI cortos en M1 Max).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno de gran duracion gracias a la ventana de 262.144 tokens, con historial de cliente y base de conocimiento persistente y un coste de memoria de 8,51 GB en Apple M1 Max.
- Agentes autonomos con tool calling: los 12/12 escenarios Pi validados a contexto completo lo hacen adecuado para orquestar llamadas a APIs y herramientas en flujos multi-paso sin degradacion apreciable por longitud.
- Asistente de programacion en local: 83,3 % (40/48) en MultiPL-E con compilador en vivo y cero truncados, util en entornos de desarrollo con GPU de consumo o Apple Silicon.
- Analisis de documentos extensos (informes legales, normativa, codigo): el soporte de 262K tokens permite ingerir repositorios o expedientes completos en una sola pasada, con una compresion 2,78x de la cache.
- Tutor de matematicas y razonamiento: 96,5 % en GSM8K-200 y 70,0 % en AIME 2026 a 32K, con cadenas de razonamiento un 32 % mas cortas que la cuantizacion 4-bit estandar.
- Investigacion academica sobre cuantizacion: el modelo es un banco de pruebas reproducible (documentacion de KLD = 0,0166, 96,6 % de acuerdo Top-1 contra BF16) para estudiar metodos de cuantizacion sin calibracion.
- Clasificacion y QA sobre corpus multilingues (en/ru/zh): util para proyectos de investigacion con presupuestos reducidos, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B-DOT-Cuckoo | Qwen3.5-9B 16-bit | 4-bit estandar |
|---|---|---|---|
| MultiPL-E (48 tareas, 8K) | 83,3 % (40/48), 0 % cutoffs | 77,1 % | 60,4 % (29,2 % cutoffs) |
| GSM8K-200 (32K) | 96,5 % (193/200), 0 cutoffs, 2,45k tokens | 92,5 % | 97,0 %, 3,63k tokens |
| ARC-Challenge-200 (32K) | 97,0 % (194/200), 0 loops, 0,90k tokens | 98,0 % | 96,5 %, 1,95k tokens |
| AIME 2026 (32K) | 70,0 % (21/30), 30 % cutoffs | 66,0 % | 63,3 % |
| AllenAI IFBench (100 items, 32K) | 63,0 % estricto (64,0 % laxo) | 64,0 % | 65,0 % |
| Agregado 530 tareas 32K | 88,9 % (471/530), 2,6 % cutoffs | 5,1 % cutoffs | 6,4 % cutoffs |
| KLD frente a BF16 (c4_beacon56, 56 prompts, 15.815 tokens) | 0,0166; 96,6 % Top-1; ratio perplejidad 1,010 | referencia | no disponible |

Metricas de rendimiento en Apple M1 Max: decodificacion 34,3 tok/s base y 38,3 tok/s con MTP (pico 42,4 tok/s), prefill de 512 tokens a 198,0 tok/s, CPU ARM64 de 8 nucleos con MTP a 4,1 tok/s. Memoria minima a 262.144 tokens: 8,51 GB (frente a 26,5 GB en 16-bit y 14,2 GB en 4-bit con KV FP16).

## Requisitos de hardware

- VRAM/memoria minima a contexto corto: aproximadamente 5,61 GB de pesos mas overhead del runtime; no hay dato oficial exacto de VRAM minimo a 8K en GPU.
- Memoria a 262.144 tokens: 8,51 GB segun benchmarks del autor en Apple M1 Max (cache KV comprimida a 3,09 GB).
- GPU recomendadas: CUDA (no se detallan modelos concretos de GPU NVIDIA en la informacion); Apple Silicon con Metal; CPU x86 con AVX-512 VNNI y ARM64 con NEON.
- Cabe en GPU de consumo: no hay confirmacion explicita para RTX 4090 u similares; por tamano de peso (5,61 GB) cabria en cualquier GPU con >=8 GB, pero la informacion disponible solo valida Apple M1 Max y CPU ARM64.
- Opciones de despliegue: exclusivamente Cuckoo Runtime v0.2.0 (CUDA, Metal, CPU). No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 34,3-42,4 tok/s en decodificacion M1 Max; 198,0 tok/s en prefill 512 tokens; 4,1 tok/s en CPU ARM64 de 8 nucleos con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B 16-bit | 9B | no disponible en la ficha | MultiPL-E 77,1 %, GSM8K 92,5 %, AIME 66,0 % | Apache-2.0 | Hugging Face |
| Qwen3.5-9B 4-bit estandar | 9B | no disponible | MultiPL-E 60,4 %, GSM8K 97,0 %, AIME 63,3 % | Apache-2.0 (base) | Hugging Face |
| Qwen3.5-9B-DOT-Cuckoo | 9B | 262.144 | MultiPL-E 83,3 %, GSM8K 96,5 %, AIME 70,0 % | No comercial (licencia propia) | Hugging Face (1577 descargas) |

La comparativa con otras cuantizaciones 4-bit (GPTQ, AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Cuckoo Non-Commercial Research License v1.0: prohibitivo para uso comercial; no se conceden licencias de patentes para uso comercial. Hay patentes pendientes en Rusia.
- Compatibilidad restringida: requiere Cuckoo Runtime v0.2.0; los pesos `.sph` no son consumibles por vLLM, llama.cpp, Ollama ni TGI. Esto crea dependencia de una implementacion mantenida por un unico autor.
- Solo tres idiomas (en, ru, zh); el castellano no figura entre los soportados.
- Riesgo de alucinacion inherente a modelos de 9B y a la cuantizacion 4-bit; el KLD de 0,0166 indica degradacion no nula frente a BF16.
- En AIME 2026 se registra un 30 % de truncados (13,3 % por tope sano, 16,7 % por bucles estancados), lo que indica un riesgo real de bucles en tareas de razonamiento extremadamente complejas.
- La cuantizacion y la teoria subyacente (Distinction Observable Theory) estan documentadas principalmente por el autor, sin replicacion independiente conocida.
- Los benchmarks se han ejecutado con un perfil y un conjunto de prompts del propio autor; la comparacion con terceros puede no ser directamente trasladable.
- El tamaño del repositorio (17,5 GB) no coincide con el contenedor de 5,61 GB, probablemente por artefactos auxiliares; comprobar el uso de disco antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuckoo Runtime (GitHub): https://github.com/Nondual-Observer/cuckoo-runtime
- Release v0.2.0: https://github.com/Nondual-Observer/cuckoo-runtime/releases/tag/v0.2.0
- Coleccion DOT-Cuckoo: https://huggingface.co/collections/Nondual-Observer/dot-cuckoo-data-free-4-bit-models-6b1d06c171bfb89b06c3bdc4
- Articulo de publicacion (EN): article/ARTICLE_EN.md
- Articulo de publicacion (RU): article/ARTICLE_RU.md
- README en ruso: README_RU.md
- Teoria DOT Parte I: https://hexagonmath.org/2612.00140v1
- Teoria DOT Parte II: https://hexagonmath.org/2612.00141v1
- DOI Zenodo: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
