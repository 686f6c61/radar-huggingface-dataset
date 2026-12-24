# qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K

## Resumen

Qwen4-35B-A3B-ZeroSpine-256K es una distribución GGUF del modelo Qwen4-35B-A3B publicada por qingblue-ai, orientada a inferencia en llama.cpp con una ventana de contexto de 256K y compatibilidad con 512K. Se apoya en una arquitectura MoE (expertos mezclados) del linaje Qwen4-35B-A3B, con pesos completos declarados en el Hub de 20.480.458.752 parámetros y un tamaño de repositorio de 38,9 GB, lo que corresponde a una cuantificación IQ3_S repartida en dos shards.

La propuesta diferenciadora no es solo el archivo de pesos: el autor empaqueta un "exoesqueleto" neuro-simbólico en Python (`qb_cortex_lite.py`) y scripts de precarga de tablas de n-gramas (`gguf_ple_thp_preload.c`) que, según la model card, permiten ejecutar contexto de 512K en una sola GPU de 24 GB manteniendo los pesos activos en VRAM y paginando una tabla de búsqueda de 21,76 GB desde RAM del host. El modelo deriva de Qwen/Qwen4-35B-A3B y de dos cuantificaciones previas (ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y nokeepai/Qwen4-35B-A3B-Unbound), y se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque combina un MoE de tamaño medio con una ventana de contexto muy grande y una estrategia de memoria fuera del patrón habitual (offload de tabla de n-gramas en lugar de expertos), algo atractivo para despliegues on-premise con hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos mezclados) con cuantizacion IQ3_S y tensores "Spine" en Q8_0/BF16 |
| Parametros totales | 35B nominales (20.480.458.752 parametros declarados en los metadatos del Hub) |
| Parametros activos | 3B (según la nomenclatura A3B; no detallado en la informacion disponible) |
| Longitud de contexto | 256K nativa; con el runtime incluido se declara compatibilidad y ejecución a 512K |
| Tipos de cuantizacion | GGUF IQ3_S (pesos de expertos) con tensores Q8_0/BF16 en la "Spine"; se menciona `--ple` para la tabla de n-gramas |
| Idiomas soportados | Ingles y chino (tag `multilingual` en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `Qwen4-35B-A3B-ZeroSpine-256K-IQ3_S-00001-of-00002.gguf` y siguientes) |

Otros datos del Hub: pipeline `text-generation`, librería `gguf`, 710 descargas, 0 likes, repositorio de 38,9 GB, creado el 2026-12-12 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B, con 35B parámetros totales y unos 3B activos por token. La cuantización empleada es IQ3_S para los 256 expertos, mientras que un conjunto de aproximadamente 250 tensores denominados "Spine" se mantiene en Q8_0/BF16. Según la model card, solo residen en GPU los 17,10 GB (15,92 GiB) de pesos activos, mientras que la tabla de n-gramas `--ple` de 21,76 GB (20,27 GiB) se pagina bajo demanda desde RAM del host mediante `mmap`, lo que permite situar el total de VRAM en 20,08 GiB para 512K y 18,92 GiB para 256K en una única GPU de 24 GB.

El autor no documenta en la parte disponible de la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o RL más allá de mencionar "Full-Param DPO" como técnica de comparación para otros enfoques. La parte visible describe innovaciones de inferencia más que de entrenamiento: un módulo `qb_cortex_lite.py` v1.3.1 con decodificación asistida por un exoesqueleto neuro-simbólico, un script `qb_zerospine.py` y una precarga en C con capa de transparencia de páginas (`gguf_ple_thp_preload.c`) que reduce las lecturas de NVMe en un 95,0% (20,0x) con una tasa de acierto declarada del 97,14%. También se menciona el sellado de KV comprimido y un espacio de trabajo de Flash-Attention.

Conviene tratar todas estas cifras como declaraciones del autor: son datos de la model card sin verificación independiente en la información disponible.

## Capacidades

