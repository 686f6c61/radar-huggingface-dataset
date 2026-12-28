# Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix

## Resumen
Pebble-10M-Chat-Tenstorrent-Tensix es una exportación cuantizada en formatos nativos de Tenstorrent (Tensix) del modelo de chat compacto basically-ai/Pebble-10M-Chat, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base es una arquitectura híbrida Mamba2/Transformer de aproximadamente 11 millones de parámetros con un patrón repetido de 3 bloques Mamba2 por cada bloque de atención, dimensión oculta 384 y 8 capas (6 Mamba2 y 2 de atención). Esta variante empaqueta 14 matrices lineales alineadas a tiles en formatos de bloque bfloat8 (`bfp8-packed/`) y bfloat4 (`bfp4-packed/`), pensados para ejecutarse sobre hardware Tensix de Tenstorrent.

La relevancia de esta ficha no radica en el rendimiento del modelo, que es un experimento de escala mínima (10M de parámetros, contexto de 512 tokens), sino en el interés técnico de la metodología de cuantización: se trata de una cuantización GPTQ adaptada a formatos de bloque de Tenstorrent, con métricas de paridad verificables frente al checkpoint original (PCC mínimo de 0.999930 en BFP8 y 0.992567 en BFP4). Sirve como referencia práctica para quienes quieran llevar modelos híbridos SSM-atención a aceleradores Tensix o validar pipelines de cuantización con pesos empaquetados.

