# Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-2.0-BCQ-M es una cuantizacion en formato nativo BCQ-M (no GGUF) del fine-tune sin censura nokeepai/Qwen4-35B-A3B-Unbound v2.0, publicado por el usuario Trecto. El modelo base es un MoE de Qwen4-35B-A3B con 20.480.458.752 parametros en los pesos completos (metadatos del Hub) y arquitectura mixta multimodal (pipeline image-text-to-text). La cuantizacion emplea el formato propietario BCQ-M en su nivel "medium", disenado especificamente para la GPU AMD BC-250 y ejecutable unicamente en el runtime PreonStar (p36).

El pack ocupa 12,43 GiB en GPU RAM residente con aproximadamente 2,84 bits por peso (bpw) en los expertos enrutados, lo que permite desplegar el modelo completo en una GPU consumer BC-250 de 16 GB con contexto seguro de entre 131K y 214K tokens segun la configuracion de SealKV. Es relevante ahora porque demuestra inferencia de un MoE multimodal de ~20B de parametros en hardware AMD de gama baja mediante un formato de pesos especializado, con velocidades de decodificacion de ~99 t/s y hasta ~158 t/s activando decodificacion especulativa MTP.

El modelo mantiene las capacidades multilingues del base (ingles, chino, portugues, espanol, japones, coreano, ruso, arabe) bajo licencia Apache-2.0, y su principal proposito es ofrecer una version sin capa de seguridad del modelo Qwen4 para entornos controlados con moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (pipeline image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (metadatos del Hub) |
| Parametros activos | no disponible (modelo MoE denominado A3B, dato de activos exacto no publicado) |
| Longitud de contexto | ~160K con SealKV K4V2; ~214K con K2V2; ~131K con KV Q4/Q4 (MTP off) en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ-M nativo (~2,84 bpw en expertos enrutados), PLE q4 y q8_0 opcional, vision q6r / q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingue) |
| Licencia | Apache-2.0 (ver NOTICE del modelo base) |
| Formato de pesos | BCQ-M nativo (safetensors para expertos, trunk, head, mtp; PLE en .bin y .gguf; vision en safetensors); NO es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Unbound es un MoE multimodal de la familia Qwen4; esta version concreta es la cuantizacion BCQ-M de la entrega v2.0 de nokeepai, reconstruida por nokeep a partir de Qwen/Qwen4-35B-A3B (23 de 33 shards difieren respecto a la version anterior, incluido el lm_head reentrenado). La cuantizacion BCQ-M se genero con bcq-quant (preset bcq-m, build v4b-bcqm-u8-hb995ml995, commit base 1995ec91, tag v2.0) a 2,836164 bpw con escalas u8, lambda 0,60, alfa 0,70 y GPTQ con batch size 2; el lm_head usa un esquema bucketed con 72.700 filas calidas en q8r y 175.620 filas frias en nf4b.

Los componentes `embed_tokens`, `mtp.safetensors`, la torre de vision y las tablas PLE son identicos a la version anterior (1.4). El modelo no incorpora capa de seguridad; conserva el comportamiento del fine-tune sin censura Unbound. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El soporte de vision es opcional mediante un mmproj separado (q6r de 338 MiB o q8r de 444 MiB) y el PLE opcional q8_0 ocupa 20,27 GiB en mmap de host. La decodificacion especulativa MTP (draft 5, margin 1.0) esta soportada.

## Capacidades

- Generacion de texto conversacional multi-turno en regimen de chat (`conversational`).
- Comprension de imagen y texto (pipeline image-text-to-text) con mmproj opcional.
- Razonamiento y generacion general gracias a las capacidades heredadas de Qwen4-35B-A3B (sin datos de benchmarks especificos del fine-tune).
- Multilingue: ingles, chino, portugues, espanol, japones, coreano, ruso y arabe.
- Contexto largo extensible hasta ~214K tokens en configuraciones SealKV.
- Decodificacion especulativa MTP integrada (`mtp.safetensors`) para acelerar la generacion.
- Modo "uncensored": responde a instrucciones que el Qwen4 original rechaza, sin capa de seguridad añadida.
- Soporte de cuantizacion selectiva de cabezas de atencion (`bucketed head`) y PLE en dos precisiones.
- No se mencionan en la informacion disponible capacidades de tool calling, function calling, agentes ni modos de razonamiento explicito ("think" u otros).

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo responde a peticiones rechazadas por el base, lo que permite estudiar jailbreaks, sesgos y comportamiento sin filtros en entornos aislados y con moderacion downstream propia.
- Despliegue en hardware AMD BC-250 de bajo coste: con 12,43 GiB de VRAM residente y ~99-158 t/s de decodificacion, es adecuado para servir un MoE de ~20B en GPUs consumer de 16 GB mediante PreonStar con Vulkan.
- Procesamiento de documentos largos e imagenes: el contexto de ~160K-214K tokens (con SealKV) y la torre de vision opcional permiten analizar contratos, informes o capturas en una sola pasada.
- Generacion de texto multilingue: cubre ocho idiomas (en, zh, pt, es, ja, ko, ru, ar), util para traduccion y asistencia en mercados hispanohablantes, asiaticos y de Oriente Medio.
- Baterias de evaluacion local ("board pass@1" con qa/gen reportados en 1.0): util para validar pipelines de inferencia y comparar cuantizaciones sin depender de la nube.
- Prototipado de asistentes conversacionales con imagen: usando el mmproj q6r (338 MiB, codificacion de imagen ~2x mas rapida que GGUF) en flujos internos con moderacion propia.
- Benchmarking de cuantizacion: comparar la fidelidad de BCQ-M frente al BF16 teacher (KL 0,0405 en turnos de asistente) para estudios de compresion de pesos.

