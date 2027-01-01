# UraionLabs/Uraion-2.0-35B-MLX-oQ5e

## Resumen

Uraion-2.0-35B-MLX-oQ5e es una cuantización de precisión mixta del modelo Uraion-2.0-35B desarrollada por UraionLabs, publicada bajo el identificador `UraionLabs/Uraion-2.0-35B-MLX-oQ5e`. Está pensada para ejecutarse en Apple Silicon mediante MLX y el runtime oMLX, aprovechando la memoria unificada de los equipos Mac. La cuantización emplea el método `oQe` de matrices de importancia (`imatrix`) con `group_size=64`, calibración en `bfloat16` y un tamaño efectivo de 5,89 bits por peso (BPW).

El modelo base es de tipo MoE con arquitectura Qwen4 (`qwen4_moe`, `35b-a3b`), con atención DeltaNet y un contexto declarado de hasta 1 millón de tokens, orientado a código, ingeniería de software, razonamiento, matemáticas y uso agéntico con llamada a herramientas. Esta build ocupa 41,86 GB en disco y requiere del orden de 48 GB o más de memoria unificada según la propia tabla de fidelidad del autor.

Su relevancia práctica radica en que permite ejecutar localmente un modelo de 35B con contexto muy largo en equipos Mac, con una pérdida de fidelidad medida de 0,0357 KLD medio y un incremento de perplejidad del 0,31 % frente a la referencia BF16. La licencia Apache 2.0 facilita el uso comercial, aunque el propio autor etiqueta el modelo como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`) con DeltaNet; etiquetada como `35b-a3b` |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura `35b-a3b`; dato no verificado) |
| Longitud de contexto | Hasta 1M de tokens (según etiqueta `1m-context`) |
| Tipos de cuantizacion | Cuantización mixta MLX `oQ5e` con `imatrix`, `group_size=64`, calibración en `bfloat16`; 5,89 BPW efectivos. La familia incluye oQ8e, oQ6e, oQ5e, oQ4e, oQ3.5e, oQ3e, oQ2.7e, oQ2.5e y oQ2e |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` para MLX; existe una build GGUF hermana en el mismo repositorio de familia |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen4 en su variante MoE `35b-a3b`, con atención DeltaNet y soporte de ventanas de contexto declaradas de hasta 1 millón de tokens. Se trata de un modelo de mezcla de expertos con un tamaño total de 35B y una nomenclatura que apunta a unos 3B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. El autor incluye etiquetas de razonamiento conciso y eficiencia de tokens, además de capacidades de generación de código, ingeniería de software, razonamiento matemático y uso agéntico con llamada a funciones.

