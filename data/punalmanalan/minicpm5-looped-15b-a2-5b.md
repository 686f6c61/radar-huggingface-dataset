# punalmanalan/MiniCPM5-Looped-15B-A2.5B

## Resumen
MiniCPM5-Looped-15B-A2.5B es un repositorio de artefactos binarios (sidecars y overlays) que transforman, en tiempo de carga, los pesos oficiales de OpenBMB MiniCPM5-15B-A2.5B en un transformer "loopeado" de 34 capas efectivas. Lo desarrolla el usuario independiente punalmanalan y se apoya en el modelo base de OpenBMB (15B totales, 2.5B activos, arquitectura MoE). No redistribuye pesos completos: los sidecars son ficheros de aproximadamente 22 MiB en total que se aplican sobre los GGUF oficiales sin modificar el modelo base.

El problema que aborda es el de aumentar la profundidad efectiva de razonamiento de un modelo MoE compacto sin reentrenar los pesos base y sin multiplicar el coste de memoria, algo relevante para despliegue en hardware de borde (Jetson Orin, MacBook Air M1, GPUs de 2 GB, CPUs con AVX2). La propuesta se enmarca en técnicas de weight-space programming y compresión de KV cache, con contexto declarado de hasta 512k tokens y licencia Apache-2.0 en todos los artefactos de este repositorio.

Es relevante ahora porque combina tres tendencias: modelos MoE de alta densidad de parámetros activos, adaptación post-entrenamiento mediante deltas binarios de bajo coste y despliegue en dispositivos de gama baja. El autor documenta verificación cruzada en CUDA, Apple Silicon, Vulkan y CPU AVX2, y publica una receta de entrenamiento reproducible y una auditoría de licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 34 capas efectivas (looped transformer) sobre MiniCPM5-15B-A2.5B |
| Parametros totales | 15B (modelo base) |
| Parametros activos | 2.5B (MoE) |
| Longitud de contexto | 512k tokens (declarado) |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M-LCO, Q8_0-LCO (referenciados en los artefactos) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sidecars binarios .loopbin, .f16ovl, .wspbin) |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 15B parámetros totales y 2.5B activos por token. Sobre él, este repositorio aplica un esquema de "looped transformer": los sidecars .loopbin introducen un bucle que eleva la profundidad efectiva a 34 capas en tiempo de carga, sin mutar los pesos base. Los artefactos incluyen un adaptador LoRA-like de rango 16 (minicpm5_loop_a2_c1_s0240.loopbin, 5.47 MiB), un adaptador ancla compacto (421 KB), un overlay de precisión de 16 bits para los expertos compartidos en las capas L20..L27 (16 MiB) y un delta anti-repetición para checkpoints de 8 bits.

El entrenamiento se realizó, según la model card, exclusivamente con datos Apache-2.0, MIT, CC-BY-4.0, ODC-BY y sintéticos propios, sin solapamiento con el "Blind Vault" de evaluación. Se mencionan técnicas de RLVR (RL con recompensas verificables), self-distillation y weight-space programming. La receta de entrenamiento (fase 11) y la especificación de datasets están publicadas en el repositorio de GitHub del autor. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades
- Generación de texto y razonamiento multi-paso, con profundidad efectiva ampliada por el bucle de 34 capas.
- Razonamiento sobre contextos largos (hasta 512k tokens declarados).
- Capacidades de código y lógica, según las familias de evaluación citadas (reasoning/coding/tool/logic).
- Soporte de tool calling y function calling (familia "tool" evaluada en el entrenamiento).
- Modo de razonamiento con etiquetas think (implícito en la evaluación con "unconstrained thinking").
- Compresión de KV cache para reducir el coste de memoria en contextos largos.
- Despliegue en hardware heterogéneo: CUDA, Apple Silicon, Vulkan/AMD, CPU AVX2.
- Capacidades multilingües limitadas: solo inglés declarado.

## Casos de uso
- Razonamiento en dispositivos de borde: el adaptador ancla de 421 KB permite ejecutar el modelo en Jetson Orin 8 GB o MacBook Air M1 8 GB, útil para asistentes locales sin conexión.
- Atención al cliente con contexto largo: los 512k tokens declarados permiten mantener historiales extensos de conversación y documentación de producto en una sola ventana.
- Generación de código en pipelines locales: el soporte de tool calling y las familias de evaluación de código lo hacen apto para asistentes de programación en entornos con requisitos de privacidad.
- Análisis de documentos extensos: resúmenes y extracción de información sobre contratos o informes largos gracias a la ventana de contexto y a la compresión de KV cache.
- Despliegue en GPUs de gama baja: el overlay de 16 bits para expertos compartidos permite mantener precisión en capas críticas con solo +16 MiB de RAM, útil en Quadro P600 2 GB.
- Investigación en adaptación post-entrenamiento: la receta reproducible y los deltas binarios sirven para estudiar weight-space programming y RLVR sin reentrenar el modelo base.
- Precalentamiento de caché en NVMe: la lista de expertos calientes (hot_experts) acelera el primer turno en un 55,8 % según el autor, útil en servidores de inferencia con arranque en frío.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de benchmarks del modelo base en BF16 con "unconstrained thinking", pero el contenido proporcionado se corta antes de mostrar las cifras. Los resultados citados en el texto son de evaluaciones internas del autor sobre gates propios, no benchmarks estándar:

