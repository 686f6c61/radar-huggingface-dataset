# Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.4-BCQ-M es una cuantizacion en formato BCQ-M (mediano) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.4, un ajuste fino sin censura de Qwen4-35B-A3B. Lo publica el usuario Trecto en Hugging Face y esta pensado para ejecutarse en la GPU AMD BC-250 (arquitectura RDNA2 de consola) mediante el runtime PreonStar (`p36`) sobre Vulkan.

El modelo base es un transformer MoE (Mezcla de Expertos) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion BCQ-M reduce el peso residente en GPU a 12.43 GiB, lo que permite ejecutar el modelo con contexto de hasta ~131K–214K tokens en una BC-250 de 16 GB de RAM unificada. Ademas, incorpora un decodificador MTP (Multi-Token Prediction) opcional que eleva el throughput de decodificacion de 99.3 t/s a 154.2 t/s.

Su relevancia actual radica en que demuestra que un modelo MoE de 35B puede desplegarse en hardware de consumo atipico (BC-250) con cuantizacion especifica para Vulkan y manteniendo una fidelidad alta respecto al profesor BF16 (KL de 0.0448 en tokens de asistente). Es, sin embargo, un formato propietario del runtime PreonStar, no GGUF estandar, y el modelo base carece de capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos) con atencion GDN, hyper-connection y router; cabezal MTP opcional |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | ~131K con cuantizacion Q4/Q4 (MTP off) en BC-250 de 16 GB; ~160K con SealKV K4V2; ~214K con K2V2 |
| Tipos de cuantizacion | BCQ-M nativo (no GGUF): XCOAL en expertos, q8r/q6r en trunk, lm_head con 72.700 filas calientes q8r + 175.620 filas frias nf4b; PLE en q4 o Q8_0 opcional |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 (con NOTICE de atribucion de nokeep) |
| Formato de pesos | safetensors (trunk, head, experts por capa, mtp), bin (PLE q4), gguf (PLE Q8_0); manifiesto bcq.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Emplea atencion GDN (Gated Delta Network, una variante de atencion lineal), hyper-connection y router, segun los nombres de ficheros del trunk (`attention / GDN / hyper-connection / router trunk`). El modelo base de nokeep es un ajuste fino sin censura ("uncensored") de Qwen4-35B-A3B, con datos de entrenamiento no disponibles en la informacion proporcionada.

La cuantizacion BCQ-M es obra de Trecto: un formato de pesos especifico para el runtime PreonStar (`p36`) sobre Vulkan. Los expertos enrutados se cuantizan con codigos XCOAL, escalas de grupo u8 y super-escalas f16 por fila (`expert_table`). El trunk usa q8r/q6r. El `lm_head` se particiona en cabezal "bucketed": 72.700 filas calientes en q8r y 175.620 filas frias en nf4b, con permutacion `lm_head_perm`. La tabla PLE (n-gram Positional/Lexical Embedding) puede ir en q4 (10.13 GiB, mmap en host) o Q8_0 (20.27 GiB). Incluye un cabezal draft MTP opcional (259.7 MiB) para decodificacion especulativa.

La fidelidad respecto al profesor BF16 es alta: en el evaluador Torch `bcq_eval6.py` (sin cuantizacion KV en runtime), la KL global sobre tokens de asistente es 0.0448 con top-1 del 94.37%; por dominios: tools KL 0.0162 (top-1 97.74%), agentic_code 0.0351 (94.13%), math 0.0458 (95.99%) y chat 0.0587 (92.04%). Como referencia, el chequeo GPTQ obtiene 0.1267 KLD y 89.0% top-1.

## Capacidades

- Generacion de texto conversacional multi-turno en 8 idiomas (en, zh, pt, es, ja, ko, ru, ar) y capacidad multilingue.
- Vision: el modelo base tiene pipeline `image-text-to-text`; el modulo de vision BCQ se descarga aparte (`mmproj-Qwen4-35B-A3B-q6r.safetensors` de 338 MiB o q8r de 444 MiB, ~2x mas rapido en codificacion de imagen que el GGUF de 586 MiB).
- Razonamiento, codigo agentico y matematicas: el evaluador cubre dominios `tools`, `agentic_code`, `math` y `chat`.
- Tool calling / function calling: dominio `tools` evaluado con top-1 97.74% frente al profesor BF16.
- Razonamiento multi-paso / agentic: dominio `agentic_code` con top-1 94.13%.
- Decodificacion especulativa con cabezal MTP opcional (draft 5, margin 1.0) para acelerar generacion.
- El modelo base es "uncensored": sigue instrucciones que el Qwen4-35B-A3B estandar rechaza, sin capa de seguridad anadida.

## Casos de uso

