# thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-EXL3 es una cuantización EXL3 publicada por el usuario thundron sobre el modelo upstream DeepSeek-V4.1-Flash-1214 (MIT) de DeepSeek, que a su vez parte de una versión cuantizada intermedia: DeepSeek-V4.1-Flash-1214-MixedBit-EXL3. Se trata de una variante "Megazord" que incorpora un merge estático de 210 proyecciones LoRA (atención densa y shared-expert) en las capas L24–L37, mientras que las capas L38–L39 y los 40 shards de expertos enrutados permanecen idénticos byte a byte a la versión MixedBit-EXL3.

El modelo es relevante porque reduce el footprint del checkpoint nativo FP8/MXFP4 (~245 GB + 203 GB de Engram) a unos 94,2 GB de pesos EXL3 más 72 GB de sidecars `.hple` de Engram, permitiendo ejecutarlo en hardware de gama alta con memoria unificada (por ejemplo, un Apple M4 Max de 128 GB) o GPUs con suficiente VRAM. La arquitectura subyacente es un transformer MoE con atención densa, memoria condicional vía lookup escalable (Engram), decodificación especulativa multi-token (DSpark) y un mecanismo de ejecución con profundidad adaptativa que no se pliega en estas matrices estáticas.

La versión publicada el 20 de diciembre de 2026 acumula 114 descargas y 0 likes, y está destinada a text-generation conversacional. Su licencia MIT y su compatibilidad con zord-engine (Metal/Vulkan) y ExLlamaV3 la hacen adecuada para experimentación local con modelos MoE de gran tamaño cuantizados agresivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención densa (DeepSeek-V4.1), memoria condicional Engram y decodificación especulativa DSpark |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; el repo ocupa 373,9 GB) |
| Parametros activos | no disponible (MoE con 384 expertos enrutados por capa según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1` a 5,0 bpw en 40 shards densos; 1,0 / 1,5 / 2,0 bpw en 40 shards enrutados (media 1,22 bpw); sidecars Engram a 3,0 bpw en formato `.hple` |
| Idiomas soportados | no disponible (la model card reporta 4/4 en suite multilingüe, sin especificar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) + `.hple` para Engram + `engram-token-map.u32` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeepSeek-V4.1-Flash-1214: un transformer MoE con 40 shards densos y 40 shards de expertos enrutados (384 expertos por capa en el reparto mixto). Sobre esa base, esta variante aplica un merge estático de 210 proyecciones LoRA correspondientes a atención densa y shared-expert en las capas L24–L37, derivado del adaptador Looped-Swift publicado por el autor. El entrenamiento del adaptador se realizó con Looped-Swift y destilación offline de trazas concisas, según la model card.

El objetivo del merge es mejorar la fidelidad respecto a la línea base cuantizada sin reentrenar los shards enrutados. Los pesos de la cabeza de vocabulario (`dense-40.safetensors`) y de DSpark se distribuyen por separado. Las referencias de entrenamiento citadas incluyen LoopCD (arXiv:2610.02185), Contextual On-Policy Distillation (arXiv:2608.07935), Adaptive Entropy-Sparing (arXiv:2611.11901) y Swift de ukisai. Características de runtime como la entrada de workspace aprendida, las pasadas recurrentes, Adaptive Harmonic Depth `phase_latch` y LoopCD no se pliegan en estas matrices estáticas; en EXL3 estándar la inferencia se ejecuta en profundidad de una pasada. La memoria Engram sigue el diseño Conditional Memory via Scalable Lookup (arXiv:2601.07372) con tokenizer y layout de n-gramas de Flash-1214.

## Capacidades

- Generación de texto y razonamiento conversacional.
- Capacidades matemáticas y de código evaluadas por el autor: 10/10 (100%) en suite held-out de Math/Code/Factual.
- Capacidades multilingües: 4/4 (100%) en la suite multilingüe del autor, sin detalle de idiomas.
- Decodificación especulativa multi-token mediante pesos DSpark separados.
- Compatibilidad con servidor compatible con OpenAI mediante `zord-engine serve`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: memoria condicional Engram mediante lookup escalable, con sidecars `.hple` transmitidos desde disco (72 GB) y mapas de tokens `engram-token-map.u32`. Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: ejecutar el modelo en un M4 Max de 128 GB con `zord-engine --backend metal`, donde se midió 3,13 tok/s de media (3,40 tok/s pico) con 11,7 GB de RSS activo y sin swap, gracias al dispatch zero-copy de expertos activos.
- Despliegue en GPUs Vulkan: usar `zord-engine --backend vulkan` para servir el modelo con `zord-engine serve` en GPUs compatibles que soporten suficiente VRAM para los 94,2 GB de pesos más el Engram transmitido.
- Servicio con API compatible OpenAI: levantar `zord-engine serve --port 8000` para integrar el checkpoint en aplicaciones que esperan el formato de API de OpenAI.
- Evaluación introspectiva de atención: la atención densa cuantizada en L24–L37 tras el merge estático es analizable comparando resultados frente a MixedBit-EXL3 y Megazord-Abliterated-EXL3, con métricas de PPL y KLD sobre WikiText-2.
- Investigación de memoria condicional: usar los sidecars Engram y el mapa de tokens para estudiar el comportamiento de la memoria condicional basada en lookup en tareas factuales (100% en la suite del autor).
- Reproducibilidad y verificación de integridad: validar los shards con `SHA256SUMS` antes de servir, excluyendo `engram-upstream-*.safetensors` o los ficheros `.hple` según el motor elegido, para pipelines que exigen trazabilidad.

## Benchmarks y rendimiento

Evaluación del autor en Apple M4 Max (128 GB), zord-engine v1.27.2 (backend Metal, 11,7 GB de RSS activo en Metal), sobre WikiText-2-raw-v1 test (4×512 = 2.044 posiciones) frente al checkpoint nativo FP8/MXFP4:

| Variante | Huella (pesos + Engram) | Metal (media / pico) | PPL WikiText-2 | ΔPPL | KLD media (nats) | Top-1 / Top-5 vs nativo | Math·Code / Multilingual |
|---|---|---|---|---|---|---|---|
| Native FP8/MXFP4 (referencia) | ~245 GB + 203 GB Engram | — | 3,2385 | — | 0,0000 | 100% / 100% | — |
| MixedBit-EXL3 | 94,2 GB + 72 GB `.hple` | 3,30 / 3,42 tok/s | 6,9809 | +115,56% | 0,9116 ± 0,0299 | 68,4% / 91,4% | 100% / 100% |
| Megazord-EXL3 | 94,2 GB + 72 GB `.hple` | 3,13 / 3,40 tok/s | 6,9612 | +114,95% | 0,9090 ± 0,0301 | 68,9% / 91,3% | 100% / 100% |
| Megazord-Abliterated-EXL3 | 94,2 GB + 72 GB `.hple` | 3,13 / 3,42 tok/s | 7,0597 | +117,99% | 0,9216 ± 0,0305 | 68,1% / 90,9% | 100% / 100% |

Además, los tres checkpoints EXL3 obtuvieron 10/10 (100%) en la suite Math/Code/Factual y 4/4 (100%) en multilingüe, con 0% de falsos rechazos en sondas benignas de seguridad y creatividad en decodificación greedy. La ganancia de Megazord frente a MixedBit-EXL3 es marginal: −0,0197 de PPL y −0,0026 nats de KLD, con una pérdida ligera de throughput (3,13 frente a 3,30 tok/s de media). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia: huella EXL3 de 94,2 GB de pesos más 72 GB de Engram `.hple` transmitidos desde disco; se requiere un sistema con memoria unificada o VRAM suficiente para sostener los 94,2 GB de pesos más los sidecars en disco.
- GPUs recomendadas: no disponibles en la información proporcionada; el autor valida Apple M4 Max de 128 GB y GPUs compatibles con Vulkan mediante zord-engine.
- Cabe en GPU de consumo: no disponible (el peso de 94,2 GB excede el estándar de GPU de consumo actuales sin streaming o descarga de expertos).
- Opciones de despliegue: zord-engine v1.27.1+ (`--backend metal` o `--backend vulkan`); ExLlamaV3 (`DeepseekV41ForCausalLM`) para EXL3 estándar.
- Latencia y throughput: 3,13 tok/s medios y 3,40 tok/s pico en M4 Max Metal con zord-engine v1.27.2 (según el autor).
- Nota de implementación: zord-engine requiere los dos ficheros `.hple` (`engram_L01_3.0bpw.hple` y `engram_L14_3.0bpw.hple`) y `engram-token-map.u32` en la raíz del checkpoint. ExLlamaV3 no lee `HPLE0001` y consume los `engram-upstream-L01-*.safetensors` y `engram-upstream-L14-*.safetensors` FP8 (~203 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento WikiText-2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Megazord-EXL3 | no disponible | no disponible | 6,9612 | MIT | HF (114 descargas) |
| DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 | no disponible | no disponible | 6,9809 | MIT | HF |
| DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3 | no disponible | no disponible | 7,0597 | MIT | HF |
| DeepSeek-V4.1-Flash-1214 nativo FP8/MXFP4 | no disponible | no disponible | 3,2385 | MIT | HF (deepseek-ai) |

El nativo FP8/MXFP4 conserva la fidelidad de referencia con un footprint ~245 GB + 203 GB de Engram, muy superior al EXL3. Las tres variantes EXL3 comparten layout y licencia; Megazord-EXL3 presenta la mejor PPL de las tres y un KLD ligeramente menor, mientras que MixedBit-EXL3 ofrece un throughput algo mayor en M4 Max.

## Limitaciones y advertencias

- La cuantización EXL3 introduce una degradación sustancial frente al nativo: ΔPPL +114,95% y KLD media 0,9090 nats; solo el 68,9% de coincidencia Top-1 y 91,3% Top-5 con la referencia.
- El merge estático de LoRA solo afecta a L24–L37; capacidades de runtime (workspace, pasadas recurrentes, `phase_latch`, LoopCD) no están disponibles en EXL3 estándar, que se ejecuta a profundidad de una pasada.
- Las métricas de la model card provienen de una evaluación propia del autor (zord-engine, M4 Max, suite reducida de 2.044 posiciones); no sustituyen benchmarks de referencia (MMLU, HumanEval, GSM8K).
- La model card no documenta idiomas soportados, longitud de contexto, sesgos ni riesgo de alucinación más allá de las métricas KLD.
- ExLlamaV3 necesita ~203 GB adicionales de pesos Engram FP8 en disco si no se usa zord-engine; el despliegue con zord-engine requiere 72 GB de `.hple` accesibles en disco.
- Verificar `SHA256SUMS` después de la descarga y excluir los ficheros no usados según el motor elegido; el repo ocupa 373,9 GB.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- Licencia MIT: permite uso comercial sin restricciones más allá de mantener el aviso de copyright; no se documentan restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante MixedBit-EXL3: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3
- Variante Megazord-Abliterated-EXL3: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3
- Adaptador Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- zord-engine: https://github.com/thundron/zord-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- LoopCD: https://arxiv.org/abs/2610.02185
- Contextual On-Policy Distillation: https://arxiv.org/abs/2608.07935
- Adaptive Entropy-Sparing: https://arxiv.org/abs/2611.11901
- Swift (ukisai/Swift-Qwen4-35B-A3B): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Conditional Memory via Scalable Lookup (Engram): https://arxiv.org/abs/2601.07372
