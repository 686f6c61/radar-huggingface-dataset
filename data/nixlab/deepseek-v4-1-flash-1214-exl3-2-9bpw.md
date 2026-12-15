# nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen
`nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw` es una cuantización EXL3 de 2,9 bits por peso del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario nixlab. El modelo base es un transformer MoE de DeepSeek con capacidad image-text-to-text (torre de visión nativa) y pesos completos de 105.247.870.674 parámetros según los metadatos del Hub. La cuantización reduce el checkpoint a 210,58 GB (196,1 GiB) repartidos en 43 shards, pensada para ejecutarse en 2× NVIDIA DGX Spark con TensorFold TP2.

El interés de esta ficha radica en que permite desplegar un MoE multimodal de gran tamaño en hardware de consumo profesional (RTX PRO 6000) mediante asignación de bits entera por tensor: 3 bits en la mayoría de expertos enrutados, 2 bits en las capas 18-22, 5 bits en atención/indexer/compresor y torre de visión sin cuantizar en 16 bits. El autor reporta una degradación de perplejidad del +4,03 % frente a los pesos FP8/FP4 originales, con un 92,35 % de acuerdo Top-1.

Es relevante ahora porque demuestra que es viable servir modelos MoE multimodales de ~105B parámetros con cuantización agresiva sub-3 bpw manteniendo fidelidad razonable, siempre que se adjunten las tablas Engram FP8 del repositorio base (no incluidas en este repo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con torre de visión, MTP/DSpark drafter y tablas Engram |
| Parámetros totales | 105.247.870.674 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 (trellis/suh/svh/mul1), bitrate medio 2,90 bpw; expertos enrutados 3 bits (capas 0-17, 23-39) y 2 bits (capas 18-22); atención/indexer/compresor 5 bits; expertos compartidos 4-5 bits; head de salida 6 bits; MTP 4 bits; torre de visión 16 bits sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), librería exllamav3 |

## Arquitectura y entrenamiento
El modelo base `DeepSeek-V4.1-Flash-1214` es un transformer MoE multimodal con torre de visión nativa, cabezas MTP/DSpark (3 módulos `mtp.0-2`) para decodificación especulativa y tablas Engram de n-gramas en FP8 que se cargan por separado. La cuantización EXL3 se generó con `exllamav3 v1.7.4` sobre 40 capas de tronco más 3 MTP, con asignación de bits entera por tensor (sin tensores a media tasa) y codebook `mul1` con `out_scales=always`.

La calibración empleó el corpus por defecto de ExLlamaV3 (250 × 2048 = 512.000 tokens), Hessian compartido desde la capa 3 (`--no-scaled_hessian`), y se ejecutó en 4× NVIDIA RTX PRO 6000. El autor aplicó tres parches al conversor para paridad con TensorFold TP2: habilitar cuantización en `layers.{1,14}.engram.wkv` y `layers.{2,8,14,20}.attn.indexer.wk`, preservar `mtp.*.ffn.gate.bias_vl` (43 vectores F32) y los nombres de claves `markov_head`, y restaurar en F32 exacto los sesgos de router y los pesos `k_weight`/`q_weight` de Engram. Los sesgos de router (`gate.bias`, `gate.bias_vl`) se mantienen bit-exactos en F32 desde el checkpoint base.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes y texto combinados mediante torre de visión nativa sin cuantizar (16 bits).
- Razonamiento y resolución de tareas de agente de código, según los benchmarks del modelo base (Terminal Bench, SWE-sweep, OSWorld).
- Decodificación especulativa mediante cabezas MTP/DSpark (`mtp.0-2`) para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso
- Despliegue de agente de código en local sobre 2× DGX Spark: el modelo base obtiene 61,1 en Terminal Bench 4.1 y 13,1 en SWE-sweep, por lo que puede integrarse en flujos tipo Claude Code con la cuantización EXL3 como alternativa de bajo coste de memoria.
- Automatización de tareas de escritorio (OSWorld V2.1, 83,3 en el base): útil para agentes que interpretan capturas de pantalla y ejecutan acciones sobre interfaces gráficas.
- Asistente multimodal con imágenes: la torre de visión en 16 bits permite analizar documentación técnica, diagramas o capturas sin pérdida adicional por cuantización en esa rama.
- Investigación matemática asistida: el base reporta 65,7 en THU-ResearchMath (conjunto privado), adecuado para prototipado de razonamiento simbólico en entornos con recursos limitados.
- Servicio de chat conversacional con contexto largo: aunque la longitud de contexto no está publicada en esta ficha, el modelo base es de la familia V4.1-Flash, orientada a conversaciones multi-turno.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de fidelidad (perplejidad, KL, acuerdo Top-1) que permiten usar este checkpoint como referencia para estudiar el impacto de EXL3 a 2,9 bpw en modelos MoE multimodales.
- Prototipado en estaciones de trabajo con 4× RTX PRO 6000: el proceso de conversión y calibración está documentado y es reproducible con `exllamav3 v1.7.4`.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al base `1214` FP8/FP4 (65.536 tokens, WikiText-2 test, con tablas Engram originales):

