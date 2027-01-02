# smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF es una cuantización GGUF ultraligera del modelo MoE Qwen/Qwen4-35B-A3B publicada por el usuario smoothovalrock. Empaqueta los checkpoints `Coding` (11,55 GiB) y `Heretic-F16` (11,86 GiB) en formato Unsloth Dynamic v3.5 (`UD3.5-IQ2_XXS`), pensados para ejecutarse en GPUs de 16 GB de VRAM con el resto del modelo (la tabla Per-Layer Engram de 20,5B y el shard PLE de 10,73 GiB) alojado en RAM del sistema o leído desde NVMe.

El modelo base es un MoE de 35B parámetros totales con 3B activos, decodificación especulativa MTP integrada (bloque `blk.40`) y deltas propios del autor que añaden proyección de rechazos en tres puertas, capacidad agéntica de tool calling multi-turno y soporte bilingüe inglés/chino. La variante `Heretic-F16` retira las capas de censura del modelo original.

Su relevancia radica en que permite ejecutar un MoE de 35B (con 3B activos) en hardware de consumo de 16 y 24 GB manteniendo tool calling estricto (96,88% en pruebas multi-turno) y decodificación especulativa a ~135-244 tok/s según configuración, algo reservado habitualmente a GPUs de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con MTP (Multi-Token Prediction) integrado y tabla Per-Layer Engram (PLE) |
| Parámetros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parámetros activos | 3B |
| Longitud de contexto | No disponible (la model card muestra configuraciones de ejemplo con `-c 8192` y `-c 16384`) |
| Tipos de cuantización | `UD3.5-IQ2_XXS` (Unsloth Dynamic v3.5); cuantizaciones mixtas dentro del repo (PLE en `IQ4_NL`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | `mitnc-1.0` (MIT + No Claude) para deltas; pesos base `Qwen/Qwen4-35B-A3B` bajo Apache-2.0; layout de cuantización basado en `unsloth/Qwen4-35B-A3B-GGUF` |
| Formato de pesos | GGUF (shards: trunk + PLE), más LoRA-toggle GGUF de 2,09 MiB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, al que se le añade decodificación especulativa MTP mediante el bloque `blk.40` y una tabla Per-Layer Engram (PLE) de 20,5B parámetros. Esta tabla PLE se puede colocar en CPU (`-ot per_layer_token_embd=CPU`) o en RAM/almacenamiento, permitiendo que el "trunk" del modelo (11-12 GiB) quepa en VRAM de 16 GB. La cuantización empleada es Unsloth Dynamic v3.5 en `UD3.5-IQ2_XXS`, con el shard PLE cuantizado a `IQ4_NL` (10,73 GiB).

Según la model card, los deltas de autoría propia (proyección de rechazos en tres puertas, destilación, evaluación y tarjeta) corresponden a "Plato v5.6 Agentic-Unlooped" y "Plato v5.5", con mejoras de loop ratio en etiquetas think (0,0060 en 8-gram) y de tool calling multi-turno (96,88%). No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) más allá de la mención de destilación y evaluación por parte del autor. La cuantización del shard PLE y los shards múltiples permiten ejecución en modo mmap con lectura perezosa desde NVMe (`--load-mode mmap --lazy-mode on`), reduciendo la RAM residente (VmRSS) de 4464 MiB a 1799 MiB en pruebas del autor.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento matemático y de código: 92,40% MATH-500 y 85,37% HumanEval+ según la model card.
- Tool calling y function calling multi-turno con agentes: 96,88% (31/32) en pruebas estrictas según el autor.
- Razonamiento multi-paso con "efficient-thinking" (etiquetas think optimizadas para minimizar bucles).
- Capacidad "heretic" / uncensored en la variante Heretic-F16 (eliminación de filtros de rechazo).
- Decodificación especulativa MTP integrada (`--spec-type draft-mtp`).
- Soporte de LoRA-toggle (`lora-Plato-v5.5-CleanHeretic-Qwen4-35B-A3B.gguf`) para alternar el comportamiento de censura.

## Casos de uso

- **Programación asistida en local con GPU de 16 GB**: el modelo cabe en VRAM (`-ot per_layer_token_embd=CPU` + PLE en RAM) y logra 85,37% HumanEval+. Se usaría como asistente de código en IDE o CLI sin enviar código a la nube, aprovechando tool calling para ejecutar linters y compilar.
- **Agentes de automatización con tool calling**: el 96,88% en pruebas multi-turno lo hace adecuado para agentes que encadenan llamadas a búsqueda, ejecución de comandos y APIs de terceros en flujos autónomos.
- **Atención al cliente bilingüe (inglés/chino)**: soporte nativo de ambos idiomas con contexto de ejemplo de 8K a 16K tokens, apto para operadores que atienden clientes chinos o angloparlantes.
- **Análisis matemático y financiero offline**: 92,40% MATH-500 permite resolver problemas de cálculo, estadística y álgebra en entornos sin conexión o con requisitos de privacidad.
- **Investigación sobre alineamiento y censura**: la variante Heretic-F16 y el LoRA-toggle permiten estudiar experimentalmente cómo cambian las respuestas al desactivar filtros de rechazo, comparando con los checkpoints originales.
- **Prototipado de modelos MoE en Apple Silicon**: la model card incluye perfiles para Mac de 24 GB y de 36-64 GB+, permitiendo desarrollo local en equipo de escritorio con memoria unificada.
- **Despliegue en clúster con vLLM/llama.cpp**: se puede servir vía `llama-server` con MTP y KV-cache f16, usando múltiples réplicas en GPUs de 16/24 GB para cargas moderadas de inferencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MATH-500 | 92,40% | Variante Heretic-F16-UD3.5-IQ2_XXS según la model card |
| HumanEval+ | 85,37% | Variante Heretic-F16-UD3.5-IQ2_XXS según la model card |
| Multi-turn tool calling (estricto) | 96,88% (31/32) | Plato v5.6 Agentic-Unlooped |
| etiquetas think loop ratio (8-gram) | 0,0060 | Plato v5.6 |
| Throughput con MTP | ~244 tok/s | En 16/32 GB RAM con MTP (`--spec-draft-n-max 2`) |
| Throughput con MTP en RX 7900 XTX + NVMe | 135,7 tok/s | vs 82,7 tok/s sin MTP |