| Evaluación interna | Resultado declarado |
|---|---|
| Gate 42 (Vega 11) | 41/42 (12/12 M, 10/10 C, 12/12 H, 0 % cyc) |
| Gate 48 (Vega 11) | 37/48 |
| v4_dev32 (Vega 11) | 17/32 |
| Gate 42 (Mac M1) | 40/42 (10/10 C, 8/8 R) |
| Gate 700 tokens (vs v1.1) | 185 vs 181/254 |
| Gate 4K (vs v1.1) | 29 vs 27/47 |
| Honesty (Jetson/Mac M1) | 23/32, 0 % falsos rechazos |
| hfval100 (RTX 3090 Ti) | 190/254 (75/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este repositorio concreto.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el modelo base en Q4_K_M ocupa aproximadamente 8-9 GB, y los sidecars añaden unos 22 MiB.
- GPU verificadas por el autor: RTX 3090, RTX 3090 Ti, RTX 3060 Ti, RTX 2080 Ti, A100, T4, Quadro P600 (2 GB), Jetson Orin Nano Super.
- Apple Silicon: MacBook Air M1 8 GB e iPhone 17 Pro Max 12 GB.
- AMD: Ryzen 3400GE con Vega 11 mediante Vulkan.
- CPU: Xeon y Ryzen con AVX2.
- Cabe en GPU de consumo: sí, en RTX 3060 Ti y superiores con cuantización Q4; en Quadro P600 2 GB solo con el adaptador ancla y cuantización agresiva.
- Opciones de despliegue: llama.cpp (librería declarada), con artefactos GGUF; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: el autor cita una mejora del 55,8 % en velocidad del primer turno en borde gracias al precalentamiento de expertos; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-Looped-15B-A2.5B | 15B / 2.5B | 512k | Apache-2.0 | Sidecars sobre GGUF oficiales |
| MiniCPM5-15B-A2.5B (base) | 15B / 2.5B | no disponible | Apache-2.0 | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters | 15B / 2.5B | no disponible | CC-BY-NC-4.0 (archivo legacy) | Hugging Face (punalmanalan) |

No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés declarado; no hay soporte multilingüe verificado.
- El repositorio no contiene pesos completos, solo sidecars binarios; requiere descargar los GGUF oficiales de OpenBMB por separado.
- Los benchmarks publicados son gates internos del autor, no evaluaciones estándar independientes; la comparación con otros modelos es limitada.
- Riesgo de alucinación inherente al modelo base; el delta anti-repetición solo aplica a checkpoints Q8_0-LCO.
- El archivo legacy de adaptadores en CC-BY-NC-4.0 no es apto para uso comercial; solo los artefactos de este repositorio son Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.
- La verificación de hardware la realiza el propio autor; no hay auditoría externa de las cifras de rendimiento.
- El contexto de 512k es una declaración del autor; no se aportan mediciones de calidad de recuperación a esa longitud.

## Enlaces
- Hugging Face: https://huggingface.co/punalmanalan/MiniCPM5-Looped-15B-A2.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- GGUF Q4_K_M-LCO: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Repositorio principal: https://github.com/punal100/MiniCPM5-Looped-512K
- Receta de entrenamiento: https://github.com/punal100/MiniCPM5-Looped-512K/blob/main/docs/PHASE11_TRAINING_RECIPE.md
- Especificación de datasets RL: https://github.com/punal100/MiniCPM5-Looped-512K/blob/main/docs/HF_RL_DATASETS_SPEC.md
- Despliegue en Jetson Orin: https://github.com/punal100/MiniCPM5-Jetson-Orin-Looped-512K
- Despliegue en MacBook Air M1: https://github.com/punal100/MiniCPM5-Mac-M1-8GB
- Despliegue en iPhone 17 Pro Max: https://github.com/punal100/MiniCPM5-iPhone17PM-12GB
- App iOS: https://github.com/punal100/MiniCPM5-iOS-App
- Despliegue en AMD Vega 11: https://github.com/punal100/MiniCPM5-Ryzen3400GE-Vega11
- Despliegue en Quadro P600: https://github.com/punal100/MiniCPM5-QuadroP600-2GB
- Configuración híbrida de tres vías: https://github.com/punal100/MiniCPM5-Ryzen3400GE-Vega11-QuadroP600
- Archivo legacy de adaptadores: https://huggingface.co/punalmanalan/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters
