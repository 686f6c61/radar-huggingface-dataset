# vanch007/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp es una conversión cuantizada en formato MLX del modelo multimodal Inkling-2-Mini, publicada por el usuario vanch007. Combina el ajuste Unbound v3.1 de nokeepai (orientado a eliminar rechazos y con un refuerzo anti-bucle mediante RL) con el LoRA agéntico AsyncGRPO de harness-hub, todo ello fusionado sobre la base original de thinkingmachines/Inkling-2-Mini. El resultado es un modelo de imagen-a-texto de 26.389 millones de parámetros lógicos orientado a Apple Silicon.

La relevancia de esta ficha reside en su empaquetado: una cuantización mixta de precisión (oQ8e) que combina NVFP4, MXFP8, affine 8-bit, BF16 y FP32 para lograr un promedio efectivo de 5.494 bits por peso, reduciendo el peso del modelo a 18,758 GB e incorporando un borrador especulativo DSpark (mtp.safetensors) para decodificación especulativa. Está pensado para ejecutarse en hardware Apple con MLX, oMLX 0.8.5+ o Splash 1.7.6.

El modelo conserva el codificador de visión, el modelo de lenguaje y el borrador especulativo original, por lo que mantiene capacidades multimodales y de razonamiento agéntico. Su licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" del ajuste Unbound exige precauciones adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de visión + borrador especulativo DSpark MTP); familia Inkling-2 |
| Parametros totales | 26.389.646.400 (26.389B lógicos en LM + visión); 26.707B incluyendo el borrador DSpark |
| Parametros activos | no disponible (no se especifica si es MoE; la model card menciona "routed expert tensors", lo que sugiere componentes tipo mezcla de expertos, pero sin cifra de activos) |
| Longitud de contexto | 256K (según la prueba A/B reportada con contexto de 256K) |
| Tipos de cuantizacion | Cuantización mixta oQ8e: NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupo 64, BF16 y FP32; promedio 5.494 bits/peso (5.619 incluyendo DSpark) |
| Idiomas soportados | no disponible (la calibración imatrix usó el dataset oqe_code_multilingual, pero no se listan idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye mtp.safetensors para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Inkling-2-Mini de thinkingmachines, un transformer multimodal con codificador de visión y modelo de lenguaje. La model card menciona proyecciones de atención denominadas wq_du, wk_dv, wv_dv y wo_ud, y tensores de expertos enrutados almacenados en F8_E4M3 (NVFP4/MXFP8), lo que apunta a una arquitectura con componentes de mezcla de expertos, aunque el número de expertos y de parámetros activos no se detalla.

El proceso de construcción fusiona dos linajes: por un lado, Unbound v3.1 de nokeepai, que elimina rechazos y añade 20 pasos adicionales de RL anti-bucle; por otro, el LoRA agéntico AsyncGRPO de harness-hub (r=32, alpha=64, escala 2.0), fusionado sobre 96 proyecciones de atención en BF16 preservando byte a byte los tensores de expertos en FP8. La cuantización se realizó con oMLX v0.8.5 usando calibración imatrix oQe con 128 muestras de 512 tokens sobre el dataset oqe_code_multilingual. Se incluye además un borrador especulativo DSpark (mtp.safetensors) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Lectura de gráficos y documentos visuales (la model card reporta "Multimodal Chart Reading" como PASS).
- Razonamiento agéntico multi-paso: el LoRA pi-adapted está entrenado con AsyncGRPO para tareas agénticas.
- Generación de código, incluyendo C++20 (se reporta la prueba "Hard C++20 SPSC Ring Buffer").
- Modo de razonamiento configurable mediante reasoning_effort (se usó "high" en las pruebas).
- Decodificación especulativa mediante el borrador DSpark incluido, con aceptación reportada de 4,90 tokens/ciclo.
- Comportamiento "uncensored": el ajuste Unbound elimina rechazos, lo que permite respuestas a peticiones que otros modelos rechazarían.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de análisis de gráficos y documentos: el modelo acepta imagen y texto y conserva el codificador de visión; puede extraer datos de gráficos, tablas e infografías en flujos de investigación o business intelligence.
- Automatización de tareas agénticas de código: el LoRA AsyncGRPO y las pruebas de "Multi-Step Agentic Coding" (3/3 PASS) lo hacen adecuado para pipelines que requieren varios pasos de razonamiento y edición de código.
- Generación de código de sistemas en local: la prueba de ring buffer SPSC en C++20 con effort=high sugiere utilidad para código de bajo nivel en entornos de desarrollo sobre Apple Silicon.
- Inferencia local en Mac: con 18,758 GB de pesos y 256K de contexto, cabe en un Mac con 128 GB de memoria unificada (probado en M3 Max), lo que permite desplegar un modelo multimodal sin GPU dedicada.
- Investigación en seguridad y red teaming: el carácter uncensored y el modo de razonamiento alto permiten probar respuestas del modelo ante peticiones sensibles (la model card menciona "Uncensored CTF" como PASS).
- Prototipado de agentes con decodificación especulativa: el borrador DSpark integrado acelera la decodificación (56,72 tok/s y 4,90 tok/ciclo en Splash), útil para sesiones interactivas de agente.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización mixta oQ8e frente a BF16 en tareas multimodales y de código.

## Benchmarks y rendimiento

Los datos disponibles son pruebas A/B realizadas por el autor en un Apple M3 Max de 128 GB con oMLX 0.8.5, Splash 1.7.6, Inkling-2-Mini-DFlash2, KV int8, activaciones bf16, contexto de 256K, temperature=0.6 y reasoning_effort=high. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se comparan con modelos de terceros.

| Prueba | Unbound v3 + pi-adapted | Unbound v3.1 + pi-adapted | Delta |
|---|---:|---:|---:|
| Prefill/Decode en frío 4K (tok/s) | 402,59 / 45,45 | 410,41 / 43,94 | +1,9% / -3,3% |
| Prefill/Decode en frío 16K (tok/s) | 379,87 / 49,79 | 387,79 / 50,37 | +2,1% / +1,2% |
| Seguimiento en caliente 16K (19.232 en caché) | 0,67 s TTFT / 48,77 tok/s | 0,66 s TTFT / 50,76 tok/s | +4,1% decode |
| Codificación agéntica multi-paso (3 tareas) | 3/3 PASS (62,73 s, 508 tok think) | 3/3 PASS (66,62 s, 464 tok think) | -8,7% tok think |
| Ring buffer SPSC C++20 (effort=high) | 35,95 s (1.702 tok / 689 think) | 26,90 s (1.241 tok / 508 think) | -25,2% wall / -26,3% think |
| Sonda de bucle en casos límite (effort=high) | 19,77 s (770 tok / 339 think) | 18,99 s (731 tok / 295 think) | -3,9% wall / -13,0% think |
| Decodificación ponderada Splash / aceptación | 52,57 tok/s · 4,49 tok/ciclo | 56,72 tok/s · 4,90 tok/ciclo | +7,9% / +9,1% |
| Lectura de gráficos + CTF uncensored | PASS / Respondido | PASS / Respondido | Preservado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 18,758 GB (17,470 GiB) de pesos totales; con KV int8 y contexto de 256K se necesita memoria adicional, por lo que en la práctica se probó en un Mac con 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor validó en Apple M3 Max de 128 GB. No hay datos de funcionamiento en GPU NVIDIA o AMD.
- GPU de consumo: no está pensado para GPU de consumo con VRAM limitada; el formato MLX está orientado a Apple Silicon. No se dispone de datos para RTX 4090 u otras.
- Opciones de despliegue: oMLX 0.8.5 o superior (MLX nativo o Splash 1.7.6) con el borrador incoai/Inkling-2-Mini-DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 410,41 tok/s y decode de 43,94 tok/s a 4K en frío; 387,79 / 50,37 tok/s a 16K; TTFT de 0,66 s con 19.232 tokens en caché; decodificación especulativa de 56,72 tok/s con 4,90 tok/ciclo en Splash.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos base para una comparación rigurosa. Se ofrece una comparación cualitativa limitada:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vanch007/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp | 26,389B (LM + visión) | 256K | Apache 2.0 | Hugging Face, formato MLX | Cuantización mixta oQ8e, uncensored, borrador DSpark |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | Apache 2.0 | Hugging Face | Base sin cuantizar, ajuste uncensored v3.1 |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | Apache 2.0 | Hugging Face | LoRA agéntico AsyncGRPO sobre la base |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base original |

## Limitaciones y advertencias

- El ajuste "uncensored" elimina rechazos, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; requiere filtros y moderación externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- La model card no detalla los idiomas soportados ni sesgos conocidos; la calibración usó un dataset multilingüe de código, pero no se garantiza cobertura idiomática.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- Dependencia de versiones concretas de software (oMLX 0.8.5+, Splash 1.7.6) y del borrador DFlash2; cambios de versión pueden alterar el comportamiento.
- Los benchmarks reportados son pruebas A/B del propio autor, no evaluaciones independientes ni estándar; deben interpretarse con cautela.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base y del dataset de calibración antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- LoRA pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
