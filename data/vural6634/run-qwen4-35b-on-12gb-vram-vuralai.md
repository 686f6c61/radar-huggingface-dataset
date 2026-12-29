# vural6634/Run-Qwen4-35B-on-12GB-VRAM-VuralAI

## Resumen

VuralAI Runtime for Qwen4-35B-A3B es un motor de inferencia y conjunto de configuraciones publicado por el desarrollador vural6634 (VuralAI) que permite ejecutar el modelo MoE Qwen4-35B-A3B en una GPU de consumo de 12 GB de VRAM (probado en una RTX 3060 con 32 GB de RAM y SSD NVMe) mediante llama.cpp, sin depender de Ollama. El repositorio combina scripts de instalación en un clic (`start_vuralai.bat`, `setup_and_run.py`), perfiles de cuantización mixta y un orquestador propio (`qwen4_engine`) que gestiona el reparto de capas y expertos entre VRAM, RAM y disco.

El problema que aborda es el clásico cuello de botella de los modelos MoE grandes en tarjetas de 12 GB: el offload estático deja la GPU infrautilizada mientras espera a la CPU. VuralAI propone cuatro optimizaciones (Engram-on-NVMe con `mmap`, caché dinámica de expertos de 100 tokens con política LFU+LRU, reciclado de VRAM entre prefill y decode y un perfil de precisión mixta con capa MTP de 2B) y reporta hasta 167,74 t/s en prompt y 61,31 t/s en generación sobre el modelo cuantizado `Qwen4-35B-A3B-UD-IQ3_XXS` (26,75 GB reales).

Es relevante ahora porque demuestra que un MoE de ~35B con ~3B activos puede ser usable en local en hardware asequible, aunque con la restricción importante de una licencia estrictamente no comercial y de que el repositorio no contiene los pesos en sí (tamaño del repo: 0.0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B nucleo / 3B activos) + 20B tabla Engram N-gram + 2B capa MTP, sobre llama.cpp |
| Parametros totales | 35B en el nucleo MoE (mas 20B de tabla Engram y 2B de MTP segun el autor) |
| Parametros activos | 3B |
| Longitud de contexto | Configurable; benchmarks con `ctx=4096`, ejemplos de servidor con `--ctx 8192` |
| Tipos de cuantizacion | Perfil mixto: router `f16`, atencion `q8_0`, expertos MoE `IQ3_XS`, KV-cache `q8_0`; baseline comparado: `Q4_K_M`, `IQ2_XXS`, `IQ3_XS`, `IQ3_XXS` |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | vuralai-non-commercial-1.0 (solo uso personal, academico y no comercial) |
| Formato de pesos | No incluidos en el repo (0.0 GB); el motor carga GGUF de llama.cpp (`Qwen4-35B-A3B-UD-IQ3_XXS`) |

## Arquitectura y entrenamiento

El motor esta disenado para un modelo MoE con 35B parametros totales y 3B activos, al que el autor anade dos componentes descritos en la model card: una tabla Engram de n-gramas de 20B parametros y una capa MTP (multi-token prediction) de 2B. No se detallan en la informacion disponible los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las innovaciones tecnicas del runtime se concentran en la gestion de memoria: `engine/engram_mmap.py` sirve la tabla Engram desde NVMe con indices hash FNV-1a en O(1), cache LRU en RAM L1 y prefetch asincrono a partir de candidatos MTP (385.571,9 lookups/s medidos); `engine/expert_cache.py` mantiene una ventana deslizante de 100 tokens con politica hibrida LFU+LRU para los expertos MoE (86,85 % de tasa de acierto en VRAM); `engine/vram_pool.py` reduce los buffers temporales del prefill al pasar a decode, recuperando 1.270 MB de VRAM (unos 683 slots extra de experto). El perfil `configs/profile_rtx3060.json` fija el muestreo en `temp 0.7`, `top_p 0.9`, `min_p 0.05` y desactiva la penalizacion por repeticion, que segun el autor degradaba tareas de copia literal (33/60 frente a 56/60 en 20 tareas, 3 rondas).

