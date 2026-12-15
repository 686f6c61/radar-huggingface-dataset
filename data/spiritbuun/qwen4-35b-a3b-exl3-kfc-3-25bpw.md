# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.25bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, desarrollado por el usuario spiritbuun. La cuantizacion emplea la tecnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina BlockLDLQ bidireccional con asignacion fraccionaria globalmente optima de bits por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}), calibracion logit-KL con `svh` de coste cero, una tabla PLE `ng8` residente en RAM de host y una cabeza MTP de decodificacion especulativa destilada on-policy.

El modelo esta pensado para inferencia en GPUs de consumo con un presupuesto de VRAM reducido: la cuantizacion a 3,25 bits por peso (bpw) ocupa 13,86 GiB de VRAM en el decodificador de texto y el `lm_head`, o 15,88 GiB incluyendo el codificador visual BF16, los embeddings BF16 y la cabeza MTP. Segun la model card, supera a cuantizaciones EXL3, EXLR8, REXL3, FITQ y TurboQuant existentes en aproximadamente 0,5-0,8 bpw, y empata con cuantizaciones GGUF dinamicas de Unsloth (UD-Q4_K_M / UD-Q4_K_XL) usando entre 6,3 y 7,3 GiB menos de VRAM.

Es relevante ahora porque permite desplegar un modelo MoE de 35B con capacidades multimodales (vision), decodificacion especulativa MTP y una tabla PLE de 20,80 GB en RAM de host, todo ello en GPUs de 16 GB de VRAM, algo que las cuantizaciones convencionales de 4 bits no permiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer, con tabla PLE `ng8` y cabeza MTP |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo base |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-KFC a 3,25 bpw, con expertos MoE de bits mixtos (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}) y `lm_head` a K=8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, tensores trellis `mul1`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parametros totales y 3B activos. La cuantizacion EXL3-KFC introduce varias innovaciones tecnicas: BlockLDLQ bidireccional con Kronecker-Fisher, asignacion fraccionaria de bits por experto (incluyendo valores semienteros 2,5 y 3,5), calibracion logit-KL con `svh` de coste cero, una tabla PLE `ng8` sin perdida de 20,80 GB que permanece en RAM de host (coste cero de VRAM) y una cabeza MTP de decodificacion especulativa destilada on-policy de 254 MiB.

Los pesos cuantizados usan tensores trellis EXL3 `mul1` estandar con `K` mixto por experto y expertos MoE de medio bit. El `lm_head` se mantiene a K=8 (`hK8`), los `embed_tokens` y el codificador visual `model.visual` se conservan en BF16. La model card no proporciona datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas (heredados del modelo base Qwen4-35B-A3B; no se detallan en la model card).
- Capacidad multimodal: incluye codificador visual `model.visual` en BF16.
- Decodificacion especulativa mediante cabeza MTP destilada on-policy (`--spec-type draft-mtp` en `buun-llama-cpp`).
- Tabla PLE `ng8` sin perdida para embeddings n-grama residentes en RAM de host.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el modelo cabe en 15,88 GiB de VRAM completos (13,86 GiB de nucleo) gracias a la cuantizacion a 3,25 bpw con expertos de bits mixtos, permitiendo ejecutar un MoE de 35B en tarjetas como RTX 4080/4090 o RTX 5080.
- Asistente conversacional multimodal: el codificador visual BF16 permite procesar imagenes junto con texto en tareas de descripcion, VQA o extraccion de informacion de documentos.
- Generacion de codigo con decodificacion especulativa: la cabeza MTP destilada acelera la generacion autoregresiva en `buun-llama-cpp`, reduciendo la latencia en tareas de autocompletado y generacion de codigo.
- Servidor de inferencia local con `llama-server`: el quickstart documenta un despliegue con `-ngl 99 -fa on --spec-type draft-mtp` en el puerto 8080, adecuado para entornos de desarrollo o prototipado.
- Evaluacion de calidad de cuantizaciones: la model card reporta metricas KLD (mediana 0,011656, media 0,04449) y flips de alta confianza (0,109% para p>=0,90) sobre 286.580 tokens en 7 dominios, lo que lo hace util como referencia para comparar tecnicas de cuantizacion.
- Investigacion en compresion de modelos MoE: la asignacion fraccionaria de bits por experto y la calibracion Kronecker-Fisher son tecnicas reproducibles para estudiar el compromiso entre VRAM y fidelidad de logits.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluacion sobre `sealed_v3_140` (140 documentos en held-out x 2.048 tokens = 286.580 tokens en 7 dominios), comparando con cuantizaciones de la comunidad. No se proporcionan benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base.

