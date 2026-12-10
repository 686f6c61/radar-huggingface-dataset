# scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4. El checkpoint ha sido producido por el usuario scottlowry mediante la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta por tensor en lugar de un esquema uniforme. El resultado es un checkpoint de 56.823 millones de parametros logicos almacenados en 32,797 GiB, con un promedio efectivo de 4,958 bits por peso.

El modelo integra cuatro componentes diferenciados: el modelo de lenguaje principal (35.038B parametros logicos), una tabla de embeddings N-gram de gran tamano (20.480B), un modulo de vision (0.447B) y una cabeza MTP (Multi-Token Prediction) de 0.859B. Esta combinacion sugiere un modelo multimodal con decodificacion especulativa nativa, orientado a inferencia en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que se trata de un artefacto de cuantizacion comunitario, no de un modelo base oficial: no hay model card descriptiva del entrenamiento, benchmarks publicados ni informacion sobre licencia o idiomas. Su interes practico esta en la estrategia de cuantizacion mixta, que preserva capas criticas en 6 y 8 bits mientras comprime el grueso de los pesos a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con modulo de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (logicos, incluye N-gram embedding y vision) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |

## Arquitectura y entrenamiento

La model card no documenta el proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es la estructura del checkpoint cuantizado. El modelo de lenguaje ocupa 35.038B parametros logicos almacenados en 19,569 GiB, lo que confirma una arquitectura MoE con un numero reducido de parametros activos por token (el sufijo A3B del nombre sugiere aproximadamente 3B activos). La tabla de embeddings N-gram, con 20.480B parametros logicos y 11,921 GiB de almacenamiento, representa el 36% del total de pesos y se cuantiza a 4 bits con grupo 32, un esquema mas agresivo que el resto.

La innovacion principal del checkpoint es la cuantizacion de precision mixta de oQ: el 58,1% de los pesos logicos (33.018B) se almacena a 4 bits con grupo 64, mientras que un 3,9% (2.218B) se preserva a 8 bits con grupo 64 y un 0,9% (0.509B) a 6 bits. Los pesos en BF16 (0.470B) corresponden probablemente a capas de normalizacion o embeddings sensibles. La cabeza MTP (Multi-Token Prediction) de 0.859B parametros logicos, almacenada en 0.475 GiB, habilita decodificacion especulativa multi-token, una tecnica que predice varios tokens por paso para acelerar la generacion. El modulo de vision (0.447B) confirma capacidades multimodales.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B esta disenado para tareas de razonamiento complejo, aunque la model card no detalla capacidades especificas.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros, lo que indica soporte de entrada de imagenes.
- Decodificacion especulativa: la cabeza MTP permite prediccion multi-token, acelerando la inferencia en hardware compatible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible en la model card (el nombre "ThinkingCap" sugiere un modo de razonamiento extendido, pero no se documenta).

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y ocupa 32,797 GiB, por lo que puede ejecutarse en un Mac con 64 GB de memoria unificada, permitiendo prototipado y experimentacion sin GPU dedicada.
- Procesamiento de documentos con imagenes: el modulo de vision permite extraer informacion de capturas, diagramas o documentos escaneados combinando entrada visual y texto en una sola pasada.
- Generacion de texto asistida por decodificacion especulativa: la cabeza MTP acelera la generacion en entornos MLX, adecuada para aplicaciones interactivas donde la latencia por token es critica.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de preservar capas selectivas en 6 y 8 bits frente a una cuantizacion uniforme de 4 bits.
- Despliegue de un MoE multimodal en estaciones de trabajo: con 3B parametros activos estimados, el coste computacional por token es bajo en comparacion con modelos densos de 35B, lo que facilita su uso en entornos con recursos limitados.
- Evaluacion comparativa de tecnicas de compresion: al documentarse la distribucion exacta de bits por componente, es util para medir la degradacion de calidad frente al modelo original en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 32,797 GiB para el checkpoint completo en MLX (memoria unificada en Apple Silicon o VRAM en GPU compatible).
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (series M1/M2/M3/M4 con 64 GB o mas de memoria unificada). No se documenta soporte para CUDA.
- Cabe en consumer GPU: no en GPUs consumer convencionales de 24 GB (RTX 4090); requiere al menos 48 GB de memoria para margen de trabajo, por lo que un Mac Studio o MacBook Pro con 64 GB es el objetivo natural.
- Opciones de despliegue: MLX (libreria nativa), oMLX/oQ para gestion de cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX de forma nativa.
- Latencia y throughput: no disponibles. La cabeza MTP sugiere mejoras en velocidad de generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp | 56.823B logicos (MoE, ~3B activos estimados) | no disponible | no disponible | safetensors MLX | Cuantizacion mixta 4/6/8 bits, vision y MTP |
| Qwen4-35B-A3B (base) | 35B (MoE, ~3B activos) | no disponible | no disponible | safetensors | Modelo original sin cuantizar; referencia de calidad |
| Alternativas MoE cuantizadas en GGUF | variable | variable | variable | GGUF | Compatibles con llama.cpp/Ollama, no con MLX |

No se dispone de datos de benchmarks ni de especificaciones oficiales del modelo base en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones, lo que impide validar su calidad en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base Qwen4 podria tener restricciones que se heredan.
- Artefacto comunitario: producido por un usuario individual (scottlowry) con 0 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento o soporte.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no se puede estimar su magnitud.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto real y la cobertura linguistica.
- Dependencia de MLX: el checkpoint no es portable a ecosistemas CUDA sin conversion previa, lo que limita su uso a hardware Apple.
- Cuantizacion agresiva: el 58% de los pesos a 4 bits puede degradar tareas de precision (matematicas, codigo) frente al modelo original; no se aportan mediciones de perdida de calidad.
- Etiquetas think: si el modelo base las emplea, la model card no lo documenta ni describe como activarlas.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
