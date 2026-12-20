# Ryma/Muse-Glimmer-1.5-30B-p100-ternary-GGUF

## Resumen

Muse-Glimmer-1.5-30B-p100-ternary-GGUF es una cuantización ternaria (1,58 bits) de los modelos base de Meta `meta-models/Muse-Glimmer-1.5-30B` y su modelo borrador `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2), publicada por el usuario Ryma. El paquete combina pesos GGUF con cuantización ternaria FWHT-512 (`PQ2_0`), protección híbrida de 22 capas MLP en `Q4_0` y recuperación secuencial STE-QAT, y está diseñado específicamente para inferencia sin offload a RAM (100 % residente en VRAM) en una única NVIDIA Tesla P100 de 16 GB HBM2 (`sm_60`) mediante el motor `p100-ternary-swar`.

El modelo base tiene 30 000 millones de parámetros según su identificador, y el repositorio incluye también un modelo borrador de 5 capas para decodificación especulativa DFlash-2. La cuantización reduce el peso en VRAM a unos 13,6 GiB para el modelo objetivo y ~1,0 GiB para el borrador, permitiendo decodificación especulativa con aceleraciones medidas de hasta 1,87× en código Python y 9,15× en prefill por bloques. Es relevante porque demuestra una vía para ejecutar modelos de 30B en hardware antiguo sin soporte de tensor cores modernos, aunque con compatibilidad restringida a un motor propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas MLP ternarias y atención densa; cuantización híbrida FWHT-512 `PQ2_0` + 22 capas MLP protegidas en `Q4_0` + proyecciones densas en F16 en disco |
| Parámetros totales | 30B (según identificador del modelo base; el recuento no está verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32 768 tokens (`--max-ctx 32768`); validado con NIAH a 2,4K, 4,4K y 6,7K |
| Tipos de cuantización | Ternaria 1,58-bit (`PQ2_0`, 1,75 bpw en MLP), `Q4_0` (MLP protegidas, KV cache), `Q8_0` (atención con `--attn-q8`), F16 en disco |
| Idiomas soportados | Inglés, japonés, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cuantización ternaria propietaria FWHT-512, no compatible con `llama.cpp` estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B parámetros con 52 proyecciones de atención y 52 capas MLP (30 ternarias + 22 protegidas), más `embed_tokens` y `lm_head`. La cuantización aplica una transformada rápida de Walsh-Hadamard de 512 puntos (`FWHT-512`) con cuantización ternaria alternante por grupos de 128 (`{-1, 0, +1}`), denominada `PQ2_0`. Las 22 capas MLP más sensibles se preservan en `Q4_0` en tiempo de ejecución, mientras que las 30 restantes se ejecutan como ternarias a 1,75 bpw mediante tablas T-MAC de 5 trits. Las proyecciones de atención, `embed_tokens` y `lm_head` se almacenan en F16 en disco y se empaquetan al arranque en VRAM como `Q8_0` o `Q4_0`.

La recuperación se realizó con STE-QAT secuencial con compensación de error, capa por capa, con validación estricta sobre documentos no vistos y sin sobrecoste de inferencia ni VRAM adicional. El modelo borrador DFlash-2 de 5 capas se cuantizó íntegramente con FWHT-512 `PQ2_0` (SQNR medio de MLP de 7,28 dB) y se verificó bit-exacto al 100 % frente a la decodificación de un solo token del modelo objetivo. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, japonés y multilingüe.
- Generación de código en Python y Rust (verificado con salida compilable en Rust).
- Razonamiento lógico en inglés y aritmética paso a paso en japonés.
- Modo de razonamiento extendido (`enable_thinking: true`) con etiquetas think y modos `split`/`strip`.
- Tool calling con salida JSON estricta en una sola línea y parada inmediata.
- Decodificación especulativa mediante el modelo borrador DFlash-2 de 5 capas (bloque de 4, verificación de 3).
- Soporte de API compatible con OpenAI (`/v1/chat/completions` con streaming SSE).
- Capacidad de ventana larga validada con prueba NIAH hasta 6,7K tokens (contexto configurable hasta 32K).
- No incluye capacidades de visión: el codificador ViT-G/14 se omitió deliberadamente para inferencia solo de texto.

## Casos de uso

- Generación de código Python en producción: el modelo produce funciones como `is_prime` y utilidades CLI con 53,06 tok/s mediante decodificación especulativa, con salida bit-exacta al 100 % frente a decodificación greedy, adecuado para pipelines de CI/CD en entornos con GPU P100.
- Servicio de chat con API OpenAI: expone `/v1/chat/completions` con streaming SSE a 56,84 tok/s, permitiendo integrarlo como backend compatible con clientes existentes de OpenAI.
- Tool calling y agentes: la salida JSON estricta en una línea a 43,93 tok/s con parada inmediata lo hace apto para orquestación de herramientas y flujos multi-paso con latencia controlada.
- Razonamiento con cadena de pensamiento: el modo `enable_thinking` a 42,70 tok/s con etiquetas think permite tareas de razonamiento lógico y matemáticas con separación de la traza de pensamiento.
- Atención al cliente multilingüe: soporte de inglés, japonés y multilingüe con ventana de 6,8K tokens en conversaciones multi-turno (33,04 tok/s en frío, 23,19 tok/s sostenido) y 100 % de acierto en NIAH.
- Procesamiento de documentos largos con prefill por bloques: el prefill por bloques de 4K–6,7K alcanza 149,1 tok/s (9,15× frente a prefill secuencial), adecuado para resúmenes y extracción sobre documentos extensos.
- Inferencia en hardware legacy: despliegue en una única Tesla P100 de 16 GB sin offload a RAM ni swap, útil en entornos con GPUs antiguas sin tensor cores modernos.

## Benchmarks y rendimiento

Rendimiento medido en una única Tesla P100-SXM2-16GB con `p100-ternary-swar` (`--attn-q8 --max-ctx 32768 --dflash-block 4 --dflash-verify 3`, CUDA Graphs, sin offload a RAM):

| Carga de trabajo | Baseline (Batch=1) | + DFlash-2 ternario | Notas |
|---|---:|---:|---|
| Código Python (`is_prime`, CLI) | 28,31 tok/s | 53,06 tok/s | 1,87×, 82,4 % de aceptación (3,47 tok/step), 100 % bit-exacto |
| Código Python (API SSE OpenAI) | — | 56,84 tok/s | Streaming en vivo `/v1/chat/completions` |
| Tool calling JSON estricto | — | 43,93 tok/s | JSON estricto en una línea con parada inmediata |
| Cadena de pensamiento (`enable_thinking: true`) | — | 42,70 tok/s | Razonamiento con etiquetas think |
| Razonamiento lógico en inglés | 28,81 tok/s | 40,76 tok/s | Coincidencia exacta greedy |
| Generación de código Rust | 28,31 tok/s | 36,66 tok/s | Salida compilable |
| QA aritmética en japonés | — | 34,99 tok/s | Salida japonesa paso a paso |
| Prefill por bloques (4K–6,7K) | ~16,3 tok/s (secuencial) | 149,1 tok/s | 9,15× frente a secuencial |
| Multi-turno 6,8K (`cache_hit=6 734`) | — | 33,04 tok/s (frío) / 23,19 tok/s (sostenido) | 100 % NIAH (2,4K / 4,4K / 6,7K) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,6 GiB para el modelo objetivo con `--attn-q8` y ~1,0 GiB para el borrador DFlash-2; total medido de 15 853–15 859 MiB sobre 16 384 MiB con KV cache `Q4_0` de 32K.
- RAM host: ~323–330 MiB, con 0 Swap (sin offload a RAM).
- GPU recomendada: NVIDIA Tesla P100-SXM2-16GB (`sm_60`). No se indica compatibilidad con otras GPUs.
- Cabe en GPU consumer: no disponible (el motor está orientado específicamente a P100).
- Opciones de despliegue: únicamente `p100-ternary-swar` (compilado en Rust con `cargo build --release`); no es compatible con `llama.cpp` estándar, vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (28–57 tok/s en decodificación, 149,1 tok/s en prefill por bloques).
- Almacenamiento en disco: 32,58 GiB para el modelo objetivo (F16 en disco) y 1,94 GiB para el borrador; el empaquetado se realiza al arranque, con caché opcional vía `MG_PACK_CACHE`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-p100-ternary-GGUF (este) | 30B | Hasta 32K | 28–57 tok/s en P100 con DFlash-2 | Apache 2.0 | GGUF, solo motor `p100-ternary-swar` |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | No disponible | No disponible en esta ficha | No disponible | Pesos del modelo base referenciados |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` (borrador) | 5 capas | No disponible | No disponible | No disponible | Pesos del modelo borrador referenciados |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los GGUF usan cuantización ternaria FWHT-512 `PQ2_0` propietaria y no funcionan con `llama.cpp` estándar; solo son utilizables con `p100-ternary-swar`.
- Hardware específico: diseñado para una única Tesla P100 de 16 GB (`sm_60`); no se documenta compatibilidad con otras GPUs.
- Sin visión: el codificador ViT-G/14 se omitió, por lo que no hay capacidades multimodales de imagen.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación; como modelo generativo de texto, el riesgo existe y no está cuantificado.
- Sesgos conocidos: no disponible.
- Idiomas: el soporte documentado se limita a inglés, japonés y multilingüe; no hay evaluación por idioma más allá de las pruebas citadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta y del motor `p100-ternary-swar`.
- Recuento de parámetros sin verificar: el tamaño de 30B proviene del identificador y el propio repositorio advierte que no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte de la comunidad no verificables.
- La cuantización ternaria introduce pérdida de precisión (SQNR medio de MLP de 7,28 dB en el borrador); el impacto en tareas sensibles no está evaluado más allá de las pruebas citadas.

## Enlaces

- Hugging Face: https://huggingface.co/Ryma/Muse-Glimmer-1.5-30B-p100-ternary-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia: https://github.com/RYMATKR/p100-ternary-swar
- Resultados de búsqueda web: sin enlaces relevantes al modelo (los resultados corresponden a entidades no relacionadas denominadas RYMA).