| Métrica | Base FP8/FP4 `1214` | EXL3 2,9 bpw `1214` | Delta |
|---|---:|---:|---:|
| Perplejidad | 2,8393 | 2,9536 | +0,1144 (+4,03 %) |
| Ground-truth en Top-1 | 74,93 % | 74,17 % | -0,76 pp |
| Ground-truth en Top-2 | 84,43 % | 83,75 % | -0,68 pp |
| Ground-truth en Top-5 | 91,51 % | 91,18 % | -0,33 pp |
| Acuerdo Top-1 (EXL3 vs Base) | — | 92,35 % | — |
| KL(EXL3 ‖ Base) media | — | 0,0616 nats | — |
| KL(Base ‖ EXL3) media | — | 0,0655 nats | — |
| KL por token mediana / p90 | — | 0,0101 / 0,1606 nats | — |
| KL en tokens de alta confianza (p ≥ 0,95) | — | 0,0076 media / 0,00043 mediana | — |

Benchmarks del modelo base (no medidos sobre la cuantización):

| Benchmark | Base `1017` | Base `1214` |
|---|---:|---:|
| Terminal Bench 4.1 | 38,9 | 61,1 |
| Terminal Bench Science 0.1 | 11,3 | 46,5 |
| SWE-sweep | 4,9 | 13,1 |
| OSWorld V2.1 | 74,9 | 83,3 |
| THU-ResearchMath (privado) | 42,7 | 65,7 |

## Requisitos de hardware
- Tamaño del checkpoint EXL3: 210,58 GB (196,1 GiB) en 43 shards; requiere además descargar las tablas Engram FP8 del repo base `1214` (~203 GB en `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`).
- Configuración de referencia: 2× NVIDIA DGX Spark con TensorFold TP2 (196 GiB por nodo), según el autor.
- Conversión y calibración realizadas en 4× NVIDIA RTX PRO 6000.
- GPU de consumo: no disponible; el tamaño del checkpoint excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: exllamav3 (librería nativa del checkpoint), TensorFold TP2 con el repo `MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks`; vLLM, llama.cpp, Ollama o TGI no están documentados para este formato EXL3.
- Latencia y throughput: no disponibles; el autor indica que se añadirán tras finalizar las pruebas en 2× DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw` | 105,25 B | no disponible | EXL3 2,90 bpw | MIT | Hugging Face |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | 105,25 B | no disponible | FP8/FP4 original | MIT (según este repo) | Hugging Face |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` | no disponible | no disponible | FP8/FP4 | no disponible | Hugging Face |

El modelo base `1214` y la versión previa `1017` son las alternativas naturales; el resto de modelos comparables de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Las tablas Engram FP8 (~203 GB) no están incluidas en este repositorio y deben descargarse del repo base `1214` en la revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`; reutilizar las de `1017` o de la release original de V4.1-Flash provoca resultados incorrectos.
- La cuantización introduce una degradación medible: +4,03 % de perplejidad, -0,76 pp en Top-1 y KL medio de ~0,06 nats; en tareas sensibles a precisión (matemáticas, agentes de código) el impacto real no está medido.
- Los benchmarks de Terminal Bench, OSWorld o SWE-sweep corresponden al modelo base sin cuantizar, no a este checkpoint EXL3.
- El formato EXL3 solo es compatible con exllamav3; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- La longitud de contexto, los idiomas soportados y los parámetros activos no están publicados en esta ficha.
- Licencia MIT declarada por el autor de la cuantización; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de las métricas reportadas.
- El autor advierte de un bug de `--include` repetido en `prepare.sh` al pre-descargar los shards Engram; hay que descargarlos manualmente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repo de despliegue en 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks
- Conversor exllamav3: https://github.com/turboderp-org/exllamav3
