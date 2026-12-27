# Xylolabs/Qwen3.6-35B-A3B-Strata

## Resumen

Qwen3.6-35B-A3B-Strata es una familia de cuantizaciones en formato `.strata` v1.2 (tres niveles: Compact, Balanced y Ultra) del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. El modelo base es un transformer causal multimodal (lenguaje y vision) de 35.000 millones de parametros totales con 3.000 millones activos, lo que lo convierte en un modelo de mezcla de expertos (MoE) especialmente eficiente para inferencia. La cuantizacion busca reducir el espacio en disco y la VRAM necesarios para ejecutar el modelo en GPUs de consumo, manteniendo la fidelidad respecto al modelo en BF16.

La propuesta de valor de esta ficha es la combinacion de tres factores: un modelo MoE de contexto nativo de 262.144 tokens (extensible hasta 1.010.000), una cuantizacion con metricas publicadas de divergencia KL y acuerdo top-1 frente a BF16, y un runtime especifico (`strata-q4-lite`) que soporta decodificacion especulativa mediante un drafter MTP y torre de vision en BF16. Esto permite ejecutar un modelo de clase 35B en GPUs con 12-16 GB de VRAM (nivel Compact), 24 GB (Balanced) o 32 GB o mas (Ultra).

Es relevante en este momento porque el modelo base, Qwen3.6-35B-A3B, es la primera variante de pesos abiertos de la serie Qwen3.6, orientada a programacion agentica y razonamiento a nivel de repositorio, con una licencia Apache-2.0 permisiva que se conserva en las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal (lenguaje + encoder de vision) con mezcla de expertos (MoE) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | Strata `.strata` v1.2 en tres niveles: Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB). Peso troncal en S8_K/S6_K denso; expertos enrutados en slabs Strata de bits mixtos; MTP con expertos S4_K; vision en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 (pesos); el parche de runtime `Strata-qwen35.patch` modifica Strata, que es MIT |
| Formato de pesos | `.strata` v1.2 (formato propietario de Xylolabs, no GGUF ni safetensors); el modelo base se distribuye en formato Hugging Face Transformers |

Datos adicionales del modelo base: dimension oculta 2048, 248.320 entradas de embedding (con padding), 40 capas, 256 expertos con 8 enrutados + 1 compartido activados, dimension intermedia de experto 512.

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea un layout hibrido de atencion: 10 bloques de `3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)`. La Gated DeltaNet es un mecanismo de atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128; la Gated Attention clasica usa 16 cabezas para Q, 2 para KV, dimension de cabeza 256 y dimension de RoPE de 64. La capa MoE tiene 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, cada uno con dimension intermedia 512. El modelo se entrena en dos fases, preentrenamiento y postentrenamiento, y el MTP (multi-token prediction) se entrena con multiples pasos, lo que habilita la decodificacion especulativa en el runtime Strata.

La cuantizacion Strata reparte los bits de forma distinta segun el componente: el troncal usa pesos densos S8_K/S6_K con normas, routers y `conv1d` en BF16/FP32; los expertos enrutados usan slabs de bits mixtos con asignacion por experto (detallada en BENCHMARKS.md del repositorio); el MTP usa expertos S4_K con troncal BF16; y la torre de vision permanece en BF16 (archivo separado de 0,89 GB). El drafter MTP se distribuye por separado en 0,33 GB. La publicacion incluye un parche de runtime para el proyecto Strata (Niko1221/Strata, commit `f73230db...`) que anade soporte para Qwen3.6, y el binario se compila con `Q4LITE_CUDA_ARCH=90` en Hopper.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Capacidades de vision: el pipeline es `image-text-to-text` y el modelo integra un encoder de vision (torre BF16 de 0,89 GB en la version Strata).
- Programacion agentica y razonamiento a nivel de repositorio, con especial enfasis en flujos de trabajo de frontend segun la model card del modelo base.
- "Thinking preservation": opcion que conserva el contexto de razonamiento de mensajes historicos para reducir sobrecarga en desarrollo iterativo (mencionada con etiquetas think en el modelo base).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Decodificacion especulativa mediante drafter MTP (`Qwen3.6-35B-A3B-MTP.strata`).
- Capacidades multilingues: no disponibles de forma explicita (la model card no enumera idiomas).
- Servidor de inferencia integrado mediante `--serve` en `strata-q4-lite`.

## Casos de uso

