# NotSoCompany/notsosafety-text-base

## Resumen

NotSoSafety text, base (`v0.11-preview`) es un encoder multilingüe de moderación de contenido desarrollado por NotSoCompany, construido sobre `jhu-clsp/mmBERT-base`. Resuelve un problema concreto: clasificar texto potencialmente dañino en 19 etiquetas calibradas y, en la misma pasada, censurar 17 idiomas en 11 tipos de span (profanidad, insultos, PII, etc.), todo en CPU sin GPU.

El modelo tiene 307M parámetros totales (110M no-embedding) y hereda una ventana de contexto nativa de 8.192 tokens del encoder base, con chunking por ventanas solapadas para textos largos. Su principal atractivo es la eficiencia: `14,31 ms` de latencia p50 en 2 hilos de CPU con ONNX int8, unos `68` escaneos por segundo y `0 GB` de VRAM.

Es relevante ahora porque compite en AUROC medio (`0,8861`) con modelos guard de 1-8B servidos en GPU, superando a `Qwen3Guard-Gen-8B` (`0,8606`) y `Llama-Guard-3-1B` (`0,8204`), con licencia Apache-2.0 y entrenamiento clean-room sobre datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base), clasificacion multi-etiqueta + cabeza de spans |
| Parametros totales | 306.983.462 (~307M; 110M no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; chunking por ventanas solapadas para textos largos |
| Tipos de cuantizacion | FP32, FP16, INT8 (weight-only, ONNX) |
| Idiomas soportados | 17: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi |
| Licencia | Apache-2.0 (pesos, loader y umbrales); encoder base MIT |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |
| Pipeline | text-classification |
| Etiquetas de salida | 19 etiquetas de moderacion + 11 tipos de span de censura |
| Tamano del repo | 10,8 GB |
| Modelo base | jhu-clsp/mmBERT-base |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-base`, un encoder multilingüe preentrenado sobre 1.833 idiomas con ventana nativa de 8.192 tokens. Sobre esa base, NotSoCompany añade una cabeza de clasificación multi-etiqueta de 19 etiquetas calibradas y una cabeza de spans (`span_head/`, con dropout 0.25) para censura neuronal de 11 tipos en una sola pasada. Las 19 etiquetas separan etiquetas de daño de etiquetas de contexto no bloqueantes (`text/context/profanity`, `text/context/gaming_fiction`, `text/context/meta_discussion`) y una puerta composicional `text/subject/minor` que cubre señales de menores y parentesco sin generar contenido inseguro sobre menores.

El entrenamiento es clean-room: solo corpus abiertos comercialmente limpios y datos sintéticos de primera parte publicados en `NotSoCompany/notsosafety-dataset-text` (898.928 filas de entrenamiento y 39.215 de validación empaquetadas), sin envíos de usuarios en producción y sin solapamiento con los benchmarks retenidos. El modelo soporta tres perfiles de umbral (`strict`, `standard`, `relaxed`) y chunking por ventanas solapadas con fusión por máximo riesgo, de modo que textos largos pegados dejan de ser un punto ciego. La censura tiene `0.0` de deriva en la puntuación de moderación según la model card.

## Capacidades

- Clasificación multi-etiqueta de 19 categorías de moderación con probabilidades calibradas.
- Censura neuronal de 11 tipos de span en 17 idiomas en la misma pasada (`-censor.int8.onnx`), con deriva nula en moderación.
- Perfiles de umbral `strict`, `standard` y `relaxed` para ajustar recall frente a falsos positivos.
- Chunking por ventanas solapadas con fusión por máximo riesgo para textos largos.
- Robustez ante hate codificado y needles dañinos embebidos en texto copiado.
- Detección de prompt injections (`0,9042` AUROC) y scams OCR renderizados (`0,9322` AUROC).
- Etiquetas de contexto no bloqueantes para profanidad, ficción/gaming y discusión meta.
- Puerta composicional `text/subject/minor` (AUROC `0,9814` en validación).
- Ejecución CPU-first vía ONNX int8; no requiere GPU.

## Casos de uso

- Moderación de chat en tiempo real: con `14,31 ms` p50 en 2 hilos de CPU, permite filtrar mensajes entrantes por debajo del umbral perceptible de latencia sin consumir VRAM.
- Pasarela de contenido en aplicaciones multilingües: 17 idiomas con una sola cabeza de clasificación simplifica el despliegue frente a apilar clasificadores por idioma.
- Detección de spam y scams en formularios: `0,9789` AUROC en Spam/Scam lo hace adecuado para prefiltrar registros, comentarios o mensajes de contacto antes de revisión humana.
- Protección frente a prompt injection en agentes: `0,9042` AUROC en injections permite envolver las entradas del usuario antes de pasarlas al LLM.
- Censura de PII y profanidad en salidas de usuario: la cabeza de spans cubre 11 tipos en una pasada, útil para redactar emails o nombres en foros públicos.
- Detección de scams en capturas OCR: `0,9322` AUROC en renders OCR permite cubrir anuncios e imágenes de estafa en plataformas de compraventa.
- Filtrado de contenido sobre menores: la puerta `text/subject/minor` (0,9814 AUROC) separa menciones legítimas de menores de contenido dañino sin bloquear contexto escolar o familiar.
- Clasificación de textos largos: el chunking solapado captura needles dañinos en copias extensas, útil en revisiones de documentos o tickets.

## Benchmarks y rendimiento

Evaluación sobre 10 suites retenidas (57.796 filas). Resultados de la model card:

| Suite / metrica | Resultado |
|---|---|
| AUROC medio (10 suites) | 0,8861 (#2 de 11) |
| AP medio (10 suites) | 0,8705 |
| NotSoSafety Bench Text v2.0 (3.000 filas, 17 idiomas) | 78,67 % recall / 0,72 % FPR (strict); 76,08 % recall / 0,56 % FPR (relaxed) |
| NotSoSafety Bench Text v1.0 | 0,9956 AUROC; 900/900 recall inseguro; 0,19 % falsos bloqueos |
| OCR scam renders | 0,9322 AUROC |
| Prompt Injections | 0,9042 AUROC |
| Spam/Scam | 0,9789 AUROC |
| ToxicChat | 0,9363 AUROC |
| XSTest | 0,9131 AUROC |
| Censoring head 11 tipos F1 | 0,8233 (challenge-108: 0,8352) |
| Validacion (39.215 filas) | 0,7873 AP medio; 0,8259 AP harm; minor 0,9814 AUROC / 0,8564 AP |

Comparacion de modelos en el mismo benchmark:

| Modelo | AUROC medio |
|---|---|
| mistralai/Shieldstral-1.0-3B | 0,9016 |
| NotSoSafety text base | 0,8861 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 |
| Llama-Guard-3-1B | 0,8204 |
| ShieldGemma-2B | 0,7721 |
| Encoders open-weight comparados | 0,5852–0,6523 |

Artefactos ONNX y latencia:

| Artefacto | Tamano | Paridad vs PyTorch | CPU int8 p50 (t2) |
|---|---|---|---|
| `notsosafety-text-base.fp32.onnx` | 1.171,7 MB | 5,0e-6 | — |
| `notsosafety-text-base.fp16.onnx` | 586,3 MB | — | — |
| `notsosafety-text-base.int8.onnx` | 860,0 MB | — | 14,31 ms (67,95 scans/s) |
| `notsosafety-text-base-censor.int8.onnx` | 860,0 MB | probs 1,4e-6, spans 7,4e-5 (fp32) | 14,42 ms (67,46 scans/s) |

## Requisitos de hardware

- VRAM para inferencia: 0 GB en ONNX int8 con CPU. La ejecucion es CPU-first por diseno.
- RAM: 1,83 GiB con `-censor.int8.onnx` en CPU a 2 hilos; el artefacto fp32 pesa 1.171,7 MB, lo que exige al menos ~2-3 GB de RAM por proceso.
- GPU recomendadas: no requeridas; el modelo esta pensado para CPU. No se publican requisitos de GPU.
- Cabe en cualquier entorno con CPU multicore y 2 hilos por instancia; 67,95 scans/s por instancia en int8.
- Opciones de despliegue: loader oficial `notsosafety_text` con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 14,31 ms (moderacion) y 14,42 ms (moderacion + censura), ambos sobre 2 hilos de CPU.
- FP16 (586,3 MB) puede ser util en GPU o CPU con soporte de fp16, aunque la model card no publica latencias de ese artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC medio (bench propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety text base | 307M (110M no-embedding) | 8.192 tokens | 0,8861 | Apache-2.0 (base MIT) | Hugging Face, ONNX int8 |
| mistralai/Shieldstral-1.0-3B | 3B | no disponible en informacion | 0,9016 | no disponible en informacion | GPU requerida |
| Qwen/Qwen3Guard-Gen-8B | 8B | no disponible en informacion | 0,8606 | no disponible en informacion | GPU requerida |
| Llama-Guard-3-1B | 1B | no disponible en informacion | 0,8204 | no disponible en informacion | GPU recomendada |
| ShieldGemma-2B | 2B | no disponible en informacion | 0,7721 | no disponible en informacion | GPU recomendada |

Los modelos comparados de la tabla son los reportados por el autor en `NotSoCompany/notsosafety-bench-text`; no se dispone de sus datos de contexto y licencia en la informacion proporcionada.

## Limitaciones y advertencias

- La ficha corresponde a una version `v0.11-preview`; el modelo puede cambiar de comportamiento entre versiones.
- Es un encoder de clasificacion, no un generador: no produce explicaciones ni justificaciones, solo puntuaciones y spans.
- El rendimiento en idiomas fuera de los 17 declarados no esta evaluado.
- Los umbrales `strict`/`standard`/`relaxed` son parametros de despliegue; el recall y el FPR publicados dependen del perfil elegido.
- El modelo se entreno sin envios reales de usuarios; el dominio de produccion puede introducir sesgos de distribucion no cubiertos.
- No se publican datos de sesgo por idioma ni por variante dialectal.
- Los resultados de benchmarks proceden del propio autor (bench propio); conviene validar en datos propios antes de depender de los numeros.
- La licencia de los pesos, loader y umbrales es Apache-2.0, compatible con uso comercial; el encoder base `mmBERT-base` es MIT, asi que no hay restriccion de licencia para produccion, aunque debe conservarse el archivo `NOTICE`.
- Existe un canal de opt-out y solicitudes de retirada en `optout@notsocompany.com`.
- No se documenta soporte para integracion con frameworks de servidor habituales (vLLM, TGI) ni para tokenizacion batched fuera del loader oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-text
- Dataset de benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluacion: eval_report.json (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
- Contacto opt-out: optout@notsocompany.com
