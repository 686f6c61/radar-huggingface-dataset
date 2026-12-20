# Wan0play/Helix-Chimera-29B-A3B

## Resumen

Helix-Chimera-29B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario Wan0play, distribuido en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo podado de 192 expertos, con aproximadamente 29.000 millones de parámetros totales y unos 3.000 millones activos por token, derivado de una versión anterior denominada Qwen 4 Helix Chimera (C2) / Qwen-4-Helix-35B. Su orientación principal es el uso local en estaciones de trabajo con GPU de consumo profesional (Intel Arc Pro B60 de 24 GiB) y el control de escritorio mediante visión por computador.

El modelo se distribuye junto a un ecosistema propietario de software: el motor de inferencia `helix-engine.exe` y el entorno de escritorio nativo en Rust `Argus.exe`, que incluye edición de vídeo (Cinema v2), un bucle de computer-use con `GroundGUI-8B` y un sandbox de verificación. La model card reporta una ventana de contexto elástica de hasta 2.000.000 de tokens con una jerarquía KV de tres niveles, decodificación especulativa con borradores MTP-7 y una velocidad media de 126,07 tok/s (pico de 188,7 tok/s) en una única Intel Arc Pro B60 con 18,24 GiB de VRAM ocupada.

La relevancia actual del modelo reside en su propuesta de pila local-first completa: pesos en safetensors y GGUF, cuantización con imatrix, soporte SYCL para Intel Arc, decodificación especulativa y un agente de escritorio con verificación visual. No obstante, la información pública disponible es limitada y proviene casi exclusivamente de la model card del autor, sin resultados de benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K) ni publicación académica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) podado, 192 expertos; tag de arquitectura `qwen4exp`; atención con GDN y jerarquía KV de 3 niveles |
| Parametros totales | ~29B según la model card; 20.989.018.112 según metadatos del Hub |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 2.000.000 tokens (elástica, con Tier-1 FP16, Tier-2 PRO-KV y almacén NVMe `.hxv2`) |
| Tipos de cuantizacion | GGUF con imatrix; cuantizaciones específicas no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 55,8 GB |
| Pipeline | text-generation |
| Descargas / likes | 809 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 192 expertos podados, aproximadamente 29.000 millones de parámetros totales y unos 3.000 millones activos por token. La model card menciona atención con GDN (probablemente *Gated Delta Network* o variante similar) y una jerarquía de caché KV en tres niveles: Tier-1 en FP16, Tier-2 con cuantización PRO-KV (rotación ortogonal de Hadamard y cuantización de claves con preservación de valores atípicos, que el autor cifra en 188,58× menor MSE en las claves de Tier-2) y un almacén en NVMe con formato `.hxv2`. También se describe un componente llamado Premix / RadixGraph que preserva prefijos GDN compartidos de 2.048 tokens entre turnos ramificados, con una mejora de coste de replay de 32×.

En cuanto a decodificación, el motor `helix-engine` implementa decodificación especulativa con borradores MTP-7 en chip (`b60-dflash2-hectare`), telemetría de `draft_n` y `draft_n_accepted`, y soporte para 4 ranuras paralelas con batching continuo en GPU. La model card menciona además un modo de pensamiento con dos estados (`Auto` y `Xhigh`) y un verificador de artefactos intermedios (`POST /v1/verify/artifacts`) con 1,345 ms de latencia y un límite de retroalimentación de 260 bytes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detalla el proceso de poda de expertos ni el origen exacto de los pesos base.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno y contexto largo (hasta 2.000.000 de tokens declarados).
- Razonamiento y resolución de problemas, con un modo de pensamiento conmutable entre `Auto` y `Xhigh`.
- Generación y verificación de código, con un verificador de artefactos intermedios (código, JSON, comandos) integrado en el motor.
- Matemáticas y deducción, según los resultados declarados en el conjunto `v3_24hard` (4/4 en matemáticas duras y 4/4 en deducción no vista).
- Soporte de tool calling y function calling mediante un selector unificado de herramientas (`list_available_tools`) que cubre Core, Code, Argus, Video, Studio, MCP y Skills.
- Soporte de agentes y razonamiento multi-paso, con un bucle nativo de computer-use en Rust (CUA) y comprobaciones de seguridad previas al despacho de acciones GUI.
- Capacidades de visión por computador para control de escritorio, delegadas en un modelo auxiliar residente `GroundGUI-8B` emparejado con el modelo principal.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: decodificación especulativa con borradores MTP-7, cuantización PRO-KV, caché jerárquica con almacén NVMe, y un sandbox de verificación local con Docker en WSL2 y Job Objects de Win32.

