# SEBK4C/Bonsai-2-27B-DFlash2-Drafter

## Resumen

Bonsai-2-27B-DFlash2-Drafter es un conjunto de pesos drafter para decodificación especulativa, entrenados por SEBK4C sobre la arquitectura DFlash2 original de z-lab. No es un modelo de lenguaje autónomo, sino un componente auxiliar que acelera la inferencia del modelo Ternary Bonsai 2 27B de PrismML, una cuantización ternaria de 1,7 bits (formato PQ2_0) de Qwen3.8-27B. El drafter propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación secuencial.

El problema que resuelve es concreto: los drafters DFlash2 originales, entrenados contra Qwen3.8-27B en BF16, sufren una deriva de distribución cuando se emparejan con los pesos ternarios de Bonsai 2, porque las representaciones internas del modelo cuantizado difieren de las del original. El autor recoge estados ocultos directamente del modelo ternario y reentrena el drafter sobre ellos, mejorando la tasa de aceptación y, en consecuencia, el throughput servido.

La relevancia es práctica: sobre una RTX 4090 con llama-server, el drafter r1-full eleva el rendimiento de 90,6 tok/s sin decodificación especulativa a 173,2 tok/s, un incremento del 91,2 %, y supera en un 13,6 % al drafter DFlash2 estándar. El paquete incluye pesos en GGUF Q8_0 listos para servir, checkpoints completos en safetensors y el código de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificación especulativa, transformer auxiliar) |
| Parametros totales | 1.924.404.480 (1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF incluido); checkpoint completo en safetensors; modelo objetivo en PQ2_0 ternario 1,7 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-gguf; z-lab/Qwen3.8-27B-DFlash2 |
| Tamano del repo | 11,8 GB |
| Variantes incluidas | r1-full (fine-tuning completo) y r1-lora (LoRA, r=64, alpha=128, 37,9M parametros entrenables) |

## Arquitectura y entrenamiento

El drafter es una inicialización del DFlash2 de z-lab (1,92B parametros) reentrenada para alinearse con las representaciones internas del modelo ternario Bonsai 2 27B. El entrenamiento se realiza sobre estados ocultos precalculados: 4.162 secuencias de entrenamiento y 120 de validación, 4,84M tokens en total, recolectados del modelo objetivo a 920 tok/s agregados con dos servidores y 48 slots sobre 2× RTX 4090 con KV en q8_0. Se generan dos variantes: r1-full con learning rate 1e-5, 2 épocas, paso 8324 y 17,8 GB de VRAM pico; y r1-lora con learning rate 1e-4, rango 64, 37,9M parametros entrenables, paso 5600 y 11,5 GB pico.

La innovación clave es el ajuste del drafter a la distribución del modelo cuantizado en lugar de al BF16 original, lo que eleva la longitud aceptada en validación greedy offline de 4,473 (stock) a 4,836 en r1-full (+8,1 %) y 4,829 en r1-lora (+7,9 %), con pérdidas de validación de 2,087 y 2,099 frente a 2,476 del baseline. El paquete incluye un parche obligatorio para SpecForge (`specforge-noncausal-mask.patch`) que corrige la máscara de atención de bloque no causal necesaria para entrenar DFlash2.

## Capacidades

- Decodificación especulativa: propone tokens candidatos verificados por el modelo objetivo Bonsai 2 27B.
- Aceleración de inferencia single-stream en llama.cpp mediante `--spec-type draft-dflash`.
- Dos perfiles de rendimiento: r1-full maximiza throughput; r1-lora ofrece aceptación ligeramente superior en n_max=7 (50,9 % frente a 50,6 %).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No genera texto de forma autónoma: requiere el modelo objetivo para producir la salida final.
- Soporte de tool calling, agentes o visión: no disponible (no aplica al drafter; depende del modelo objetivo).

## Casos de uso

- Servicio de chat de baja latencia: desplegar Bonsai 2 27B con el drafter r1-full en llama-server para reducir el tiempo hasta el primer token efectivo en conversaciones multi-turno, aprovechando el incremento de 90,6 a 173,2 tok/s en RTX 4090.
- Generación de código interactiva: el benchmark incluye dominios de código; el drafter mantiene tasas de aceptación del 50,6 % en n_max=7, adecuado para autocompletado en IDE donde la latencia percibida es crítica.
- Razonamiento por lotes en una sola GPU consumer: usar r1-full con KV en q8_0 y flash attention para servir cargas de razonamiento en una única RTX 4090 sin degradar el throughput.
- Sustitución de drafter estándar en despliegues existentes: reemplazar el DFlash2 de z-lab por r1-full en un pipeline llama.cpp ya configurado para ganar un 13,6 % de throughput sin cambiar el modelo objetivo.
- Evaluación comparativa de drafters: emplear los artefactos de `eval/` (JSON de A/B servido y `sweep.tsv`) como base reproducible para medir aceptación y tok/s en distintos n_max.
- Investigación sobre cuantización extrema: estudiar cómo la deriva de distribución entre BF16 y ternario afecta a la decodificación especulativa, usando los checkpoints r1-full y r1-lora como referencia.
- Entrenamiento de drafters propios: reutilizar `train_drafter.py`, `collect.cpp` y el parche de SpecForge para alinear drafters a otros modelos cuantizados.

