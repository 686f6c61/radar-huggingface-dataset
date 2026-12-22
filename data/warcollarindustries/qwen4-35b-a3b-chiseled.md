# WarCollarIndustries/Qwen4-35B-A3B-Chiseled

## Resumen

Qwen4-35B-A3B Chiseled es un fine-tuning del modelo MoE Qwen4-35B-A3B de Qwen, desarrollado por WarCollarIndustries dentro de su serie Chiseled. El objetivo declarado es doble: reducir los rechazos innecesarios mediante ablación direccional (técnica de "abliteration") y mejorar la eficiencia en tokens de razonamiento, ya que el modelo base en esfuerzo `xhigh` promediaba unas 205.000 tokens de salida por tarea en el Artificial Analysis Intelligence Index, más del doble de la mediana de modelos similares.

La arquitectura es un mixture of experts de 40 capas con aproximadamente 3.000 millones de parámetros activos por token y unos 56.800 millones de parámetros totales según los metadatos del Hub. Acepta texto e imágenes como entrada y produce texto, con niveles de esfuerzo de razonamiento configurables (`off`, `low`, `high`, `xhigh`) y soporte de predicción multi-token. Se distribuye en múltiples formatos (BF16, FP8, NVFP4, GGUF con imatrix, MLX y Strata) para facilitar el despliegue local y en servidor.

Es relevante para desarrolladores que quieren un modelo agéntico y de código con menos fricción de rechazos y menor consumo de tokens de razonamiento que el base, manteniendo el rendimiento en tareas largas de varios pasos. La licencia no está indicada en la información disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, Qwen4 (transformers, `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la ficha; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF (imatrix, IQ4_XS, Q4_K_M), MLX, Strata |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16 y FP8), GGUF, NVFP4, MLX, Strata |
| Modalidad | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | `off`, `low`, `high` (por defecto), `xhigh` |
| Tamano del repo | 168,1 GB (incluye todos los formatos) |
| Checkpoint BF16 / FP8 | ~106 GiB / ~56 GiB en disco |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE de 40 capas con unos 3.000 millones de parámetros activos por token. El fine-tuning de WarCollarIndustries aplica primero ablación direccional para reducir rechazos, después estabiliza el rendimiento en tareas largas de varios pasos y finalmente ajusta la eficiencia en tokens de razonamiento. El autor indica que la ablación puede debilitar el razonamiento, por lo que el orden de las etapas busca compensar ese efecto. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

El checkpoint conserva visión y predicción multi-token tanto en BF16 como en FP8. El razonamiento se controla mediante el parámetro `reasoning_effort` y el parser de razonamiento `qwen4` en vLLM; la model card menciona etiquetas think para el modo de razonamiento. Los benchmarks de BF16 se ejecutaron en dos NVIDIA H100, y las comprobaciones de MLX y Strata en una NVIDIA RTX PRO 6000 Blackwell.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`).
- Entrada de imágenes (pipeline `image-text-to-text`) con salida de texto.
- Programación y tareas de terminal, con etiquetas y referencias a terminal-bench y coding.
- Comportamiento agéntico y orientado a herramientas, con etiquetas de agentic y post-training.
- Generación de SVG (etiqueta `svg`).
- Eficiencia en tokens de razonamiento (etiquetas `efficient-thinking` y `token-efficient`).
- Multilingüe limitado a inglés y chino.
- Modelo "abliterated" y "uncensored": menos rechazos en solicitudes legítimas.
- Predicción multi-token en los checkpoints BF16 y FP8.
- Compatible con endpoints y con vLLM mediante `--reasoning-parser qwen4`.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código con razonamiento controlable; en `low` u `off` se reduce el consumo de tokens para tareas rutinarias y en `high` o `xhigh` se activa el razonamiento para depuración compleja.
- Agente de terminal y automatización de tareas: sus etiquetas de agentic y terminal-bench lo orientan a flujos de varios pasos con ejecución de comandos y razonamiento encadenado.
- Atención al cliente y conversación multi-turno: el modo conversacional y la reducción de rechazos permiten gestionar diálogos más naturales, aunque el contexto efectivo debe fijarse según el despliegue (el ejemplo de vLLM usa 32.768 tokens).
- Análisis de imágenes con salida de texto: al aceptar entrada de imagen, sirve para describir, resumir o extraer información de capturas y diagramas en inglés o chino.
- Generación de gráficos SVG: la etiqueta `svg` indica uso para producir ilustraciones vectoriales a partir de descripciones textuales.
- Despliegue en hardware de consumo o estación de trabajo: las builds GGUF (IQ4_XS de 28,84 GiB) y MLX/Strata permiten ejecutarlo fuera de clústeres H100.
- Evaluación de eficiencia de razonamiento: útil para investigadores que comparan el coste en tokens frente al modelo base y a Swift-Qwen4-35B-A3B.