Las dos carpetas `bfp8-packed/` (28.82 MB) y `bfp4-packed/` (26.17 MB) cubren las 14 matrices lineales empaquetables; embeddings (`wte`, `lm_head`), normas, pesos conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2/Transformer (patrón 3:1), 8 capas (6 Mamba2, 2 atención), hidden 384 |
| Parametros totales | ~10M (11M en la variante híbrida; ~10.000.000 en la model card base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Tensix bfloat8_b (bfp8-packed, 28.82 MB) y bfloat4_b (bfp4-packed, 26.17 MB); 14 matrices empaquetadas, resto sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/` (tile-packed, formato Tensix); se pueden desempaquetar a BF16 |

## Arquitectura y entrenamiento
El modelo base es un Transformer híbrido de tipo SSM autoregresivo: combina bloques Mamba2 (state-space) con bloques de atención en una proporción de 3 Mamba2 por 1 atención, con 8 capas totales y hidden de 384. El vocabulario es de 2.048 tokens mediante un BPE a nivel de byte personalizado. El preentrenamiento consumió ~25.000 millones de tokens procedentes de FineWeb-Edu (30%), DCLM (20%), Cosmopedia-v2 (15%), FineMath-4+ (15%), FinePhrase (12%) y NPset (8%). Se optimizó con un split Muon + AdamW (Muon para pesos 2D ocultos y AdamW para embeddings, normas y escalares), en precisión fp32 con autocast bf16. Posteriormente se aplicó SFT con 250 millones de tokens provenientes de smol-smoltalk.

Respecto a la variante publicada por Xylolabs, se trata de una cuantización de bloque orientada a Tenstorrent (Tensix bfp8/bfp4) implementada mediante la herramienta `tensix-bfp-gptq`. Solo se cuantizan las 14 matrices lineales alineadas a tiles (Mamba2 y atención); los embeddings, normas, pesos conv1d y las capas `in_proj` no alineadas a 32 permanecen sin cuantizar para preservar la precisión. La evaluación de exactitud en espacio de pesos se realizó en CPU con PyTorch 2.15.0 frente al checkpoint original.

## Capacidades
- Generación de texto autoregresiva en inglés (asumido por los datasets; no se declaran idiomas explícitos).
- Modelo de chat tras SFT con smol-smoltalk.
- Razonamiento básico y aritmética elemental, con rendimiento apenas superior al azar (ver benchmarks).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, visión, audio ni modo thinking.
- Salida en formato de texto de baja perplejidad sobre vocabulario reducido de 2.048 tokens.

## Casos de uso
- Pruebas de concepto de cuantización en hardware Tensix: usar `bfp8-packed/` y `bfp4-packed/` para validar el pipeline `tensix_bfp.packed` sobre un modelo pequeño antes de escalar a modelos mayores destinados a Wormhole o Blackhole.
- Investigación en arquitecturas híbridas SSM-atención: servir como referencia reproducible de un patrón 3:1 Mamba2/atención con hidden 384 y 8 capas, útil para estudios de ablación en modelos de juguete.
- Experimentos de eficiencia de vocabulario: con 2.048 tokens de vocabulario y contexto de 512, el modelo permite medir costes de embeddings y head de salida en pipelines didácticos.
- Validación de paridad de pesos en cuantización: los ficheros `BENCHMARKS.md` y `quant_report.json` incluidos permiten reproducir PCC y L2 relativo frente al checkpoint original como test de regresión de herramientas GPTQ.
- Demos locales de chat en entornos con recursos muy limitados (28.82 MB de pesos BFP8 o 26.17 MB en BFP4), útiles para probar integración de tokenizadores con `trust_remote_code=True`.
- Benchmarking de infraestructura Tenstorrent: al ser un modelo de 10M, permite medir latencia y throughput de kernels Tensix sin grandes requerimientos de memoria.

## Benchmarks y rendimiento
El modelo base reporta las siguientes exactitudes en evaluación zero-shot de opción múltiple (extraídas de la model card base). No hay benchmarks propios de la variante Tensix beyond los de paridad de pesos.

| Benchmark | Exactitud | Línea base aleatoria |
|---|---|---|
| PIQA | 51,41 % | 50,00 % |
| ARC-Easy | 26,09 % | 25,00 % |
| ARC-Challenge | 20,22 % | 25,00 % |
| HellaSwag | 25,30 % | 25,00 % |
| ArithMark-2.0 | 27,28 % | 25,00 % |
| ArithMark-3.0 | 27,50 % | 25,00 % |

Paridad en espacio de pesos de la cuantización Tensix (medida en CPU, PyTorch 2.15.0, 14 matrices empaquetadas):

| Carpeta | Tamaño | Matrices | PCC mínimo | PCC medio | L2 relativo medio |
|---|---|---|---|---|---|
| BFP8 `bfp8-packed/` | 28,82 MB | 14 | 0,999930 | 0,999969 | 0,00773 |
| BFP4 `bfp4-packed/` | 26,17 MB | 14 | 0,992567 | 0,993568 | 0,11316 |

## Requisitos de hardware
- VRAM estimada: los pesos BFP8 ocupan 28,82 MB y los BFP4 26,17 MB; en BF16 desempaquetado, ~20 MB por checkpoint de 10M parámetros. El coste dominante es el runtime de Mamba2 (kernels CUDA/Triton), no los pesos.
- El modelo base requiere GPU con CUDA (Ampere o superior recomendada por los kernels Mamba2/Triton); no hay indicación de ejecución pura en CPU.
- Los checkpoints Tensix están pensados para hardware Tensix de Tenstorrent (Wormhole, Blackhole); no obstante, pueden desempaquetarse a BF16 con `tensix_bfp.packed unpack` para su uso en GPU/CPU.
- Cabe en cualquier GPU consumer, incluso integradas, siempre que se cumplan los requisitos de CUDA/Triton de la implementación Mamba2.
- Despliegue: no se documenta soporte de vLLM, Ollama, llama.cpp ni TGI; la vía soportada es `transformers` con `trust_remote_code=True` y tokenizador propio, más la herramienta `tensix-bfp-gptq` para verificar/desempaquetar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Observaciones |
|---|---|---|---|---|---|
| Pebble-10M-Chat-Tenstorrent-Tensix (esta ficha) | ~10M (11M híbrido) | 512 | Híbrida Mamba2/Transformer 3:1 | Apache-2.0 | Cuantizado en BFP8/BFP4 para Tensix; PCC ≥0.9999 en BFP8 |
| basically-ai/Pebble-10M-Chat | ~10M | 512 | Híbrida Mamba2/Transformer 3:1 | Apache-2.0 | Checkpoint original en BF16 con SFT; referencia de paridad |
| Mamba-130M (state-spaces) | 130M | mayor (SSM) | Mamba puro | Apache-2.0 | ~13× parámetros; distinto objetivo (investigación general) |
| SmolLM2-135M | 135M | 2.048 | Transformer denso | Apache-2.0 | Rinde en tareas reales de chat; ~13× parámetros |

No se han localizado comparativas directas publicadas de esta variante cuantizada frente a otros modelos del mismo tamaño en formato Tensix.

## Limitaciones y advertencias
- El modelo base obtiene resultados cercanos al azar en todos los benchmarks (PIQA 51,41 %, HellaSwag 25,30 %); no es apto para uso en producción ni para tareas realistas, solo para experimentación técnica.
- Riesgo alto de alucinación y generación sin coherencia fuera de distribuciones muy estrechas.
- Contexto limitado a 512 tokens, lo que impide casos de uso con ventanas largas.
- Vocabulario de solo 2.048 tokens: cobertura limitada en muchos idiomas y dominios; no se declaran idiomas soportados.
- Requiere `trust_remote_code=True` para cargar tokenizador y modelo, ya que la arquitectura Mamba2/Transformer es personalizada; riesgo de seguridad si no se audita el código remoto.
- Los checkpoints Tensix están en formatos `bfp8-packed/` y `bfp4-packed/` específicos de hardware Tenstorrent; sin la herramienta `tensix-bfp-gptq` no son directamente utilizables en `transformers`.
- La variante cuantizada no ha sido evaluada end-to-end en tareas de downstream; solo se reporta paridad en espacio de pesos, no degradación funcional.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos; no obstante, la marca Tenstorrent y Tensix no implican afiliación con Tenstorrent Inc.
- El repo tiene 0 descargas y 0 likes en la fecha de consulta, lo que reduce la evidencia comunitaria de su funcionamiento.

## Enlaces
- [Hugging Face – Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Pebble-10M-Chat-Tenstorrent-Tensix)
- [Modelo base – basically-ai/Pebble-10M-Chat](https://huggingface.co/basically-ai/Pebble-10M-Chat)
- [Revisión base 112b13b067bf](https://huggingface.co/basically-ai/Pebble-10M-Chat/tree/112b13b067bfeb37cd8d3cb0d108135aa8071bc2)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/pebble-10m-chat-tenstorrent-tensix/)
- [Dataset smol-smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk)
