# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700 es una cuantización del modelo Qwen4-35B-A3B en su variante "Uncensored Heretic-v2", publicada por el usuario NeuralNotwerk. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, derivado de la familia Qwen4 y con la censura de alineamiento reducida mediante el proceso "Heretic". Sobre ese checkpoint se aplica una receta de cuantización IQ4R-V4 (4 bits en expertos, int8 en K/V/output/shared expert/lm_head) calibrada con GPTQ sobre las activaciones del propio checkpoint, y se le añade el drafter de difusión por bloques DFlash2 de RadixArk para decodificación especulativa.

El paquete está construido específicamente para el motor de inferencia Radiance 2.5.0+ (repositorio `stilldeadcode/radiance`) sobre GPU AMD Radeon AI PRO R9700 (gfx1201, arquitectura RDNA4), en configuraciones de una o dos tarjetas. La particularidad técnica más destacable es que la tabla n-gram (engram) se mantiene en BF16 y reside en RAM del host fijada (pinned), no en VRAM, lo que reduce la huella en tarjeta a costa de unos 38 GiB de memoria del sistema. El contexto declarado alcanza 524.288 tokens.

Su relevancia es acotada pero concreta: es una de las pocas builds públicas optimizadas para ROCm/RDNA4 con cuantización de precisión mixta, decodificación especulativa integrada y datos de calidad medidos frente a BF16 (KL media de 0,0262 y acuerdo top-1 del 92,5 %). No obstante, el repo tiene 0 descargas y 2 likes en el momento de la consulta, y no dispone de model card completa ni de resultados de benchmarks extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas DeltaNet (SSM) y atención, más drafter DFlash2 de difusión por bloques |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 524.288 tokens (declarado con `--max-ctx 524288 --max-tok 4096`) |
| Tipos de cuantizacion | IQ4R-V4: expertos a 4 bits, K/V/output/shared expert/lm_head a int8; atención q/gate y proyección de entrada DeltaNet a 5 bits (trellis GPTQ) o int8 (variantes `attn8`); tabla n-gram en BF16 o E4M3 |
| Idiomas soportados | no disponible (la evaluación de calidad incluye inglés, chino, alemán, código, SQL, matemáticas y JSON) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos. La arquitectura combina capas de atención con capas DeltaNet (state-space model lineal), lo que explica la presencia de una proyección de entrada específica (`ssm_inz`) mencionada en la receta de cuantización. La variante "Heretic-v2" del checkpoint base ha sido modificada para reducir el comportamiento de rechazo (uncensoring), aunque no se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO.

Sobre el checkpoint base se aplica una receta de cuantización IQ4R-V4 calibrada con GPTQ usando las activaciones del propio checkpoint Heretic-v2 (no las del modelo stock). El drafter DFlash2 de RadixArk se incluye empaquetado para decodificación especulativa con ventana adaptativa (`draft-window: adaptive`). La tabla n-gram (engram) se mantiene en BF16 y se ubica en RAM del host fijada, no en VRAM; las variantes `attn8` elevan a int8 dos proyecciones que en la receta upstream están a 5 bits (`attn_qg` y `ssm_inz`), lo que según las mediciones del autor reduce la KL media un 2,4 % a costa de un 3-6 % de velocidad de decodificación.

## Capacidades

- Generación de texto en modo chat con razonamiento activable o desactivable (thinking on/off).
- Razonamiento matemático: en GSM8K (5-shot, primeros 250 problemas) obtiene 85,6 % ± 2,2 en flexible-extract y 87,6 % ± 2,1 en strict-match.
- Generación de código, SQL y JSON; la evaluación de calidad incluye prompts de código, SQL y JSON.
- Salida estructurada: el motor Radiance impone restricciones en el sampler (puerto GBNF del código de gramáticas de llama.cpp) y soporta `response_format: {"type": "json_schema", ...}` en `/v1/chat/completions`, con thinking activado o desactivado; se verificaron 28 de 28 esquemas.
- Capacidad de visión: verificación puntual correcta (describió un cuadrado rojo y un círculo azul).
- Decodificación especulativa integrada mediante el drafter DFlash2 con ventana adaptativa.
- Multilingüe: la evaluación incluye inglés, chino y alemán, aunque no hay lista oficial de idiomas soportados.
- No se menciona soporte de tool calling, function calling ni de uso como agente multi-paso en la información disponible.

