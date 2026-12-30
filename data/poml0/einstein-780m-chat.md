# poML0/Einstein-780M-Chat

## Resumen

Einstein-780M-Chat es un modelo de lenguaje conversacional de 782,2 millones de parámetros (704,7 millones sin contar los embeddings) desarrollado por poML0 y entrenado íntegramente desde cero. Emplea una arquitectura transformer decoder-only nativa de `Qwen3ForCausalLM`, con 28 capas, dimensión de modelo de 1536 y atención GQA en proporción 3:1. El entrenamiento se realizó sobre 19.030 millones de tokens con un optimizador híbrido Muon + AdamW y un calendario Warmup-Stable-Decay (WSD) en 4× TPU v5e.

Tras el preentrenamiento recibió SFT conversacional con `smol-smoltalk` y DPO offline con `ultrafeedback_binarized`, todo por un coste de cómputo en la nube de aproximadamente 478 dólares. Su relevancia radica en que, con 16 veces menos tokens de preentrenamiento que GPT-3 Large (760M, 300B tokens), supera su media cero-shot en cinco benchmarks sobre un conjunto completo de 16.695 ítems (53,79 % en Base y 53,55 % en DPO Chat frente a 53,22 % de GPT-3 Large).

Se distribuye en safetensors BF16 y en builds GGUF (Q8_0 y BF16) listos para LM Studio, `llama.cpp` y Ollama, con plantilla ChatML y token de parada `<|im_end|>` embebidos. El modelo está orientado a conversación en inglés y a ejecución en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer, compatible con `Qwen3ForCausalLM`; atención GQA 3:1 (12 cabezas query, 4 KV, head_dim 128), MLP SwiGLU, Pre-RMSNorm con QK-Norm por cabeza, RoPE |
| Parametros totales | 782.201.344 (782,20M); 704,74M sin embeddings (`tie_word_embeddings = true`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings = 2048`, `rope_theta = 10.000,0`) |
| Tipos de cuantizacion | GGUF Q8_0 (833 MB) y BF16 (1,57 GB); safetensors en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1,56 GB) y GGUF (Q8_0 y BF16) |
| Vocabulario | GPT-2 BPE (0–50256) + 5 tokens especiales ChatML (50257–50261), ampliado a 50.432 para alineación MXU en TPU; `add_bos_token = false` |
| Profundidad / anchura | 28 capas, `d_model = 1536`, `d_ff = 4096` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso entrenado desde cero en JAX (`pmap`, TPU Pallas FlashAttention, `lax.scan` para acumulación de gradientes y rematerialización completa) sobre un pod `v5litepod-4` de 4× TPU v5e (16 GB de HBM por chip, 788 TFLOPS BF16 en pico), aprovisionado mediante DWS Flex-start no preventivo a 2,76 dólares por hora (0,69 dólares por chip-hora). El preentrenamiento consumió 19.030 millones de tokens usando un optimizador híbrido Muon + AdamW y un calendario Warmup-Stable-Decay. Un uploader asíncrono a GCS eliminó las paradas por checkpoint, elevando el throughput realizado de 31,5k a 35,8k tok/s (aproximadamente 128–129 millones de tokens por hora, con un pico de HBM de 9,62 GB sobre 15,75 GB disponibles).

Los datos de preentrenamiento provienen de `HuggingFaceFW/fineweb-edu`, `mlfoundations/dclm-baseline-1.0-parquet`, `HuggingFaceTB/cosmopedia-v2` y `HuggingFaceTB/finemath`. La fase de postentrenamiento consistió en SFT de chat con `HuggingFaceTB/smol-smoltalk` y DPO offline con referencia usando `HuggingFaceH4/ultrafeedback_binarized`. La plantilla de conversación es ChatML con tokens atómicos de rol (`<|system|>`, `<|user|>`, `<|assistant|>`) y token de fin `<|im_end|>` (id 50258).

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y system prompt explícito.
- Razonamiento y respuesta a preguntas factuales, con precisión estricta de instrucciones de 26,50 % en prompt y 39,62 % en instrucción sobre `google/IFEval`.
- Generación de código y matemáticas a nivel básico-intermedio, ajustando temperatura a 0,2–0,4 para estas tareas.
- Seguimiento de conversaciones multiturno dentro de una ventana fija de 2048 tokens.
- Parada limpia de secuencia: 90 % de terminaciones con EOS correcto.
- No dispone de soporte documentado de tool calling, function calling, visión, audio ni modo de pensamiento extendido.
- No dispone de razonamiento agéntico multi-paso documentado en la información disponible.

## Casos de uso

- Asistente conversacional local en portátil: el modelo cabe en CPU o en GPU de gama baja con el GGUF Q8_0 (833 MB) y puede servirse con Ollama o LM Studio para un asistente personal sin conexión a la nube.
- Atención al cliente automatizada de dominio acotado: con una ventana de 2048 tokens puede sostener conversaciones multiturno en inglés con system prompt fijo, suficiente para consultas de una sola sesión corta en flujos de soporte de nivel 1.
- Generación de código asistida en entornos con restricciones de hardware: su formato GGUF Q8_0 y su plantilla ChatML permiten integrarlo en editores locales y pipelines de autocompletado con temperatura baja (0,2–0,4), útil para entornos donde no se puede enviar código a servicios externos.
- Educación y tutoría con presupuesto de cómputo mínimo: el coste total de entrenamiento de 478 dólares y su licencia Apache 2.0 lo hacen apto para prototipos educativos y despliegues en centros con GPU modestas.
- Base para investigación de recetas de entrenamiento: al ser un modelo desde cero con Muon + WSD y DPO sobre TPU v5e, sirve como referencia reproducible para estudiar escalado y estabilidad en modelos sub-1B.
- Evaluación comparativa de eficiencia de datos: con 19.030 millones de tokens frente a los 300.000 millones de GPT-3 Large, es útil como caso de estudio en experimentos de eficiencia de datos y evaluaciones automáticas de instrucciones.
- Aplicaciones embebidas y de borde: 704,74 millones de parámetros no-embedding y pesos BF16 de 1,56 GB permiten despliegue en dispositivos con memoria unificada o GPU de 4–8 GB mediante cuantización Q8_0.

## Benchmarks y rendimiento

| Benchmark | Einstein-780M Base | Einstein-780M DPO Chat | GPT-3 Large (760M) |
|---|---|---|---|
| Media cero-shot en 5 benchmarks (16.695 ítems) | 53,79 % | 53,55 % | 53,22 % |
| IFEval (precisión estricta de prompt) | no disponible | 26,50 % | no disponible |
| IFEval (precisión estricta de instrucción) | no disponible | 39,62 % | no disponible |
| Paradas limpias con EOS | no disponible | 90 % | no disponible |
| Tokens de preentrenamiento | 19,03B | 19,03B | 300B |

No se han publicado desgloses por benchmark individual (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en BF16; 833 MB en GGUF Q8_0; margen adicional para la caché KV de 2048 tokens, pequeña por las 4 cabezas KV y `head_dim = 128`.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer de 4 GB o más (RTX 3060, RTX 4090, portátiles con 8 GB); en servidor puede ejecutarse en A100, H100 o L4, aunque el modelo no aprovecha ese hardware.
- Ejecución en CPU: viable con GGUF Q8_0 mediante `llama.cpp` u Ollama.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp`, Ollama, LM Studio y Text Generation Inference (el tag `text-generation-inference` está presente en el repositorio).
- Throughput de entrenamiento de referencia: 35,8k tok/s en 4× TPU v5e; no se ha publicado latencia ni throughput de inferencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Einstein-780M-Chat | 782,2M (704,7M no-embedding) | 2048 | 53,55 % DPO Chat media 5 benchmarks; IFEval 39,62 % instrucción | Apache 2.0 | HF safetensors + GGUF Q8_0/BF16 |
| GPT-3 Large | 760M | no disponible en la información | 53,22 % media 5 benchmarks | Propietaria | Solo API (histórica) |
| Alternativas sub-1B open source (por ejemplo, familias Qwen3 o SmolLM) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

Comparativa limitada a los datos aportados: únicamente se dispone del punto de referencia GPT-3 Large frente al que el autor compara el modelo. No hay datos verificados de otros modelos sub-1B en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Ventana de contexto fija de 2048 tokens; las conversaciones o documentos más largos requieren truncado o resumen previo.
- Tamaño de 782M: previsiblemente débil en razonamiento complejo, matemáticas avanzadas, código de gran complejidad y conocimiento factual extenso; los benchmarks por tarea individuales no están publicados.
- Riesgo de alucinación inherente a modelos pequeños entrenados con 19B tokens; el autor no documenta tasas de alucinación.
- Precisión estricta de instrucciones en IFEval de 39,62 % (instrucción) y 26,50 % (prompt), lo que limita su uso fiable en tareas con formato estricto.
- Parada con EOS correcta del 90 %: un 10 % de generaciones puede requerir corte manual o límite de tokens.
- Licencia Apache 2.0: permite uso comercial, pero incluye obligaciones de atribución y de conservación del aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha; no existe validación independiente ni comunidad establecida.
- No cuenta con pila de seguridad ni documentación de mitigaciones de sesgos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/poML0/Einstein-780M-Chat
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de preentrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized

No se han encontrado paper, blog ni demostración adicionales en la información proporcionada.
