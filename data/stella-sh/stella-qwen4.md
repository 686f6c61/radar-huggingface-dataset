# stella-sh/stella-qwen4

## Resumen

stella-qwen4 es un conjunto de pesos preempaquetados (packs) derivados de Qwen/Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos. Los packs han sido creados por stella-sh (Stella, FROMYOU, LLC) para su motor de inferencia nativo stella-qwen4, orientado a GPU NVIDIA RTX 30/40/50 y Apple Silicon. El objetivo es ejecutar un modelo MoE de gran tamaño en hardware de consumo con presupuestos de VRAM muy reducidos: desde 2,5 GB hasta 16 GB.

La relevancia de este repositorio radica en su enfoque de cuantización agresiva combinada con decodificación especulativa (MTP) y streaming de expertos desde NVMe o RAM del sistema. Los packs emplean formatos propietarios (`.stella`) que no son compatibles con GGUF ni safetensors, lo que limita su uso al motor stella-qwen4. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; modelo base Qwen/Qwen4-35B-A3B-FP8 |
| Parametros totales | 35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT3 + GPTQ (3,455 bpw), LUT3 + VQ2P5 (3,240 bpw), VQ mixta + GPTQ (3,058 bpw), VQ2 con rotación Hadamard + LUT3 (2,615 bpw), tronco denso GPTQ Q4_G32 (sidecar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.stella` (propietario del motor stella-qwen4); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. El repositorio no entrena un modelo nuevo, sino que redistribuye y cuantiza los pesos del checkpoint oficial FP8 en varios niveles de compresión. Cada pack aplica técnicas distintas: cuantización GPTQ calibrada para los expertos, tablas de búsqueda LUT3, cuantización vectorial VQ2/VQ2P5, rotación Hadamard en el pack `vq2h_l4`, y un sidecar de tronco denso en Q4_G32.

Los packs conservan la cabeza MTP (multi-token prediction) original, y el repositorio del motor incluye `tools/update_mtp.py` para injertar los pesos MTP de Qwen del 7 de diciembre. La calidad se mide mediante KL forzado por profesor frente a BF16 sobre 169.000 tokens: el FP8 oficial obtiene 0,078, `lut3_gptq` 0,175, `mixed_vq_gptq` 0,205 y `vq2h_l4` 0,262. El sidecar `trunk_q4.stella` añade entre +0,017 y +0,020 de KL sobre el tronco FP8.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa mediante MTP (multi-token prediction).
- Razonamiento de múltiples pasos y tareas de matemáticas y ciencia: el pack `lut3_gptq` recupera el 97,7 % en AIME25 + GPQA-Diamond (92,0 / 87,9 frente a 95,33 / 88,72 del base).
- Ejecución en hardware de consumo con presupuestos de VRAM desde 2,5 GB.
- Streaming de expertos desde NVMe o RAM del sistema para packs de bajo consumo.
- Soporte de modo chat con prompt de conversación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con 16 GB de RAM: el pack `mixed_vq_gptq` permite ejecutar el modelo con 4,5–5,5 GB de VRAM y expertos en RAM o en streaming desde NVMe, adecuado para portátiles y estaciones de trabajo modestas.
- Ejecución en MacBook Air M4 de 24 GB en modo 8 GB: el pack `mixed_vq_gptq` alcanza 11,6–13,9 tok/s (16,1 con MTP-1), lo que permite usar el modelo en portátiles Apple Silicon sin GPU dedicada.
- Despliegue en GPU de gama media con 16 GB: el pack `lut3_gptq` mantiene todos los expertos residentes en unos 15 GiB y recupera el 97,7 % de la calidad del base en tareas de razonamiento.
- Prototipado de agentes y chat en RTX 4060 Ti: el pack `vq2h_l4` con `trunk_q4.stella` y presupuesto de 2.384 MB alcanza 48,7 tok/s con logits idénticos bit a bit a los packs sin límite.
- Evaluación de razonamiento matemático y científico en local: el pack `lut3_gptq` ofrece 92,0 en AIME25 y 87,9 en GPQA-Diamond, suficiente para experimentación en investigación sin depender de la nube.
- Streaming desde almacenamiento NVMe en RTX 5090: el pack `mixed_vq_gptq` a 400 W y 13,7 GB/s de NVMe logra 38–62 tok/s con 1,86 s de tiempo hasta el primer token en prompts de 4K, útil para cargas interactivas con presupuesto de VRAM muy ajustado.
- Integración en pipelines de CI/CD o entornos de desarrollo: el modo chat y el bajo consumo de VRAM permiten ejecutar el modelo en máquinas de desarrollador para pruebas de generación de texto y razonamiento.

## Benchmarks y rendimiento

| Benchmark | lut3_gptq | Base (BF16) | Notas |
|---|---|---|---|
| AIME25 | 92,0 | 95,33 | Recuperación del 97,7 % en AIME25 + GPQA-Diamond |
| GPQA-Diamond | 87,9 | 88,72 | Recuperación del 97,7 % en AIME25 + GPQA-Diamond |
| KL vs BF16 (169K tokens) | 0,175 | 0,078 (FP8 oficial) | `mixed_vq_gptq`: 0,205; `vq2h_l4`: 0,262 |
| KL adicional por `trunk_q4.stella` | +0,017 a +0,020 | — | Sobre el tronco FP8 |

Rendimiento medido por el motor:

| Escenario | Pack | VRAM | Throughput | TTFT (prompt 4K) |
|---|---|---|---|---|
| RTX 4060 Ti, límite 2,5 GB | `vq2h_l4` + `trunk_q4.stella` | 2,457 GB | 48,7 tok/s | no disponible |
| RTX 5090, límite 2,5 GB | `vq2h_l4` + `trunk_q4.stella` | 2,455 GB | 94,2 tok/s | no disponible |
| RTX 5090, 5,5 GB + NVMe | `mixed_vq_gptq` | 5,5 GB | 38–62 tok/s | 1,86 s |
| MacBook Air M4 (24 GB), modo 8 GB | `mixed_vq_gptq` | 8 GB | 11,6–13,9 tok/s (16,1 con MTP-1) | 29,2 s |

No se han publicado resultados de benchmarks para el pack `t325` en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 2,5 GB (`vq2h_l4` + `trunk_q4.stella`) hasta unos 15 GiB (`lut3_gptq` con todos los expertos residentes).
- GPU recomendadas: NVIDIA RTX 30/40/50 (Linux y Windows) y Apple Silicon. Medidas concretas en RTX 4060 Ti, RTX 5090 y MacBook Air M4.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con `lut3_gptq`; en tarjetas de 14 GB con `t325`; en tarjetas de 4,5–5,5 GB con `mixed_vq_gptq` (expertos en RAM o streaming NVMe); en tarjetas de 2,5–3 GB con `vq2h_l4` + `trunk_q4.stella`.
- Opciones de despliegue: exclusivamente el motor stella-qwen4 (repositorio GitHub de stella-sh). No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato `.stella`.
- Latencia y throughput: 48,7 tok/s en RTX 4060 Ti y 94,2 tok/s en RTX 5090 con límite de 2,5 GB; 38–62 tok/s en RTX 5090 con streaming NVMe; 11,6–13,9 tok/s en MacBook Air M4 en modo 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| stella-qwen4 (`lut3_gptq`) | 35B totales / 3B activos | no disponible | Apache-2.0 | `.stella` (propietario) | HF, motor stella-qwen4 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | FP8 (safetensors) | HF |
| GSQ-RCO IQ3_XXS (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card señala que, a tamaño similar, el IQ3_XXS de GSQ-RCO publica una recuperación superior (99,2 %), por lo que la calidad por bit de estos packs sigue siendo un aspecto abierto.

## Limitaciones y advertencias

- Los pesos están en formato `.stella`, propietario del motor stella-qwen4; no son compatibles con GGUF, safetensors ni con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Los packs de menor tamaño (`vq2h_l4`, `mixed_vq_gptq`) son opcionalmente con pérdida (lossy); el pack `vq2h_l4` presenta un KL de 0,262 frente a BF16, superior al del FP8 oficial (0,078).
- El pack `t325` no tiene puntuaciones de tareas publicadas; solo se conoce su coste de +0,009 KL sobre `lut3_gptq` con top-1 igual.
- La calidad por bit es inferior a la de GSQ-RCO IQ3_XXS (99,2 % de recuperación) según la propia model card.
- Los sidecars `ple_host.bin` y `embed_host.bin` son obligatorios y deben colocarse junto a `model.stella` en cada pack.
- El repositorio no especifica idiomas soportados ni longitud de contexto; no disponibles en la información proporcionada.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- El rendimiento en MacBook Air M4 en modo 8 GB es bajo (11,6–13,9 tok/s) y el TTFT con prompt de 4K es de 29,2 s.
- La cabeza MTP original requiere ejecutar `tools/update_mtp.py` para incorporar los pesos MTP de Qwen del 7 de diciembre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stella-sh/stella-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor de inferencia stella-qwen4: https://github.com/stella-sh/stella-qwen4
- Búsqueda web: sin resultados relevantes; los enlaces devueltos corresponden a entidades homónimas no relacionadas (VIVÉA, Stella Baby-Foot, residencias Stella, Cucq Trépied Stella-Plage, Maison Stella & Suzie).