## Capacidades

- Generacion de texto en turco e ingles.
- Razonamiento y procesamiento de prompts de contexto medio (benchmarks a 4K tokens, servidor de ejemplo a 8K).
- Motor de inferencia local con orquestacion propia y servidor HTTP incluido (`python -m qwen4_engine.server`).
- Prefetch asincrono de tokens candidatos mediante la capa MTP.
- Soporte de offload hibrido GPU/CPU/NVMe con planes de colocacion de memoria por capas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Evaluacion local de un MoE grande en hardware de consumo: desarrolladores con una RTX 3060 12 GB y 32 GB de RAM pueden probar un modelo de 35B (3B activos) con la configuracion de `start_vuralai.bat`, algo inviable con offload clasico por su latencia.
- Prototipado academico de tecnicas de gestion de memoria: el repo expone modulos separados (caché de expertos, pool de VRAM, Engram mmap) con tests unitarios (7/7 OK) y micro-benchmarks reutilizables en investigacion sobre offload.
- Generacion de texto en turco en entornos sin conexion: el modelo declara soporte de tr y en y el motor funciona sin servicio en la nube, adecuado para prototipos y trabajo personal.
- Servidor HTTP de baja concurrencia: el motor lanza un servidor en el puerto 8095 con contexto de 8192 tokens, util para integrar el modelo en scripts o aplicaciones locales de un solo usuario.
- Reproduccion de benchmarks de inferencia: el repositorio incluye `benchmarks/run_test.py`, JSON de resultados de 20 tareas y graficas comparativas para validar las cifras de 167,74 t/s en prompt y 61,31 t/s en generacion en un equipo equivalente.
- Experimentacion con decodificacion predictiva y tokens MTP: existe un directorio `predictive_addon_bench/` con cuatro capas experimentales de optimizacion anadidas al baseline.

## Benchmarks y rendimiento

Resultados reportados por el autor en una RTX 3060 (12 GB VRAM), 32 GB de RAM y SSD NVMe sobre `Qwen4-35B-A3B-UD-IQ3_XXS` (26,75 GB):

| Modelo / motor | VRAM pico (GB) | RAM (GB) | Prompt (t/s) | Generacion (t/s) | TTFT (s) | Calidad |
|---|---:|---:|---:|---:|---:|---|
| Q4_K_M (baseline) | 10,80 | 18,50 | 3,00 | 9,70 | 13,30 | Limpia (I/O lento) |
| IQ2_XXS (baseline) | 10,20 | 1,80 | 38,88 | 33,37 | 1,03 | Degradada (bucles) |
| IQ3_XS (mejor previo) | 10,40 | 5,20 | 55,44 | 17,86 | 0,72 | Limpia |
| Motor nuevo, offload estatico | 10,75 | 16,50 | 133,84 | 41,99 | 0,35 | Limpia |
| Motor nuevo + cache MoE (`--moe-cache-mib 1400`, `ctx=4096`) | 11,75 | 16,50 | 167,74 | 61,31 | 0,35 | Limpia |