- Despliegue local en AMD BC-250: el modelo esta optimizado para esta GPU concreta (12.43 GiB residentes) con PreonStar sobre Vulkan; permite servir chat con contexto de ~131K–214K tokens en 16 GB de RAM unificada.
- Asistente de codigo agentico en local: el dominio `agentic_code` mantiene top-1 94.13% frente al BF16 y soporta tool calling, por lo que puede integrarse en un servidor local (`p36-server`) para automatizar tareas multi-paso sobre repositorios.
- Atencion al cliente multiidioma: cubre en, zh, pt, es, ja, ko, ru y ar con contexto de 131K tokens o mas, suficiente para conversaciones largas y documentos extensos sin truncar.
- Procesamiento de documentos con imagenes: el modulo de vision BCQ permite pasar capturas y diagramas junto con texto; la codificacion q6r es ~2x mas rapida que el GGUF equivalente, util en pipelines de OCR-asistido o analisis de pantallas.
- Razonamiento matematico asistido: dominio `math` con top-1 95.99% y KL 0.0458 frente al BF16, apto para resolver problemas algebraicos o de calculo en un entorno sin conexion.
- Investigacion sobre cuantizacion MoE: los datos de eval6 (PPL, KL, top-1, top-5 por dominio) y la comparacion con GPTQ (0.1267 KLD) sirven como referencia para estudiar tecnicas de cuantizacion post-entrenamiento en arquitecturas MoE.
- Experimentacion con decodificacion especulativa: el cabezal MTP incluido permite medir el impacto de la prediccion multi-token (99.3 t/s a 154.2 t/s en BC-250) en entornos controlados.

## Benchmarks y rendimiento

Evaluacion `eval6` (tokens de turno de asistente, profesor BF16 de Unbound 1.4, top-4096), generada con el evaluador Torch `bcq_eval6.py` sin cuantizacion KV en runtime:

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1.465 | 1,464 | 0,0162 | 97,74 % | 99,98 % |
| agentic_code | 10.013 | 2,481 | 2,487 | 0,0351 | 94,13 % | 99,78 % |
| math | 14.916 | 1,874 | 1,855 | 0,0458 | 95,99 % | 99,91 % |
| chat | 17.080 | 3,256 | 3,265 | 0,0587 | 92,04 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,359 | 2,355 | 0,0448 | 94,37 % | 99,86 % |

Referencia GPTQ: 0,1267 KLD, 89,0% top-1.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `393480d`, PLE Q8_0, 2026-12-19):

| Metrica | Valor |
|---|---:|
| Decode MTP off | 99,3 t/s |
| Decode MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 154,2 t/s |
| Prefill (2K) | 904 t/s |

No medido en esta build: eval6 sobre el runtime `p36`, pass@1 y la comprobacion de cabezal multilingue.

## Requisitos de hardware

- GPU RAM residente: 12.43 GiB en BCQ-M.
- GPU objetivo: AMD BC-250 (16 GB de RAM unificada) con Vulkan; es el hardware para el que se disena el formato.
- Contexto seguro en BC-250 de 16 GB: ~131K con cuantizacion Q4/Q4 (MTP off), ~160K con SealKV K4V2, ~214K con K2V2.
- Modulo de vision opcional: 338 MiB (q6r) o 444 MiB (q8r), descargable una sola vez y reutilizable entre modelos Qwen4 BCQ/BCQ-M.
- PLE Q8_0 opcional: 20.27 GiB mmap en host (frente a los 10.13 GiB del PLE q4 por defecto).
- No cabe en GPU consumer NVIDIA estandar porque el formato BCQ-M solo lo ejecuta PreonStar (`p36`), no llama.cpp, vLLM, Ollama ni TGI.
- Opciones de despliegue: `p36-server --vulkan` con la build minima de PreonStar `4882b3d`+ (cabezal bucketed) o `9c7d94e`+ (PLE Q8_0).
- Latencia / throughput medidos: decode 99.3 t/s (MTP off) y 154.2 t/s (MTP on); prefill 904 t/s a contexto 2K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.4-BCQ-M | 20.480.458.752 (Hub); base 35B-A3B MoE | ~131K–214K en BC-250 16 GB | Apache 2.0 | Solo PreonStar (`p36`) sobre Vulkan; 668 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | 35B MoE, 3B activos (base) | no disponible | Apache 2.0 | Modelo base sin cuantizar; referencia BF16 |
| Trecto/Qwen4-35B-A3B-BCQ-M (version 1.3) | Cuantizacion BCQ-M de la 1.3 | no disponible | Apache 2.0 | PreonStar; decode medido 99.2–100.4 / 139.9–141.2 t/s con PreonStar `b329f43` |
| Qwen4-35B-A3B estandar (sin Unbound) | 35B MoE, 3B activos | no disponible | Apache 2.0 | Incluye capa de seguridad que rechaza instrucciones daninas |

Nota: no se dispone de datos de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que el Qwen4-35B-A3B estandar rechaza, sin capa de seguridad; no exponer directamente a usuarios finales sin moderacion propia, segun aviso de la model card original.
- Formato no estandar: BCQ-M solo se ejecuta en PreonStar (`p36`) sobre Vulkan; requiere commits minimos `4882b3d`+ o `9c7d94e`+. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Requiere hardware AMD BC-250 o similar con Vulkan; no hay soporte documentado para CUDA ni Metal.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de factibilidad o hallucination rate.
- El modelo base es un fine-tune sin censura con datos de entrenamiento no disponibles; posibles sesgos no documentados.
- El contexto se degrada al crecer: el limite seguro depende de la cuantizacion KV elegida (SealKV K4V2, K2V2, Q4/Q4) y del hardware (16 GB en BC-250).
- La evaluacion de fidelidad (`eval6`) se ha hecho solo con el evaluador Torch, no sobre el runtime `p36`; no hay pass@1 ni verificacion de cabezal multilingue medidas.
- Licencia Apache 2.0 con NOTICE de nokeep que impone terminos de atribucion; permitido uso comercial si se respeta el NOTICE.
- El modulo de vision BCQ requiere una build de PreonStar con soporte de vision BCQ (el mmproj GGUF tambien funciona).

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del base: https://nokeep.ai
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Cuantizacion previa (1.3): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
