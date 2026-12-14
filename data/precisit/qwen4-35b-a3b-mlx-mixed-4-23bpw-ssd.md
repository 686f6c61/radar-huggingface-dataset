# precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD es una cuantización mixta en precisión, empaquetada para MLX (Apple Silicon), del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario precisit. El checkpoint completo contiene 56.823.261.843 parámetros (el nombre "35B" corresponde al modelo original e incluye una tabla de embeddings n-gram de 20,5B y una torre de visión de 0,45B), y esta versión reduce el peso a 30.070.706.168 bytes (28,01 GiB) en 6 shards, con una tasa efectiva de 4,234 bits por parámetro.

La propuesta técnica es una asignación de bits guiada por sensibilidad (`SegKGB`, basada en divergencia KL-Fisher de segundo orden en BF16 completo) que protege la "espina dorsal" computacional siempre activa (hyper-connection, self_attn, shared_expert, lm_head, linear_attn) con 5-8 bits y comprime con más agresividad la tabla n-gram, mil veces menos sensible por byte. Además, incluye la torre de visión sin cuantizar en BF16, los pesos de la cabeza MTP y un modo de streaming SSD-PLE desde NVMe que reduce la RAM de carga a ~15,63 GiB, pensado para Macs de 24 GB.

Su relevancia radica en que demuestra que una cuantización mixta bien asignada puede superar a un 4 bits uniforme en calidad (KL un 48,1% menor, +5,59 pp de acuerdo top-1 con BF16) mientras reduce el requisito de memoria a la mitad, habilitando inferencia multimodal de un MoE de 56,8B en hardware Apple de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atención lineal (DeltaNet), sparse-attention indexer, hyper-connections de 4 flujos, shared experts y torre de visión |
| Parametros totales | 56.823.261.843 (checkpoint completo; "35B" es el nombre del modelo original) |
| Parametros activos | No disponible (A3B sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible (medido a 1,6k de contexto en las pruebas de RAM) |
| Tipos de cuantizacion | Mixta afín: 2@128, 2@64, 3@128, 3@64, 4@128, 4@32, 4@64, 5@64, 6@64, 8@32, 8@64; tabla n-gram uniforme 4@32; torre de visión en BF16 sin cuantizar |
| Idiomas soportados | No disponible (datos de evaluación en inglés y sueco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, con `ple-store.json` para streaming SSD |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (MoE) con innovaciones estructurales: atención lineal tipo DeltaNet con proyecciones `in_proj_a`/`in_proj_b`, un indexador de atención dispersa, bloques de hyper-connection de 4 flujos con pesos de inyección, expertos compartidos con gates, y una torre de visión multimodal. La cuantización conserva en BF16 la torre de visión completa (333 tensores, 446,6M parámetros), los routers MoE y gates de expertos compartidos, los pesos de hyper-connection, el indexador de atención dispersa, las normalizaciones, las conv1d y los buffers hash n-gram en I64.

El proceso de cuantización usa `SegKGB`, un método de asignación de precisión por tensor basado en la medición de sensibilidad KL-Fisher de segundo orden sobre los 624 tensores cuantizables del modelo de lenguaje, con optimización minimax RDO multi-eje (inglés, código, matemáticas), ponderación por margen de decisión (β=1,0) y sin suelos manuales. El análisis reveló un rango de sensibilidad de ~1.000× por byte: el 4,1% de parámetros siempre activos concentra el 79-85% del error de una cuantización uniforme a 4 bits, mientras que la tabla n-gram de 20,48B (36,9% de los pesos) es ~1.000× menos sensible. La tabla PLE n-gram (128 shards, 11,92 GiB) se cuantiza uniformemente a 4@32 y se verifica streaming SSD bit-exacto (`max_abs_diff = 0.0`). No se dispone de información sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes y vídeo mediante torre de visión BF16 sin cuantizar, con procesadores de imagen y vídeo incluidos.
- Generación de código: 89,63% pass@1 en HumanEval+ (164 problemas).
- Razonamiento matemático: 98,00% en GSM8K (n=200).
- Conocimiento general: 78,50% en MMLU-Pro (n=200).
- Modo de razonamiento configurable vía plantilla de chat Qwen (`enable_thinking` y `reasoning_effort`).
- Soporte multilingüe parcial (evaluado en inglés y sueco; lista completa de idiomas no disponible).
- Cabeza MTP incluida (4@64) para decodificación especulativa, aunque `mlx-vlm` la descarta al cargar.
- Streaming SSD-PLE bit-exacto desde NVMe para la tabla n-gram, con `group_size=32`.
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Asistente multimodal local en Mac de 24 GB: el modo SSD-PLE por defecto mantiene ~15,63 GiB de RAM en carga y ~17,25 GiB a 1,6k de contexto, permitiendo describir imágenes y mantener conversaciones en un Mac mini o MacBook de gama alta sin GPU dedicada.
- Análisis de documentos con imágenes: la torre de visión en BF16 sin cuantizar procesa capturas, diagramas o fotos junto con texto, adecuado para extracción de información de documentos escaneados en flujos locales con privacidad.
- Generación y revisión de código asistida: con 89,63% en HumanEval+, puede integrarse en editores o pipelines de revisión local para autocompletado y corrección, aprovechando el modo `reasoning_effort` para tareas complejas.
- Tutoría matemática y resolución de problemas: el 98% en GSM8K lo hace viable para explicar paso a paso ejercicios de aritmética y álgebra en aplicaciones educativas offline.
- Prototipado de agentes conversacionales con contexto largo: el streaming SSD-PLE permite escalar la ventana de contexto sin agotar la RAM, útil para asistentes que mantienen historiales extensos en portátiles.
- Evaluación e investigación de cuantización: el repositorio incluye configuraciones resident y SSD, lo que permite comparar ambos modos y reproducir las mediciones de KL y perplejidad en un mismo entorno MLX.
- Despliegue en entornos sin GPU NVIDIA: al usar MLX, sirve como alternativa para equipos Apple en laboratorios o desarrollos donde no hay CUDA disponible.

## Benchmarks y rendimiento

Mediciones del autor en Mac mini M5 Pro (64 GB, macOS 27, límite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificación greedy (`reasoning_effort=low`, `max_tokens=2048`):

| Metrica | BF16 completo (105 GiB) | 4-bit uniforme (4@64, 29,6 GiB) | Este modelo | Delta vs 4-bit uniforme |
|---|---:|---:|---:|---|
| KL verdadera (32.768 tokens held-out) | 0,00000 | 0,39077 | 0,20289 | -48,1% (1,93× menor, p=0,0001, 61/64 victorias) |
| Acuerdo top-1 con BF16 | 100,00% | 77,96% | 83,55% | +5,59 pp |
| Perplejidad chat held-out (169 docs, 217k tok, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 9,6789 (7,49 EN / 10,89 SV) | -1,0107 |
| Perplejidad código held-out (8,2k tok) | 2,968 | 3,836 | 3,071 | -0,765 |
| GSM8K (n=200) | — | 197/200 (98,50%) | 196/200 (98,00%) | -0,50 pp |
| HumanEval+ (164, pass@1) | — | 140/164 (85,37%) | 147/164 (89,63%) | +4,27 pp (p=0,1671) |
| MMLU-Pro (n=200) | — | 153/200 (76,50%) | 157/200 (78,50%) | +2,00 pp (p=0,5847) |
| RAM pico residente (carga / 1,6k ctx) | — | 31,47 / 33,79 GiB | 27,56 / 29,17 GiB | — |
| RAM pico SSD-PLE (carga / 1,6k ctx) | — | no soportado (g=64) | 15,63 / 17,25 GiB | — |

## Requisitos de hardware

- RAM de carga en modo SSD-PLE: ~15,63 GiB; ~17,25 GiB a 1,6k de contexto (diseñado para Macs de 24 GB).
- RAM en modo residente: 27,56 GiB de carga y 29,17 GiB a 1,6k de contexto (recomendado para Macs de 48-64+ GB).
- Almacenamiento: repositorio de 30,1 GB (6 shards); el streaming SSD-PLE requiere NVMe y `ulimit -n 4096` en macOS para los 384 descriptores de los 128 shards.
- Hardware objetivo: Apple Silicon exclusivamente (MLX); no hay soporte CUDA ni GGUF en esta publicación.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX.
- Despliegue: `mlx-vlm` en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones del autor se centran en memoria, perplejidad y precisión, no en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B MLX Mixed 4.23bpw) | 56,8B totales | Mixta 4,234 bpw | No disponible | Apache-2.0 | Hugging Face (MLX) | HumanEval+ 89,63%, MMLU-Pro 78,50%, GSM8K 98,00% |
| Qwen4-35B-A3B (BF16 original) | 56,8B totales | BF16 | No disponible | Apache-2.0 | Hugging Face | Referencia de calidad (KL=0) |
| Mismo modelo en 4-bit uniforme (4@64) | 56,8B totales | 4@64 uniforme | No disponible | Apache-2.0 | — | HumanEval+ 85,37%, MMLU-Pro 76,50%, RAM 31,47 GiB |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una cuantización de terceros (precisit), no una publicación oficial de Qwen; la reproducibilidad depende de commits concretos de `mlx-vlm` y `mlx`.
- Exclusivo para Apple Silicon con MLX: no usable en GPUs NVIDIA, AMD ni en servidores Linux x86 estándar.
- El modo SSD-PLE depende de NVMe y de un límite de descriptores elevado (`ulimit -n 4096`); sin ello falla la carga de los 128 shards.
- El streaming SSD puede degradar la latencia frente al modo residente; no hay datos de throughput publicados.
- La cabeza MTP se incluye pero `mlx-vlm` la descarta al cargar, por lo que la decodificación especulativa no está activa de serie.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Sesgos conocidos: no disponibles; solo se han evaluado inglés y sueco, y no se documenta la cobertura multilingüe real.
- El nombre "35B" no refleja el tamaño real del checkpoint (56,8B), lo que puede inducir a errores al estimar recursos.
- Las métricas provienen de muestras pequeñas (n=200 en GSM8K y MMLU-Pro; 164 en HumanEval+) y mediciones del propio autor, sin revisión independiente.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `mlx-vlm` (commit de referencia): https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Repositorio `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
