# qwegnai/NemoChonk-Nano-95B-A7B-Preview-QWP_4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-QWP_4 es una cuantización selectiva del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (arquitectura `MistralLarge5ForConditionalGeneration`, tipo `mistral_large5`), publicada por el usuario `qwegnai` en formato propietario `QWP1` para el motor de inferencia Qwegn. Se trata de un modelo de mezcla de expertos (MoE) con 95B parámetros totales y 7B activos, orientado a Apple Silicon mediante Metal, con ventana de contexto nativa de 1.048.576 tokens y torre de visión Pixtral de 30 capas.

El pack aplica una mezcla de precisión no uniforme: `MXFP4_G32` sin pérdida para los slabs de expertos enrutados (el 95,12% de los parámetros de texto, unos 99,25B), `HQ8_G32` para proyecciones sensibles (`mtp`, `smqa`, `routed_latent`, 88 tensores), `HQ4_G32` para el resto de lineales densas y `lm_head` (129 tensores), y `BF16`/`F32` para embeddings, torre de visión, routers, normas y parámetros de recurrencia delta. El resultado es un contenedor de 53,60 GiB (57.550.486.379 bytes, 1.263 tensores) que solo carga en Qwegn y no es compatible con safetensors, GGUF ni MLX.

Su relevancia radica en que demuestra una estrategia de cuantización selectiva que mejora la aceptación de decodificación especulativa: fijar `HQ8_G32` en módulos críticos añade solo 203 MiB y eleva la aceptación en `4096_q4_d3` en +0,20 tok/rnd (75,35 frente a 69,79 tok/s, +8,0%) respecto al build uniforme `HQ4_G32`, manteniendo la ventaja de ancho de banda de `QWP_4` sobre `QWP-Mixed` (74,7–86,0 frente a 60,4–65,5 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MistralLarge5ForConditionalGeneration` (`mistral_large5`) con `WideResidual` (3 flujos residuales, `max_forget=0.1`, `clamped_relu2` escala 16,0); 40 capas: 32 Gated DeltaProduct + 8 SparseMQA NoPE |
| Parametros totales | 95B (aproximados; el pack cuantiza 99,25B de expertos MoE enrutados y 4,214B de lineales densas/cabeza) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | `MXFP4_G32` (`u8`), `HQ8_G32`, `HQ4_G32`, `BF16`, `F32` |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (categoría `other`) |
| Formato de pesos | `QWP1` (contenedor propietario de Qwegn, `model.qwp`); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base combina 40 capas divididas en dos bloques: 32 capas Gated DeltaProduct (`H_hh=3`, 24Q/24V, `d_qk=128`, `d_v=64`, `conv_k=4`) y 8 capas SparseMQA NoPE (16Q/1KV, `head_dim=256`, indexador DSA Top-2048 con 4 cabezas). El feed-forward tiene 28 capas Latent MoE con 512 expertos, `top-10`, `latent=768`, `moe_inter=4096` y un experto compartido de 4096; se añaden 4 capas densas de 12.288 y 8 capas solo de atención. Incluye un drafter MTP nativo de 1 capa (SparseMQA + MoE, `depth=3`, norma `megatron`) y una torre de visión Pixtral ViT de 30 capas (2048 ocultos, imagen máxima 1540, `merge=2`). El tokenizador es Tekken v15 con vocabulario de 262.144.

En cuanto a entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del pack es la cuantización selectiva por sensibilidad: los 116 slabs `MXFP4_G32` de expertos enrutados (99,25B) se mantienen sin pérdida, mientras que 88 tensores `HQ8_G32` cubren `mtp`, `smqa` (atención + indexador DSA) y `routed_latent`; los 129 tensores restantes usan `HQ4_G32`. La fidelidad medida frente a BF16 en los 4,214B de parámetros cuantizados no expertos da SQNR global ponderado de 23,23 dB (+2,69 dB sobre el build uniforme) y similitud coseno de 0,996415; por módulos, `mtp` alcanza 46,73 dB (0,999918) y `smqa_attn` 46,36 dB (0,999868).

## Capacidades

- Generación de texto conversacional y multimodal (`image-text-to-text`): entrada de imagen y texto con salida de texto mediante la torre Pixtral ViT de 30 capas.
- Razonamiento de contexto largo: ventana nativa de 1.048.576 tokens.
- Decodificación especulativa nativa mediante MTP (`depth=3`), con aceptación medida de hasta 2,19 tok/rnd en `4096_f16_d3`.
- Mezcla de expertos con enrutamiento Top-10 sobre 512 expertos y experto compartido, más indexador DSA Top-2048 para atención dispersa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (`thinking`), audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el pack está optimizado para Metal y Apple Silicon (medido en Apple M5 Max con 128 GB de memoria unificada), lo que permite ejecutar un MoE de 95B/7B activos en un equipo de sobremesa con memoria unificada grande, sin GPU dedicada.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto nativo, el modelo puede analizar libros completos, expedientes o repositorios de código en una sola pasada sin chunking agresivo.
- Análisis de imágenes con texto asociado: la torre Pixtral ViT permite tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o preguntas sobre figuras técnicas.
- Decodificación especulativa de alto rendimiento: el drafter MTP de 1 capa con `depth=3` y `HQ8_G32` está pensado para maximizar la aceptación en Qwegn; en `4096_q4_d3` se miden 75,35 tok/s con 2,15 tok/rnd, útil en servicios de generación interactiva donde la latencia por token es crítica.
- Evaluación de estrategias de cuantización: el pack sirve como referencia reproducible para estudiar el compromiso entre precisión selectiva (`HQ8` en módulos sensibles) y ancho de banda, con tablas de SQNR y similitud coseno por grupo de módulos.
- Despliegue de MoE de gran tamaño con presupuesto de memoria ajustado: al mantener los expertos enrutados en `MXFP4_G32` sin pérdida y el resto en 4/8 bits, el contenedor ocupa 53,60 GiB, lo que permite cargar el modelo en máquinas con 64 GB o más de memoria unificada.
- Investigación sobre arquitecturas híbridas de recurrencia y atención: las 32 capas Gated DeltaProduct más 8 SparseMQA NoPE y el `WideResidual` de 3 flujos ofrecen un caso de estudio para modelos híbridos SSM/atención con contexto de un millón de tokens.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son mediciones de inferencia en Qwegn sobre Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, macOS 26.2+, greedy `T=0`, `--no-profile`, 0 asignaciones en estado estacionario, 128 tokens máximos):

| Benchmark (`prompt_kv_drafts`) | Selective `QWP_4` (este pack) | Uniform `QWP_4` | `QWP-Mixed` (`HQ8`) |
|---|---|---|---|
| `512_f16_d0` (serial) | 82,03 tok/s (1.419,5 pre, 12,0 ms, 51,46G) | 85,09 tok/s (51,30G) | 64,38 tok/s (53,22G) |
| `512_f16_d1` (`MTP-1`) | 93,71 tok/s (1.389,1 pre, 1,63/rnd, 16,0 ms) | 102,41 tok/s (1,74/rnd) | 75,05 tok/s (1,65/rnd) |
| `4096_f16_d1` (`MTP-1`) | 92,05 tok/s (2.536,2 pre, 1,69/rnd, 17,0 ms) | 92,44 tok/s (1,67/rnd) | 74,71 tok/s (1,69/rnd) |
| `4096_q4_d3` (`q4` KV, `MTP-3`) | 75,35 tok/s (2,15/rnd, 2.531,2 pre, 24,0 ms) | 69,79 tok/s (1,95/rnd) | 65,09 tok/s (2,23/rnd) |
| `4096_f16_d3` (`f16` KV, `MTP-3`) | 76,82 tok/s (2,19/rnd, 2.508,3 pre, 24,0 ms) | 76,47 tok/s (2,12/rnd) | 61,97 tok/s (2,12/rnd) |

Fidelidad de pesos frente a BF16 (4,214B parámetros cuantizados no expertos):

| Módulo | Params | Precisión | SQNR vs BF16 (dB) | Cosine Sim |
|---|---|---|---|---|
| `mtp` | 77,5M | `HQ8_G32` | 46,73 | 0,999918 |
| `smqa_attn` | 217,1M | `HQ8_G32` | 46,36 | 0,999868 |
| `smqa_indexer` | 12,6M | `HQ8_G32` | 46,36 | 0,999959 |
| `routed_latent` | 132,1M | `HQ8_G32` | 46,36 | 0,999911 |
| `gdp_linear` | 1.962,9M | `HQ4_G32` | 20,54 | 0,995470 |
| `shared_expert` | 704,6M | `HQ4_G32` | 20,55 | 0,995381 |
| `dense_ffn` | 302,0M | `HQ4_G32` | 20,56 | 0,995808 |
| `lm_head` | 805,3M | `HQ4_G32` | 20,49 | 0,997954 |
| Total ponderado | 4.214M | Selectivo `HQ8` + `HQ4` | 23,23 (+2,69 dB) | 0,996415 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el contenedor `model.qwp` ocupa 53,60 GiB (57.550.486.379 bytes); se necesita memoria suficiente para cargar el pack más el espacio de trabajo de activaciones y KV cache. La medición de referencia usa 51,46G en `512_f16_d0` y 53,22G en la configuración `QWP-Mixed`, lo que sugiere un pico de trabajo en torno a 51–54 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; la medición oficial se realizó en Apple M5 Max (Mac17,6, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, macOS 26.2+). No hay datos para A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 64 GB de memoria unificada (estimación basada en el tamaño del pack de 53,60 GiB); no hay datos de ejecución en RTX 4090 (24 GB) porque el pack excede esa capacidad.
- Opciones de despliegue: exclusivamente el motor Qwegn (formato `QWP1`, `library_name: qwegn`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: en Apple M5 Max, 82,03 tok/s en serial `512_f16_d0` (12,0 ms), 93,71 tok/s en `512_f16_d1` con `MTP-1` (16,0 ms), 92,05 tok/s en `4096_f16_d1` (17,0 ms), 75,35 tok/s en `4096_q4_d3` con `MTP-3` (24,0 ms) y 76,82 tok/s en `4096_f16_d3` (24,0 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-QWP_4 (este pack) | 95B totales / 7B activos (MoE) | 1.048.576 | `QWP1` (solo Qwegn) | `mistral-5-ecosystem-open-weight-license` | 75,35–93,71 tok/s en Apple M5 Max según configuración |
| NemoChonk-Nano-95B-A7B-Preview (uniforme `QWP_4`) | 95B / 7B activos | 1.048.576 | `QWP1` | `mistral-5-ecosystem-open-weight-license` | 69,79–102,41 tok/s; SQNR global 20,54 dB |
| NemoChonk-Nano-95B-A7B-Preview (`QWP-Mixed` `HQ8`) | 95B / 7B activos | 1.048.576 | `QWP1` | `mistral-5-ecosystem-open-weight-license` | 60,4–65,5 tok/s (hasta 75,05 tok/s en `512_f16_d1`) |
| Modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B activos | 1.048.576 | safetensors (BF16, presumible) | `mistral-5-ecosystem-open-weight-license` | no disponible |

Las alternativas comparadas son variantes del mismo modelo base; no se dispone de datos de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Restricción de formato: el pack usa el contenedor propietario `QWP1` y solo carga en el motor Qwegn; no es un checkpoint safetensors, GGUF ni MLX, lo que impide su uso en ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- Restricción de hardware: las mediciones y la optimización están orientadas a Apple Silicon con Metal; no hay datos de rendimiento en GPUs NVIDIA o AMD.
- Licencia: `mistral-5-ecosystem-open-weight-license` (categoría `other`), con posibles restricciones de uso comercial que deben revisarse en el archivo `LICENSE.md` del repositorio; no se detallan en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin verificar el modelo base.
- Riesgo de alucinación: no hay evaluaciones de calidad publicadas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el rendimiento se mide solo en throughput y fidelidad de pesos.
- Precisión reducida en módulos densos: `gdp_linear`, `shared_expert`, `dense_ffn` y `lm_head` usan `HQ4_G32` con SQNR de 20,49–20,56 dB y similitud coseno de 0,995–0,998, lo que puede introducir degradación acumulada en tareas sensibles a la precisión.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; el proyecto Qwegn es un motor propio del autor, con menor madurez y soporte que alternativas establecidas.
- Dependencia de la versión del motor: el rendimiento depende de la versión de Qwegn y de las condiciones de medición (greedy `T=0`, `--no-profile`, 0 asignaciones en estado estacionario), por lo que los números no son directamente extrapolables a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/NemoChonk-Nano-95B-A7B-Preview-QWP_4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Licencia (referenciada en la model card): `LICENSE.md` en el repositorio del modelo
- Imagen de benchmarks citada en la model card: `media/nemochonk_nano_95b_qwp4_bench.png`