## Casos de uso

- Servicio de chat de baja latencia en hardware AMD RDNA4: con una R9700 se obtienen 198 tok/s con thinking activado y 234 tok/s con thinking desactivado en flujo único; con dos R9700 en TP2 se alcanzan 285 y 329 tok/s respectivamente, lo que permite servir conversaciones interactivas en GPUs de consumo profesional AMD.
- Generación de código y consultas SQL en pipelines internos: el modelo se ha evaluado con prompts de código y SQL, y el motor impone gramáticas GBNF, por lo que puede forzar salidas JSON válidas en integraciones con herramientas internas.
- Salidas estructuradas para APIs: el soporte verificado de `response_format` con `json_schema` en `/v1/chat/completions` permite integrar el modelo como backend compatible con la API de OpenAI para extracción de datos y formularios.
- Razonamiento matemático en entornos educativos o de análisis: con un 85,6-87,6 % en GSM8K (5-shot) es adecuado para resolución de problemas aritméticos de nivel escolar en lotes moderados.
- Despliegue en clústeres pequeños con concurrencia alta: en TP2 con concurrencia 16 el rendimiento agregado alcanza 1519-1527 tok/s, útil para servir múltiples usuarios simultáneos con un presupuesto de dos tarjetas.
- Experimentación con decodificación especulativa y cuantización de precisión mixta: el repo incluye recetas, configuraciones y reportes de KL (`eval/kld-*.json`), lo que lo convierte en una referencia reproducible para investigar el compromiso precisión/velocidad en ROCm.
- Evaluación de modelos sin censura en investigación de alineamiento: la variante Heretic-v2 permite estudiar el efecto de la reducción de rechazos manteniendo la arquitectura y el resto de capacidades del modelo base.

## Benchmarks y rendimiento

Calidad frente al contenedor BF16 del propio checkpoint (modo `kld-record`/`kld-ref` de Radiance, 4.933 posiciones puntuadas sobre 44 documentos):

| Metrica | Valor |
|---|---|
| KL media | 0,0262 |
| KL mediana | 0,0115 |
| KL p99 | 0,241 |
| Acuerdo top-1 con BF16 | 92,5 % |
| Perplejidad vs BF16 | 8,103 vs 8,086 (×1,002) |

GSM8K (lm-eval 0.4.11, `local-completions`, 5-shot, primeros 250 problemas), comparado con el mismo checkpoint Heretic-v2 en block-FP8 bajo vLLM:

| Modelo | flexible-extract | strict-match |
|---|---:|---:|
| Esta build (Radiance, TP2) | 85,6 % ± 2,2 | 87,6 % ± 2,1 |
| Heretic-v2 block-FP8 (vLLM, TP2) | 86,4 % ± 2,2 | 87,2 % ± 2,1 |

Comparativa de las tres variantes publicadas (KL media frente a BF16 sobre un corpus de 138.688 posiciones y 470 documentos):

| Variante | Atención q/gate + DeltaNet | Tabla n-gram | Tamano | RAM host | KL media | tok/s chat TP2 |
|---|---|---|---:|---:|---:|---:|
| `attn8-bf16ngram` | 8 bits | BF16 | 59,3 GiB | ~38 GiB | 0,0318 | ~309 |
| `bf16ngram` (5 bits) | 5 bits GPTQ trellis | BF16 | 58,9 GiB | ~38 GiB | 0,0326 | ~329-344 |
| `attn8-e4m3ngram` (baja memoria) | 8 bits | E4M3 | 40,2 GiB | ~19 GiB | 0,0325 | similar a attn8 |