- Generación de texto multilingüe en inglés y chino, con el tag Hub `multilingual`.
- Razonamiento y matemáticas, con cifras declaradas por el autor de 96,88% en un benchmark matemático del exoesqueleto Cortex-Lite.
- Generación de código: la model card reporta 93,29% en HumanEval+ y 61,22% en LCBv6 (30/49, con Easy al 100%).
- Agentes y razonamiento de múltiples pasos, mediante el runtime `qb_cortex_lite.py` incluido en el repositorio.
- Contexto largo: 256K nativo y 512K en modo compatibilidad, con 100% declarado en RULER 512K (509,60x) bajo el exoesqueleto; con pesos crudos IQ3_S la cifra declarada de RULER estricto cae a 0,0%.
- Control de contaminación CJK: la model card declara un 0,0000% de sangrado entre idiomas en 18 idiomas (0 caracteres sobre 23.648).
- No se mencionan capacidades de vision, audio ni tool calling nativo del modelo base en la información disponible.

## Casos de uso

- Asistente de código con contexto de repositorio completo: la ventana de 256K y la compatibilidad con 512K permiten cargar varios miles de líneas de proyecto y ficheros de configuración en una sola petición, útil para revisión de código y refactorizaciones dentro de un repositorio mediano.
- Agentes de desarrollo con múltiples pasos: el runtime Cortex-Lite y el soporte de llama.cpp permiten orquestar tareas encadenadas (leer fichero, proponer parche, verificar) con 100,28 tok/s declarados en la suite Tier-1 y 74,8-88,5 tok/s a 512K.
- Análisis documental extenso en inglés o chino: documentación técnica, normativa o contratos de cientos de miles de tokens pueden procesarse sin trocear, manteniendo coherencia global.
- Despliegue on-premise en una única GPU de 24 GB: la combinación IQ3_S + tabla `--ple` paginada en RAM está pensada para servidores con RTX 4090 o A5000 y sin offload de expertos a CPU, lo que simplifica la operativa.
- Servicios de atención con contexto largo: conversaciones multi-turno prolongadas con historial extenso, donde la reducción declarada del 95% en lecturas de NVMe mejora la estabilidad de latencia en disco.
- Razónamiento matemático y verificación simbólica asistida: el módulo neuro-simbólico del exoesqueleto apunta a tareas de cálculo y comprobación, aunque conviene validar los resultados dado que las cifras son autoinformadas.
- Evaluación y benchmarking reproducibles en aislado: el autor distribuye tests de holdout con bwrap y `--unshare-net`, lo que permite a un equipo de investigación replicar las métricas sin red.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor y no tienen verificación independiente. Se presentan tal cual.

| Metrica | ZeroSpine-256K / 512K (declarado) | Qwen4-35B-A3B IQ3_S crudo | Claude Sonnet 5.5 / otros |
|---|---|---|---|
| Cortext-Lite matematicas | 96,88% | 78,13% | Qwen4-Max 96,34%; Gemini 4 Neon 87,50% |
| HumanEval+ | 93,29% | no disponible | Qwen4-Max 96,34% |
| LCBv6 | 61,22% (30/49, Easy 100,0%) | no disponible | Qwen4-Max 89,80% |
| RULER 512K | 100,0% (509,60x) | 0,0% en modo estricto | Qwen4-Max 100,0% |
| Suite ciega offline 256K (Tier-0, N=24) | 82,65 OEC | 52,64 OEC | Claude Sonnet 5.5 78,84 |
| Suite de 8 dominios de ingeniería de software (Tier-1, N=120) | 84,78 OEC (90,00% Pass@1, 108/120) | 55,20 OEC | Claude Sonnet 5.5 80,12 |
| VRAM máxima a 512K en 1x 24 GB | 20,08 GiB | n/a (caídas en NVMe cerca de 256K) | n/a |
| Velocidad de decodificación | 100,28 tok/s Tier-1; 142,63 tok/s en ráfaga multi-slot 2xV100 | 96,40 tok/s | n/a |
| Lecturas de NVMe con `--ple` (21,76 GB) | 1.234,30 MiB (-95,0%, 97,14% de aciertos) | 24.678,72 MiB | n/a |
| Sangrado CJK en 18 idiomas (23.648 caracteres) | 0,0000% | 28,43% | n/a |

No hay resultados de MMLU, GSM8K ni otros benchmarks estándar en la información proporcionada. Las métricas OEC y "Cortex-Lite" son definiciones propias del autor sin publicación de metodología en la parte disponible de la model card.

## Requisitos de hardware

