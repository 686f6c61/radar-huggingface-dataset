# vural6634/Run-Qwen4-35B-on-12GB-VRAM-VuralAI

## Resumen

VuralAI Engine es un motor de inferencia ligero y autocontenido desarrollado por VuralAI para ejecutar el modelo Qwen 4 35B-A3B en hardware de consumo, concretamente una RTX 3060 de 12 GB de VRAM con 32 GB de RAM y una unidad NVMe SSD. El modelo objetivo es una arquitectura MoE de 35B parametros totales y 3B activos, complementada con una tabla de n-gramas Engram de 20B y una capa MTP (Multi-Token Prediction) de 2B. El motor incorpora un orquestador embebido y un servidor HTTP local para inferencia con contexto configurable.

La relevancia de este proyecto radica en su enfoque de gestion de memoria: en lugar de cargar toda la tabla Engram de 20B en VRAM o RAM, la delega en un almacen mmap sobre NVMe con indice hash FNV-1a O(1), cache LRU en RAM L1 y prefetch asincrono. Combinado con una cache dinamica de expertos MoE sobre una ventana deslizante de 100 tokens, recuperacion de VRAM entre las fases de prefill y decode, y un perfil de cuantizacion mixta, el motor reporta alcanzar 133,84 tokens/s en prompt y 41,99 tokens/s en generacion con 10,75 GB de VRAM pico sobre una RTX 3060.