Velocidad de decodificación agregada con completions de 200 tokens (tok/s):

| Concurrencia | TP1 | TP2 |
|---:|---:|---:|
| 1 | 205-211 | 491-500 |
| 2 | 369-371 | 397-510 |
| 4 | 520-528 | 714-732 |
| 8 | 543-559 | 1137-1175 |
| 16 | no disponible (4 seqs) | 1519-1527 |

## Requisitos de hardware

- VRAM: el tamaño de los ficheros es de 59,3 GiB (variante `attn8-bf16ngram`), 58,9 GiB (variante de 5 bits) y 40,2 GiB (variante de baja memoria con tabla E4M3). El repo completo ocupa 170 GB en disco.
- RAM del host: aproximadamente 38 GiB para las variantes con tabla n-gram en BF16 y unos 19 GiB para la variante E4M3, ya que la tabla reside en RAM fijada y no en VRAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4), en configuración de una o dos tarjetas. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) como soportadas en la información disponible.
- Cabe en GPU de consumo: sí, en una R9700 para las variantes de 40,2 GiB; las de ~59 GiB requieren dos tarjetas o una tarjeta con más de 60 GiB de VRAM.
- Opciones de despliegue: exclusivamente el motor Radiance 2.5.0+ (`stilldeadcode/radiance`) con formato `.rad`. No se distribuyen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: arranque de 20-40 s con caché de páginas caliente; 198-234 tok/s en TP1 y 285-329 tok/s en TP2 en chat de flujo único; hasta 1519-1527 tok/s agregados en TP2 con concurrencia 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Esta build (IQ4R-V4, Radiance) | 35B totales / 3B activos | 524.288 | GSM8K 85,6-87,6 %; KL 0,0262 vs BF16 | apache-2.0 | Solo formato `.rad` para Radiance |
| Heretic-v2 block-FP8 (vLLM) | 35B totales / 3B activos | no disponible | GSM8K 86,4 % flexible-extract / 87,2 % strict-match | apache-2.0 (modelo base) | Pesos FP8 para vLLM |
| Qwen4-35B-A3B stock | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante "Uncensored Heretic-v2" reduce deliberadamente los mecanismos de rechazo del modelo base; puede producir contenido que el modelo original bloquearía, lo que exige controles adicionales en producción.
- La cuantización IQ4R-V4 introduce una pérdida medible de precisión: KL media de 0,0262 frente a BF16, perplejidad ×1,002 y un 7,5 % de desacuerdo top-1. La variante de baja memoria (tabla E4M3) eleva la KL media un 2,1 % adicional.
- La tabla n-gram en BF16 consume unos 38 GiB de RAM del host por instancia; con varias instancias en el mismo servidor el coste de memoria del sistema se multiplica.
- El formato `.rad` es propietario del motor Radiance y no es portable a vLLM, llama.cpp, Ollama ni TGI; el modelo queda atado a esa herramienta y a su versión 2.5.0+.
- El soporte de hardware se limita a AMD RDNA4 (R9700) en ROCm; no hay evidencia de funcionamiento en GPUs NVIDIA.
- No se dispone de lista oficial de idiomas soportados ni de benchmarks más allá de GSM8K y las métricas de KL internas.
- No se menciona soporte de tool calling, function calling ni de agentes multi-paso, por lo que no debe asumirse en integraciones que lo requieran.
- El repositorio tiene 0 descargas y 2 likes, sin pipeline declarado ni model card completa, lo que indica un nivel de madurez bajo y ausencia de validación comunitaria.
- La evaluación de visión es una comprobación puntual (un cuadrado rojo y un círculo azul), no un benchmark sistemático.
- La licencia apache-2.0 del repo no necesariamente cubre los términos del modelo base Qwen4, que no se detallan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-Radiance-IQ4R-V4-BF16ngram-DFlash2-R9700
- Modelo base (Heretic-v2): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
