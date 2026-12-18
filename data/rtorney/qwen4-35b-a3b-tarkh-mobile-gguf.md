# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

`Qwen4-35B-A3B-Tarkh-Mobile-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `Qwen/Qwen4-35B-A3B` (arquitectura hibrida MoE con Gated DeltaNet, vision nativa y decodificacion especulativa MTP), publicada por el usuario RTorney bajo el paraguas del proyecto Tarkh Mobile. Su objetivo es ejecutar un modelo de 35B parametros totales con aproximadamente 3B activos en dispositivos de 12-16 GB de RAM, como smartphones Android arm64 sin root y Raspberry Pi 5, mediante kernels optimizados (`quanta_core v6.3`) y soporte Vulkan.

El repositorio contiene variantes con distintos niveles de poda de expertos (`256E` sin poda y `96E` con un 62,5 % de expertos podados) y cuantizaciones mixtas Q4/Q2 por bloque. Segun la model card, la variante sin poda alcanza 17,83 tok/s en un Galaxy S24 Ultra (12 GB) y 15,20 tok/s en una Raspberry Pi 5 (16 GB), con 256K de contexto en la version v2.2 del proyecto. Es relevante porque demuestra inferencia local de un MoE de 35B en hardware movil de consumo, un escenario historicamente reservado a GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet, MTP y vision nativa (ViT) |
| Parametros totales | 39.401.452.672 (metadatos Hub); ~35B segun nombre del modelo |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 256K en Tarkh v2.2; 64K verificado en variante 96E-BF16-BalREAP |
| Tipos de cuantizacion | GGUF mixta: IQ4XS, Q4Core, SymQ2, PerBlockPV, Q2, BF16 en capas selectas |
| Idiomas soportados | no disponible (la app Tarkh soporta 16 idiomas; no se detalla el soporte linguistico del modelo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 92,4 GB con multiples variantes) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura Mixture of Experts con atencion hibrida que combina Gated DeltaNet (mecanismo de estado recurrente lineal) con atencion estandar, lo que reduce el coste de contexto largo. Incluye Multi-Token Prediction (MTP) nativo, que la model card asocia a la decodificacion especulativa DFlash2, y un codificador de vision ViT nativo (se menciona una codificacion 256x256 en 2,93 s en Raspberry Pi 5).

Las cuantizaciones de RTorney aplican una estrategia de cuantizacion por bloques con mezcla de precisiones (IQ4XS, Q4Core, SymQ2, PerBlockPV) y, en las variantes 96E, poda de expertos (62,5 % eliminados) con tecnicas de reescalado tipo REAP/BalREAP. El runtime `quanta_core v6.3` anade kernels `i8mm` de una pasada para capas densas y MoE, cache LRU de expertos en RAM, bloqueo Vulkan KGSL (`--vk-lock`) y un sesgo de expertos calientes (`--moe-hot-bias`). No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K en v2.2, 64K verificado en 96E-BF16).
- Razonamiento y matematicas: la model card reporta mejoras de +59,7 % en tareas de matematicas con `--moe-hot-bias 0.50`.
- Generacion de codigo: se cita una mejora de +38,2 % en Python con la misma configuracion.
- Vision nativa: codificador ViT integrado para entrada de imagenes (archivo `mmproj` en el repo).
- Decodificacion especulativa MTP/DFlash2 con tasas de aceptacion del 85,7-87,5 %.
- Salida JSON exacta (`K=8`) con streaming SSE.
- Ejecucion en Android arm64 sin root, Raspberry Pi 5 y escritorio (APK, `.ipa`, binario Rust de 700 KB).
- Continuidad USB-C y Bluetooth mediante la app Tarkh.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en smartphone: ejecutar un MoE de 35B en un Galaxy S24 Ultra de 12 GB sin conexion, con 17,83 tok/s y 256K de contexto, adecuado para resumen de documentos largos y conversaciones multi-turno privadas.
- Vision en dispositivo: clasificacion o descripcion de imagenes mediante el ViT nativo (2,93 s por codificacion 256x256 en Pi 5), util para accesibilidad o inventario fotografico offline.
- Servidor HTTP local en Raspberry Pi 5: exponer el modelo via SSE (14,41 tok/s, 0,32 s TTFT) para automatizacion domestica o prototipos de agentes en el borde.
- Generacion de codigo asistida offline: la mejora del +38,2 % en Python con `--moe-hot-bias` lo hace viable para autocompletado y explicacion de codigo en entornos sin red.
- Razonamiento matematico en el aula o campo: +59,7 % en tareas matematicas con ajuste de sesgo de expertos, para tutoria offline en dispositivos de bajo coste.
- Salida JSON estructurada para integracion: el modo Exact `K=8` con streaming SSE (16,30 tok/s) permite alimentar pipelines que requieren respuestas parseables sin servidor remoto.
- Evaluacion de cuantizaciones: el repo ofrece variantes 256E sin poda y 96E podadas con metricas PPL/KLD, util para investigar el impacto de la poda de expertos en calidad.

## Benchmarks y rendimiento

Datos publicados en la model card (no son benchmarks academicos estandar, sino mediciones del autor en hardware concreto):

| Metrica | 256E-Unpruned-v2 (0 % poda) | 96E-BF16-BalREAP | 96E-Turbo |
|---|---|---|---|
| Tamano en disco / RAM activa | 15,42 / 5,90 GiB | 10,10 / 4,54 GiB | 10,10 / 4,74 GiB |
| Calidad (Live / PPL) | 8,9/10 | EN PPL 12,29 · ML-6 15,31 | PPL 12,78 · KLD 0,850 |
| Galaxy S24 Ultra B=1 | 17,83 tok/s | 18,8-20,9 tok/s | 32,34 tok/s (MTP) |
| SSE en vivo | 16,30 tok/s (JSON exacto) | 15,0 tok/s @ 64K | 25,73 tok/s (DFlash2) |
| Prefill | 31,29 tok/s (pp256) | 39,4 tok/s (pp256) | 67,02 tok/s (pp128) |
| Raspberry Pi 5 | 15,20 tok/s CLI / 14,41 SSE | no disponible | 13,10 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,54-5,90 GiB de RAM activa con `--vk-lock`; el archivo completo ocupa 10,10-15,42 GiB en disco.
- Smartphones: Galaxy S24 Ultra (12 GB, sin root) validado; la model card indica que la variante 96E esta pensada para telefonos de 12 GB y la 256E para 12-16 GB.
- SBC: Raspberry Pi 5 de 16 GB (Cortex-A76 a 2,4 GHz), con 3,53 GiB de RAM en la variante Turbo.
- GPUs de escritorio: no se documentan pruebas en A100, H100 ni RTX 4090; el foco es arm64 con Vulkan.
- Despliegue: runtime propio Tarkh (`quanta_core v6.3`) con backend Vulkan KGSL; los GGUF son compatibles con llama.cpp segun los tags, y se menciona un servidor HTTP con SSE y sincronizacion de KV para MTP.
- Latencia: TTFT de 0,14-0,32 s en SSE; throughput de 13-67 tok/s segun dispositivo y variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile (este) | 39,4B totales / ~3B activos | 256K (v2.2) | Apache 2.0 | GGUF en HF + app Tarkh |
| Qwen/Qwen4-35B-A3B (base) | 39,4B totales / ~3B activos | no disponible | Apache 2.0 | Pesos originales en HF |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | mismo base | 256K | Apache 2.0 | Formato nativo `.tarkh` |
| RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF | 15B / 2,5B activos | no disponible | no disponible | GGUF en HF |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las variantes `96E` podan el 62,5 % de los expertos; la propia model card advierte de no usar GGUFs podados en instalaciones nuevas por perdida de calidad.
- Este repositorio aloja la version legacy v1.3.1; el autor recomienda migrar a `.tarkh` v2.1/v2.2 para el doble de velocidad y 0 % de poda.
- Las cifras de rendimiento son mediciones del autor en hardware concreto, no benchmarks reproducibles de terceros.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones academicas.
- El soporte de idiomas del modelo no esta documentado; los 16 idiomas citados corresponden a la interfaz de la app Tarkh.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las obligaciones de atribucion deben verificarse en `Qwen/Qwen4-35B-A3B`.
- El runtime propietario Tarkh (`quanta_core`) es necesario para las optimizaciones anunciadas; con llama.cpp generico el rendimiento puede diferir.
- El repo ocupa 92,4 GB por incluir multiples variantes; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release v2 nativo: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
- App Tarkh (releases): https://github.com/RubenTorney/tarkh/releases/latest
- Repositorio Tarkh: https://github.com/RubenTorney/tarkh
- Guia de la app: https://github.com/RubenTorney/tarkh/blob/main/docs/APP-GUIDE.md
- Servidor USB-C: https://github.com/RubenTorney/tarkh/blob/main/docs/USB-COMPUTE-SERVER.md
- Blog con benchmarks moviles: https://rubentorney.com/blog/en/ia-locale-smartphone-tarkh-limites-materiel.html
- Nanbeige4.3-3B Tarkh Boost: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Tarkh-Agent-Mobile: https://huggingface.co/RTorney/Tarkh-Agent-Mobile-GGUF
- MiniCPM5-15B-A2.5B Tarkh Mobile: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-Mobile-GGUF
- Inkling-2-Mini Tarkh Mobile: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-Mobile
