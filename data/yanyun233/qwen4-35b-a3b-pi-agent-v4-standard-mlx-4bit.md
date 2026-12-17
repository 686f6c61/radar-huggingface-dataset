# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit es una exportacion cuantizada en 4 bits con precision mixta para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, fusionado con el LoRA Pi-Agent v3.0 de jamesarslan. El autor de la exportacion es Yanyun233 y el resultado esta pensado para ejecutarse en equipos con chip de Apple mediante OXIL, mlx-lm u oMLX.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B del identificador. La cuantizacion es mixta: los expertos enrutados y la tabla PLE n-gram quedan en 4 bits, las capas densas afectadas por el LoRA y el `lm_head` se conservan a 8 y 6 bits respectivamente, y los routers, normas y la torre de vision permanecen en BF16.

La relevancia de esta ficha radica en que preserva intactos el cabezal especulativo MTP, la tabla PLE n-gram y la torre ViT de 27 bloques, lo que permite mantener las capacidades de agente y function calling del modelo base en un formato ejecutable en memoria unificada de Apple Silicon. La licencia es Apache-2.0 y el repo ocupa 35,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision ViT de 27 bloques, cabezal MTP y tabla PLE n-gram |
| Parametros totales | 35B (segun identificador; recuento no verificado por el autor) |
| Parametros activos | ~3B (segun sufijo A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (expertos enrutados y PLE n-gram), 6-bit (`lm_head`), 8-bit (capas densas LoRA, `embed_tokens`, Hyper-Connections, `ple.{key,value}_proj`, MTP denso), BF16 (routers, normas, biases, `conv1d`, torre de vision) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, U32 packed weights, escalas/sesgos BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de expertos enrutados (`switch_mlp.{gate,up,down}_proj`), routers `mlp.gate`, un `shared_expert` denso y mecanismos GDN, QSA y Hyper-Connections. Sobre esa base se aplico el LoRA Pi-Agent v3.0 (revision `08c9142`), fusionado en FP32 y convertido a BF16 con alpha = 1.0 antes de cuantizar. La exportacion MLX conserva el cabezal MTP (76 tensores `mtp.*`), la tabla PLE n-gram shardeada en 128 fragmentos (`shards.0..127`) con mmap NVMe nativo en OXIL, y la torre de vision completa (333 tensores `vision_tower.*`).

La cuantizacion se realizo con `mlx 0.32.5` en modo affine, con escalas y sesgos en BF16 y pesos empaquetados en U32. El diseno busca que el 100% de las proyecciones densas adaptadas por el LoRA permanezcan en 8 bits (grupo 64, grupo 128 para `shared_expert`) para no perder las ganancias del ajuste fino, mientras que los expertos enrutados y la tabla PLE se mantienen en 4 bits (grupos 64 y 32 respectivamente). El `lm_head` se eleva a 6 bits para preservar la fidelidad de los logits de salida. Se transpuso `conv1d` a `[C, K, 1]` y `vision_tower.patch_embed.proj.weight` a `[1152, 2, 16, 16, 3]` para paridad de layout con MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base o en el LoRA.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento de multiples pasos y modo de pensamiento extendido (la model card menciona evaluaciones con `xhigh`, pero no detalla el mecanismo).
- Function calling y tool calling, con benchmarks especificos de BFCL v3.
- Capacidades de agente: el sufijo Pi-Agent y las etiquetas `harness-adapter` indican adaptacion para uso como agente dentro de harnesses.
- Capacidades de vision mediante la torre ViT de 27 bloques preservada en BF16.
- Decodificacion especulativa mediante el cabezal MTP incluido.
- Memoria n-gram PLE para recuperacion de patrones locales.
- Soporte de cuantizacion mixta nativa MLX en Apple Silicon.

## Casos de uso

- Agentes autonomos en macOS: el modelo puede ejecutarse en Apple Silicon con OXIL y actuar como agente con function calling y multiples pasos, aprovechando el LoRA Pi-Agent y el harness-adapter para integrarse en flujos de herramientas locales sin depender de la nube.
- Asistente de codigo local: con HumanEval+ reportado en 89,63%, es adecuado para autocompletado y generacion de codigo en entornos de desarrollo sobre equipos Apple, manteniendo los datos en local.
- Automatizacion de tool calling: el rendimiento de 90,75% en BFCL v3 lo hace viable para pipelines que requieren llamadas a funciones paralelas y multiples, como orquestacion de APIs internas.
- Analisis de documentos con vision: la torre ViT preservada permite procesar imagenes y capturas junto a texto, util para extraccion de informacion de documentos escaneados en flujos locales.
- Razonamiento cientifico asistido: el resultado de 88,38% en GPQA-Diamond (ajustado) sugiere utilidad en tareas de dominio cientifico con modo de pensamiento extendido, aunque requiere verificacion humana.
- Despliegue en portatiles con memoria unificada: al estar cuantizado en 4 bits con precision mixta, permite ejecutar un MoE de 35B en equipos Apple con memoria unificada limitada, habilitando prototipado e investigacion sin GPU dedicada.
- Servidor local de inferencia para equipos de desarrollo: mediante `oxil serve` se puede exponer el modelo como endpoint de generacion de texto para pruebas internas en redes locales.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los pesos `v4-Standard` fusionados en BF16 y evaluados en formato Q4K GGUF, no directamente a esta exportacion MLX 4-bit. Se presentan como referencia.

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA-Diamond | 175/198 (88,38%) | `xhigh`, recheck-adjusted; 171/198 estricto a 64K |
| HumanEval+ | 147/164 (89,63%) | — |
| BFCL v3 | 363/400 (90,75%) | paralelo y paralelo_multiple |

No se han publicado resultados de benchmarks especificos para la version MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 35,2 GB, por lo que se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos; el offload NVMe de la tabla PLE en OXIL puede reducir la huella en RAM a costa de latencia.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con soporte MLX; no esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en consumer: si, en equipos Apple con 48 GB o mas de memoria unificada (Mac Studio, MacBook Pro de gama alta); en configuraciones de 32 GB puede requerir offload de la tabla PLE.
- Opciones de despliegue: OXIL (`oxil serve`), mlx-lm, oMLX. Para otros entornos existen variantes GGUF y Basalt NVFP4 del mismo autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit | 35B (A3B) | no disponible | Apache-2.0 | MLX 4-bit, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | Apache-2.0 | safetensors BF16 |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF | 35B (A3B) | no disponible | Apache-2.0 | GGUF |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt | 35B (A3B) | no disponible | Apache-2.0 | NVFP4, NVIDIA Blackwell |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- El recuento de parametros no esta verificado por el autor y no debe inferirse tamano de pesos ni VRAM a partir del identificador.
- Los benchmarks publicados corresponden a la variante GGUF Q4K, no a esta exportacion MLX 4-bit; el rendimiento real puede diferir.
- La cuantizacion 4-bit en expertos introduce perdida de precision frente al modelo base en BF16.
- Existe una variante v4.2-Uncensored del mismo autor; esta ficha corresponde a la v4-Standard, sin que se detallen las diferencias de comportamiento.
- El modelo esta orientado a Apple Silicon; no es directamente ejecutable en GPU NVIDIA o AMD en este formato.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache-2.0, pero deben respetarse las atribuciones al modelo base y al LoRA.
- La dependencia de OXIL o mlx-lm restringe la portabilidad a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Variante MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Variante GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Variante Basalt NVFP4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Repositorio de benchmarks y scripts: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Documentacion V4: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/V4.md
