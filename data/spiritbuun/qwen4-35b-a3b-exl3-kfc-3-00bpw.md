# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.00bpw es una cuantizacion de alta fidelidad del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun bajo el metodo propietario EXL3-KFC (Kronecker-Fisher Calibrated EXL3). El checkpoint combina asignacion fraccionaria globalmente optima de bits por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}, `mul1`), calibracion logit-KL `svh` de coste cero, una tabla PLE `ng8` residente en RAM de host y una cabeza de borrador especulativo MTP destilada on-policy (`c93e56`, 254 MiB). El objetivo es ofrecer una calidad cercana al modelo original con un consumo de VRAM muy reducido (12,72 GiB de nucleo GPU, 14,74 GiB completos).

El modelo base es un MoE de Qwen con vision encoder (`model.visual`) y embeddings BF16 intactos. Esta cuantizacion concreta ocupa 15,85 GB en disco para los pesos y 36,65 GB incluyendo la tabla PLE de 20,80 GB, que se mantiene en RAM del host con coste nulo de VRAM. Su relevancia actual radica en que, segun la model card, domina la frontera de Pareto frente a cuantizaciones EXL3, EXLR8, REXL3, FITQ y TQ de la comunidad, igualando cuantizaciones GGUF dinamicas de Unsloth con 5,5 GiB menos de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con vision encoder, MTP y PLE |
| Parametros totales | no disponible (el recuento del repo es sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis `mul1` con K mixto por experto (2.0, 2.5, 3.0, 3.5, 4.0, 5.0), 3.00 bpw efectivos; `lm_head` en K=8; embeddings y vision encoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas en el decodificador de texto, `lm_head`, encoder de vision (`model.visual`) y una tabla PLE (probablemente embedding de n-gramas o similar) que en esta cuantizacion se almacena en formato `ng8` sin perdida en RAM del host. La cuantizacion aplica BlockLDLQ Kronecker-Fisher de dos lados, asignacion fraccionaria de bits por experto con valores K enteros y medios, y calibracion logit-KL `svh` de coste cero. Incluye una cabeza MTP (multi-token prediction) destilada on-policy (`c93e56`) de 254 MiB para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable de esta cuantizacion es el uso de expertos MoE con K mixto y valores medios (2,5 y 3,5) junto a la tabla PLE `ng8` fuera de GPU, lo que reduce la VRAM necesaria sin degradar la fidelidad de logits.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen4-35B-A3B, no detalladas en la model card.
- Codigo: capacidades heredadas del modelo base, no detalladas.
- Vision: incluye encoder de vision BF16 intacto (`model.visual`), por lo que conserva capacidad multimodal del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Decodificacion especulativa MTP integrada mediante cabeza destilada `c93e56`.
- Tabla PLE `ng8` sin perdida para contexto extendido de n-gramas.

## Casos de uso

- Inferencia local de alta calidad en GPU de 16 GB: el checkpoint cabe con 14,74 GiB de VRAM completa (incluyendo vision encoder y MTP) y 21 GiB de RAM de host para la tabla PLE, lo que permite ejecutar un MoE de 35B en tarjetas como RTX 4080/4090 o RTX 5080.
- Servicio de generacion de texto con vLLM-like o servidor llama.cpp: el Quickstart documenta `llama-server` de `buun-llama-cpp` con `-ngl 99 -fa on --spec-type draft-mtp`, adecuado para despliegues de chat con decodificacion especulativa activada.
- Evaluacion de cuantizaciones y comparativas de fidelidad: util como referencia en estudios de KLD y flips de alta confianza (`p>=0.90`) frente a EXL3, EXLR8, REXL3, FITQ y GGUF dinamico.
- Aplicaciones multimodales: al conservar el vision encoder BF16, puede emplearse en tareas de descripcion de imagenes o VQA heredadas del modelo base.
- Prototipado de agentes con contexto largo: la tabla PLE `ng8` en RAM de host aporta representaciones de n-gramas sin coste de VRAM, util en pipelines que requieren contexto amplio.
- Investigacion en decodificacion especulativa: la cabeza MTP destilada permite medir speedups de `draft-mtp` frente a generacion autoregresiva estandar.
- Despliegue en entornos con VRAM limitada pero RAM de host abundante: la separacion entre pesos en GPU y PLE en host hace viable servir el modelo en nodos con 16 GB de VRAM y 32 GB de RAM.

## Benchmarks y rendimiento

La model card reporta resultados de evaluacion en `sealed_v3_140` (140 documentos retenidos x 2.048 tokens = 286.580 tokens, 7 dominios) frente a 33 modelos de 10 familias. Metricas propias de la cuantizacion:

| Metrica | 3.00 bpw | 3.25 bpw | 3.50 bpw |
|---|---|---|---|
| VRAM nucleo GPU | 12,72 GiB | 13,86 GiB | 14,86 GiB |
| VRAM GPU completa | 14,74 GiB | 15,88 GiB | 16,88 GiB |
| Disco (pesos / +PLE) | 15,85 / 36,65 GB | 17,07 / 37,87 GB | 18,15 / 38,95 GB |
| KLD mediana | 0,014517 | 0,011656 | 0,009935 |
| KLD media | 0,05495 | 0,04449 | 0,03819 |
| Flips `p>=0.90` | 0,141% | 0,109% | 0,065% |

Comparativas destacadas segun la model card:

| Comparacion | Resultado |
|---|---|
| EXL3-KFC-3.00 (12,72 GiB) vs EXLR8-3.00 (13,71 GiB) | 1,40x mejor en KLD mediana, 1,87x mejor en flips |
| EXL3-KFC-3.00 vs EXLR8-3.50 (15,58 GiB) | Igual calidad con -2,86 GiB |
| EXL3-KFC-3.25 (13,86 GiB) vs EXLR8-3.50 (15,58 GiB) | 24% mejor en KLD mediana |
| EXL3-KFC-3.50 (14,86 GiB) vs EXLR8-4.00 (17,46 GiB) | Mejor en KLD mediana, igual en media y flips |
| EXL3-KFC-3.00 vs Morrowmake-FITQ-3.20 (13,46 GiB) | 1,73x mejor en KLD mediana, 3,4x mejor en flips |
| EXL3-KFC-3.00 vs UD-IQ4_XS (18,22 GiB) | Igual calidad con -5,50 GiB |
| EXL3-KFC-3.25 (13,86 GiB) vs UD-IQ4_NL (19,27 GiB) | Mejor con -5,41 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,72 GiB de nucleo GPU (decodificador de 40 capas + `lm_head`) y 14,74 GiB completos incluyendo embeddings BF16, vision encoder y cabeza MTP.
- RAM de host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB).
- GPU recomendadas: tarjetas con 16 GB de VRAM o mas (RTX 4080, RTX 4090, RTX 5080, A4000, L4). Cabe en consumer GPU de 16 GB con margen ajustado; no cabe en GPUs de 12 GB.
- Opciones de despliegue: `buun-llama-cpp` (recomendado por el autor, con MTP especulativo), `REXL3`, y ExLlamaV3/TabbyAPI con soporte de dispatch `MultiLinear` por experto con K mixto en `BlockSparseMLP`. No es compatible con llama.cpp estandar ni Ollama sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | VRAM nucleo GPU | KLD mediana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-KFC-3.00bpw (este) | 12,72 GiB | 0,014517 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-KFC-3.50bpw | 14,86 GiB | 0,009935 | apache-2.0 | Hugging Face |
| EXLR8-3.00 (kindlingai) | 13,71 GiB | ~1,40x peor | no disponible | Hugging Face |
| UD-IQ4_XS (Unsloth GGUF) | 18,22 GiB | comparable a 3.00 bpw | no disponible | Hugging Face |
| Morrowmake-FITQ-3.20 | 13,46 GiB | ~1,73x peor | no disponible | Hugging Face |

## Limitaciones y advertencias

- Requiere motores EXL3 con soporte de K mixto por experto y expertos MoE de bit medio (2,5 / 3,5); ExLlamaV3 stock v1.7.4 necesita parcheo de `BlockSparseMLP` para cargar a velocidad completa.
- La tabla PLE ocupa 20,80 GB en RAM de host; entornos con menos de 21 GiB de RAM libre no podran cargar el modelo completo.
- No hay informacion sobre sesgos conocidos ni sobre idiomas soportados; el uso multilingue debe validarse empiricamente.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 3,00 bpw introduce una KLD mediana de 0,014517 y un 0,141% de flips de alta confianza, lo que puede alterar predicciones en casos limite.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el metodo EXL3-KFC y las herramientas `buun-llama-cpp` / `REXL3` son de la comunidad, no oficiales de Qwen.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar capacidades de razonamiento, codigo o matematicas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor REXL3: https://github.com/REXL3/REXL3
