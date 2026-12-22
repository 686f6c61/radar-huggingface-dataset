# precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD es una cuantización mixta en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para su uso en Apple Silicon. El modelo base es un transformer MoE (mixture of experts) con capacidad de vision, desarrollado por Alibaba Qwen, y esta versión cuantizada reduce el checkpoint completo a 30,1 GB (28,01 GiB) en seis shards, con un tamaño efectivo de 4,234 bits por parámetro sobre los 56,8 mil millones de parámetros totales del checkpoint.

La particularidad de esta ficha es su enfoque de asignación de bits guiada por sensibilidad (`SegKGB`), que reparte la precisión de forma no uniforme entre los 624 tensores cuantizables del modelo de lenguaje: protege el "spine" computacional siempre activo (atención, expertos compartidos, `lm_head`, conexiones hiper) con 5-8 bits, mientras comprime agresivamente la tabla n-gram de embeddings PLE (20,48B parámetros) a 4 bits. Adicionalmente, la torre de vision se mantiene íntegra en BF16 y se incluye soporte de streaming de la tabla PLE desde NVMe SSD para reducir la RAM de carga a unos 16 GiB, pensado para Macs de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (DeltaNet), atencion dispersa con indexador, hyper-connections de 4 flujos y torre de vision (base: Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (checkpoint completo: ~35B LM + 20,48B tabla n-gram PLE + 0,45B torre de vision) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible (la model card menciona mediciones a 1,6k de contexto, sin especificar el maximo) |
| Tipos de cuantizacion | Mixta afin por sensibilidad: 2@128, 2@64, 3@128, 3@64, 4@128, 4@32, 4@64, 5@64, 6@64, 8@32, 8@64; torre de vision en BF16; routers, gates, normas y conv1d sin cuantizar |
| Idiomas soportados | No disponible (mediciones en EN y SV, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 30.070.706.168 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con innovaciones destacadas: atencion lineal DeltaNet con proyecciones `in_proj_a`/`in_proj_b`, atencion dispersa con indexador, hyper-connections de 4 flujos con pesos de inyeccion por bloque y una tabla n-gram PLE (probablemente "Per-Layer Embeddings" o similar) de 20,48B parametros almacenada en 128 shards. La torre de vision tiene 333 tensores y 446,6M parametros. El checkpoint incluye tambien una cabeza MTP (multi-token prediction) con pesos en 4@64, que `mlx-vlm` descarta al cargar.

Esta version cuantizada no ha sido reentrenada: es una cuantizacion post-entrenamiento. La asignacion de bits se realizo midiendo la sensibilidad KL-Fisher en BF16 completo sobre los 624 tensores cuantizables del LM, revelando un rango de ~1.000x de sensibilidad por byte. El 4,1% del spine siempre activo (hyper_connection 0,61%, self_attn 0,49%, shared_expert 0,23%, lm_head 0,92%, linear_attn 1,81%) concentra el 79-85% del error de la cuantizacion uniforme a 4 bits, mientras que la tabla n-gram es ~1.000x menos sensible. El algoritmo `SegKGB` aplica un RDO minimax multi-eje (EN + Code + Math) con ponderacion de margen de decision beta=1,0 y sin suelos manuales. La tabla PLE se cuantiza uniformemente a 4@32 (11,92 GiB) con streaming SSD bit-exacto verificado (`max_abs_diff = 0.0`).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y video (pipeline image-text-to-text, torre de vision BF16 intacta).
- Generacion de codigo: 89,63% en HumanEval+ (164) segun la model card.
- Razonamiento matematico: 196/200 en GSM8K (98,0%) frente a 197/200 del uniforme 4-bit.
- Conocimiento general: 78,5% en MMLU-Pro (200).
- Modo de razonamiento configurable: la plantilla de chat Jinja soporta `enable_thinking` y `reasoning_effort` (etiquetas think).
- Decodificacion con cabeza MTP incluida en el checkpoint (aunque `mlx-vlm` la descarta al cargar).
- Streaming de la tabla PLE desde NVMe SSD mediante `ple-store.json` con `group_size=32`.
- Capacidades multilingues: no disponibles en la informacion (mediciones en ingles y sueco).

## Casos de uso

- Asistente multimodal local en Mac de 24 GB: con el modo SSD-PLE activado por defecto, el modelo carga en ~16 GiB de RAM y permite describir imagenes o mantener conversaciones con entrada visual sin salir del equipo, algo inviable con el checkpoint BF16 (105 GiB).
- Generacion de codigo en portatiles Apple Silicon: el 89,63% en HumanEval+ y el soporte de plantilla de chat con `reasoning_effort` lo hacen util para autocompletado, refactorizacion y explicacion de codigo en un flujo de desarrollo local sin GPU dedicada.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16 y el pipeline image-text-to-text, puede extraer informacion de capturas, diagramas o PDFs renderizados en un pipeline de automatizacion documental.
- Razonamiento matematico asistido: el 98,0% en GSM8K permite usarlo como tutor o verificador de problemas aritmeticos en aplicaciones educativas locales.
- Prototipado de agentes con razonamiento multi-paso: el soporte de `enable_thinking` y `reasoning_effort` permite ajustar el presupuesto de razonamiento segun la tarea, util en pipelines de investigacion que comparan estrategias de prompting.
- Evaluacion de tecnicas de cuantizacion: la ficha documenta KL, PPL y HumanEval frente a uniforme 4-bit y BF16, por lo que sirve como referencia reproducible para estudiar asignacion de bits por sensibilidad en modelos MoE.
- Despliegue en entornos con RAM limitada y almacenamiento NVMe rapido: el streaming SSD-PLE reduce la huella residente a costa de latencia de acceso a disco, adecuado para demos y pruebas donde la memoria es el cuello de botella.

## Benchmarks y rendimiento

Mediciones de la model card en Mac mini M5 Pro (64 GB, macOS 27, limite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy (`reasoning_effort=low`, `max_tokens=2048`):

| Metrica | BF16 completo (105 GiB) | Uniforme 4-bit (4@64, 29,6 GiB) | Este modelo | Delta vs uniforme 4-bit |
|---|---:|---:|---:|---|
| KL verdadera (32.768 tokens held-out) | 0,00000 | 0,39077 | 0,20289 | -48,1% (1,93x menor, p=0,0001, 61/64 victorias) |
| Acuerdo Top-1 con BF16 | 100,00% | 77,96% | 83,55% | +5,59 pp |
| PPL chat held-out (169 docs, 217k tok, EN+SV) | no disponible | 10,6896 (8,25 EN / 12,05 SV) | 9,6789 (7,49 EN / 10,89 SV) | -1,0107 |
| PPL codigo held-out (8,2k tok) | 2,968 | 3,836 | 3,071 | -0,765 |
| GSM8K (n=200) | no disponible | 197/200 (98,50%) | 196/200 (98,0%) | -1 problema |
| HumanEval+ (164) | no disponible | no disponible | 89,63% | no disponible |
| MMLU-Pro (200) | no disponible | no disponible | 78,5% | no disponible |

Nota: la model card se corta en la fila de GSM8K; el resto de resultados de HumanEval+ y MMLU-Pro se citan en el texto introductorio sin comparativa completa.

## Requisitos de hardware

- RAM de carga con SSD-PLE activado (por defecto): ~15,63 GiB; ~17,25 GiB a 1,6k de contexto. Disenado para Macs de 24 GB.
- RAM residente sin streaming SSD: requiere cargar los 128 shards de la tabla n-gram (~11,92 GiB adicionales); la model card indica que es adecuado para Macs de 48-64+ GB.
- Almacenamiento: 30,1 GB de repo en disco; se recomienda NVMe por el streaming de la tabla PLE.
- GPU: exclusivamente Apple Silicon (formato MLX). No hay soporte CUDA ni ROCm en esta ficha.
- Limite de descriptores: en macOS es necesario `ulimit -n 4096` para el streaming de 128 shards (384 handles superan el limite por defecto de 256).
- Despliegue: `mlx-vlm` con soporte `qwen4_moe` (probado en commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B MLX Mixed 4.23bpw SSD) | 56,8B totales (checkpoint) | no disponible | KL 0,20289; HumanEval+ 89,63%; MMLU-Pro 78,5%; GSM8K 98,0% | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B BF16 (base) | 56,8B totales | no disponible | Referencia (KL 0,00000; PPL codigo 2,968) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B uniforme 4-bit (4@64) | 56,8B totales | no disponible | KL 0,39077; PPL codigo 3,836; GSM8K 98,50% | Apache 2.0 | Referencia en la model card |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se proporcionan datos de modelos externos comparables.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: KL 0,20289 y acuerdo Top-1 del 83,55%, con un 16,45% de tokens donde la prediccion top-1 difiere del modelo completo.
- El modo SSD-PLE por defecto anade latencia de acceso a disco; para cargas de produccion con alto throughput conviene usar el modo residente en Macs con suficiente RAM.
- Requiere `ulimit -n 4096` en macOS; sin ello el streaming de 128 shards falla por limite de descriptores.
- Dependencia de una version concreta de `mlx-vlm` (commit `bb224121`); cambios posteriores en la libreria pueden romper la carga.
- La cabeza MTP incluida en el checkpoint es descartada por `mlx-vlm` al cargar, por lo que no aporta aceleracion en el flujo estandar.
- La lista de idiomas soportados no esta documentada; las mediciones solo cubren ingles y sueco.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la ficha.
- Sesgos conocidos: no disponibles en la informacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales que conviene revisar antes de desplegar.
- El nombre "35B" del modelo base no refleja el tamano real del checkpoint (56,8B parametros), lo que puede llevar a estimaciones erroneas de VRAM y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Imagen OG de la ficha: https://og.tensorlens.dev/cards/og-v1/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD/b5f304a13e3c414d31512eed2223f287e34edf24.png
