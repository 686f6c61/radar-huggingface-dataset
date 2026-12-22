# slybase/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantizacion EXL3 de 4,23 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario slybase. Se trata de una variante cuantizada pensada para inferencia local en GPUs de consumo y estaciones de trabajo con memoria limitada, manteniendo el pipeline multimodal image-text-to-text del modelo original. La cuantizacion utiliza un esquema mixto de codebooks (`mul24` y `mul1`) con un bitrate efectivo de 4,23 bpw y un conjunto de calibracion especifico (`cal_v2`) construido con datos de chat y tool calling nativos de Qwen4.

El modelo base es un Mixture of Experts (MoE) de 35B parametros totales con aproximadamente 3B parametros activos por token (segun la nomenclatura A3B), lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. Esta version cuantizada ocupa 31,8 GB en el repositorio, con shards GPU de 21,14 GB y una tabla de n-gramas de 9,84 GiB para decodificacion especulativa. Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware con 24-32 GB de VRAM usando el motor exllamav3.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se dispone de informacion adicional sobre el modelo base fuera de lo referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con vision tower; cuantizacion EXL3 (exllamav3) |
| Parametros totales | 35B (modelo base); pesos en el Hub: 10.562.625.152 parametros almacenados |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-codebook `mul24` + `mul1`, 4,23 bpw efectivos; vision tower en 6-bit EXL3 `mul1` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exllamav3), shards GPU de 21.142.375.306 B + tabla n-gram de 10.560.262.064 B |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture of Experts (tag `qwen4_moe`) con capacidades multimodales image-text-to-text. Esta version cuantizada emplea el formato EXL3 de exllamav3, con un perfil de bits mixto: `mul24` en expertos enrutados y compartidos, 6 bits en expertos de las capas L0/L1/L39, expertos compartidos, GDN, atencion, indexer, `lm_head` y vision; y 4 bits en expertos de las capas L2-38, MTP y un n-gram de host K=4. El bitrate efectivo del decoder es de 4,23 bpw.