No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la información disponible. Las cifras provienen de la model card del autor y no son verificables de forma independiente.

## Requisitos de hardware

- **VRAM estimada con 8K de contexto**: 12,71 GiB (Coding) / 13,03 GiB (Heretic-F16), con PLE alojado en CPU (`-ot per_layer_token_embd=CPU`), equivalente a ~2,7-3 GiB de margen en GPU de 16 GB.
- **RAM del sistema**: el shard PLE ocupa 10,73 GiB (cuantizado a `IQ4_NL`); la model card recomienda 16 GB + NVMe en modo lazy, o 32 GB con el PLE en RAM. VmRSS reducido a 1799 MiB con `--load-mode mmap --lazy-mode on`.
- **GPU recomendadas**: RX 7900 XTX (validada en la model card con MTP funcionando), GPU de 16 GB y de 24 GB en general; tier adicional UD3.5-IQ4_XS (19,36 GiB trunk) para 24 GB.
- **Apple Silicon**: 24 GB (perfil "16 GB VRAM + RAM") y 36-64 GB+ (PLE en memoria unificada).
- **Opciones de despliegue**: `llama-server`, `llama.cpp`, `ollama`, `lmstudio`, con flags `--spec-type draft-mtp --spec-draft-n-max 2 -ngl 999 -fa on -ctk f16 -ctv f16 --jinja`.
- **Latencia/throughput estimado**: ~244 tok/s en configuración 16 GB/32 GB RAM con MTP; ~135,7 tok/s en RX 7900 XTX + NVMe; 82,7 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5.5 (este) | 35B / 3B | No disponible (ejemplos 8K-16K) | MATH-500 92,40%; HumanEval+ 85,37%; tool calling 96,88% | `mitnc-1.0` (deltas) + Apache-2.0 (base) | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Plato v5 Coding GGUF (`smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF`) | 35B / 3B | No disponible | Tier ladder completo UD3.5 | No disponible | Hugging Face |
| Plato v5 Heretic-Uncensored-GGUF (`smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF`) | 35B / 3B | No disponible | Tier ladder completo UD3.5 | No disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia `mitnc-1.0` es MIT + No Claude: prohíbe su uso con Claude u otros términos específicos, y los pesos base mantienen Apache-2.0; es obligatorio leer el `LICENSE` antes de uso comercial.
- El alcance del recuento de parámetros es "no verificado" según la propia ficha de Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir del número de parámetros.
- Los parámetros reportados (35B/3B) y la existencia de MTP en el bloque `blk.40` provienen exclusivamente del autor; no hay verificación independiente.
- Las cifras de benchmarks y throughput (92,40% MATH-500, 85,37% HumanEval+, 96,88% tool calling, 244 tok/s) son del autor y no son reproducibles sin la configuración exacta de hardware y flags descrita.
- La cuantización `UD3.5-IQ2_XXS` es agresiva (2 bits por peso): se espera degradación notable en tareas sensibles a precisión respecto al checkpoint original en FP16/BF16.
- La variante Heretic-F16 elimina la censura, lo que puede producir contenido no filtrado y aumenta el riesgo de uso indebido.
- El soporte de idiomas se limita a inglés y chino; no se garantiza calidad en castellano.
- La cuantización con múltiples shards y lectura perezosa introduce dependencia del estado del sistema de archivos (NVMe/SSD); un almacenamiento lento degrada drásticamente el throughput.
- El repositorio pesa 74,2 GB con todos los tiers, por encima de una descarga típica de usuario; requiere selección de shards específicos.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación (TruthfulQA, etc.) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Repo Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repo Heretic-Uncensored GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Deltas y reports: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de cuantización upstream (mencionado): `unsloth/Qwen4-35B-A3B-GGUF`
- Shard 1 (Trunk): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF/resolve/main/Qwen4-35B-A3B-Plato-v5.6-Heretic-F16-UD3.5-IQ2_XXS-00001-of-00002.gguf
- Shard 2 (PLE): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF/resolve/main/Qwen4-35B-A3B-Plato-v5.6-Heretic-F16-UD3.5-IQ2_XXS-00002-of-00002.gguf
- LoRA toggle: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF/resolve/main/lora-Plato-v5.5-CleanHeretic-Qwen4-35B-A3B.gguf
- Licencia (LICENSE en repo): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF/blob/main/LICENSE
