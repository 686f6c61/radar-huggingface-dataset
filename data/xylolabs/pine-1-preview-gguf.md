# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview-GGUF es la version cuantizada en formato GGUF de Pine-1-Preview, un modelo multimodal de tipo image-text-to-text desarrollado por Xylolabs. Se trata de un modelo MoE (Mixture of Experts) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, afinado a partir de Qwen/Qwen4-35B-A3B y orientado a razonamiento, generacion de codigo y uso de herramientas, con soporte adicional de coreano.

Esta publicacion concreta contiene las cuantizaciones GGUF para llama.cpp, con cabecera MTP (multi-token prediction) integrada, proyectores de vision (mmproj), sidecars MTP independientes y tablas de embedding por capa (PLE) intercambiables. Requiere llama.cpp build b12969 o superior para aprovechar el engram externo `--ple` y la decodificacion especulativa `draft-mtp`.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B con cuantizaciones de 35,7 GB (Q4_K_M) y 60 GB (Q8_0), manteniendo divergencia KL muy baja respecto a BF16 (0,025 y 0,015 respectivamente) y con soporte nativo de decodificacion especulativa, lo que reduce la latencia en despliegues locales y en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 capas Gated DeltaNet + Sparse Attention, 256 expertos, encoder de vision, MTP nativo |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la model card del modelo base indica 35B-A3B |
| Parametros activos | 3B (A3B) segun la model card del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M; PLE en Q8_0 o IQ4_NL; mmproj en Q8_0 y BF16; sidecars MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible en la ficha; la model card del modelo base menciona soporte de coreano ademas de ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado de Qwen/Qwen4-35B-A3B mediante fine-tuning de Xylolabs para razonamiento, codigo y uso de herramientas. La arquitectura combina 40 capas hibridas de Gated DeltaNet y Sparse Attention, 256 expertos, una tabla de n-gramas de 20B (denominada PLE, per-layer embedding) y un encoder de vision. Incluye una cabecera MTP (multi-token prediction) nativa que permite decodificacion especulativa sin drafter externo.

La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La publicacion GGUF anade, respecto al modelo base, cuantizaciones optimizadas con imatrix, proyectores de vision separados y sidecars MTP independientes para sustituir la cabecera embebida por versiones de mayor precision.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con resultados destacados en AIME 2026 (83,3%) y GPQA Diamond (86,4%).
- Generacion y comprension de codigo, con LiveCodeBench v6 del 57,7% y HumanEval+ del 78,7%.
- Capacidades multimodales de vision: el pipeline es image-text-to-text y se apoya en los proyectores `mmproj-Pine-1-Preview-Q8_0.gguf` o `mmproj-Pine-1-Preview-BF16.gguf`.
- Soporte de tool calling y uso de herramientas, medido en AutomationBench (Zapier 60Q) con un 26,7%.
- Razonamiento agente y multi-paso, con IFEval en ingles del 90,4% e IFBench del 50,9%.
- Capacidades multilingues con enfasis en coreano: CLIcK 79,8%, KMMLU-Pro 70,2% y KoBALT 55,1%.
- Decodificacion especulativa nativa mediante la cabecera MTP embebida (`--spec-type draft-mtp`) o sidecars MTP externos.
- Tablas PLE intercambiables que pueden residir en RAM del sistema (`--ple`) para aliviar la VRAM.

## Casos de uso