Los detalles concretos del entrenamiento del modelo base, como el número de tokens, la composición del dataset o el uso de RLHF/DPO, no están disponibles en la información proporcionada. La cuantización específica de este repositorio se generó a partir del checkpoint BF16 no cuantizado mediante la cuantización `oQe` con matrices de importancia de oMLX `0.8.10.dev2`, con calibración por capas en streaming y `group_size=64`. El autor documenta fidelidad de cuantización sobre una porción pública de 64 secuencias de 512 tokens (32.704 posiciones), compuesta por WikiText-2, MBPP y MMLU STEM, frente a logits de referencia BF16 con perplejidad 4,872.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (`thinking`), incluyendo razonamiento conciso y eficiente en tokens.
- Generación y asistencia de código, orientada a ingeniería de software y tareas tipo SWE.
- Razonamiento matemático y científico, con etiquetas asociadas a GPQA y HumanEval.
- Llamada a herramientas y funciones (`tool-calling`, `function-calling`).
- Uso agéntico y razonamiento multi-paso (`agent`, `agentic`, `coding-agent`).
- Contexto largo declarado de hasta 1 millón de tokens.
- Ejecución local en Apple Silicon mediante MLX y oMLX, con memoria unificada y descarga por mmap de la tabla PLE en SSD (`qwen4_ple_ssd_offload`).
- Soporte declarado de `mlx-lm` y `mlx-vlm` como librerías de ejecución.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede mantener conversaciones multi-turno sobre bases de código gracias a su ventana de hasta 1M de tokens y a sus etiquetas de razonamiento y generación de código, sin enviar código a servicios externos.
- Agente de ingeniería de software: con soporte de llamada a herramientas y razonamiento multi-paso, puede encadenar lectura de ficheros, ejecución de comandos y edición de parches en un flujo agéntico local.
- Generación de código en producción asistida: se puede integrar en pipelines que invoquen el modelo mediante `mlx-lm` para autocompletado, revisión o generación de tests, manteniendo la privacidad del código.
- Atención al usuario o soporte técnico privado: el contexto largo permite incluir historiales extensos o documentación completa en una sola ventana, y el modo de razonamiento conciso reduce el consumo de tokens en respuestas acotadas.
- Análisis de documentación técnica y código fuente extenso: la ventana de 1M tokens permite cargar repositorios o manuales completos para consultas y resúmenes en un equipo Mac con memoria unificada suficiente.
- Prototipado e investigación con modelos de razonamiento: útil para experimentar con ajustes de `reasoning_effort`, comparar fidelidad entre builds oQ y medir la pérdida de perplejidad antes de desplegar.
- Evaluación de cuantizaciones en local: el repositorio incluye informes de fidelidad (`quant_fidelity.json`, `oq_imatrix_report.json`), lo que permite reproducir comparativas de KLD y divergencia top-1 entre builds.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo padre y no se volvieron a ejecutar en esta build MLX. Se midieron con `llama.cpp b13733` (`UD-IQ4_XS` + delta en float32, NVIDIA L4 de 24 GB, temperatura 0,0, semilla 42, `reasoning_effort = high`, 1 muestra por ítem). La tabla del autor está truncada en la información disponible, por lo que solo se reproduce la fila completa.

| Benchmark (referencia del padre) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Delta de tokens de pensamiento |
|---|---:|---:|---:|---:|
| Held-out multi-domain overall | 500 | 85,2 % (426/500) | 80,8 % (404/500) | -39,5 % (ambos...) |

Métricas de fidelidad de cuantización de esta build frente a BF16 (64 × 512 tokens, 32.704 posiciones; perplejidad de referencia 4,872):

| Build | Tamano (GB) | BPW | KLD medio | Divergencia Top-1 % | Delta de perplejidad | RAM sugerida |
|---|---:|---:|---:|---:|---:|---:|
| oQ8e | 62,04 | 8,73 | 0,0246 | 5,62 % | +0,28 % | 64 GB+ |
| oQ6e | 48,72 | 6,86 | 0,0269 | 5,80 % | +0,28 % | 48 GB+ |
| **oQ5e** | **41,86** | **5,89** | **0,0357** | **6,52 %** | **+0,31 %** | 48 GB+ |
| oQ4e | 35,22 | 4,96 | 0,0563 | 8,27 % | +0,53 % | 32 GB+ |
| oQ3.5e | 31,83 | 4,48 | 0,1252 | 11,90 % | +1,08 % | 32 GB+ |
| oQ3e | 30,86 | 4,34 | 0,1224 | 11,79 % | +1,80 % | 32 GB+ |
| oQ2.7e | 28,50 | 4,01 | 0,2636 | 17,30 % | +9,58 % | 24–32 GB |
| oQ2.5e | 27,83 | 3,92 | 0,2960 | 18,44 % | +11,88 % | 24–32 GB |
| oQ2e | 27,27 | 3,84 | 0,3251 | 19,21 % | +12,85 % | 24–32 GB |

El autor recomienda oQ4e como punto de partida y documenta que la RAM sugerida asume la descarga por mmap de la tabla PLE a SSD; conviene dejar margen para macOS y la caché KV.

## Requisitos de hardware