## Benchmarks y rendimiento

La model card menciona comparaciones con el modelo base Qwen4-35B-A3B y con Swift-Qwen4-35B-A3B en el Artificial Analysis Intelligence Index, y una comparación entre builds Chiseled (BF16, FP8, NVFP4) sobre 822 preguntas con el mismo seed y límite de salida. Sin embargo, en la información proporcionada no aparecen las tablas numéricas completas de resultados (las secciones de benchmarks, NVFP4, GGUF, RCO, MLX y Strata están truncadas).

Datos concretos disponibles:

| Dato | Valor |
|---|---|
| Tokens de salida por tarea del base en `xhigh` | ~205.000 (más del doble de la mediana de modelos similares) |
| Tiempo medio por tarea del base | 33,7 minutos |
| Reducción de descarga FP8 frente a BF16 | 47% |
| Tamano IQ4_XS | 28,84 GiB |
| Preguntas en la comparativa entre builds | 822 |
| Ejecuciones por pregunta (BF16 y NVFP4) | 5 |
| Ejecuciones por pregunta (comparativa FP8/BF16/NVFP4) | 1 |

No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: BF16 ~106 GiB en disco, requiere dos H100 de 80 GB según el ejemplo de vLLM con `--tensor-parallel-size 2`; FP8 ~56 GiB, cabe en una H100 de 80 GB con `gpus=1`.
- GPU recomendadas: NVIDIA H100 (BF16 en 2 GPU, FP8 en 1), NVIDIA RTX PRO 6000 Blackwell (usada para MLX y Strata).
- Hardware de consumo: no se indica compatibilidad directa con GPU de consumo; la build GGUF IQ4_XS de 28,84 GiB podría requerir GPUs de gama alta o descarga parcial a CPU, dato no confirmado en la ficha.
- Opciones de despliegue: vLLM (con build compatible con Qwen4 y `--reasoning-parser qwen4`), llama.cpp/GGUF, MLX, Strata, NVFP4.
- Latencia y throughput: no disponibles; solo se conoce el tiempo medio por tarea del modelo base (33,7 minutos) en el índice de Artificial Analysis.
- Nota: los tamaños indicados son de archivo en disco; hay que reservar memoria adicional para contexto y runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Chiseled | ~56,8B totales, ~3B activos | No disponible (ejemplo 32.768) | Abliterated + eficiencia de tokens | No disponible | HF, múltiples formatos |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales, ~3B activos | No disponible | Base MoE con visión | No disponible | HF |
| Swift-Qwen4-35B-A3B (UkisAI) | ~56,8B totales, ~3B activos | No disponible | Fine-tuning de eficiencia | No disponible | HF |
| Nanbeige4.3-3B-Chiseled | No disponible | No disponible | Primer modelo de la serie Chiseled | No disponible | HF |

La comparativa se limita a los modelos citados en la model card; no hay datos de rendimiento numérico para contrastar en la información disponible.

## Limitaciones y advertencias

- La ablación direccional puede debilitar el razonamiento; el autor reconoce este riesgo y afirma haberlo compensado, pero no hay métricas completas en la información disponible para verificarlo.
- Riesgo de alucinación no cuantificado; el modo "uncensored" reduce rechazos, lo que puede aumentar la probabilidad de respuestas no filtradas en dominios sensibles.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Longitud de contexto no declarada en la ficha; el ejemplo de despliegue usa 32.768 tokens, por lo que contextos mayores requieren verificación.
- El ejemplo de vLLM requiere `--trust-remote-code`; el autor recomienda revisar el código del tokenizer antes de activarlo.
- Los tamaños de checkpoint son de archivo en disco; el consumo real de VRAM depende del runtime y del contexto.
- El modelo está orientado a entrada de imagen y texto; no se declara soporte de audio ni otras modalidades.
- La información de benchmarks está truncada en la fuente, por lo que no se pueden extraer conclusiones cuantitativas de rendimiento frente al base o a Swift.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-NVFP4
- Build GGUF Imatrix: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Build RCO allocation + Imatrix: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-RCO-Imatrix-GGUF
- Build MLX: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-MLX
- Build Strata: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-Strata
- Serie Chiseled (Nanbeige4.3-3B-Chiseled): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Artificial Analysis Intelligence Index (Qwen4-35B-A3B): https://artificialanalysis.ai/models/qwen4-35b-a3b
- Guía de despliegue de Qwen4-35B-A3B en vLLM: https://huggingface.co/Qwen/Qwen4-35B-A3B#serving-qwen4-35b-a3b