- VRAM: 20,08 GiB para ventana de 512K y 18,92 GiB para 256K con el runtime y la paginación `--ple`; los pesos activos en GPU ocupan 15,92 GiB.
- RAM del host: al menos los 20,27 GiB de la tabla de n-gramas paginada por `mmap`, más margen para el sistema operativo y las cachés.
- Disco: repositorio completo de 38,9 GB.
- GPU recomendada: 1x 24 GB (RTX 4090, RTX 3090, A5000 o equivalentes); también se menciona una ráfaga multi-slot con 2x V100.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB de VRAM efectivos según las cifras declaradas; en tarjetas con menos memoria no hay datos en la información disponible.
- Opciones de despliegue: llama.cpp (librería principal declarada), con los scripts `qb_cortex_lite.py`, `qb_zerospine.py` y `gguf_ple_thp_preload.c`; no se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput declarados: 100,28 tok/s en la suite Tier-1, 74,8-88,5 tok/s a 512K, 142,63 tok/s en ráfaga multi-slot con 2x V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroSpine-256K | 35B totales / 3B activos | 256K nativo, 512K interop | Cuantizado GGUF con exoesqueleto propio; métricas autoinformadas | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | Modelo base oficial | no disponible en la informacion | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B | no disponible en la informacion | Cuantización GGUF alternativa sin exoesqueleto | no disponible en la informacion | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | ~35B | no disponible en la informacion | Cuantización o variante GGUF de la comunidad | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B-ZeroSpine-512K | 35B totales / 3B activos | 512K completo | Versión sucesora del propio autor, 38,86 GB | Apache-2.0 | Hugging Face, ModelScope, GitHub |

La diferencia clave de esta variante frente a las cuantizaciones GGUF convencionales del mismo base es el empaquetado de runtime (`qb_cortex_lite.py`) y la estrategia de paginación de la tabla de n-gramas. Los números comparativos frente a "Qwen4-Max", "Claude Sonnet 5.5" o "Gemini 4 Neon" provienen solo del autor y no son reproducibles con la información disponible.

## Limitaciones y advertencias

- Las cifras de rendimiento, VRAM, velocidad y reducción de E/S son declaraciones del autor sin evaluación independiente; trátese con cautela en decisiones de compra o producción.
- La evaluación de contexto de 512K bajo el exoesqueleto contrasta con un RULER estricto de 0,0% en el modelo cuantizado crudo según la propia tabla del autor, lo que sugiere que la ventana larga depende críticamente del runtime y no está garantizada en llama.cpp genérico.
- La combinación de cuantización IQ3_S en expertos y un exoesqueleto simbólico puede degradar el razonamiento abierto frente a pesos completos; el autor reporta 61,40 OEC en su escenario "Full-Param DPO" como referencia de comparación, pero no es una evaluación del modelo base sin exoesqueleto.
- Riesgo de alucinación no cuantificado: no hay tasas de error ni evaluaciones de calibración en la información disponible.
- Idiomas: el modelo está orientado a inglés y chino; el castellano no aparece en los idiomas declarados, así que su rendimiento en español es desconocido.
- Licencia Apache-2.0 sin restricciones adicionales declaradas, pero el repositorio incluye scripts de instalación que se ejecutan con `curl | bash`; conviene revisar `install.sh` antes de ejecutarlo en entornos corporativos.
- La model card mezcla datos técnicos con afirmaciones de marketing (comparaciones con modelos propietarios no disponibles en el Hub, referencias a monografías propias); no se dispone de publicación revisada por pares.
- La versión 256K se declara "backward-compatible" y de mantenimiento; el propio autor remite a la versión 512K para despliegues nuevos, lo que sugiere que esta variante puede quedar obsoleta.
- El nombre de la carpeta y de los scripts se referencia de forma inconsistente entre las secciones visibles de la model card, lo que puede complicar la reproducción exacta del arranque.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K
- Versión 512K en Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Repositorio GitHub: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- ModelScope Hub: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Sitio del autor: https://qing.blue
- Instalador turnkey: https://qing.blue/assets/install.sh
- Columna de monografías: https://qing.blue/blog/monographs/
- Monografía Cortex-Lite (M09): ./docs/en/M09-cortex-lite-kv-splice-exoskeleton.md
- Índice de monografías (EN): ./docs/en/INDEX.md
- Índice de monografías (ZH): ./docs/zh/INDEX.md
- Vídeo técnico (96 s): https://youtu.be/HKHZ6yNiJ9I
- Demo en Douyin: https://www.douyin.com/video/7718471746860485929
- Modelo base: Qwen/Qwen4-35B-A3B (referencia en el Hub)
- Cuantización previa: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización previa: nokeepai/Qwen4-35B-A3B-Unbound
