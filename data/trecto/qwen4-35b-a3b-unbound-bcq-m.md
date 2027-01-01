# Trecto/Qwen4-35B-A3B-Unbound-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-BCQ-M es una cuantización en formato BCQ-M (un formato propietario nativo para GPU AMD BC-250, distinto de GGUF) de nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura del modelo MoE Qwen4-35B-A3B. Lo publica el usuario Trecto dentro del proyecto PreonStar (`p36`), un runtime Vulkan orientado a la APU AMD BC-250 con 16 GB de memoria unificada. El objetivo es ejecutar un MoE de ~35B de parámetros totales con unos 3B activos en hardware de bajo coste, manteniendo 12,43 GiB residentes en memoria de GPU.

La ficha del repositorio declara el pipeline `image-text-to-text`, soporte multilingüe (en, zh, pt, es, ja, ko, ru, ar) y licencia Apache 2.0. Los pesos cuantizados ocupan 48,1 GB en el repositorio y el modelo base tiene 20.480.458.752 parámetros totales según los metadatos del Hub. Es relevante ahora porque demuestra una vía de cuantización específica para hardware AMD BC-250 con decodificación especulativa MTP integrada (hasta ~141 t/s de decodificación en 2K de contexto) y contexto seguro de hasta ~214K tokens con SealKV K2V2 en una BC-250 de 16 GB.