## Benchmarks y rendimiento

Resultados servidos en RTX 4090 con llama-server (`draft-dflash`), 50 prompts held-out × 512 tokens en dominios de chat, código y razonamiento:

| Drafter | n_max=7 tok/s | n_max=7 aceptación | n_max=7 tok/ronda | n_max=3 tok/s | n_max=3 aceptación |
|---|---:|---:|---:|---:|---:|
| Ninguno (Bonsai 2 27B) | 90,6 | — | 1,00 | — | — |
| DFlash2 estándar (z-lab) | 152,5 | 44,7 % | 4,13 | 138,4 | 67,2 % |
| ft5 (fine-tune comunitario) | 157,3 | 46,4 % | 4,25 | 141,0 | 68,8 % |
| r1-lora (Q8_0, r=64) | 169,2 | 50,9 % | 4,56 | 145,8 | — |
| r1-full (Q8_0, FT completo) | 173,2 | 50,6 % | 4,54 | 148,5 | — |

Referencia adicional: MTP single-stream en el mismo equipo alcanzó 111,4 tok/s con n_max=1 y 133,8 tok/s con n_max=2. Validación greedy offline: baseline 4,473 de longitud aceptada (val loss 2,476); r1-full 4,836 (+8,1 %, val loss 2,087); r1-lora 4,829 (+7,9 %, val loss 2,099).

## Requisitos de hardware

- VRAM para inferencia del drafter: el GGUF Q8_0 ocupa 2,0 GB; el checkpoint safetensors completo, 3,6 GB. Se suma a la memoria del modelo objetivo Bonsai 2 27B.
- VRAM para entrenamiento: 17,8 GB pico en r1-full; 11,5 GB pico en r1-lora.
- GPU validadas: RTX 4090 (benchmarks servidos y recolección de datos); 2× RTX 4090 para generación de estados ocultos a 920 tok/s agregados.
- Cabe en GPU consumer: sí, el drafter es ligero; el conjunto completo depende del modelo objetivo de 27B cuantizado a 1,7 bits.
- Despliegue: llama.cpp con el fork de PrismML (`llama-server --spec-type draft-dflash`), con `-ctk q8_0 -ctv q8_0 -fa on` y `--draft-max 7`.
- Latencia y throughput: 173,2 tok/s con r1-full en RTX 4090 a n_max=7; 148,5 tok/s a n_max=3.

## Comparativa con modelos similares

| Drafter | Parametros | Aceptación n_max=7 | tok/s n_max=7 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Bonsai-2-27B-DFlash2-Drafter (r1-full) | 1,92B | 50,6 % | 173,2 | Apache 2.0 | Hugging Face |
| DFlash2 estándar (z-lab) | 1,92B | 44,7 % | 152,5 | no disponible | Hugging Face |
| ft5 (comunitario) | no disponible | 46,4 % | 157,3 | no disponible | comunitario |
| MTP single-stream | no disponible | — | 111,4 (n_max=1) | no disponible | integrado en llama.cpp |

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin el modelo objetivo Bonsai 2 27B no produce salida útil.
- Alineado específicamente a Ternary Bonsai 2 27B (PQ2_0); su ventaja puede no transferirse a otros modelos o cuantizaciones.
- Los benchmarks se limitan a una RTX 4090 y a llama-server; el rendimiento en otras GPU o backends no está documentado.
- Idiomas soportados no declarados; la cobertura multilingüe depende del modelo objetivo.
- Longitud de contexto del drafter no disponible.
- Requiere el fork de PrismML de llama.cpp y, para reentrenar, el parche no causal de SpecForge; sin ellos el flujo no es reproducible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias del modelo base y del DFlash2 original.
- Riesgo de alucinación heredado del modelo objetivo; el drafter no lo corrige, solo acelera la verificación.
- Repositorio con 0 descargas y 0 likes: sin validación independiente de la comunidad en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/SEBK4C/Bonsai-2-27B-DFlash2-Drafter
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Drafter DFlash2 original: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