## Casos de uso

- **Asistente de programación local en estación de trabajo**: el modelo puede generar y revisar código en inglés con tool calling y verificación de artefactos intermedios, integrándose en un flujo de edición con `Argus.exe` sin depender de servicios en la nube. Es adecuado por su licencia Apache 2.0 y su capacidad de ejecutarse en una única GPU de 24 GiB.
- **Automatización de escritorio con visión (computer-use)**: el bucle CUA nativo en Rust, emparejado con `GroundGUI-8B`, permite ejecutar acciones GUI con verificación visual posterior (EVIDENT) y comprobaciones de seguridad previas al despacho. Adecuado para tareas repetitivas de escritorio en entornos controlados.
- **Edición de vídeo asistida (Cinema v2)**: el modelo puede operar sobre el editor de vídeo integrado en Argus, con soporte para EDL, ruedas de color RGB simétricas, LUTs `.cube`, medición LUFS en vivo y scopes de forma de onda, parade, vectorscopio e histograma. Adecuado para flujos de postproducción local.
- **Procesamiento de documentos largos con contexto elástico**: la ventana de hasta 2.000.000 de tokens con jerarquía KV de tres niveles permite analizar corpus extensos o historiales de conversación muy largos sin truncamiento, siempre que se acepte el coste de almacenamiento en NVMe.
- **Atención al cliente o chat multi-turno en inglés**: con 4 ranuras paralelas y batching continuo, el modelo puede atender conversaciones concurrentes en un servidor local. Adecuado para despliegues con requisitos de privacidad que impidan usar APIs externas.
- **Investigación en agentes autónomos y auto-mejora**: el sandbox de verificación local con evaluador sellado multi-semilla y bucle MAP-Elites permite experimentar con agentes que verifican sus propias salidas. Adecuado para laboratorios que estudien agentes verificables.
- **Despliegue en hardware Intel Arc con SYCL**: el soporte explícito de SYCL y la cuantización con imatrix permiten ejecutar el modelo en GPUs Intel Arc Pro B60, una alternativa poco común frente al ecosistema CUDA.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Standard Workstation (`v2_44tasks`) | 43 / 44 (97,73%) | Tests unitarios deterministas y verificadores exactos, sin LLM-as-a-judge |
| Hard Fluid-IQ (`v3_24hard`) | 20 / 24 (83,33%) | 4/4 en coding duro, 4/4 en deducción no vista, 4/4 en matemáticas duras, 4/4 en descubrimiento interactivo |
| Velocidad de decodificación | 126,07 tok/s de media (pico 188,7 tok/s) | En una Intel Arc Pro B60 de 24 GiB con borradores MTP-7 |
| Huella de VRAM | 18,24 GiB | Con 0 truncamientos en una GPU de 24 GiB |
| Verificador de artefactos | 1,345 ms | Con límite de retroalimentación de 260 bytes |