| Metrica | EXL3-KFC-3.25 (este repo) | Referencia comparada | Diferencia |
|---|---|---|---|
| KLD mediana | 0,011656 | EXLR8-3.50: 0,014483 | 24% mejor con 1,72 GiB menos |
| KLD mediana | 0,011656 | SAGE-REXL3-3.89 | Mejor con 2,52 GiB menos |
| KLD mediana | 0,011656 | Mia-v2-24GB | Empate con menos VRAM |
| KLD mediana | 0,011656 | YTan-TQT | Empate con menos VRAM |
| VRAM nucleo | 13,86 GiB | EXLR8-3.50: 15,58 GiB | -1,72 GiB |
| VRAM nucleo | 13,86 GiB | UD-IQ4_NL: 19,27 GiB | -5,41 GiB |
| Flips p>=0,90 | 0,109% | EXLR8-3.50: no disponible | no disponible |
| KLD media | 0,04449 | EXLR8-3.50: no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 13,86 GiB para el nucleo (decodificador de 40 capas + `lm_head`); 15,88 GiB completos incluyendo embeddings BF16, codificador visual BF16 y cabeza MTP de 254 MiB.
- RAM de host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB) que se mantiene fuera de la GPU.
- GPU recomendadas: tarjetas con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5080, A100, H100). Cabe en consumer GPU de 16 GB.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con soporte nativo de MTP y expertos de bits mixtos), `REXL3`. ExLlamaV3 estandar (v1.7.4) requiere anadir dispatch `MultiLinear` con `K` mixto por experto en `BlockSparseMLP` para cargar estos pesos a plena velocidad. TabbyAPI no soporta de forma nativa los expertos de bits mixtos.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP puede reducir la latencia, pero no se reportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM nucleo | KLD mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL3-KFC-3.25 (este repo) | 35B MoE (3B activos) | 13,86 GiB | 0,011656 | apache-2.0 | Hugging Face |
| EXL3-KFC-3.00 | 35B MoE (3B activos) | 12,72 GiB | 0,014517 | apache-2.0 | Hugging Face |
| EXL3-KFC-3.50 | 35B MoE (3B activos) | 14,86 GiB | 0,009935 | apache-2.0 | Hugging Face |
| EXLR8-3.50 | 35B MoE (3B activos) | 15,58 GiB | 0,014483 | no disponible | Hugging Face |
| SAGE-REXL3-3.89 | 35B MoE (3B activos) | 16,38 GiB | no disponible | no disponible | Hugging Face |
| UD-IQ4_NL (Unsloth) | 35B MoE (3B activos) | 19,27 GiB | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser una cuantizacion del modelo base Qwen4-35B-A3B, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada. La cuantizacion introduce una KLD mediana de 0,011656 y un 0,109% de flips de alta confianza (p>=0,90), lo que implica una pequena deriva respecto al modelo BF16.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Compatibilidad de motor: los pesos usan `K` mixto por experto y expertos MoE de medio bit (2,5 y 3,5). No cargan de forma nativa en ExLlamaV3 estandar sin el dispatch `MultiLinear` en `BlockSparseMLP`; se recomienda `buun-llama-cpp` o `REXL3`. TabbyAPI no es compatible de forma nativa.
- Requiere aproximadamente 21 GiB de RAM de host adicionales para la tabla PLE `ng8`; sin esa RAM el modelo no funciona correctamente.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 35B/3B procede del nombre del modelo base.
- Fecha de creacion del repositorio: 2026-12-15. Descargas y likes: 0 en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor REXL3: https://github.com/REXL3/REXL3