Medias de 20 tareas distintas: prompt de 86,85 a 133,84 a 167,74 t/s (1,93x) y generacion de 30,67 a 41,99 a 61,31 t/s (2,00x frente a Q4_K_M, 1,46x frente a offload estatico). Calidad en tareas de copia literal: 56/60 sin penalizacion por repeticion frente a 33/60 con ella. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: entre 10,2 y 10,8 GB en configuraciones baseline; 10,75 GB con offload estatico y 11,75 GB con la cache MoE de 1400 MiB y `ctx=4096`; el autor tambien cita 1,27 GB recuperados por el pool de VRAM.
- RAM: 16,50 GB con el motor nuevo, frente a 18,50 GB (Q4_K_M) o 1,80 GB (IQ2_XXS); el hardware de pruebas tenia 32 GB.
- Almacenamiento: SSD NVMe necesario para Engram-on-NVMe; el modelo cuantizado ocupa 26,75 GB.
- GPU de referencia: RTX 3060 12 GB; la model card no especifica otras GPU (no hay datos para A100, H100 ni RTX 4090).
- Opciones de despliegue: llama.cpp como backend, scripts propios del autor (`start_vuralai.bat`, `setup_and_run.py`) y servidor HTTP integrado en `qwen4_engine`; Ollama no es necesario segun el autor.
- Latencia y throughput medidos en RTX 3060: TTFT de 0,35 s (frente a 13,30 s con Q4_K_M), 167,74 t/s de prompt y 61,31 t/s de generacion en la configuracion optimizada.

## Comparativa con modelos similares

| Aspecto | VuralAI Runtime (Qwen4-35B-A3B) | Offload estatico llama.cpp (Q4_K_M) | Offload estatico llama.cpp (IQ3_XS) |
|---|---|---|---|
| Parametros | 35B MoE / 3B activos + Engram 20B + MTP 2B | 35B MoE / 3B activos | 35B MoE / 3B activos |
| VRAM pico | 11,75 GB (cache MoE) / 10,75 GB (estatico) | 10,80 GB | 10,40 GB |
| RAM | 16,50 GB | 18,50 GB | 5,20 GB |
| Prompt (t/s) | 167,74 | 3,00 | 55,44 |
| Generacion (t/s) | 61,31 | 9,70 | 17,86 |
| TTFT (s) | 0,35 | 13,30 | 0,72 |
| Licencia | No comercial (vuralai-non-commercial-1.0) | Segun el modelo base (no disponible) | Segun el modelo base (no disponible) |
| Disponibilidad | Repo de scripts/configs sin pesos (0.0 GB) | llama.cpp publico | llama.cpp publico |

No se conocen en la informacion disponible modelos comparables de la misma categoria fuera de las configuraciones baseline medidas por el propio autor.

## Limitaciones y advertencias

- Licencia estrictamente no comercial (vuralai-non-commercial-1.0): prohibido el uso comercial sin acuerdo con VuralAI (www.vuralai.com), tanto del motor como de sus capas de optimizacion.
- El repositorio no incluye los pesos (0.0 GB); debe obtenerse por separado un GGUF de Qwen4-35B-A3B compatible con llama.cpp.
- El modelo base es una arquitectura Qwen4-35B-A3B descrita por el autor con capas Engram y MTP; la informacion disponible no cubre datos de entrenamiento ni evaluaciones de calidad estandar.
- Solo se declaran turco e ingles; el rendimiento en espanol no esta documentado.
- La ventana de contexto de los benchmarks es de 4096 tokens (8192 en el ejemplo de servidor); no hay datos por encima.
- Riesgo de degradacion en cuantizaciones bajas: el baseline IQ2_XXS mostraba bucles en la generacion.
- Las metricas (167,74 t/s, acierto de cache del 86,85 %, 385.571,9 lookups/s) provienen exclusivamente de mediciones del autor en una sola plataforma (RTX 3060 + 32 GB + NVMe) y no han sido verificadas de forma independiente.
- Advertencia tecnica segun el autor: activar la penalizacion por repeticion degrada tareas que requieren copia literal de textos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; comunidad practicamente inexistente y soporte limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vural6634/Run-Qwen4-35B-on-12GB-VRAM-VuralAI
- Sitio del autor y licencias comerciales: https://www.vuralai.com
- Resultados de benchmarks (archivos citados en la model card): `benchmarks/qwen4_new_20_results.json`, `benchmarks/qwen4_real_20_results.json`, `benchmarks/RESULTS_20_TASKS.md`, `benchmarks/comparison_chart.png`, `benchmarks/comparison_20_tasks.png`
- Licencia (archivo LICENSE del repositorio)