## Benchmarks y rendimiento

Resultados publicados frente al teacher BF16 de Unbound 2.0 (eval6, tokens de turno de asistente, top-4096):

| Metrica | Valor |
|---|---|
| KL en turnos de asistente | 0,0405 (top-1 94,15 %, top-5 99,88 %) |
| Promedio de 6 dominios (torch) | KL 0,2445, top-1 88,71 %, top-5 98,11 % |
| p36-perplexity en dispositivo (KV Q8/Q4, PLE Q8_0) | KL 0,2557, top-1 88,62 %, PPL 10,29 ± 0,12 |
| Verificacion GPTQ | KLD 0,1094, top-1 89,5 % |
| Board pass@1 | qa 1.0 / gen 1.0, 0 bucles |

Rendimiento en AMD BC-250 (p36-bench, contexto 2K, 128 tokens, PreonStar b329f43, PLE Q8_0, 2026-12-21):

| Metrica | Valor |
|---|---|
| Prefill | 893-991 t/s |
| Decode (MTP off) | 99,1 / 99,8 t/s |
| Decode (MTP draft 5, margin 1.0) | 157,1 / 158,0 t/s |
| Tiempo de carga | 18,5 s |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en GPU para el modelo cuantizado BCQ-M; el PLE q8_0 opcional anade 20,27 GiB en mmap de host (RAM de sistema).
- GPU objetivo: AMD BC-250 (16 GB) es el diseno de referencia, con backend Vulkan y runtime PreonStar.
- Vision opcional: mmproj q6r 338 MiB o q8r 444 MiB.
- Opciones de despliegue: unicamente PreonStar (`p36-server`) con Vulkan; el formato BCQ-M no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es GGUF). Requiere PreonStar commit `4882b3d`+ para cabezas bucketed y `9c7d94e`+ para PLE Q8_0 opcional.
- Latencia y throughput medidos en BC-250: prefill 893-991 t/s, decode ~99-100 t/s sin MTP y ~157-158 t/s con MTP (draft 5, margin 1.0); carga ~18,5 s.
- Contexto seguro en 16 GB: ~160K (SealKV K4V2), ~214K (K2V2), ~131K (KV Q4/Q4, MTP off).
- No se dispone de datos sobre vRAM en otras GPU (A100, H100, RTX 4090) ni de soporte CUDA/ROCm documentado; la implementacion registrada es Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | 20.480.458.752 (pesos completos); MoE A3B | ~131K-214K en BC-250 | KL 0,0405 assistant-turn; ~99-158 t/s decode en BC-250 | Apache-2.0 | Solo PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound (base, BF16) | MoE A3B | no disponible | teacher de referencia (fidelidad 94,15 % top-1 de la cuantizacion) | Apache-2.0 | HF, pesos BF16 |
| Qwen/Qwen4-35B-A3B | MoE A3B | no disponible | modelo original de Qwen | Apache-2.0 | HF |
| Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M | similar (BCQ-M) | similar | fidelidad inferior a 2.0 (teacher reconstruido) | Apache-2.0 | Solo PreonStar |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el Qwen4 original rechaza; no debe exponerse a usuarios finales sin moderacion propia.
- Solo ejecutable en PreonStar (formato BCQ-M nativo); no hay soporte GGUF, llama.cpp, vLLM, Ollama ni TGI documentado.
- Disenado y medido para la GPU AMD BC-250 (16 GB); rendimiento en otras GPU no disponible.
- Compatibilidad dependiente de versiones concretas de PreonStar (commits `4882b3d`+ y `9c7d94e`+), lo que impone restricciones de actualizacion.
- Contexto efectivo variable segun esquema SealKV y KV; no es un contexto fijo universal.
- Riesgo de alucinacion y sesgos propios del base Qwen4 y del fine-tune sin censura; no hay auditorias publicadas en la informacion disponible.
- Licencia Apache-2.0: uso comercial permitido, pero aplican los terminos de atribucion del NOTICE de nokeepai.
- Solo 247 descargas y 0 likes en el Hub, con actualizacion reciente (2026-12-28): madurez de comunidad muy limitada.
- Datos de entrenamiento del fine-tune (tokens, dataset, RLHF/DPO) no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PreonStar (runtime): https://github.com/Trecto34/PreonStar
- bcq-quant (cuantizador): https://github.com/Trecto34/bcq-quant
- Issues: https://github.com/Trecto34/bcq-quant/issues
- Coleccion BCQ-M: https://huggingface.co/collections/Trecto/preonstar-bcq-m-quants-6b29915a58ce9498f6423164
- Version anterior 1.4: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Version anterior 1.3: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Version BCQ 1.3: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Autor del fine-tune: https://nokeep.ai