La calibracion (`cal_v2`) se construyo con 384 secuencias de 2048 tokens, de las cuales se usaron 96 filas, con verificacion de fuga de contenido (0/32 tokens) frente a wikitext2, betterbench_real, domains-v1 y QuantMark. El conjunto de calibracion incluye bloques XML `<tool_call>` (20,8%), `tools_no_call` (9,4%) y `code_raw` (7,3%), usando la plantilla de chat nativa de Qwen4 sin modificar. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Tool calling / function calling, con plantilla de chat nativa que incluye bloques XML `<tool_call>`.
- Razonamiento agentico y multi-paso (la model card reporta metricas especificas de la categoria `agentic`).
- Generacion de codigo (el conjunto de calibracion incluye `code_raw`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: si, mediante vision tower cuantizado en 6-bit EXL3 `mul1`.
- Decodificacion especulativa mediante tabla n-gram de host K=4.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling nativo (bloques `<tool_call>`), adecuado para integrarse en sistemas de soporte que consultan APIs externas.
- Agentes autonomos con vision: al ser image-text-to-text, puede procesar capturas o documentos escaneados y ejecutar acciones mediante function calling en flujos agenticos.
- Generacion de codigo asistida: el modelo base y la calibracion incluyen datos de codigo, lo que permite usarlo en asistentes de programacion con tool calling para ejecutar tests o consultar repositorios.
- Despliegue local en estacion de trabajo: con shards GPU de 21,14 GB y cuantizacion de 4,23 bpw, cabe en GPUs de 24-32 GB (por ejemplo, gfx1201 32 GiB usada en las pruebas del autor), permitiendo inferencia privada sin nube.
- Evaluacion de cuantizaciones: util como referencia para comparar esquemas EXL3 (`mul24` vs `mul1`) en tareas de chat, tool calling y codigo con metricas KL y Top-1.
- Pipelines de vision y documentos: procesamiento de imagenes con texto asociado (image-text-to-text) para extraccion de informacion estructurada mediante tool calling.
- Investigacion en decodificacion especulativa: la tabla n-gram K=4 incluida permite estudiar el impacto en throughput (el autor reporta 291,35 tok/s en decode con betterbench v0.6.1).

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (hardware gfx1201 32 GiB, 210 W, binario TensorFold `klbin/tensorfold-native`):

| Benchmark | Metrica | v2 (este modelo) | v1 | Mia v2 |
|---|---|---:|---:|---:|
| QuantMark `fast_core` (Policy ON) | Macro-KL `lumped_20` | 0.03550 | 0.03614 | 0.03850 |
| QuantMark `fast_core` (Policy ON) | Macro-KL `api_k20` | 0.02822 | 0.02878 | 0.03062 |
| QuantMark `fast_core` (Policy ON) | Top-1 | 92.00% | 91.91% | 91.68% |
| QuantMark `fast_core` (Policy ON) | `agentic` Top-1 | 93.79% | 92.64% | 93.51% |
| QuantMark `fast_core` (Policy OFF) | Macro-KL `lumped_20` | 0.03511 | 0.03492 | 0.03734 |
| QuantMark `fast_core` (Policy OFF) | Top-1 | 92.26% | 92.02% | 91.86% |
| `domains-v1` (Policy ON) | KL | 0.01964 | 0.02036 | 0.02005 |
| `domains-v1` (Policy ON) | Top-1 | 97.40% | 97.34% | 97.34% |
| WikiText-2 (Policy ON) | KL | 0.04376 | 0.04269 | 0.04551 |
| WikiText-2 (Policy ON) | Top-1 | 92.47% | no disponible | no disponible |

Throughput (210 W, ABBA vs v1, `tensorfold-native.r1-a`): decode ponderado 291,35 tok/s (+0,38% frente a 290,25 tok/s), TTFT p50 48,0 ms, prefill d=96/512/2048 con +0,33%/+0,08%/+0,22% y 0 fallos de GPU.

El autor indica que v2 supera a Mia v3 en Top-1 OFF (92,26% vs 92,14%), mientras que Mia v3 mantiene ventaja en `agentic` Top-1 (94,16% vs 93,60% OFF / 93,79% ON).

## Requisitos de hardware

- VRAM estimada: shards GPU de 21,14 GB mas tabla n-gram de 9,84 GiB (total ~31 GB en disco); en inferencia se recomienda GPU de 24-32 GB segun el motor y el offload de la tabla n-gram.
- GPU recomendadas: el autor probo en gfx1201 32 GiB (Radeon/AMD); por tamano, encaja en GPUs de 24-32 GB como RTX 4090 (24 GB con margen ajustado) o estaciones con 32 GB.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas, aunque el margen es reducido por la tabla n-gram.
- Opciones de despliegue: exllamav3 (libreria nativa), TensorFold `klbin/tensorfold-native` (usado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decode 291,35 tok/s y TTFT p50 48,0 ms en gfx1201 32 GiB a 210 W (betterbench v0.6.1).
- Nota: motores que requieran tensores de vision en BF16 (por ejemplo TensorFold `r1-a --vision`) necesitan empalmar `model.visual.*` desde el checkpoint BF16 base en el shard 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (QuantMark Top-1 OFF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B-EXL3-4bpw-v2** (este) | 35B MoE (~3B activos) | no disponible | 92,26% | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-EXL3-4bpw (v1, slybase) | 35B MoE | no disponible | 92,02% | apache-2.0 | Hugging Face |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB | 35B MoE | no disponible | 91,86% | no disponible | Hugging Face (20,70 GB) |
| Mia v3 (publicada, autor no citado) | 35B MoE | no disponible | 92,14% | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion de 4,23 bpw: introduce perdida de calidad respecto al modelo BF16 base (KL frente a la referencia, no frente al modelo original).
- El vision tower esta en 6-bit EXL3 `mul1`; algunos motores que exigen vision en BF16 requieren empalmar `model.visual.*` desde el checkpoint base, lo que anade complejidad operativa.
- La tabla n-gram de 9,84 GiB incrementa el consumo de memoria y disco; el shard GPU es +0,45 GB mayor que Mia v2 por el uso de 6 bits en L0/L1/L39, expertos compartidos, GDN y atencion.
- El modelo base puede presentar sesgos y alucinaciones; no se dispone de informacion especifica sobre sesgos en la documentacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Licencia apache-2.0 en el modelo cuantizado, pero se debe verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validacion por terceros.
- Los benchmarks son del autor y se midieron en un unico hardware (gfx1201 32 GiB); la reproducibilidad en otras GPUs no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior v1: https://huggingface.co/slybase/Qwen4-35B-A3B-EXL3-4bpw
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Alternativa Mia v2: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
