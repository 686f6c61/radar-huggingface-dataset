# qwegnai/d1-2B-QWP_8

## Resumen

`qwegnai/d1-2B-QWP_8` es un empaquetado cuantizado del modelo multimodal `LiquidAI/d1-2B` (1.918.181.888 parámetros) en el formato propietario `QWP1` de Qwegn, un motor de inferencia en Swift + Metal 4 para Apple Silicon sin dependencias de Python ni de runtime C. El modelo combina un backbone de lenguaje híbrido `lfm3` (24 capas: 13 ShortConv con kernel L=7, 6 de atención completa y 5 de ventana deslizante de 256) con una torre de visión `LFM3-VL` de 14 capas, y está orientado a tareas de decisión de "sistema 1": clasificación, extracción y calibración probabilística sobre entradas de texto e imagen.

La relevancia de este pack está en su esquema de cuantización `Tile16_W8A8_G64`: 142 proyecciones lineales del backbone en INT8 simétrico con grupo 64, mientras que embeddings, normas, planos pequeños y toda la torre de visión se mantienen en BF16. Según la model card, esto reduce el tamaño del pack un 35,8 % (de 3,57 GiB a 2,29 GiB) y la latencia mediana de decisión un 13,4 % (de 60,69 ms a 52,55 ms) en un Apple M5 Max, con una concordancia de decisión de 6/6 frente a la versión BF16 y una deriva máxima de probabilidad de 0,00646.

