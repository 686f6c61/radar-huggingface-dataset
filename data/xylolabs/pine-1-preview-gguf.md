# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Xylolabs/Pine-1-Preview, desarrollado por Xylolabs y derivado del modelo base Qwen/Qwen4-35B-A3B. Se distribuye especificamente para su uso con llama.cpp y sus derivados (llama-server, llama-cli, Ollama y wrappers compatibles), e incorpora la cabeza MTP nativa del modelo, los proyectores de vision (`mmproj`) y tablas de embeddings por capa (PLE) intercambiables.

El modelo subyacente es un MoE multimodal de tipo 35B-A3B (35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token) afinado para razonamiento, generacion de codigo y uso de herramientas, con soporte adicional de coreano. La arquitectura combina 40 capas hibridas de Gated DeltaNet y atencion dispersa (sparse attention), 256 expertos y una tabla de n-gramas de 20B.

Su relevancia practica radica en que permite ejecutar un MoE multimodal de 35B en hardware de consumo o en servidores modestos gracias a cuantizaciones Q4_K_M (35,73 GB) y Q8_0 (59,99 GB), con decodificacion especulativa nativa via MTP y un desajuste medido frente a BF16 muy bajo (KL media de 0,0251 en Q4_K_M). La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (hibrida Gated DeltaNet + sparse attention, 40 capas, 256 expertos) con cabezal MTP nativo y encoder de vision |
| Parametros totales | 56.376.690.560 en los pesos del repo GGUF; el modelo base se describe como 35B-A3B |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (verificadas en benchmarks); variantes PLE IQ4_NL/Q8_0; sidecars MTP en BF16, Q8_0, Q4_K_M; mmproj en Q8_0 y BF16 |
| Idiomas soportados | No disponibles en metadatos; la model card menciona ingles y coreano (benchmarks KMMLU-Pro, CLIcK, KoBALT), ademas del origen Qwen4 |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (esta distribucion), mmproj GGUF, PLE GGUF, MTP sidecar GGUF |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal afinado a partir de Qwen/Qwen4-35B-A3B. Emplea 40 capas hibridas que alternan Gated DeltaNet (atencion lineal con estado recurrente) y atencion dispersa, con 256 expertos por capa y una tabla de n-gramas de 20B parametros (la tabla PLE, *per-layer embedding*, que en los GGUF se puede cargar de forma separada en RAM del sistema). Incluye un encoder de vision para entrada image-text-to-text y una cabeza MTP (*multi-token prediction*) nativa para decodificacion especulativa.

El afinado de Xylolabs se centra en razonamiento, codigo y uso de herramientas, con soporte adicional de coreano. La distribucion GGUF preserva la cabeza MTP dentro de los ficheros principales (`blk.40.*`, 915 MB sobre Q8_0 y 557 MB sobre Q4_K_M), proporciona proyectores de vision separados (`mmproj-Pine-1-Preview-Q8_0.gguf` y `mmproj-Pine-1-Preview-BF16.gguf`) y tablas PLE intercambiables. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento de varios pasos.
- Generacion y edicion de codigo (evaluado en HumanEval+, LiveCodeBench v6).
- Razonamiento matematico y cientifico (AIME 2026, GPQA Diamond, SuperGPQA, MMLU-Pro).
- Entrada multimodal image-text-to-text mediante encoder de vision y ficheros mmproj.
- Seguimiento de instrucciones (IFEval, IFBench).
- Uso de herramientas y automatizacion (AutomationBench con Zapier, OfficeQA Pro).
- Soporte multilingue con enfasis en ingles y coreano (CLIcK, KMMLU-Pro, KoBALT).
- Decodificacion especulativa nativa con cabeza MTP embebida o sidecar de mayor precision.
- Tablas PLE intercambiables y posibilidad de residir en RAM del sistema para ahorrar VRAM.
- Compatibilidad con la API de endpoints de Hugging Face (`endpoints_compatible`) y con `--jinja` en llama.cpp para plantillas de chat.

## Casos de uso

- Asistente de codigo en local o en CI/CD: con 3B parametros activos y cuantizacion Q4_K_M (35,73 GB) puede servirse en una GPU de 48 GB o en varias de consumo, integrandose via `llama-server` en pipelines que generan tests o revisiones de PRs.
- Agentes con uso de herramientas: soporta function calling y `--jinja` para plantillas de chat, lo que permite conectarlo a frameworks de agentes que necesitan alternar razonamiento y llamadas a APIs.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con mmproj permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de backoffice.
- Atencion al cliente multilingue (ingles/coreano): los resultados en KMMLU-Pro (70,2%) y KoBALT (55,1%) lo hacen util para despliegues orientados a mercado coreano, con la precaucion de la fuga CJK medida (8,7% en KoBALT-700).
- Generacion acelerada en servidor: activar `--spec-type draft-mtp` con la cabeza MTP embebida o un sidecar Q8_0 reduce la latencia en decodificacion autoregresiva sin cambiar el modelo principal.
- Despliegue en estaciones de trabajo con poca VRAM: cargar la tabla PLE en CPU (`--ple ple-Pine-1-Preview-Q8_0.gguf -ot per_layer_token_embd=CPU`) libera memoria de GPU y permite ejecutar Q4_K_M en tarjetas de 24-32 GB.
- Evaluacion de razonamiento cientifico offline: con 86,4% en GPQA Diamond y 83,3% en AIME 2026, es apto para prototipos de tutoria o resolucion de problemas en entornos sin conexion.

