# Patriot-OSS/Patriot-Inkling2-Mini-GGUF

## Resumen

Patriot-Inkling2-Mini-GGUF es una cuantización GGUF de terceros (no oficial) del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por el usuario Patriot-OSS. Se trata de un modelo de arquitectura MoE "looped" (con controlador de bucle) de 26.070.386.048 parámetros totales, orientado a inferencia local en GPU de consumo de 6–8 GB de VRAM mediante llama.cpp, con soporte de visión (pipeline image-text-to-text) y capacidades de agente de código.

La build no es una cuantización pura del modelo base: según la model card, combina tensores base de `oracomputing/Inkling-2-Mini-Ora-GGUF` (2.6 bpw), overrides de `token_embd.weight` y `output.weight` de `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`, un LoRA de agente de código (rank 32, alpha 64) de `harness-hub/Inkling-2-Mini-pi-adapted` fusionado en 96 tensores de atención, y una cuantización adicional de 168 tensores F32 de router/loop-controller a Q8_0 ("LabSlim"). El resultado es un archivo principal de 8,47 GiB (9,10 GB) que, según el autor, alcanza 34,5 tok/s en modo estándar y 55,0–56,9 tok/s en decodificación de código con DFlash2 sobre una RTX 4060 de 8 GB.

Es relevante ahora porque propone una vía para ejecutar un modelo multimodal MoE de ~26B en GPUs de gama media con 64K de contexto, aunque con la advertencia importante de que los datos de rendimiento proceden únicamente del autor y de que la build es un experimento de empalme de tensores y fusión de LoRA, no una cuantización canónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (loop-controller), multimodal (image-text-to-text) |
| Parametros totales | 26.070.386.048 (metadatos Hub; la model card habla de "26.4B") |
| Parametros activos | no disponible (la model card indica 8 expertos enrutados por token por defecto, reducible a 6 con `expert_used_count`) |
| Longitud de contexto | Hasta 64K con KV Q4_0 en 8 GB; 32K en el tier de 6 GB; 64K–128K con KV Q8_0 en 12–16 GB+ (estimado) |
| Tipos de cuantizacion | IQ2_XXS (archivo principal, 2.6 bpw efectivos), Q8_0 (proyector de visión y 168 tensores de router/loop-controller), Q4_K_M (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no disponible en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE con mecanismo de bucle ("looped-MoE"), en el que un controlador de bucle y routers determinan el número de expertos activados por token (8 por defecto). El modelo base es `thinkingmachines/Inkling-2-Mini`; sobre él se aplica el adaptador `harness-hub/Inkling-2-Mini-pi-adapted`, que la model card describe como un LoRA de agente de código de rank 32 y alpha 64, fusionado a escala 1.0 en 96 tensores de atención (decuantizados a F32 y recuantizados). Además, la build empalma tensores de dos repositorios GGUF de terceros y cuantiza a Q8_0 los tensores F32 de router y loop-controller.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card de esta cuantización no los detalla. La innovación técnica destacable de la build es doble: por un lado, la reducción de VRAM mediante la cuantización agresiva del bloque de expertos y el control de expertos activos; por otro, la integración de un drafter DFlash2 (decodificación especulativa) que, según el autor, eleva la decodificación de código de 34,5 a 55,0–56,9 tok/s en una RTX 4060 de 8 GB. La model card publica deltas de PPL y KLD por cada paso de la ablación (por ejemplo, +0,156 de Wiki PPL y +0,005 de Code PPL al pasar de 8 a 6 expertos activos), aunque no se han podido verificar de forma independiente.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Capacidades de agente y razonamiento multi-paso, reforzadas por el LoRA de agente de código fusionado.
- Generación de código, con rendimiento de decodificación optimizado mediante decodificación especulativa DFlash2.
- Modo de razonamiento con etiquetas think (según los tags y la naturaleza del modelo base; no detallado en la model card).
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en llama.cpp.
- Soporte multilingüe: no disponible (no se listan idiomas).

## Casos de uso

- Asistente de código en local para equipos con GPU de 6–8 GB: el modelo puede ejecutarse con 32K–64K de contexto en una RTX 4060 o similar, permitiendo autocompletado y generación de código sin enviar datos a la nube; la decodificación especulativa DFlash2 mejora el throughput en tareas de código.
- Agente de edición de repositorios con contexto largo: con 64K de contexto y capacidades de agente, puede recibir varios archivos y trazas de error en una sola ventana para proponer parches, aunque el contexto útil real depende de la cuantización IQ2_XXS.
- Análisis de capturas de pantalla y documentación técnica: el soporte image-text-to-text permite extraer información de imágenes (diagramas, capturas de error, tablas escaneadas) junto con texto en un mismo prompt.
- Prototipado de asistentes multimodales en estaciones de trabajo sin GPU de datacenter: al caber en 8 GB con offload parcial de expertos a CPU, sirve para demos y validación de producto antes de escalar a modelos mayores.
- Automatización de tareas de soporte técnico con imágenes: clasificación y resumen de tickets que incluyen capturas, con conversaciones multi-turno dentro de la ventana de 32K–64K.
- Evaluación comparativa de técnicas de cuantización y decodificación especulativa: el repositorio incluye `manifest.json` con datos de ablación (PPL, KLD, fiabilidad) útil para investigadores que estudien el impacto de IQ2_XXS, el empalme de tensores y la fusión de LoRA.
- Inferencia en entornos con RAM limitada pero GPU modesta: el diseño permite derivar 3.295,7 MiB de expertos externos a CPU, lo que facilita desplegar el modelo en equipos con 16 GB de RAM y 6 GB de VRAM.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento son mediciones de velocidad y métricas de calidad de la propia cuantización, todas del autor y no verificadas de forma independiente:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion estandar (tg) | 34,5 tok/s | RTX 4060 8 GB, 64K, KV Q4_0, k=8 |
| Decodificacion con DFlash2 (codigo) | 55,0–56,9 tok/s | RTX 4060 8 GB, 64K, KV Q4_0 |
| Decodificacion con DFlash2 (prosa) | 31,1 tok/s | RTX 4060 8 GB |
| Decodificacion tier 6 GB (k=6) | 39,2–42,4 tok/s | RTX 4060 8 GB, 32K, KV Q4_0 |
| Coste de calidad k=6 vs k=8 | +0,156 Wiki PPL / +0,005 Code PPL | Ablacion del autor |
| Fiabilidad | 15/18 PASS (b13468) | Pruebas del autor |
| VRAM medida (stock, 64K) | 6.467 MiB | RTX 4060 8 GB |
| VRAM medida (+DFlash2) | 7.077–7.519 MiB | RTX 4060 8 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5.877–6.137 MiB para el tier de 6 GB con 32K de contexto (KV Q4_0); 6.467 MiB en modo estándar con 64K; 7.077–7.519 MiB con DFlash2 activo.
- GPU recomendadas: RTX 4060 8 GB (medida por el autor); en 12–16 GB o más se puede cargar el modelo completo en GPU (`-ngl 99`, sin `-ot`) con KV Q8_0 y contexto de 64K–128K (estimado, no medido).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con offload de 3.295,7 MiB de expertos a CPU; el tier de 6 GB no está verificado en una tarjeta física de 6 GB.
- CPU y RAM: el autor usa un Intel Core i5-13400F (10C/16T, `-t 6`) y 32 GB DDR4-3200; se recomienda 16 GB+ de RAM.
- Opciones de despliegue: llama.cpp (versión ≥ b12894; b13468 verificada) con `llama-server`; también es compatible con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 34,5 tok/s estándar y 55,0–56,9 tok/s en código con DFlash2 en RTX 4060 8 GB; 39,2–42,4 tok/s en el tier de 6 GB con k=6.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card referencia los repositorios de los que proceden los tensores y el drafter (`oracomputing/Inkling-2-Mini-Ora-GGUF`, `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`, `drofn/Inkling-2-Mini-8GB-GGUF`, `maternion/Inkling-2-Mini-DFlash2-GGUF`), pero no ofrece una comparativa de rendimiento frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Patriot-Inkling2-Mini-GGUF | 26,07B totales (MoE) | 32K–128K segun VRAM | Apache-2.0 | Build empalmada con LoRA fusionado y DFlash2 |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Modelo base de Thinking Machines |
| Modelos comparables | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- La build no es una cuantización pura: empalma tensores de dos repositorios de terceros, fusiona un LoRA de agente de código y recuantiza tensores de router/loop-controller; el propio autor lo declara explícitamente.
- Todos los datos de rendimiento, PPL, KLD y fiabilidad proceden del autor y no han sido verificados de forma independiente.
- La cuantización IQ2_XXS (2.6 bpw) implica una pérdida de calidad apreciable frente al modelo base; el autor publica deltas de PPL pero no benchmarks de tarea.
- El tier de 6 GB no está verificado en una tarjeta física de 6 GB; las mediciones se hicieron en una RTX 4060 de 8 GB.
- El rendimiento depende del escritorio y del uso de VRAM del sistema: con DFlash2 el margen libre baja a 438–880 MiB en 8 GB.
- El offload de 3.295,7 MiB de expertos a CPU hace que el rendimiento dependa de la CPU y de la RAM del sistema.
- No se listan idiomas soportados; el comportamiento multilingüe no está documentado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar la calidad de tarea de forma objetiva.
- Licencia Apache-2.0: permite uso comercial, pero la cadena de modelos base y adaptadores fusionados debe verificarse por separado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son esperables en un modelo cuantizado agresivamente y con un LoRA de dominio específico fusionado.
- La fecha de creación del repositorio (2026-12-18) y el número de descargas (4.456) indican una build reciente y poco contrastada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Patriot-OSS/Patriot-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA fusionado: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Tensores base: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Overrides de embeddings y salida: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Proyector de vision: https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF
- Drafter DFlash2: https://huggingface.co/maternion/Inkling-2-Mini-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