El proyecto se publica bajo una licencia no comercial propia (VuralAI Non-Commercial License v1.0) y el repositorio en Hugging Face no contiene pesos (tamano 0,0 GB); el codigo fuente reside en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B core / 3B activos) + tabla Engram N-gram de 20B + capa MTP de 2B |
| Parametros totales | 35B (core MoE) + 20B (Engram) + 2B (MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 8192 tokens (configurable en `--ctx` del servidor local) |
| Tipos de cuantizacion | IQ3_XS, IQ3_XXS, IQ2_XXS, Q4_K_M; router en f16, attention en q8_0, KV-cache en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | VuralAI Non-Commercial License v1.0 (uso comercial prohibido) |
| Formato de pesos | No especificado en la model card; el motor referencia `Qwen4-35B-A3B-UD-IQ3_XXS` (26,75 GB) |

## Arquitectura y entrenamiento

El motor implementa cuatro optimizaciones tecnicas originales sobre una arquitectura de inferencia para el modelo Qwen 4 35B-A3B. Primero, **Engram-on-NVMe** (`engine/engram_mmap.py`): la tabla Engram de 20B se gestiona mediante un almacen `mmap` en NVMe con indice hash FNV-1a O(1), una cache LRU en RAM L1 y prefetch asincrono guiado por los tokens candidatos del MTP; se reportan 385.571,9 lookups por segundo. Segundo, una **cache dinamica de 100 tokens para expertos MoE** (`engine/expert_cache.py`) que sustituye la particion fija de primeras y ultimas 20 capas por un seguimiento hibrido LFU+LRU sobre una ventana deslizante de 100 tokens, con una tasa de acierto en VRAM del 86,85%. Tercero, **recuperacion de VRAM entre prefill y decode** (`engine/vram_pool.py`): los buffers temporales de prefill se reducen al pasar a decode, recuperando 1270 MB de VRAM, lo que equivale a 683 slots adicionales de expertos MoE mas el crecimiento de la KV-cache. Cuarto, un **perfil de cuantizacion mixta y muestreo anti-repeticion** (`configs/profile_rtx3060.json`): router en f16 y attention en q8_0, expertos MoE en IQ3_XS, KV-cache en q8_0 y un perfil de muestreo con temperatura 0,7, DRY 0,8 y repeat_penalty 1,14.

La model card no proporciona informacion sobre datos de entrenamiento del modelo Qwen 4 35B-A3B subyacente (numero de tokens, composicion del dataset, ni si se empleo RLHF o DPO), ya que el repositorio publica un motor de inferencia y no la descripcion completa del entrenamiento. Se menciona el uso de la capa MTP de 2B como parte del modelo objetivo para los tokens candidatos del prefetch.

## Capacidades

- Ejecucion local de modelos MoE de 35B parametros con 3B activos en hardware de 12 GB de VRAM.
- Inferencia con contexto de 8192 tokens mediante servidor HTTP local (`python -m qwen4_engine.server --port 8095 --ctx 8192`).
- Gestion de memoria hibrida VRAM/RAM/NVMe con offload de la tabla Engram y cache dinamica de expertos.
- Planificacion de memoria en tres capas antes de arrancar el servidor (`--plan-only`).
- Muestreo anti-repeticion configurable (temperatura, DRY, repeat penalty) para evitar bucles en generacion.
- Aceleracion mediante MTP (Multi-Token Prediction) con prefetch asincrono de tokens candidatos.
- Verificacion con suite de 6 tests unitarios y de integracion, y micro-benchmarks de hardware.
- No se documentan en la model card capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- **Ejecucion local de un modelo de 35B en una estacion de trabajo de consumo**: el motor permite desplegar Qwen 4 35B-A3B en una RTX 3060 de 12 GB, usando NVMe para la tabla Engram y RAM para cache, con lo que se evita depender de GPU de datacenter.
- **Prototipado de aplicaciones de IA en entorno personal o academico**: el servidor HTTP local con contexto configurable permite integrar la inferencia en scripts y notebooks para pruebas de concepto no comerciales.
- **Investigacion sobre tecnicas de offload y cache de expertos MoE**: el codigo de `engram_mmap.py`, `expert_cache.py` y `vram_pool.py` sirve como base para experimentos de gestion de memoria en modelos MoE de gran tamano.
- **Benchmarking de cuantizaciones mixtas**: el repositorio incluye resultados comparativos entre Q4_K_M, IQ2_XXS, IQ3_XS e IQ3_XXS, util para decidir la cuantizacion optima segun VRAM disponible y calidad de salida.
- **Generacion de texto con control de repeticiones**: el perfil de muestreo con DRY y repeat_penalty permite obtener salidas sin bucles en tareas de generacion de texto larga, segun los resultados reportados.
- **Docencia y formacion en sistemas de inferencia**: la arquitectura de tres capas de memoria (VRAM/RAM/NVMe) y el orquestador embebido constituyen un material practico para explicar inferencia de modelos grandes en hardware limitado.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre RTX 3060 12 GB, 32 GB de RAM y NVMe:

| Modelo / motor | VRAM pico (GB) | RAM sistema (GB) | Velocidad prompt (t/s) | Velocidad generacion (t/s) | TTFT (s) | Calidad / sin bucles |
|---|---:|---:|---:|---:|---:|---|
| Q4_K_M (baseline) | 10,80 | 18,50 | 3,00 | 9,70 | 13,30 | Limpia (I/O lento) |
| IQ2_XXS (baseline) | 10,20 | 1,80 | 38,88 | 33,37 | 1,03 | Degradada (bucles) |
| IQ3_XS (mejor anterior) | 10,40 | 5,20 | 55,44 | 17,86 | 0,72 | Limpia |
| Nuevo motor (Qwen4-35B-A3B-UD-IQ3_XXS, 26,75 GB) | 10,75 | 16,50 | 133,84 | 41,99 | 0,35 | Limpia (sin repeticiones + offload Engram) |

Resultados agregados en 20 tareas distintas:

| Metrica | Q4_K_M | Motor nuevo | Mejora |
|---|---:|---:|---:|
| Prompt promedio (t/s) | 86,85 | 133,84 | 1,54x |
| Generacion promedio (t/s) | 30,67 | 41,99 | 1,37x |

Datos adicionales reportados: 13,8 s de tiempo de carga sobre el modelo real de 26,75 GB, 385.571,9 lookups/s en el indice Engram, 86,85% de acierto en cache de expertos y 1270 MB de VRAM recuperados entre prefill y decode.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 10,75 GB pico con el motor nuevo sobre cuantizacion IQ3_XXS (modelo de 26,75 GB). Otras configuraciones: 10,80 GB con Q4_K_M, 10,20 GB con IQ2_XXS y 10,40 GB con IQ3_XS.
- **RAM del sistema**: 16,50 GB en la configuracion del motor nuevo; 18,50 GB con Q4_K_M; 5,20 GB con IQ3_XS y 1,80 GB con IQ2_XXS.
- **GPU recomendada según el autor**: RTX 3060 de 12 GB. No se han publicado pruebas en otras GPU.
- **Cabe en GPU de consumo**: si, en tarjetas con 12 GB de VRAM como la RTX 3060, siempre que se disponga de al menos 32 GB de RAM y almacenamiento NVMe SSD.
- **Opciones de despliegue**: el motor propio incluido en el repositorio (`qwen4_engine.server`), con servidor HTTP local configurable en puerto y contexto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: TTFT de 0,35 s, 133,84 t/s en prompt y 41,99 t/s en generacion sobre la configuracion RTX 3060 / 32 GB RAM / NVMe con IQ3_XXS.
- **Almacenamiento**: se requiere NVMe SSD para el deposito `mmap` de la tabla Engram de 20B y para los pesos del modelo (26,75 GB en IQ3_XXS).

## Comparativa con modelos similares

| Motor / configuracion | VRAM pico (GB) | RAM (GB) | Prompt (t/s) | Generacion (t/s) | TTFT (s) | Calidad | Licencia |
|---|---:|---:|---:|---:|---:|---|---|
| Q4_K_M baseline | 10,80 | 18,50 | 3,00 | 9,70 | 13,30 | Limpia, I/O lento | No especificada |
| IQ2_XXS baseline | 10,20 | 1,80 | 38,88 | 33,37 | 1,03 | Degradada, con bucles | No especificada |
| IQ3_XS (mejor anterior) | 10,40 | 5,20 | 55,44 | 17,86 | 0,72 | Limpia | No especificada |
| Motor VuralAI con IQ3_XXS | 10,75 | 16,50 | 133,84 | 41,99 | 0,35 | Limpia, sin repeticiones | No comercial |

La model card no compara con motores de terceros como llama.cpp, vLLM o Ollama, ni con otros modelos en el mismo rango de tamano; la comparativa disponible es exclusivamente interna entre cuantizaciones y configuraciones del propio motor.

## Limitaciones y advertencias

- **Licencia no comercial**: la VuralAI Non-Commercial License v1.0 prohibe el uso comercial del motor y de su codigo fuente. Cualquier uso en produccion o en empresa requiere licencia comercial via www.vuralai.com.
- **Repositorio sin pesos**: el repositorio de Hugging Face tiene 0,0 GB y no contiene los pesos del modelo; el codigo esta en GitHub y los pesos referenciados (`Qwen4-35B-A3B-UD-IQ3_XXS`, 26,75 GB) no se alojan en este repositorio.
- **Hardware muy especifico**: los benchmarks se han medido unicamente en RTX 3060 12 GB, 32 GB de RAM y NVMe; no hay datos de rendimiento en otras GPU.
- **Dependencia de NVMe**: la tabla Engram se apoya en `mmap` sobre NVMe; un SSD lento degradara el throughput y la latencia.
- **Contexto limitado**: 8192 tokens en la configuracion documentada, insuficiente para cargas que requieran ventanas mucho mayores.
- **Idiomas no documentados**: la model card no especifica los idiomas soportados por el modelo Qwen 4 35B-A3B en esta configuracion.
- **Riesgo de bucles segun cuantizacion**: la cuantizacion IQ2_XXS presenta problemas de repeticiones segun los resultados del autor; se recomienda IQ3_XS o IQ3_XXS para salidas limpias.
- **Datos de entrenamiento no disponibles**: no se documentan datos de entrenamiento, sesgos ni evaluaciones de seguridad del modelo subyacente.
- **No se documentan capacidades de agentes o tool calling**: no hay informacion sobre soporte de function calling en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/vural6634/Run-Qwen4-35B-on-12GB-VRAM-VuralAI
- GitHub: https://github.com/vural0691004321-ui/Run-Qwen4-35B-on-12GB-VRAM-VuralAI
- Web del desarrollador y contacto de licencias: https://www.vuralai.com
- Datos brutos de benchmarks (referenciados en la model card): `benchmarks/qwen4_real_20_results.json`
- Resultados de 20 tareas (referenciados en la model card): `benchmarks/RESULTS_20_TASKS.md`
