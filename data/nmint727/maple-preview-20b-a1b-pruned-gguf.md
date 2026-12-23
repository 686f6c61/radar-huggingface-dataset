# nmint727/Maple-Preview-20B-A1B-pruned-GGUF

## Resumen

Maple-Preview 20B-A1B-pruned-GGUF es una variante cuantizada y con vocabulario podado del modelo base `deepgrove/maple-preview`, publicada por el usuario nmint727. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 20.000 millones de parámetros totales y unos 1.000 millones activos por token (de ahí la nomenclatura A1B), orientado a razonamiento y conversación, con soporte para inglés, japonés y chino.

La aportación principal de esta variante es la reducción del vocabulario de 151.936 a 96.000 tokens (un 36,7% menos), manteniendo los 256 tokens base byte-level de BPE para garantizar que cualquier texto UTF-8 siga siendo codificable sin tokens desconocidos. Además, la cabeza LM se destila a cuantización ternaria TQ1_0 mediante QAT (quantization-aware training) con el cuerpo del transformer congelado. El resultado es una reducción del 4,2× en el tráfico de bytes por token asociado a la cabeza, lo que se traduce en mejoras medidas de hasta un 23% en velocidad de decodificación en contexto corto.

Es relevante ahora porque demuestra una técnica práctica de optimización de inferencia para modelos MoE de código abierto: podar el vocabulario a los idiomas y dominios de interés y cuantizar agresivamente la cabeza de salida, que en modelos con embeddings no atados puede representar casi la mitad del tráfico de memoria durante la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, 24 capas |
| Parametros totales | 19.984.916.480 (~20B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 64k (soporte de KV cache híbrida Q4_0 en maple-engine) |
| Tipos de cuantizacion | Q4_K (cabeza y pesos), TQ1_0 ternario (cabeza, experimental), router en F16 opcional |
| Idiomas soportados | Inglés, japonés, chino (CJK); otros idiomas vía fallback byte-level |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 24 capas con 20B parámetros totales y ~1B activos, con embeddings y cabeza LM no atados (untied). La variante aquí descrita no reentrena el cuerpo del modelo: mantiene las 24 capas congeladas en BF16 y solo modifica el vocabulario y la cabeza de salida.

El proceso de creación consta de tres pasos. Primero, la poda de vocabulario (`prune_vocab.py`) parte del `tokenizer.json` de Qwen2 BPE de 151.936 tokens y conserva los 256 tokens base byte-level, todos los tokens especiales y de control (incluidas las etiquetas think), ASCII/Latino/inglés/código/espacios/puntuación, japonés (hiragana, katakana, ancho completo) e ideogramas CJK unificados, aplicando cierre estricto de merges BPE y rellenando a múltiplo de 256. Segundo, la cabeza LM se destila a TQ1_0 mediante QAT con STE de bloques de 256 (`d = fp16(amax)`, `trit = round(clamp(w/d, -1, 1))`), usando como objetivo la divergencia KL entre la cabeza FP16 y la cuantizada a T=1.0 sobre el vocabulario superviviente. El mix de destilación son ~250M tokens públicos: 40% código (opc-sft-stage2, starcoderdata), 35% razonamiento/think (OpenThoughts-114k), 15% inglés general (fineweb-edu sample-10BT) y 10% japonés/CJK y JSON (Wikipedia ja/zh + tool calls). Tercero, el GGUF se parchea en streaming: se recorta `token_embd.weight` en F16, se reemplaza `output.weight` y se actualizan metadatos de tokenizer e IDs especiales.

La innovación destacable es la reducción drástica del coste de la cabeza LM: la cabeza Q4_K no atada de 175,0 MB pasaba a representar el 43-46% del tráfico de decodificación en contexto corto; tras la poda y el QAT queda en 41,5 MB, un 4,2× menos de bytes por token en esa parte.

## Capacidades

- Generación de texto conversacional en inglés, japonés y chino.
- Razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base.
- Generación de código, con peso significativo de datos de código en la destilación de la cabeza.
- Soporte de tool calling y JSON, aunque de forma limitada (ver limitaciones).
- Codificación y decodificación de cualquier texto UTF-8 vía fallback byte-level, sin tokens `<unk>`.
- Capacidades multilingües restringidas a los idiomas conservados en el vocabulario.
- Compatible con endpoints OpenAI HTTP/SSE a través de maple-engine.

## Casos de uso

- Decodificación de alta velocidad en GPU de gama media: con 4,3-4,4 GiB de pesos y ~4,5 GiB de VRAM a 64k de contexto, el modelo cabe en una GTX 1060 6GB y alcanza 249-279 tok/s en contexto corto, adecuado para aplicaciones interactivas con presupuesto de VRAM ajustado.
- Asistencia de código en inglés y japonés: el vocabulario conserva código y japonés, y el mix de destilación dedica un 40% a código, por lo que es utilizable en autocompletado y generación de funciones en esos idiomas.
- Razonamiento conversacional con modo think: gracias al 35% de datos de razonamiento en la destilación de la cabeza, puede emplearse en tareas de análisis paso a paso en inglés, japonés o chino.
- Despliegue en entornos con presupuesto de memoria estricto: la variante TQ1_0 reduce la cabeza a 41,5 MB y el total a 4,30 GiB, útil en servidores con múltiples instancias por GPU.
- Procesamiento de documentos en japonés y chino: el vocabulario CJK conservado permite tokenizar eficientemente texto de esos idiomas, con aplicaciones en resumen y extracción de información.
- Investigación en optimización de inferencia: el repositorio incluye scripts reproducibles (`prune_vocab.py`, `train_head_tq1.py`, `patch_gguf.py`, `keep_ids.json`) para estudiar poda de vocabulario y QAT de cabeza en modelos MoE.
- Servidor local compatible con API OpenAI: maple-engine expone un servidor HTTP/SSE con TUI, lo que permite integrarlo como backend local en prototipos de agentes o chatbots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de throughput de decodificación en `maple-engine` con GTX 1060 6GB, `--router-f16` y contexto corto:

| Variante | Vocabulario | Cuantización cabeza | VRAM (64k ctx) | Decode corto | Δ vs upstream |
|---|---:|---|---:|---:|---:|
| Upstream TQ1_0-head-Q4_K | 151.936 | Q4_K | 4.620 MiB | 226,4 tok/s (4,42 ms/tok) | baseline |
| pruned-Q4_K | 96.000 | Q4_K | 4.559 MiB | 249,1 tok/s (4,01 ms/tok) | +10% (−0,40 ms) |
| pruned-TQ1_0 (WIP) | 96.000 | TQ1_0 | 4.493 MiB | 279,5 tok/s (3,58 ms/tok) | +23% (−0,84 ms) |

## Requisitos de hardware

- VRAM estimada: ~4,3-4,4 GiB para los pesos en GGUF; ~4,5-4,6 GiB con KV cache Q4_0 híbrida a 64k de contexto según las mediciones del autor.
- GPU recomendadas: el autor reporta funcionamiento en GTX 1060 6GB (sm_61). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6 GB de VRAM.
- Opciones de despliegue: `maple-engine` (motor CUDA propio con servidor OpenAI HTTP/SSE y TUI). La variante TQ1_0 requiere un motor con soporte de GEMV ternario en la cabeza LM (`maple-engine` o un fork compatible de `llama.cpp`). No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 249,1 tok/s (4,01 ms/tok) para pruned-Q4_K y 279,5 tok/s (3,58 ms/tok) para pruned-TQ1_0 en GTX 1060 6GB con `--router-f16` y contexto corto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Maple-Preview 20B-A1B-pruned (este) | ~20B totales / ~1B activos | 64k | MIT | GGUF en HF | Vocabulario podado a 96.000 tokens, cabeza QAT TQ1_0 opcional |
| deepgrove/maple-preview (upstream) | ~20B totales / ~1B activos | 64k | MIT | HF | Vocabulario completo de 151.936 tokens, base de esta variante |
| Otros MoE de ~20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas |

La única comparación con datos medidos es frente al modelo base upstream: misma arquitectura y licencia, con un 10-23% más de throughput de decodificación a costa de perder eficiencia en idiomas fuera de inglés, japonés y CJK.

## Limitaciones y advertencias

- Idiomas no conservados (cirílico, árabe, coreano, tailandés, índico, etc.): siguen codificándose y decodificándose mediante fallback byte-level, pero con menor eficiencia de tokens y calidad degradada respecto al upstream.
- El modelo base es una release preview centrada en razonamiento con post-entrenamiento mínimo en agentes y tool use; la poda y el QAT de cabeza preservan esas capacidades y no añaden entrenamiento agéntico nuevo.
- La variante `maple-preview-pruned-TQ1_0.gguf` es experimental (WIP) y usa `GGML_TYPE_TQ1_0` (tipo 34) en `output.weight`, por lo que exige un motor con soporte de GEMV ternario en la cabeza LM.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de calidad tras la poda ni tras el QAT de cabeza; la destilación KL preserva la distribución del upstream sobre el vocabulario superviviente, pero no hay benchmarks que lo verifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base `deepgrove/maple-preview` (indicada como MIT en la model card).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nmint727/Maple-Preview-20B-A1B-pruned-GGUF
- Modelo base: https://huggingface.co/deepgrove/maple-preview
- Motor de inferencia y scripts de QAT: https://github.com/neuralmint/maple-engine
- Scripts de QAT de cabeza: https://github.com/neuralmint/maple-engine/tree/main/tools/head_qat
- Datasets citados en el mix de destilación: `OpenCoder-LLM/opc-sft-stage2`, `bigcode/starcoderdata`, `open-thoughts/OpenThoughts-114k`, `HuggingFaceFW/fineweb-edu`, `wikimedia/wikipedia` (disponibles en Hugging Face).