- Almacenamiento: 41,9 GB para este repositorio (los pesos completos suman 41,86 GB en disco).
- Memoria unificada: 26,50 GB residentes según el autor, con la tabla PLE descargada por mmap desde SSD; el autor sugiere 48 GB o más para ejecutar con margen.
- Plataforma: Apple Silicon con Metal y memoria unificada. El modelo está orientado a Mac y no es la build adecuada para GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX y oMLX (runtime nativo de esta build), con soporte declarado de `mlx-lm` y `mlx-vlm`. Para entornos no Apple existe una build GGUF hermana.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor consumo: oQ4e requiere 35,22 GB en disco y se recomienda a partir de 32 GB de RAM; las builds oQ2.x bajan a unos 27 GB en disco pero duplican o triplican la divergencia top-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion-2.0-35B-MLX-oQ5e (esta build) | 35B totales, 3B activos (nomenclatura) | Hasta 1M | KLD 0,0357 frente a BF16; referencia del padre 85,2 % en 500 tareas held-out | Apache 2.0 | MLX en Hugging Face |
| Uraion-2.0-35B-MLX-oQ4e | 35B totales, 3B activos | Hasta 1M | KLD 0,0563 y delta de perplejidad +0,53 % | Apache 2.0 | MLX en Hugging Face; recomendada por el autor |
| Uraion-2.0-35B (padre BF16) | 35B totales, 3B activos | Hasta 1M | Referencia BF16 sin pérdida de cuantización | Apache 2.0 | Hugging Face |
| Uraion-2.0-35B-GGUF | 35B totales, 3B activos | Hasta 1M | No disponible en la información proporcionada (build hermana) | Apache 2.0 | Hugging Face; de 1 a 16 bits |
| Qwen4-35B-A3B | 35B totales, 3B activos | No disponible en la información proporcionada | 80,8 % (404/500) en la comparativa del autor | No disponible en la información proporcionada | Usado como referencia en la tabla del autor |

## Limitaciones y advertencias

- El autor etiqueta el modelo como experimental; no hay garantía de estabilidad en producción.
- Solo se declara soporte del idioma inglés (`en`); los resultados en castellano no están documentados.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de veracidad en esta build.
- Sesgos: no disponibles en la información proporcionada.
- La cuantización introduce pérdida: con oQ5e, la divergencia top-1 es del 6,52 % y la perplejidad aumenta un 0,31 %; las builds más pequeñas degradan notablemente más la fidelidad.
- Los benchmarks publicados corresponden al modelo padre medido con `llama.cpp` y una cuantización distinta (`UD-IQ4_XS`), no a esta build MLX; no deben presentarse como resultados de oQ5e.
- La comparativa con Qwen4-35B-A3B en la información disponible está incompleta (fila truncada), por lo que no se pueden citar más métricas.
- El contexto de 1 millón de tokens es una etiqueta del modelo; el coste real de memoria de la caché KV en Apple Silicon puede limitar el uso práctico de ventanas muy largas.
- La ejecución requiere memoria unificada elevada (48 GB+ recomendados) y depende de la descarga a SSD de la tabla PLE.
- Requiere stack MLX/oMLX; no es portable directamente a entornos CUDA sin usar la build GGUF hermana.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` y los atributos del modelo base antes de redistribuir derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Build GGUF hermana: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Build oQ8e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e
- Build oQ6e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e
- Build oQ4e (recomendada): https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e
- Build oQ3.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e
- Build oQ3e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e
- Build oQ2.7e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e
- Build oQ2.5e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e
- Build oQ2e: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
- Licencia del repositorio: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e/blob/main/LICENSE
- Informe de fidelidad de cuantización: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e/blob/main/quant_fidelity.json
- Informe de matrices de importancia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e/blob/main/oq_imatrix_report.json
- Prueba de carga: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e/blob/main/smoke_test.json
- Sumas SHA256: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e/blob/main/SHA256SUMS
- Sitio del autor: https://uraionlabs.com/