No se han publicado resultados de benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K, ARC, etc.) en la información disponible. Los resultados anteriores son métricas internas del autor y no son directamente comparables con evaluaciones de terceros.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 18,24 GiB según el autor, con cuantización no especificada y contexto gestionado mediante jerarquía KV de tres niveles.
- **GPU recomendadas**: Intel Arc Pro B60 de 24 GiB (entorno de referencia del autor, con SYCL). No se documentan configuraciones de referencia en NVIDIA o AMD, aunque el repositorio menciona soporte CUDA en el gestor `CudaLease`.
- **Cabe en GPU de consumo**: sí, en GPUs con al menos 24 GiB de VRAM (por ejemplo, RTX 3090, RTX 4090, RTX A5000). La model card menciona además una comprobación de presupuesto de VRAM para una RTX 3070 junto a `GroundGUI-8B`, lo que sugiere que el modelo puede ejecutarse en configuraciones de 8-12 GiB solo con cuantización agresiva y ventanas de contexto reducidas, aunque no se detallan cifras.
- **Opciones de despliegue**: `helix-engine.exe` (motor propietario del autor), GGUF con imatrix para llama.cpp y derivados, y una API compatible con endpoints (`endpoints_compatible`). No se menciona soporte explícito de vLLM, TGI u Ollama.
- **Latencia y throughput**: 126,07 tok/s de media y 188,7 tok/s de pico en Intel Arc Pro B60 con decodificación especulativa MTP-7. No se reportan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helix-Chimera-29B-A3B | ~29B / ~3B | 2.000.000 tokens (elástica) | Apache 2.0 | Hugging Face, motor propietario `helix-engine` |
| Qwen 4 Helix Chimera (C2) / Qwen-4-Helix-35B | ~35B / no disponible | no disponible | no disponible | Versión anterior del mismo autor, renombrada |
| Alternativas MoE de ~30B con ~3B activos (familia Qwen-MoE, Mixtral, etc.) | ~30B / ~3B | 32K-128K típicos | Apache 2.0 o similar | Hugging Face, vLLM, llama.cpp, Ollama |

No se dispone de datos verificables de modelos comparables de terceros en la información proporcionada, ni de benchmarks comunes que permitan una comparación directa. La versión anterior del propio modelo (Qwen-4-Helix-35B) es la única referencia interna, con un cambio de nombre y una poda de expertos de 35B a 29B.

## Limitaciones y advertencias

- **Idioma**: solo inglés declarado; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Sesgos**: no se documentan análisis de sesgo ni evaluaciones de seguridad en la información disponible.
- **Riesgo de alucinación**: no se reportan métricas de calibración ni tasas de alucinación; el autor menciona un mecanismo de abstención calibrada (EMMA) con 5/5 abstenciones en ruido, pero sin datos públicos de validación independiente.
- **Dependencia de software propietario**: las capacidades más destacadas (decodificación especulativa MTP-7, PRO-KV, Premix/RadixGraph, bucle CUA) dependen de `helix-engine.exe` y `Argus.exe`, cuyo código no se distribuye en el repositorio de Hugging Face. El uso con llama.cpp o vLLM no reproducirá necesariamente el rendimiento declarado.
- **Métricas no verificables**: los benchmarks reportados (43/44 en `v2_44tasks`, 20/24 en `v3_24hard`) son internos del autor, sin evaluadores estándar ni revisión independiente.
- **Discrepancia en el recuento de parámetros**: la model card declara ~29B totales, mientras que los metadatos del Hub indican 20.989.018.112 parámetros. No se aclara la causa.
- **Contexto de 2.000.000 de tokens**: la ventana elástica depende de un almacén NVMe `.hxv2` y de una jerarquía KV propietaria; no se especifica el coste en latencia ni la degradación de calidad en contextos muy largos.
- **Licencia**: Apache 2.0 permite uso comercial de los pesos, pero el software asociado (`helix-engine`, `Argus`) puede tener condiciones distintas no detalladas en la model card.
- **Madurez**: el repositorio tiene 809 descargas y 1 like, con fecha de creación en diciembre de 2026; la comunidad de usuarios y el soporte son muy limitados.
- **Hardware**: el rendimiento declarado se ha medido en Intel Arc Pro B60 con SYCL; no hay datos de rendimiento en NVIDIA, AMD o Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wan0play/Helix-Chimera-29B-A3B
- Notas de versión: ./RELEASE_NOTES.md (relativo al repositorio)
- Guía visual en PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf (relativo al repositorio)
- Referencia técnica de Argus: ./argus/ARGUS_TECHNICAL_REFERENCE.md (relativo al repositorio)
- Suite de benchmarks: ./benchmarks/Benchmarks.md (relativo al repositorio)
- Canal de YouTube del autor: https://www.youtube.com/@UnbiasedByDefault