## Benchmarks y rendimiento

Rendimiento del modelo base Pine-1-Preview frente a alternativas (datos de la model card):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 53,7% / 92,1% | 71,4% / 94,5% | 55,4% / 95,1% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak (menor mejor) | 8,7% | 13,7% | 28,1% | 59,4% |

Fidelidad de las cuantizaciones GGUF frente a BF16 (NVIDIA H200, llama.cpp, `-ngl 99`, contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answer check |
|---|---:|---:|---|---|---|---|
| Q8_0 | 59,99 GB | 0,014724 | 0,018401 / 93,91% | 0,006530 / 96,96% | 0,019241 / 94,51% | 7/7 |
| Q4_K_M | 35,73 GB | 0,025100 | 0,029135 / 92,55% | 0,011420 / 96,09% | 0,034744 / 92,91% | 7/7 |

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 59,99 GB de pesos (mas espacio para KV cache y mmproj); Q4_K_M ocupa 35,73 GB. La cabeza MTP embebida anade 915 MB (Q8_0) y 557 MB (Q4_K_M).
- GPU recomendadas: H200/B200 para Q8_0 sin compromisos; A100 80 GB o H100 80 GB para Q8_0 o Q4_K_M con contexto amplio; 2x RTX 4090 (48 GB) o A6000 para Q4_K_M.
- GPU de consumo: Q4_K_M cabe en dos RTX 4090/5090; en una unica GPU de 24 GB no cabe completo salvo reduciendo cuantizacion (no verificada en benchmarks) o volcando la tabla PLE a CPU con `-ot per_layer_token_embd=CPU`.
- Despliegue: llama.cpp build b12969 o superior, llama-server, llama-cli, Ollama mediante wrappers `-hf`, y endpoints compatibles de Hugging Face.
- Rendimiento: no se publica throughput ni latencia absolutos; se recomienda `--spec-type draft-mtp --spec-draft-n-max 3` con `-ngl 99` para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview-GGUF | 35B-A3B (56,4B en repo GGUF) | Texto + imagen | Apache-2.0 | no disponible | Hugging Face, llama.cpp |
| Qwen4-35B-A3B | 35B-A3B | Multimodal (origen) | no disponible | no disponible | Hugging Face |
| Solar Mini 4.5 | 34B-A3B | Texto | no disponible | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | Texto | no disponible | no disponible | no disponible |

Respecto a Qwen4-35B-A3B, Pine-1-Preview mejora en GPQA Diamond (86,4% frente a 85,1%), IFBench (50,9% frente a 45,9%) y fuga CJK en KoBALT-700 (8,7% frente a 59,4%), pero es inferior en AIME 2026 (83,3% frente a 93,3%), LiveCodeBench v6 (53,7% frente a 56,6%) y AutomationBench (26,7% frente a 46,7%). Frente a Solar Mini 4.5, Pine-1-Preview es claramente inferior en IFEval/IFBench y CLIcK/KMMLU-Pro/KoBALT, y superior en AutomationBench (26,7% frente a 13,3%).

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican tasas de fidelidad factual ni evaluaciones de calibracion mas alla del answer check 7/7 de las cuantizaciones.
- Fuga interlinguistica: KoBALT-700 CJK Leak del 8,7%, aunque menor que la de los modelos comparados, indica contaminacion residual de caracteres CJK en generacion coreana.
- Rendimiento inferior al modelo base Qwen4 en AIME 2026, LiveCodeBench y AutomationBench, pese a las mejoras en otras tareas.
- El autor publica correcciones de benchmarks (22-12-2026 y 23-12-2026), por lo que las cifras pueden cambiar.
- El modelo base esta etiquetado como "Preview"; no se garantiza estabilidad de versiones ni del formato GGUF.
- Contexto maximo no documentado: no se puede planificar despliegue de contexto largo sin validacion propia.
- Requiere llama.cpp b12969 o superior con soporte `--ple` y `draft-mtp`; versiones anteriores no cargaran correctamente PLE ni decodificacion especulativa.
- La distribucion GGUF hereda la licencia Apache-2.0 del modelo base; deben conservarse LICENSE y NOTICE en redistribuciones.
- Idiomas oficialmente soportados no declarados en metadatos: el uso en castellano no esta verificado.

## Enlaces

- [Xylolabs/Pine-1-Preview-GGUF en Hugging Face](https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF)
- [Xylolabs/Pine-1-Preview (modelo base)](https://huggingface.co/Xylolabs/Pine-1-Preview)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Guia Model Zoo de Pine-1-Preview-GGUF](https://modelzoo.xylolabs.com/m/pine-1-preview-gguf/)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Xylolabs](https://xylolabs.com/en/)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/accuracy-by-size.csv)
