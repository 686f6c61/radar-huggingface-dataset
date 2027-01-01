# UraionLabs/Uraion-2.0-35B-MLX-oQ2e

## Resumen

Uraion 2.0 35B MLX oQ2e es una cuantización de precisión mixta en formato MLX del modelo Uraion 2.0 35B de Uraion Labs, orientada a ejecución local en Apple Silicon (Metal, memoria unificada). El modelo base es un transformer de tipo MoE con 35.000 millones de parámetros y aproximadamente 3.000 millones activos (según la nomenclatura 35B-A3B), con arquitectura Qwen4 MoE, capa DeltaNet y una ventana de contexto declarada de 1M de tokens en las etiquetas del repositorio.

La relevancia de esta ficha está en la compresión extrema: el build oQ2e ocupa 27,27 GB en disco con 3,84 bits por peso efectivos, lo que permite cargarlo en equipos con 24-32 GB de memoria unificada mediante la tabla PLE mapeada desde SSD (`qwen4_ple_ssd_offload`). El coste es una pérdida de fidelidad notable frente al BF16 (KLD medio de 0,3251 y +12,85 % de perplejidad), por lo que la propia model card recomienda oQ4e como punto de partida y coloca a oQ2e como la variante más agresiva de la familia.

El modelo se presenta como orientado a generación de texto, código, razonamiento conciso y flujos agénticos con tool calling. Su licencia es Apache 2.0 y los idiomas declarados en el repositorio se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`) con capa DeltaNet |
| Parametros totales | 35B (familia 35B-A3B; recuento de parámetros no verificado) |
| Parametros activos | A3B, aproximadamente 3.000 millones (según nomenclatura del repositorio) |
| Longitud de contexto | 1M de tokens (según etiqueta `1m-context`; no verificada en la información disponible) |
| Tipos de cuantizacion | oQ2e, cuantización de precisión mixta con matriz de importancia (imatrix), `group_size=64`, bfloat16, 3,84 BPW efectivos; familia oQe en 2, 2.5, 2.7, 3, 3.5, 4, 5, 6 y 8 bits |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado en las etiquetas como `qwen4_moe` y `qwen4-35b-a3b`, con una capa DeltaNet y soporte de contexto de hasta 1M de tokens según las etiquetas del repositorio. La versión publicada aquí no es un modelo entrenado desde cero, sino una cuantización derivada directamente del checkpoint BF16 sin cuantizar (`UraionLabs/Uraion-2.0-35B`), generada con la cuantización oQe con matriz de importancia de oMLX 0.8.10.dev2, en bfloat16 y con calibración por streaming de capas (`group_size=64`). No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por fases de RLHF o DPO.

La cuantización y la fidelidad publicadas en la información disponible son las siguientes: el build oQ2e ocupa 27,27 GB con 3,84 BPW; la evaluación de fidelidad se realizó sobre 32.704 posiciones de predicción de siguiente token (64 × 512) en WikiText-2, MBPP y MMLU STEM, comparando contra logits BF16 de referencia (PPL de referencia 4,872). Para oQ2e se reporta KLD medio de 0,3251, divergencia Top-1 del 19,21 % y un incremento de perplejidad del 12,85 %. La model card proporciona además el repositorio de la versión GGUF, pero no ofrece detalles sobre innovaciones adicionales como decodificación especulativa o atención lineal más allá de la capa DeltaNet.

## Capacidades

- Generación de texto y razonamiento específicamente orientado a software engineering, matemáticas y resolución de tareas de tipo SWE.
- Modo de razonamiento conciso con etiquetas think, optimizado para reducir el número de tokens de razonamiento.
- Soporte de tool calling y function calling, pensado para agentes de codificación y flujos multi-paso.
- Capacidades de agente y ejecución de tareas multi-paso (agentic coding, tareas con herramientas).
- Capacidad de manejo de contexto de hasta 1M de tokens según la etiqueta del repositorio.
- Capacidad matemática y de preguntas de conocimiento (GPQA, HumanEval aparecen como etiquetas de evaluación).
- Compatibilidad con runtimes MLX / oMLX (mlx-lm, mlx-vlm) en Apple Silicon y con GGUF (1-16 bits) en la familia del proyecto.
- Capacidad en modo de razonamiento: no se describe explícitamente en la información disponible; la model card cita niveles de `reasoning_effort high` en la evaluación del modelo base.

## Casos de uso

- Desarrollo de software asistido en local: el modelo está entrenado y evaluado para tareas de tipo SWE y HumanEval; su soporte de tool calling permite integrarlo en un flujo de edición de código con acceso a archivos y terminal en una máquina Apple Silicon.
- Agentes de codificación multi-paso: con 1M de contexto declarado y soporte de multi-step reasoning, puede mantener el estado de una tarea de refactorización o depuración larga sin perder el historial de interacciones.
- Autocompletado y revisión de código en entornos privados: la cuantización oQ2e y la ejecución en MLX permiten desplegar el modelo en un portátil con 24-32 GB de memoria unificada sin enviar datos a la nube (orientación `private-ai`).
- Consulta de documentación técnica y código extenso: con la ventana de contexto declarada, el modelo puede leer varios archivos de un proyecto y responder preguntas sobre la API o los módulos relevantes.
- Asistente de razonamiento matemático y científico: las etiquetas `math` y `gpqa` indican cobertura de problemas de conocimiento y cálculo; el modo de razonamiento permite obtener trazas breves con etiquetas think.
- Automatización de tareas de análisis de datos o scripts en entornos con tool calling: el modelo puede invocar funciones de cálculo o consulta con las herramientas que se le definan, reduciendo el número de tokens consumidos gracias al razonamiento conciso.
- Evaluación de modelos en equipos con memoria limitada: la familia oQe (oQ2e a oQ8e) permite comparar fidelidad y tamaño en un mismo hardware, por ejemplo para decidir el punto de cuantización para una aplicación de inferencia local.

## Benchmarks y rendimiento

El modelo base (Uraion 2.0 35B) dispone de benchmarks de referencia medidos con `llama.cpp b13733` (UD-IQ4_XS + delta float32, NVIDIA L4 de 24 GB, temperature 0.0, seed 42, reasoning_effort high, 1 muestra por ítem, max_tokens 6144 en single-turn y 4096 en SWE por turno). Esta versión MLX oQ2e no ha sido reevaluada, como indica la propia model card:

| Benchmark (referencia del modelo base) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Delta de tokens de razonamiento |
|---|---:|---:|---:|---:|
| Held-out multi-domain overall | 500 | 85,2 % (426/500) | 80,8 % (404/500) | −39,5 % |

Para la cuantización oQ2e sí se publican métricas de fidelidad frente a los logits BF16 de referencia:

| Metrica de fidelidad | Valor |
|---|---:|
| Tamano en disco | 27,27 GB |
| BPW | 3,84 |
| KLD medio | 0,3251 |
| Divergencia Top-1 | 19,21 % |
| Incremento de perplejidad | +12,85 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) medidos directamente sobre este build MLX oQ2e.

## Requisitos de hardware

- Memoria: 27,27 GB de pesos en disco; 14,47 GB residentes si se usa la tabla PLE mapeada desde SSD (`qwen4_ple_ssd_offload`). La model card sugiere 24-32 GB de RAM, con margen para macOS y la caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada (Metal); los dem�s entornos no son el objetivo declarado de este build, aunque el proyecto publica también una versión GGUF (1-16 bits) para otros runtimes.
- Cabe en GPU de consumo: no está pensado para GPUs discretas; el soporte es MLX y la gestión de memoria unificada de Mac. No se conocen pruebas en A100, H100 o RTX 4090 para este build concreto.
- Despliegue: MLX / oMLX (oMLX 0.8.10.dev2 para la cuantización, mlx-lm, mlx-vlm); familia GGUF disponible como alternativa para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La comparación directa disponible se hace contra la familia oQe del propio proyecto y contra el modelo base:

| Modelo | Tamano (GB) | BPW | KLD medio | Divergencia Top-1 | Delta PPL | RAM sugerida |
|---|---:|---:|---:|---:|---:|---|
| oQ4e | 35,22 | 4,96 | 0,0563 | 8,27 % | +0,53 % | 32 GB+ |
| oQ3e | 30,86 | 4,34 | 0,1224 | 11,79 % | +1,80 % | 32 GB+ |
| oQ2.7e | 28,50 | 4,01 | 0,2636 | 17,30 % | +9,58 % | 24-32 GB |
| oQ2e (este) | 27,27 | 3,84 | 0,3251 | 19,21 % | +12,85 % | 24-32 GB |
| BF16 base | no disponible | no disponible | referencia | 0 % | 0 % | no disponible |

Frente a Qwen4-35B-A3B, en los benchmarks de referencia del modelo base, Uraion 2.0 35B obtiene 85,2 % frente a 80,8 % en el conjunto held-out multi-dominio de 500 tareas, con un −39,5 % de tokens de razonamiento. No se dispone de comparativas de esta cuantización oQ2e frente a cuantizaciones GGUF de modelos similares.

## Limitaciones y advertencias

- La cuantización oQ2e es la más agresiva de la familia: KLD medio de 0,3251 y divergencia Top-1 de 19,21 % indican una pérdida significativa de fidelidad frente a BF16. La model card recomienda oQ4e como punto de partida.
- El repositorio declara únicamente inglés como idioma soportado; el rendimiento en castellano no está documentado y puede ser degradado.
- No se han publicado resultados de tareas (razonamiento, código, matemáticas) sobre este build MLX; los benchmarks de la model card son del modelo base cuantizado en GGUF con llama.cpp y no son extrapolables.
- Riesgo de alucinación: no se dispone de evaluación de alucinación en la información proporcionada; al ser un modelo de 2 bits efectivos, la degradación en tareas factuales puede ser superior a la documentada por la métrica KLD.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricción de hardware: los pesos son safetensors en formato MLX y están destinados a Apple Silicon; no se garantiza carga en CUDA, y el tamaño en disco de 27,27 GB no es directamente portable a GPUs discretras sin recuantizar.
- Licencia Apache 2.0: permite uso comercial con atribución; sin embargo, la model card clasifica el modelo como `experimental`, y el autor no ofrece evidencia de producción a gran escala.
- La ventana de 1M de tokens procede de etiquetas del repositorio y no está validada con mediciones en la información disponible; el tamaño de la caché KV a esa longitud no está documentado.
- El motor de inferencia oMLX 0.8.10.dev2 es una versión de desarrollo; se recomienda fijar versión y validar con `smoke_test.json` y `SHA256SUMS` antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que no permite corroborar estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Familia GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion 2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2e/blob/main/LICENSE
- Web del autor: https://uraionlabs.com/
- Archivos de referencia citados en la model card: `quantization_info.json`, `quant_fidelity.json`, `oq_imatrix_report.json`, `smoke_test.json`, `SHA256SUMS` (en el repositorio del modelo).