Advertencia importante: el modelo base es un fine-tune "uncensored" que, según su propia model card, sigue instrucciones dañinas que Qwen4-35B-A3B rechaza y no incluye capa de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con trunk de atención / GDN / hyper-connection / router y expertos enrutados por capa; incluye cabecera MTP |
| Parámetros totales | 20.480.458.752 (según metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | ~3B (según la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | Hasta ~214K tokens seguros en BC-250 de 16 GB con SealKV K2V2 (~160K con K4V2, ~131K con Q4/Q4 y MTP desactivado) |
| Tipos de cuantización | BCQ-M nativo (CSV/códigos XCOAL + escalas u8 por grupo + super-escalas f16 por fila); trunk en `q8r`/`q6r`; `lm_head` con 72.700 filas calientes en `q8r` y 175.620 frías en `nf4b`; PLE opcional en Q4 o Q8_0 (`ple_ngram_q8_0.gguf`); visión en `q6r` (338 MiB) o `q8r` (444 MiB) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 (del repositorio); el modelo base nokeepai/Qwen4-35B-A3B-Unbound incluye su propio NOTICE y condiciones de atribución |
| Formato de pesos | BCQ-M nativo (no GGUF): `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `experts/experts_00..39.safetensors`, `ple/ple_ngram*.gguf`, manifiesto `bcq.json` / `bcq.q8_0.json`; safetensors para proyección de visión |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un transformer de mezcla de expertos con expertos enrutados por capa y un trunk que combina atención, capas GDN (atención lineal/gated) y hyper-connections con router. El fine-tune Unbound v1.3, obra de nokeep labs, modifica la conducta de seguridad del modelo original (elimina las negativas a instrucciones dañinas) y sustituye el `lm_head` por uno propio con corrección multilingüe. No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF/DPO en la información proporcionada.

La cuantización BCQ-M es la innovación central: codifica los expertos ruteados como códigos XCOAL con escalas de grupo u8 y super-escalas de fila f16, usa un trunk en `q8r`/`q6r`, una tabla de embeddings (PLE) mapeada en host en Q4 o Q8_0 y un `lm_head` con partición caliente/fría (72.700 filas `q8r` + 175.620 filas `nf4b`, elegidas por masa de eval6 y corpus Wikipedia en 20 idiomas). Incluye decodificación especulativa MTP (los 31 tensores MTP son idénticos a los del Qwen4 oficial de 2026-12-07) y soporte de cuantización KV SealKV (K2V2, K4V2). La evaluación eval6 contra el profesor BF16 reporta una PPL agregada de 2,283 (BF16: 2,278), KL de 0,0419 y top-1 del 94,41 % sobre 47.398 tokens de asistente.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Razonamiento, matemáticas y generación de código: la evaluación eval6 cubre los dominios `tools`, `agentic_code`, `math` y `chat`.
- Soporte de tool calling / function calling, con dominio específico evaluado (`tools`, top-1 97,49 %).
- Uso en modo agente con razonamiento multi-paso (dominio `agentic_code`, top-1 94,00 %).
- Entrada de imagen (pipeline `image-text-to-text`) mediante proyección de visión BCQ-native en `q6r` o `q8r`, compatible también con mmproj GGUF.
- Decodificación especulativa MTP integrada (draft 5 / margin 1,0) para aumentar throughput.
- Cuantización de caché KV configurable (SealKV K4V2 / K2V2) para maximizar la ventana de contexto en 16 GB.
- Capacidad "sin censura": el modelo sigue instrucciones que el Qwen4 original rechaza, sin capa de seguridad añadida.

## Casos de uso

- Atención al cliente multilingüe: conversaciones multi-turno en español, inglés, chino, portugués, ruso, árabe y japonés con hasta ~131K–214K tokens de contexto según configuración KV, lo que permite historial extenso sin truncar.
- Generación de código en producción: el soporte de tool calling y el alto top-1 en `agentic_code` (94,00 %) lo hacen adecuado para pipelines de asistencia de código o integración en CI/CD, siempre que se añada moderación propia.
- Agentes autónomos de varias etapas: las capacidades de function calling y reasoning permiten orquestar flujos con llamadas a herramientas en entornos de bajo presupuesto sobre BC-250.
- Razonamiento matemático y análisis: el dominio `math` obtiene top-1 del 96,19 % frente al profesor BF16, útil para asistencia analítica interna.
- Procesamiento de documentos con imagen: la entrada de visión (`q6r`, 338 MiB) permite OCR, extracción de tablas o descripción de capturas en pipelines documentales.
- Prototipado y experimentación en hardware económico: 12,43 GiB residentes y 99–141 t/s de decodificación en una APU BC-250 lo hacen viable para entornos de I+D donde no hay GPU dedicada.
- Inferencia aislada en local con requisitos de privacidad: al ejecutarse con PreonStar/Vulkan sobre una máquina BC-250, no exige hardware NVIDIA ni servicios en la nube.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de asistente, profesor BF16 de Unbound, top-4096, evaluador Torch `bcq_eval6.py`, sin cuantización KV):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Referencia de la comprobación GPTQ: KLD 0,1167 y top-1 del 89,3 %. Las métricas eval6 medidas sobre el runtime `p36` no están disponibles para este build (en el modelo base dieron 0,0539 frente a 0,0531 en Torch).

Velocidad de decodificación en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 2026-12-17):

| Configuración | Throughput BCQ-M |
|---|---:|
| MTP desactivado | 99,2–100,4 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9–141,2 t/s |

Las cifras de BCQ-S v3.0 (146,5–148,4 t/s con MTP) provienen de un build anterior de PreonStar (`2dd0e50`) y no son directamente comparables.

## Requisitos de hardware

- VRAM / memoria de GPU: 12,43 GiB residentes en formato BCQ-M; opcionalmente 20,27 GiB de mmap en host para la tabla PLE en Q8_0.
- Hardware principal: GPU AMD BC-250 con 16 GB (configuración de referencia). No hay datos de ejecución en GPUs NVIDIA o en otras tarjetas AMD.
- Cabe en GPU de consumo AMD basada en BC-250; el formato BCQ-M solo se ejecuta en PreonStar (`p36`), por lo que no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: `p36-server` con Vulkan (requiere PreonStar commit `4882b3d` o superior para la cabecera "bucketed" y `9c7d94e` o superior para PLE Q8_0); flag `--vision` para proyección de imagen; `--mtp-draft`/`--mtp-margin` para decodificación especulativa; `--seed` y `-c 65536` para contexto.
- Latencia y throughput: ~99–100 t/s de decodificación sin MTP y ~140–141 t/s con MTP en contexto 2K sobre BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware / runtime |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ-M (esta ficha) | 20,48B totales (metadatos), ~3B activos según nomenclatura | ~131K–214K en BC-250 según KV y MTP | BCQ-M nativo (no GGUF) | Apache 2.0 | AMD BC-250 16 GB, PreonStar `p36` |
| Trecto/Qwen4-35B-A3B-BCQ-M | ~35B-A3B (mismo MoE base, Qwen4 sin fine-tune Unbound) | No disponible | BCQ-M nativo | Apache 2.0 | AMD BC-250 16 GB, PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound (modelo base) | ~35B-A3B | No disponible | Safetensors/BF16 | No disponible en la información | GPU con >70 GB o cuantización |
| Qwen4-35B-A3B (oficial, inferido del nombre) | 35B-A3B | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados comparativos con Llama 3, Mixtral u otros MoE de tamano similar en la información disponible.

## Limitaciones y advertencias

- El modelo base es un fine-tune sin censura: sigue instrucciones dañinas que Qwen4-35B-A3B rechaza. La model card advierte explícitamente de no exponerlo a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación inherente a modelos cuantizados y a fine-tunes que modifican la distribución de seguridad; la cuantización BCQ-M introduce una pequeña deriva (KL 0,0419 frente al BF16).
- El formato BCQ-M solo es ejecutable en PreonStar (`p36`) con Vulkan y, según la model card, en AMD BC-250; no hay compatibilidad declarada con llama.cpp, Ollama, vLLM ni TGI.
- La evaluación eval6 sobre el runtime `p36` no está medida en este build, por lo que el rendimiento en inferencia real puede diferir del evaluador Torch.
- Requiere commits mínimos de PreonStar (`4882b3d` para la cabecera bucketizada, `9c7d94e` para PLE Q8_0); builds anteriores no cargan estos pesos correctamente.
- La cabecera multilingüe (`lm_head`) no se validó en este build: las filas calientes se eligieron en Qwen4 base, no en Unbound; la comprobación de calidad multilingüe está pendiente.
- Licencia Apache 2.0 en el repositorio, pero el modelo base nokeepai/Qwen4-35B-A3B-Unbound incluye su propio NOTICE y condiciones de atribución que deben respetarse.
- La cuantización KV SealKV (K2V2/K4V2) que permite las ventanas de ~160K–214K está declarada en la model card como "contexto seguro" en BC-250 de 16 GB; fuera de esa combinación de hardware y KV, la ventana disponible será menor.
- El proyecto tiene baja adopción (365 descargas, 0 likes) y una única fuente de benchmarks, sin evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ-M
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del fine-tune: https://nokeep.ai
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Repositorio BCQ-M de referencia del mismo autor: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
