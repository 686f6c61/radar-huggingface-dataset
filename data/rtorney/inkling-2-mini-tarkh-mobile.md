# RTorney/Inkling-2-Mini-Tarkh-Mobile

## Resumen

Inkling-2-Mini-Tarkh-Mobile es una redistribución en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario RTorney (RubenTorney) para su runtime propietario `quanta_core` / Tarkh, orientado a inferencia en dispositivos móviles Android (ARM64), Raspberry Pi 5, Apple Silicon y GPUs de escritorio. El paquete incluye cuantizaciones agresivas (Q2/Q4), cabezas de decodificación especulativa EAGLE-3 con caché Hot-16k y adaptadores LoRA de auto-especulación convertidos desde `tarat122/inkling-selfspec-p1-draft`.

El objetivo declarado es ejecutar el modelo con hasta 128K tokens de contexto manteniendo la caché KV residente en RAM (0 MiB de spill a disco) en teléfonos de 6 a 16 GB de RAM, mediante bloqueo de memoria Vulkan KGSL y cuantización `Q4_0` de la KV. La versión publicada en este repositorio es la rama legacy `v1`; el autor remite a `Inkling-2-Mini-Tarkh-Mobile-v2` para la versión nativa `.tarkh` v2 con 0% de poda de expertos.

La relevancia actual reside en que demuestra un pipeline completo de poda de expertos MoE, cuantización mixta y decodificación especulativa auto-generada aplicado a un modelo de razonamiento, con métricas de aceptación y throughput medidas en hardware móvil concreto (Galaxy S24 Ultra, RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la nomenclatura de expertos (`128E` / `48E`) y `K` (expertos activos) de los ficheros |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se infiere tamaño) |
| Parametros activos | no disponible (los ficheros indican `K=4` y `K=6` expertos activos, sin número absoluto de parámetros) |
| Longitud de contexto | hasta 131.072 tokens (128K) con caché KV `Q4_0` residente en RAM |
| Tipos de cuantizacion | Q2 (`PureQ2`, `AllQ2Core`), Q4 (`Q4_0` en KV y en cabezas EAGLE-3), Q8 (`Q8_0` en el pack LoRA de auto-especulación), imatrix |
| Idiomas soportados | en, fr, de, es, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 87,7 GB); packs auxiliares `.bin` (EAGLE-3) y `.pack` (LoRA self-spec) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un transformer con mezcla de expertos. Esta redistribución no entrena el modelo desde cero: aplica poda de expertos (0% en `Prism-Max-K6`, 62,5% en las variantes `48E`), cuantización mixta con matrices de importancia (imatrix) y empaquetado específico para `quanta_core`. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

Las innovaciones técnicas documentadas son tres. Primera, decodificación especulativa con cabezas EAGLE-3 acopladas de 27,3 MiB con caché Hot-16k (`tarkh-v3-turbo-eagle3.q4_0.bin` y `tarkh-v3-eagle3-48e.q4_0.bin`). Segunda, auto-especulación LoRA en una sola pasada (`--self-spec-lora`), convertida de `tarat122/inkling-selfspec-p1-draft`, con rollback de KV SWA bit-exacto y tasas de aceptación medidas del 89,5% (136/152) en matemáticas y 92,6% (125/135) en código en CPU de 16 hilos, y 83,5% en Galaxy S24 Ultra. Tercera, gestión de memoria con bloqueo no paginable de RAM vía Vulkan KGSL (`--vk-lock`) y caché KV `Q4_0` que ocupa 1.269,5 MiB a 128K tokens sin spill a disco.

## Capacidades

