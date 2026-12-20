# Veedy/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Veedy. Se trata de un checkpoint de tipo imagen-texto-a-texto orientado a Apple Silicon, que conserva intacta la torre de visión en BF16 nativo y cuantiza únicamente las proyecciones del modelo de lenguaje mediante una matriz de importancia (imatrix) multi-dominio en BF16 residente, refinada con descenso de coordenadas hessiano sobre Metal.

El modelo resuelve el problema de ejecutar un modelo multimodal de 30.000 millones de parámetros en hardware de Apple con una pérdida de calidad mínima: según la model card, el KLD medio en FP32 frente a la referencia BF16 es de 0,00110, con un 98,67 % de acuerdo top-1 y un 99,99 % top-5 sobre 9.240 tokens estrictamente reservados. El checkpoint ocupa 33,44 GB (31,14 GiB) repartidos en 7 shards y 2.272 tensores, con licencia Apache 2.0 heredada del modelo base.

Su relevancia actual radica en que combina dos capacidades poco habituales en cuantizaciones MLX: compatibilidad dual con MLX-Serve y con oMLX/mlx-vlm sin conversión, y soporte de decodificación especulativa DFlash-2, que eleva el rendimiento hasta 124,8 tok/s en código y 132,0 tok/s en JSON sobre un Apple M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje de 52 capas + torre de visión ViT-G/14); detalles completos de la arquitectura base no disponibles |
| Parametros totales | 30B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con `group_size=64` (proyecciones del LLM, `embed_tokens` y `lm_head`); visión, layer norms y escalares en BF16 nativo |
| Idiomas soportados | no disponible (la evaluación de calidad cubre inglés, japonés y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (7 shards, 2.272 tensores, layout `model.language_model.*` / `lm_head.*`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base meta-models/Muse-Glimmer-1.5-30B, no un modelo entrenado desde cero. La cuantización aplica 8-bit affine con `group_size=64` sobre las 52 capas del modelo de lenguaje, `embed_tokens` y `lm_head`, usando una matriz de importancia multi-dominio en BF16 residente (128 × 512 tokens) y un refinamiento hessiano por descenso de coordenadas sobre Metal que reduce el error hessiano un 47,16 % en los 417 tensores del LLM, sin capas omitidas.

La torre de visión se mantiene en BF16 byte-exacto: los 809 tensores del codificador de percepción ViT-G/14 (`vision_tower`, `vision_adapter`, `vision_projection`, `perception_emb_norm`) no se tocan, y se preserva `vision_config.use_ij_pos_encoding: true`, lo que permite procesar imágenes no cuadradas (verificado con OCR de gráficos de 1024×768). Los 209 tensores de layer norms y escalares también permanecen en BF16. El modelo soporta decodificación especulativa DFlash-2 con un drafter QAT INT4 de 1,8 GB y taps de borrador en las capas `[1, 13, 25, 37, 49]`.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): entrada de imagen y texto, salida de texto.
- Percepción visual con ViT-G/14: OCR de gráficos, lectura de colores y procesamiento de imágenes no cuadradas gracias a `use_ij_pos_encoding`.
- Razonamiento y generación de código (evaluado en dominios `code_mixed` y `code_python`).
- Matemáticas y sistemas (dominio `math_systems` evaluado).
- Soporte de tool calling / function calling con emisión estructurada de etiquetas `<atem:function_calls>`.
- Capacidades agénticas (dominio `agentic_atem` evaluado en la matriz de calidad).
- Multilingüe: evaluación de calidad en inglés y japonés, además de código.
- Decodificación especulativa DFlash-2 con drafter QAT INT4 compatible.
- Compatibilidad dual con MLX-Serve y oMLX/mlx-vlm sin conversión de pesos.
- Modo solo texto mediante `--no-vision` para ahorrar aproximadamente 3,8 GB de RAM.

## Casos de uso

- Asistente multimodal local en Mac: el modelo permite conversaciones imagen-texto-a-texto en Apple Silicon con la torre de visión en BF16 completo, adecuado para prototipado de aplicaciones de visión por computador sin depender de la nube.
- OCR de gráficos y documentos: la preservación de `use_ij_pos_encoding: true` y la torre ViT-G/14 sin cuantizar permiten leer gráficos no cuadrados (verificado con imágenes de 1024×768), útil para extracción de datos de informes y paneles.
- Generación de código asistida en local: con 124,8 tok/s en código usando DFlash-2 en MLX-Serve, es viable integrarlo en flujos de autocompletado y revisión de código en un Mac Studio.
- Generación estructurada de JSON: los 132,0 tok/s en JSON con 6,11 tokens aceptados por ronda lo hacen apto para pipelines que requieren salidas estructuradas de forma repetida.
- Agentes con tool calling: la emisión verificada de etiquetas `<atem:function_calls>` permite construir agentes que invocan funciones externas en entornos locales.
- Servicio de inferencia en Apple Silicon: el despliegue con MLX-Serve u oMLX/mlx-vlm, con decodificación especulativa opcional, sirve para exponer el modelo como servicio interno en hardware Apple.
- Evaluación de cuantizaciones: el checkpoint incluye métricas detalladas de KLD, acuerdo top-1/top-5 y coseno de taps DFlash-2 frente a BF16, útil como referencia para estudiar el impacto de la cuantización 8-bit en modelos multimodales.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (evaluación en logits FP32 sobre 9.240 tokens reservados):

| Dominio | Tokens | Mean KLD | p95 KLD | Top-1 | Top-5 | ΔPPL | Min DFlash-2 Tap Cos |
|---|---:|---:|---:|---:|---:|---:|---:|
| `code_mixed` | 2.047 | 0,00095 | 0,00407 | 99,17 % | 100,00 % | -0,091 % | 0,99879 |
| `code_python` | 2.047 | 0,00091 | 0,00383 | 99,17 % | 99,95 % | -0,100 % | 0,99750 |
| `prose_en` | 2.047 | 0,00162 | 0,00533 | 97,75 % | 100,00 % | -0,091 % | 0,99941 |
| `prose_ja` | 2.047 | 0,00101 | 0,00284 | 98,29 % | 100,00 % | -0,096 % | 0,99964 |
| `agentic_atem` | 651 | 0,00103 | 0,00321 | 99,08 % | 100,00 % | +0,147 % | 0,99737 |
| `math_systems` | 401 | 0,00087 | 0,00344 | 99,50 % | 100,00 % | -0,067 % | 0,99958 |
| **Global** | **9.240** | **0,00110** | — | **98,67 %** | **99,99 %** | **-0,076 %** | **0,99737** |

Rendimiento en Apple Silicon (Mac Studio M5 Ultra 256 GB, `temperature=0.0`, 512 tokens generados):

| Motor y modo | Código (tok/s) | JSON (tok/s) | Prosa (tok/s) | Aceptados/ronda |
|---|---:|---:|---:|---|
| MLX-Serve + DFlash-2 4-bit (`block_size=16`) | 124,8 | 132,0 | 36,7 | 5,74 código / 6,11 JSON |
| MLX-Serve + DFlash-2 4-bit (`block_size=8`) | 87,1 | 102,4 | 41,3 | 3,88 código / 4,89 JSON / 1,34 prosa |
| MLX-Serve autoregresivo | 31,4 | 31,4 | 31,4 | — |
| oMLX 0.8.7 (`mlx-vlm`) + DFlash-2 4-bit | 53,9 | — | — | — |
| oMLX 0.8.7 (`mlx-vlm`) autoregresivo | 30,0 | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 33,44 GB (31,14 GiB); el modo solo texto con `--no-vision` ahorra aproximadamente 3,8 GB. El drafter DFlash-2 QAT INT4 ocupa 1,8 GB adicionales.
- Hardware de referencia: Apple M5 Ultra con 256 GB de memoria unificada (Mac Studio).
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra verificado); no se han publicado pruebas en NVIDIA A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no hay datos disponibles; el tamaño del checkpoint (31,14 GiB) excede la VRAM de GPUs de consumo habituales, aunque el formato MLX no está pensado para ellas.
- Opciones de despliegue: MLX-Serve (con soporte de drafter DFlash-2) y oMLX / mlx-vlm; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 124,8 tok/s en código y 132,0 tok/s en JSON con DFlash-2 `block_size=16` en MLX-Serve; 31,4 tok/s en modo autoregresivo; 53,9 tok/s en oMLX con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad vs BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| Veedy/Muse-Glimmer-1.5-30B-MLX-8bit | 30B (no verificado) | no disponible | KLD 0,00110; top-1 98,67 % | Apache 2.0 | MLX safetensors 8-bit |
| Veedy/Muse-Glimmer-1.5-30B-MLX-6.8bpw | 30B (no verificado) | no disponible | KLD 0,00310; top-1 97,75 % | Apache 2.0 | MLX safetensors 6,8 bpw |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | Referencia BF16 | Apache 2.0 | BF16 |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | no disponible (drafter de 1,8 GB) | no disponible | no disponible | no disponible | MLX 4-bit |

No se dispone de datos sobre modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (30B) procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La evaluación de calidad se limita a 9.240 tokens en seis dominios; no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K).
- No se han publicado datos sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- El formato MLX y las herramientas asociadas (MLX-Serve, oMLX, mlx-vlm) están orientados a Apple Silicon; no hay evidencia de funcionamiento en GPUs NVIDIA u otros aceleradores.
- El modo DFlash-2 con `block_size=16` reduce el rendimiento en prosa abierta (36,7 tok/s, por debajo del umbral `gate_min=2.00` de MLX-Serve); se recomienda `--draft-block-size 8` para prosa.
- La licencia Apache 2.0 se hereda del modelo base; deben revisarse las condiciones del modelo base para uso comercial.
- El modelo tiene 9 descargas y 1 like en Hugging Face, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante hermana 6.8bpw: https://huggingface.co/Veedy/Muse-Glimmer-1.5-30B-MLX-6.8bpw
- Drafter DFlash-2 QAT INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
