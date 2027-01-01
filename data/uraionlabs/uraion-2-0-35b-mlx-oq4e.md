# UraionLabs/Uraion-2.0-35B-MLX-oQ4e

## Resumen

Uraion 2.0 35B MLX oQ4e es una cuantización de precisión mixta en formato MLX del modelo base UraionLabs/Uraion-2.0-35B, desarrollada por Uraion Labs para ejecución local en Apple Silicon aprovechando la memoria unificada y Metal. El modelo subyacente es un transformer MoE de arquitectura Qwen4 (con atención DeltaNet y etiquetas de contexto de 1M), con 35B de parámetros totales y 3B activos según los identificadores del repositorio (35b-a3b), orientado a generación de texto, razonamiento, código, matemáticas y flujos agénticos con tool calling.

La variante oQ4e emplea cuantización por matrices de importancia (imatrix) con group_size=64 en bfloat16, calibración por capas y una tabla PLE mapeada en SSD para reducir la huella residente. Ocupa 35,22 GB en disco y 22,41 GB residentes (4,96 BPW efectivos), lo que la convierte en el punto de partida recomendado por el autor para máquinas con 32 GB o más de RAM unificada, con una degradación medida frente a BF16 de 0,0563 KLD medio y +0,53% de perplejidad.

Su relevancia ahora radica en que permite ejecutar un MoE de 35B con capacidades de agente y contexto largo en ordenadores Mac sin GPU dedicada, manteniendo fidelidad verificada frente al checkpoint BF16 original y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen4 (familia qwen4_moe, con DeltaNet) |
| Parametros totales | 35B (identificador 35b-a3b; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (según identificador 35b-a3b; no verificado) |
| Longitud de contexto | 1M tokens (según etiqueta 1m-context; no verificado en esta build) |
| Tipos de cuantizacion | oQ4e: 4 bits mixto, group_size=64, imatrix, bfloat16, 4,96 BPW efectivos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token según los identificadores del repositorio. Incorpora atención DeltaNet y está diseñado para contexto de hasta 1M de tokens, con soporte de razonamiento en modo think y razonamiento conciso orientado a eficiencia de tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La build oQ4e se generó directamente desde el checkpoint BF16 sin cuantizar mediante oMLX 0.8.10.dev2 con cuantización por matrices de importancia (imatrix), calibración por streaming de capas y group_size=64. La fidelidad se evaluó sobre una porción fija de 64 × 512 tokens (WikiText-2 test, MBPP test y MMLU STEM test; 32.704 posiciones) frente a logits BF16 exactos: KLD medio de 0,0563, divergencia top-1% de 8,27% y ΔPPL de +0,53%. Incluye offload de la tabla PLE a SSD (`qwen4_ple_ssd_offload`), que reduce la memoria residente a 22,41 GB.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con etiquetas think y modo de razonamiento conciso (concise-reasoning) orientado a reducir tokens de pensamiento.
- Generación de código y tareas de ingeniería de software (swe, coding-agent).
- Matemáticas y razonamiento científico (etiquetas gpqa y humaneval en el repositorio).
- Tool calling y function calling.
- Uso como agente con razonamiento multi-paso.
- Contexto largo de hasta 1M tokens (según etiquetas; no verificado en esta build).
- Ejecución local en Apple Silicon con memoria unificada (privacidad, private-ai).

## Casos de uso

- Asistente de código local en Mac: integrado vía mlx-lm o mlx-vlm para autocompletado, refactorización y explicación de código en un flujo privado sin conexión a la nube, aprovechando el soporte de tool calling y el modo de razonamiento conciso para reducir latencia percibida.
- Agente de ingeniería de software (SWE): el modelo puede resolver incidencias en repositorios locales con bucles de edición y ejecución de herramientas, adecuado por su entrenamiento declarado en tareas swe y agentic.
- Automatización de atención al cliente en inglés: conversaciones multi-turno con historial extenso gracias a la ventana de contexto de 1M tokens, ejecutándose en hardware Apple para privacidad de datos.
- Análisis y generación de documentación técnica: resumen de repositorios y ficheros largos dentro del contexto extendido, con salida en inglés.
- Tutoría y resolución de problemas matemáticos y científicos: el modelo está etiquetado con capacidades de math, GPQA y razonamiento, y su modo think permite trazas de razonamiento auditables.
- Prototipado de pipelines agénticos en investigación: ejecución local con MLX en Mac para experimentar con tool calling y razonamiento multi-paso sin coste de API.
- Procesamiento por lotes offline en estaciones de trabajo Mac: generación de texto o código sobre conjuntos de datos privados aprovechando la memoria unificada y el offload SSD de la tabla PLE.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo padre (BF16) según la model card, medidos con llama.cpp b13733 (UD-IQ4_XS + delta float32, NVIDIA L4 24 GB, temperature 0.0, seed 42, reasoning_effort high, 1 muestra por ítem) y **no** se han vuelto a ejecutar en esta build MLX.

| Benchmark (referencia del padre) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Δ tokens de pensamiento |
|---|---:|---:|---:|---:|
| Multi-dominio held-out global | 500 | 85,2% (426/500) | 80,8% (404/500) | −39,5% |

No se han publicado en la información disponible resultados completos de MMLU, HumanEval o GSM8K desglosados para esta build.

## Requisitos de hardware

- Memoria unificada: 32 GB o más recomendados para oQ4e según el autor, con offload SSD de la tabla PLE (22,41 GB residentes); el repo en disco ocupa 35,2 GB.
- Entorno objetivo: Apple Silicon (Metal, memoria unificada). No aplica a GPU NVIDIA/AMD.
- Opciones de despliegue: runtime oMLX / MLX (mlx-lm, mlx-vlm); existe repo GGUF hermano (1-16 bits) para otros runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uraion-2.0-35B-MLX-oQ4e | 35B totales / 3B activos (según etiquetas) | 1M (según etiquetas) | Apache 2.0 | safetensors MLX | Build 4-bit; 35,22 GB; KLD 0,0563 vs BF16 |
| Uraion-2.0-35B-MLX-oQ8e | 35B totales / 3B activos | 1M (según etiquetas) | Apache 2.0 | safetensors MLX | 62,04 GB; 8,73 BPW; KLD 0,0246; RAM 64 GB+ |
| Uraion-2.0-35B-MLX-oQ3e | 35B totales / 3B activos | 1M (según etiquetas) | Apache 2.0 | safetensors MLX | 30,86 GB; 4,34 BPW; KLD 0,1224; ΔPPL +1,80% |
| Uraion-2.0-35B-GGUF | 35B totales / 3B activos | 1M (según etiquetas) | Apache 2.0 | GGUF | Builds de 1 a 16 bits |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Referencia en benchmarks del padre: 80,8% vs 85,2% de Uraion |

## Limitaciones y advertencias

- Idiomas: solo inglés según el campo language; no hay soporte multilingüe declarado.
- La cuantización oQ4e introduce degradación medible: 8,27% de divergencia top-1 y +0,53% de perplejidad frente a BF16; oQ3e y menores empeoran notablemente (ΔPPL hasta +12,85% en oQ2e).
- El recuento de parámetros (35B/3B) proviene de identificadores y no está verificado por el autor de la ficha; no debe usarse para inferir tamaño de pesos o VRAM.
- Los benchmarks publicados corresponden al modelo padre en llama.cpp sobre NVIDIA L4 y no a esta build MLX; el rendimiento en Mac puede diferir.
- Riesgo de alucinación: no se han publicado evaluaciones de toxicidad, sesgos o tasas de alucinación para esta variante.
- Repositorio marcado como experimental; el autor no garantiza estabilidad para producción sin pruebas propias.
- Requiere entorno Apple Silicon y runtime MLX; la tabla PLE con offload SSD añade dependencia de la velocidad del almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE y la procedencia del modelo padre (posible ascendencia Qwen4) por obligaciones de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Variantes MLX: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ8e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ6e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ5e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.5e · https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ4e/blob/main/LICENSE
- web de Uraion Labs: https://uraionlabs.com/
- Ficheros de procedencia: quantization_info.json, oq_imatrix_report.json, smoke_test.json, SHA256SUMS y quant_fidelity.json en el repositorio.