Su utilidad práctica es acotada pero clara: sirve como modelo de decisión ligero y co-residente junto a un LLM principal en Macs Apple Silicon, expuesto mediante servidor HTTP o MCP, con 128.000 tokens de contexto nativo y soporte para 16 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm3_vl` / `lfm3` híbrido: 24 capas de texto (13 gated ShortConv L=7, 6 atención completa, 5 sliding-window 256) + torre de visión LFM3-VL de 14 capas (7 conv espaciales k=3, 7 atención completa); hidden 2048, SwiGLU 7680, GQA 16 Q / 4 KV de 128D, RoPE parcial 0,5, sandwich RMSNorm, vocabulario 128.000 |
| Parametros totales | 1.918.181.888 (1,92B) entre backbone, torre de visión y proyector |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (`max_position_embeddings = 128000`) |
| Tipos de cuantizacion | `Tile16_W8A8_G64` (`decision_w8a8_g64`): INT8 simétrico por grupo de 64 en 142 proyecciones lineales + 282 tensores en BF16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `QWP1` propietario (`model.qwp`, 2.462.549.798 bytes, 424 tensores, SHA-256 `9da9c0de68a9db9cd40ca8a6b3ed89947a7593115adcc411e86b986d2ac192e0`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El backbone de texto es un transformer híbrido de 24 capas que alterna convoluciones cortas con compuerta (13 capas ShortConv con kernel L=7), atención completa (6 capas) y atención de ventana deslizante de 256 tokens (5 capas). Emplea GQA con 16 cabezas de consulta y 4 de clave/valor de 128 dimensiones, RoPE parcial de 0,5, sandwich RMSNorm y un MLP SwiGLU con dimensión intermedia de 7680. La torre de visión `LFM3-VL` tiene 14 capas (7 convoluciones espaciales k=3 y 7 de atención completa) con dimensión oculta 1024, GQA 16/8, RoPE axial 2D y un proyector GELU. La configuración de decisión usa `d1_attention = "set"`, `d1_set_size = 16` y `d1_codes = 2`.

La cuantización se aplica directamente desde BF16 a INT8 simétrico con grupo 64 en las 142 proyecciones del backbone, mapeando a instrucciones matriciales `int8×int8` NAX de Apple10 (M5 y posteriores). El resto de tensores permanece en BF16 para acotar la deriva de probabilidad. El pack incluye `calibration.json` con tablas de temperatura e isotónica para las lecturas de sistema 1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Decisión binaria y multiclase con salidas calibradas (`calibration.json`, temperatura e isotónica).
- Clasificación y extracción estructurada sobre texto e imagen.
- Modo de decisión "sistema 1" con atención de conjunto (`d1_set_size = 16`, `d1_codes = 2`).
- Soporte de tool calling y function calling a través del servidor MCP de Qwegn.
- Capacidades de agente en modo sidecar co-residente junto a un LLM principal.
- Multilingüe en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Procesamiento de imágenes mediante la torre de visión LFM3-VL y el proyector GELU.
- Ejecución nativa en Apple Silicon con Metal 4 (NAX INT8 en M5+) y Metal 3.2 en M1–M4.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: el modelo evalúa cada mensaje entrante y emite una decisión calibrada (por ejemplo, "¿solicita el cliente un reembolso?") con latencia mediana de 52,55 ms en M5 Max, lo que permite clasificar en tiempo real antes de derivar al LLM principal.
- Extracción de campos en documentos con imagen: al ser multimodal, puede procesar capturas o escaneos y extraer entidades estructuradas usando el modo de extracción, con la torre de visión en BF16 para preservar precisión.
- Sidecar de decisión junto a un LLM grande: con 2,29 GiB de pack, cabe co-residente en 8+ GB de memoria unificada y libera 1,28 GiB frente a la versión BF16, útil en Macs con memoria limitada.
- Servidor MCP para agentes: expuesto mediante `qwg mcp -m d1-2B-QWP_8`, actúa como herramienta de clasificación y extracción invocable por un agente que necesite decisiones rápidas y deterministas.
- Filtrado de contenido y moderación: la calibración isotónica y la temperatura incluidas permiten umbrales de probabilidad estables para decidir si un texto o imagen requiere revisión.
- Evaluación de pipelines de decisión en local: el CLI `qwg decide` permite ejecutar pruebas A/B contra la versión BF16 y verificar la concordancia (6/6 y deriva máxima de 0,00646 en la suite de 6 casos publicada).
- Clasificación multilingüe: con 16 idiomas soportados, puede etiquetar tickets o reseñas en varios idiomas sin cambiar de modelo.

## Benchmarks y rendimiento

La model card publica una comparación pareada de 3 rondas intercaladas A/B en un Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2+) con `qwg decide`:

| Metrica | d1-2B-bf16 | d1-2B-QWP_8 (Tile16_W8A8_G64) | Delta |
|---|---:|---:|---:|
| Tamano del pack (`model.qwp`) | 3,57 GiB | 2,29 GiB | -35,8 % |
| Latencia mediana de decision | 60,69 ms | 52,55 ms | -13,4 % (1,15× más rápido) |
| Concordancia de decision (suite de 6 casos) | Referencia | 6/6 exacta | `max_prob_delta = 0,00646` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8+ GB para ejecución independiente con el pack de 2,29 GiB; en modo dual-slot, el pack ocupa 2,29 GiB de memoria unificada junto al modelo principal.
- GPU recomendadas: Apple Silicon M1–M6; en M5 y posteriores (Apple10) se ejecutan kernels Metal 4 INT8 NAX cooperativos de prefill; en M1–M4 se usan kernels Metal 3.2.
- No es ejecutable en GPU NVIDIA, AMD ni en CPU x86: depende de Metal y de Qwegn.
- Despliegue: Qwegn v0.56.0+ (build actual de `master` con kernels `Tile16_W8A8_G64`), mediante `qwg pull`, `qwg decide`, `qwg serve` (HTTP + MCP) y `qwg mcp` (stdio). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de decisión de 52,55 ms en M5 Max; no se publican cifras de throughput de generación.
- Sistema operativo: macOS 26.2+ recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwegnai/d1-2B-QWP_8` | 1,92B | 128.000 | 52,55 ms mediana de decisión (M5 Max); 6/6 concordancia vs BF16 | lfm1.0 | Hugging Face, formato QWP1, solo Qwegn/Apple Silicon |
| `qwegnai/d1-2B-bf16` | 1,92B | 128.000 | 60,69 ms mediana de decisión (M5 Max) | lfm1.0 | Hugging Face, formato QWP1, solo Qwegn/Apple Silicon |
| `LiquidAI/d1-2B` | 1,92B | 128.000 | No disponible en la información proporcionada | lfm1.0 | Hugging Face, modelo base upstream |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El pack solo carga en Qwegn v0.56.0+ sobre Apple Silicon con Metal; no es portable a safetensors, GGUF, MLX ni a entornos con GPU NVIDIA o CPU x86.
- La licencia `lfm1.0` se declara como `other`; deben revisarse las condiciones de uso comercial en el archivo LICENSE antes de desplegar en producción.
- La deriva de probabilidad de 0,00646 y la concordancia 6/6 se midieron en una suite de solo 6 casos; no hay evidencia publicada sobre la fidelidad de la cuantización INT8 en dominios más amplios.
- No se han publicado datos de entrenamiento, sesgos conocidos ni tasas de alucinación.
- El modelo está orientado a decisiones de sistema 1 (clasificación y extracción) y no se documenta como generador de texto largo de propósito general.
- La torre de visión se mantiene en BF16, por lo que el ahorro de memoria se concentra en el backbone de texto.
- La calibración depende de `calibration.json`; su omisión en despliegues personalizados puede alterar las probabilidades de salida.
- No hay información sobre el rendimiento en idiomas distintos del inglés más allá de la lista de 16 idiomas soportados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/qwegnai/d1-2B-QWP_8
- Modelo base upstream: https://huggingface.co/LiquidAI/d1-2B
- Pack BF16 de referencia: https://huggingface.co/qwegnai/d1-2B-bf16
- Repositorio de Qwegn: https://github.com/qwegnai/qwegn
- Licencia: archivo LICENSE en el repositorio de Hugging Face del modelo