- Asistente de programacion agentica en repositorio: el modelo destaca en razonamiento a nivel de repositorio y flujos de frontend; con 262.144 tokens de contexto puede cargar arboles de repositorio y discusiones largas sin truncar.
- Despliegue en GPU de consumo: el nivel Compact (11,49 GB) cabe en GPUs de 12-16 GB, lo que permite ejecutar un MoE de 35B con 3B activos en estaciones de trabajo modestas.
- Aplicaciones multimodal de imagen y texto: la torre de vision BF16 integrada permite describir imagenes, responder preguntas sobre capturas o extraer texto de documentos escaneados.
- Generacion de codigo en produccion con decodificacion especulativa: el drafter MTP acelera la generacion en `strata-q4-lite --serve`, adecuado para pipelines CI/CD que necesiten completar codigo o revisar cambios.
- Procesamiento de documentos largos: con contexto extensible hasta 1.010.000 tokens, es util para analisis de contratos, expedientes o bases de codigo completas.
- Razonamiento iterativo con preservacion de contexto: la opcion de conservar razonamiento historico reduce repeticiones en ciclos de desarrollo o depuracion.
- Servicio de chat multilingue: el modelo base es de Qwen, pero la lista de idiomas no esta declarada; se recomienda validar los idiomas objetivo antes de produccion.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `strata-q4-lite --kv fp16` sobre WikiText-2, chat y texto held-out.

| Nivel | Archivo | Tamano | VRAM | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---|---:|---:|---:|---|---|---|---:|
| Compact* | `Qwen3.6-35B-A3B-Compact.strata` | 11,49 GB | 12-16 GB | 0,159488 | 0,197386 / 82,01% | 0,144731 / 83,84% | 0,136346 / 81,14% | 39/40 |
| Balanced | `Qwen3.6-35B-A3B-Balanced.strata` | 22,63 GB | 24 GB | 0,011363 | 0,012759 / 95,06% | 0,013395 / 95,96% | 0,007934 / 95,06% | 39/40 |
| Ultra | `Qwen3.6-35B-A3B-Ultra.strata` | 28,08 GB | 32 GB+ | 0,005813 | 0,006714 / 96,28% | 0,005688 / 96,60% | 0,005036 / 96,17% | 39/40 |

\* Compact queda por debajo de 4,5 bpw y esta pensado para entornos con memoria limitada. BF16 obtiene 39/40 en la comprobacion de 40 items.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card solo enlaza a una imagen de resultados del modelo base de Qwen sin cifras textuales.

## Requisitos de hardware

- VRAM estimada: 12-16 GB (Compact), 24 GB (Balanced), 32 GB o mas (Ultra). El drafter MTP anade 0,33 GB y la torre de vision 0,89 GB en BF16.
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas; el binario se compila por defecto para Hopper (`-DQ4LITE_CUDA_ARCH=90`).
- GPU de consumo: Compact cabe en GPUs de 12-16 GB (por ejemplo, modelos consumer de gama alta); Balanced requiere 24 GB (clase RTX 4090); Ultra requiere 32 GB o mas.
- Opciones de despliegue: runtime `strata-q4-lite` del proyecto Strata (MIT) con parche especifico de Qwen3.6 y servidor `--serve`; el modelo base Qwen3.6-35B-A3B es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, aunque los archivos `.strata` necesitan el runtime Strata.
- Latencia y throughput: no disponibles. La model card indica que la decodificacion especulativa MTP se ejecuta en CUDA, pero no publica cifras de velocidad.
- Limitacion de plataforma: las ejecuciones con CUDA cubren vision, decodificacion especulativa MTP y `--serve`; no se ha ejecutado en Apple Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Strata (esta ficha) | 35B totales / 3B activos (MoE) | 262.144 nativo, hasta 1.010.000 | Apache-2.0 (pesos) | Hugging Face, formato `.strata` |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos (MoE) | 262.144 nativo, hasta 1.010.000 | Apache-2.0 | Hugging Face, formato Transformers |
| Qwen3.5 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos cuantizados de la misma categoria (por ejemplo, variantes GGUF Q4/Q5/Q8 de Qwen3.6-35B-A3B). La comparativa relevante dentro de esta ficha es frente al modelo base: las tres cuantizaciones Strata conservan el 39/40 del BF16 en la comprobacion de respuestas, con un acuerdo top-1 de 81-96% segun nivel.

## Limitaciones y advertencias

- El nivel Compact esta por debajo de 4,5 bits por peso y solo se recomienda en entornos con memoria limitada; su divergencia KL media (0,159) es cerca de 14 veces mayor que la de Balanced (0,011) y provoca un acuerdo top-1 de 81-84%.
- El formato `.strata` v1.2 no es estandar: requiere el motor `strata-q4-lite` del repositorio Niko1221/Strata en un commit concreto con un parche especifico, lo que complica la integracion con vLLM, SGLang o llama.cpp.
- Las mediciones de fidelidad se realizaron en una NVIDIA H200; no se ha verificado el comportamiento en Apple Metal ni en otras arquitecturas.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no hay datos especificos de mitigacion publicados en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados: no declarados; debe validarse antes de usar en produccion multilingue.
- Licencia Apache-2.0 en los pesos, permisiva para uso comercial; el parche de runtime modifica Strata (MIT), por lo que deben respetarse ambas licencias si se redistribuye el binario.
- No se publican cifras de latencia ni de throughput, por lo que no se puede estimar el coste de servicio en produccion a partir de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Strata: https://github.com/Niko1221/Strata
- Repositorio de cuantizacion y activos: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Detalles de asignacion de bits: BENCHMARKS.md en el repositorio de Hugging Face