- Generación de texto conversacional en modo multi-turno (tag `conversational`).
- Razonamiento y matemáticas, con tasas de aceptación de especulación medidas sobre tareas de matemáticas.
- Generación de código, con tasa de aceptación de especulación del 92,6% en tareas de código.
- Soporte multilingüe declarado: inglés, francés, alemán, español, chino y multilingüe.
- Decodificación especulativa nativa mediante cabezas EAGLE-3 y mediante LoRA de auto-especulación en una pasada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional offline en Android: el modelo puede ejecutarse íntegramente en un Galaxy S24 Ultra con 12 GB de RAM manteniendo 128K tokens de contexto con 4,97-5,18 GiB de RAM libre, lo que permite conversaciones largas sin conexión a red y sin pérdida de contexto por truncado.
- Autocompletado y generación de código en IDE móvil o en Raspberry Pi 5: la variante `Prism-Max-K6` (7,26 GiB, 0% de poda) ofrece 89,6% de Top-1 frente al BF16 y 61,7 tok/s en RTX 3090, adecuada para completar funciones en un editor local.
- Razonamiento matemático asistido en dispositivo: la auto-especulación LoRA alcanza 89,5% de aceptación en matemáticas con rollback de KV bit-exacto, lo que reduce el coste de decodificación en cadenas de razonamiento largas.
- Servidor de inferencia personal en Raspberry Pi 5 de 16 GB: la variante `Prism-Max-K6` cabe en 16 GB y mantiene 128K de contexto, útil como backend local para automatizaciones domésticas o agentes ligeros.
- Evaluación comparativa de cuantizaciones en pipelines de investigación: el repositorio publica KLD y Top-1 ciegos sobre 100 canales para cada fichero (0,098/89,6% en `Prism-Max-K6`; 0,483/74,1% en `Mobile-48E`; 0,597/70,9% en `Turbo-48E`), lo que permite medir la degradación por cuantización de forma reproducible.
- Despliegue en GPU de escritorio con decodificación especulativa: en RTX 3090, `Turbo-48E` alcanza 69,9 tok/s en generación y 1.411 tok/s en prefill (`pp426`), con aceleración de 1,8-2,0× atribuida al pack LoRA de auto-especulación.
- Integración en aplicaciones Android mediante el APK Tarkh (19,7 MB) con soporte de servidor de cómputo por USB-C y Bluetooth, para escenarios en los que el móvil actúa como cliente y otro dispositivo como motor de inferencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos con `quanta_core v6.3`):

| Fichero | Tamano | Poda / K | KLD ciego 100ch | Top-1 | S24 Ultra 4K (B=1 / EAGLE-3 / pp256) | S24 Ultra 64K / 128K | RTX 3090 (pp426 / tg128) |
|---|---|---|---|---|---|---|---|
| `v3-Turbo-48E-AllQ2Core-K4-PV2.gguf` | 3,17 GiB | 62,5% (48E, K=4) | 0,597 | 70,9% | 28,5 / 22,8 / 36,1 tok/s | 16,4 / 19,3 tok/s (5,18 GiB libres) | 1.411 / 69,9 tok/s |
| `v3-Mobile-48E-PureQ2-Q4-K4-PV2.gguf` | 3,27 GiB | 62,5% (48E, K=4) | 0,483 | 74,1% | 24,3 / 20,2 / 37,1 tok/s | 14,4 / 16,2 tok/s (4,97 GiB libres) | 1.411 / 67,8 tok/s |
| `Prism-Max-K6.gguf` | 7,26 GiB | 0% (128E, K=6) | 0,098 | 89,6% (K=8: 0,081 / 90,5%) | excede el límite de ~6,0 GiB en Android de 12 GB | solo 16 GB+ | 1.207 / 61,7 tok/s |