- Asistente de codigo en local: con Q4_K_M (35,7 GB) puede ejecutarse en una GPU de 48 GB o en configuraciones multi-GPU consumer, ofreciendo generacion de codigo con HumanEval+ del 78,7% y soporte de tool calling para integrarse en editores o pipelines de CI/CD.
- Atencion al cliente multilingue con enfasis en coreano: los resultados en CLIcK (79,8%) y KMMLU-Pro (70,2%) lo hacen adecuado para despliegues en mercados coreanos, aunque la longitud de contexto no esta documentada.
- Automatizacion de flujos con herramientas: el soporte de function calling y los resultados en AutomationBench (26,7%) permiten construir agentes que invocan APIs externas, si bien conviene validar el comportamiento en el dominio concreto.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto, usando el proyector mmproj Q8_0 en servidor llama.cpp.
- Razonamiento matematico y cientifico asistido: AIME 2026 del 83,3% y GPQA Diamond del 86,4% lo sitúan como opcion para tutoria o resolucion de problemas tecnicos, con la cautela de que el contexto maximo no esta publicado.
- Despliegue en servidor con decodificacion especulativa: la cabecera MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 3`) reduce la latencia de generacion en llama-server sin necesidad de un modelo drafter separado.
- Inferencia con descarga de PLE a RAM: en equipos con VRAM limitada, `--ple ple-Pine-1-Preview-Q8_0.gguf -ot per_layer_token_embd=CPU` permite mantener la tabla PLE en memoria del sistema y reservar la GPU para los pesos principales.

## Benchmarks y rendimiento

La model card del modelo base incluye la siguiente comparativa (porcentajes; en la fila de parametros se indica la configuracion):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 57,7% / 78,7% | 66,3% / 80,5% | 55,4% / 78,7% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| 2027 CSAT (Std /450) | 383,3 | 365,5 | 347,6 | 395,0 |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7% | 13,7% | 28,1% | 59,4% |

La model card advierte de correcciones publicadas el 2026-12-22: las puntuaciones previas de Qwen4-35B-A3B provenian de ejecuciones con limite de respuesta de 4.096 tokens o menos y dos de su propio checkpoint; ahora usan limites iguales. Ademas, para otros modelos HumanEval+, BFCL, HLE y MBPP+ podrian estar hasta 12,2, 3,6, 2,0 y 0,5 puntos por debajo por fallos de evaluacion, y LiveCodeBench tambien podria verse afectado.

Respecto a la fidelidad de las cuantizaciones GGUF frente a BF16 (medido en NVIDIA H200 con llama.cpp, `-ngl 99`, contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answer check |
|---|---:|---:|---|---|---|---|
| Xylolabs Q8_0 (PLE Q8_0) | 59,99 GB | 0,014724 | 0,018401 / 93,91% | 0,006530 / 96,96% | 0,019241 / 94,51% | 7/7 |
| Xylolabs Q4_K_M (PLE IQ4_NL) | 35,73 GB | 0,025100 | 0,029135 / 92,55% | 0,011420 / 96,09% | 0,034744 / 92,91% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 59,99 GB de pesos; Q4_K_M ocupa 35,73 GB. A estos tamanos hay que sumar la cabecera MTP embebida (915 MB en Q8_0 y 557 MB en Q4_K_M), el proyector de vision si se usa, la KV cache y el margen de contexto.
- GPU recomendadas: la model card cita NVIDIA H200 para las mediciones de precision; por tamano, Q8_0 requiere GPUs de 80 GB (H100/H200) o multi-GPU, mientras que Q4_K_M puede caber en una GPU de 48 GB (A6000, L40S) o en configuraciones multi-GPU.
- GPU consumer: Q4_K_M (35,7 GB) no cabe en una RTX 4090 de 24 GB sin descargar capas a CPU o usar PLE en RAM; Q8_0 queda fuera de cualquier GPU consumer individual.
- Opciones de despliegue: llama.cpp build b12969 o superior (`llama-server`, `llama-cli`), con soporte de `--jinja`, `--mmproj`, `--ple` y `--spec-type draft-mtp`. El modelo tambien esta marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: no se han publicado cifras concretas de latencia o tokens por segundo en la informacion disponible; la decodificacion especulativa con `--spec-draft-n-max 3` esta pensada para reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview (GGUF) | 35B-A3B (metadatos Hub: 56,38B) | no disponible | AIME 2026 83,3%, MMLU-Pro 83,6%, KoBALT 55,1% | Apache-2.0 | GGUF en Hugging Face |
| Solar Mini 4.5 | 34B-A3B | no disponible | AIME 2026 90,0%, IFEval 96,3%, CLIcK 90,8% | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | AIME 2026 93,3%, MMLU-Pro 80,4%, KoBALT 58,9% | no disponible | no disponible |
| Qwen4-35B-A3B | 35B-A3B | no disponible | AIME 2026 93,3%, HumanEval+ 91,8%, AutomationBench 46,7% | no disponible | Hugging Face (modelo base) |

Pine-1-Preview destaca en MMLU-Pro (83,6%, por encima de Solar Mini 4.5 y Mi:dm K 3.0 Pro) y en pureza CJK (KoBALT-700 CJK Leak 8,7%, el mejor de la tabla), pero queda por detras de Solar Mini 4.5 en IFEval/IFBench y en los benchmarks coreanos, y de Qwen4-35B-A3B en HumanEval+ y AutomationBench.

## Limitaciones y advertencias

- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- La model card del modelo base advierte de correcciones de evaluacion publicadas el 2026-12-22; algunas puntuaciones de modelos comparados podrian estar infravaloradas por fallos de grading, lo que afecta a la fiabilidad de la comparativa.
- Los resultados en AutomationBench (26,7%) y IFBench (50,9%) sugieren margen de mejora en agentes y seguimiento de instrucciones complejas; conviene validar en el dominio de produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen/Qwen4-35B-A3B conviene revisar las condiciones del modelo base antes de distribuirlo.
- Requiere llama.cpp build b12969 o superior; versiones anteriores no soportan `--ple` ni `draft-mtp` y no cargaran correctamente las funcionalidades descritas.
- El tamano del repo (138 GB) y los pesos Q8_0 (60 GB) implican requisitos de almacenamiento y VRAM considerables; Q4_K_M es la opcion practica para equipos de 48 GB o configuraciones con descarga a CPU.
- La cabecera MTP embebida anade 557-915 MB segun cuantizacion; si se sustituye por un sidecar externo hay que pasar `-md` y `-ngld` correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web de Xylolabs: https://xylolabs.com/en/
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card del repositorio GGUF (no se proporciona URL directa)
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