Aceptación de la auto-especulación LoRA (`inkling-selfspec-p1-*.pack`): 89,5% (136/152) en matemáticas y 92,6% (125/135) en código en CPU de 16 hilos, 83,5% en Galaxy S24 Ultra, con rollback de KV SWA bit-exacto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,17-3,27 GiB para las variantes `48E` con poda del 62,5%; 7,26 GiB para `Prism-Max-K6` con 0% de poda. La caché KV `Q4_0` a 128K tokens consume 1.269,5 MiB adicionales.
- Dispositivos objetivo declarados: teléfonos Android de 6-12 GB (variantes `48E`), teléfonos de 16 GB+, Raspberry Pi 5 de 16 GB y GPU de escritorio (variante `Prism-Max-K6`).
- Cabe en GPU de consumo: sí; el autor reporta medidas en RTX 3090 (1.411 tok/s de prefill y 61,7-69,9 tok/s de generación según variante). No se reportan datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: runtime propietario `quanta_core` / Tarkh v1.3.1 (APK Android, iOS `.ipa`, escritorio, Pi 5), con soporte Vulkan KGSL y bloqueo de RAM no paginable (`--vk-lock`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Galaxy S24 Ultra, 36,1-37,1 tok/s a 4K (`pp256`), 16,2-19,3 tok/s a 128K; carga en frío de 0,22-0,32 s según el fragmento disponible de la model card. En RTX 3090, 61,7-69,9 tok/s de generación y 1.207-1.411 tok/s de prefill.
- Packs auxiliares: cabezas EAGLE-3 de 27,3 MiB; packs LoRA de auto-especulación de 16,6 MiB (Q4_0) y 31,3 MiB (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tarkh-Mobile (este repo) | no disponible (MoE con 48E/128E, K=4/K=6) | 128K | Top-1 ciego 70,9-89,6%; 61,7-69,9 tok/s en RTX 3090 | Apache 2.0 | Hugging Face (GGUF legacy v1) |
| Inkling-2-Mini-Tarkh-Mobile-v2 | no disponible | 128K en móvil y Pi 5 | 98,8% de calidad BF16, 0% de poda de expertos (según el autor) | Apache 2.0 | Hugging Face (`.tarkh` nativo, tiers S 5,79 GiB / L 9,36 GiB) |
| MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF | 15B totales, 2,5B activos (según el nombre del fichero) | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-Tarkh-Mobile-GGUF | 35B totales, 3B activos (según el nombre del fichero) | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

La comparación con alternativas fuera del ecosistema Tarkh (por ejemplo, otros GGUF móviles de modelos MoE) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene la rama legacy `v1`; el propio autor recomienda la versión nativa `.tarkh` v2 (`RTorney/Inkling-2-Mini-Tarkh-Mobile-v2`) por mayor velocidad, 0% de poda de expertos y tiers de precisión S/L.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Las variantes `48E` aplican un 62,5% de poda de expertos, con degradación medible: KLD ciego de 0,483-0,597 y Top-1 de 70,9-74,1% frente a 0,098 y 89,6% de la variante sin poda.
- La auto-especulación LoRA es opt-in y el autor advierte que en CPU móvil con 128E el fanout de MoE de 4-5× y el `lm_head` completo de 247 MiB por borrador hacen que no compense frente a `B=1` puro; solo rinde en backends GPU (1,8-2,0×).
- La variante `Prism-Max-K6` (7,26 GiB) excede el límite práctico de unos 6,0 GiB en Android de 12 GB y requiere 16 GB o más.
- El despliegue depende de un runtime propietario (`quanta_core` / Tarkh) y no se documenta compatibilidad con los runners estándar (llama.cpp, vLLM, Ollama, TGI), lo que limita la portabilidad.
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) que permitan comparar de forma independiente con otros modelos.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al tratarse de un modelo base conversacional cuantizado a Q2 en algunas variantes, la degradación de calidad puede aumentar el riesgo de errores factuales.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribución y las condiciones del modelo base (`thinkingmachines/Inkling-2-Mini`) deben verificarse por separado.
- Los idiomas declarados (en, fr, de, es, zh) no incluyen datos de evaluación por idioma; el rendimiento en español no está medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
- Versión v2 nativa: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile-v2
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado como `base_model`; no se proporciona URL directa)
- Releases de la app Tarkh: https://github.com/RubenTorney/tarkh/releases/latest
- Repositorio GitHub: https://github.com/RubenTorney/tarkh
- Guía de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor de cómputo USB-C / Bluetooth: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Adaptador de auto-especulación: https://huggingface.co/tarat122/inkling-selfspec-p1-draft
- Writeup de auto-especulación: https://huggingface.co/spaces/tarat122/inkling-selfspec
- MiniCPM5-15B-A2.5B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Qwen4-35B-A3B Tarkh Mobile: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
