# risorc/risorc-Bilge-9B-MLX-6bit

## Resumen

risorc-Bilge-9B-MLX-6bit es una cuantización no oficial en 6 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). La cuantización la ha realizado el usuario independiente risorc con mlx-lm 0.32.2 mediante el comando `mlx_lm convert -q`, y está pensada específicamente para ejecutarse en Apple Silicon (Macs con chip M-series). El modelo no ha sido entrenado ni ajustado: solo se ha convertido el formato y se ha aplicado la cuantización.

Se trata de un modelo base (no instruct, sin plantilla de chat): no mantiene conversaciones, sino que continúa texto a partir de un prompt. Está orientado a turco e inglés, con arquitectura de tipo Qwen3 heredada del modelo original (la etiqueta `qwen3` aparece en los metadatos del repo), y un tamaño de parámetros nominal de 9B según el nombre del modelo base. El contexto y la arquitectura exacta no se detallan en la información disponible.

Su relevancia práctica es doble: por un lado, ofrece una vía para ejecutar un modelo de ~9B en Macs con 16 GB de memoria unificada, algo imposible en precisión completa; por otro, el autor publica una comparativa de calidad entre sus propias variantes MLX (3, 4, 5, 6, 8 bits y mixta 4-6), lo que permite elegir el equilibrio tamaño/calidad con datos medidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en los metadatos; detalles no disponibles) |
| Parámetros totales | 9B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (MLX); el autor publica además variantes de 3, 4, 5, 8 bits y mixta 4-6 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors cuantizados en formato MLX (librería `mlx` / `mlx-lm`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original más allá de la etiqueta `qwen3`, por lo que se puede inferir que Bilge-9B-base sigue la familia de transformers de Qwen3, pero no se confirman detalles como número de capas, atención, cabezas o uso de atención lineal. Tampoco se especifican los datos de entrenamiento del modelo base: número de tokens, composición del corpus, ni si hubo fases de RLHF, DPO o ajuste instructivo. La model card del repo cuantizado indica explícitamente que es un modelo base sin plantilla de chat.

La contribución técnica de este repositorio es la conversión y cuantización a 6 bits con mlx-lm 0.32.2 para Apple Silicon. El autor reporta memoria mínima de 16 GB en Mac, un tamaño de repo de 7,3 GB y métricas de rendimiento medidas en un Mac mini M4 de 16 GB: 14,9 tokens/s de generación y 7,4 GB de memoria pico. Los benchmarks de calidad se han medido sobre subconjuntos de 150 ítems por tarea (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR) y perplejidad en turco sobre 150 ventanas, por limitaciones de velocidad del hardware.

## Capacidades

- Generación y continuación de texto libre en turco e inglés, al ser un modelo base.
- Respuesta a preguntas mediante prompting few-shot (la model card recomienda incluir ejemplos en el prompt).
- Razonamiento y conocimiento general evaluado en benchmarks turcos (ARC-TR, HellaSwag-TR, PIQA-TR).
- Razonamiento matemático básico (GSM8K-TR), aunque con la advertencia de no aplicar penalización por repetición en tareas numéricas.
- Ejecución local en Apple Silicon mediante mlx-lm, con integración en Python y CLI.
- No dispone de plantilla de chat ni modo conversacional nativo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a turco e inglés según los metadatos.

## Casos de uso

- Generación de texto en turco en local: escritura asistida, resúmenes o borradores en una Mac sin conexión a servicios en la nube, aprovechando que el modelo está entrenado principalmente para turco y cabe en 16 GB de memoria unificada.
- Evaluación comparativa de cuantizaciones: investigadores que quieran medir el impacto de 4, 5, 6 u 8 bits sobre tareas turcas pueden usar las variantes del autor y sus scripts de benchmark publicados como referencia reproducible.
- Prototipado de aplicaciones NLP en turco: desarrollo de pipelines de continuación de texto con mlx-lm en Python para validar ideas antes de pasar a despliegues mayores.
- Investigación lingüística del turco: análisis de perplejidad y generación controlada sobre corpus turcos, con la ventaja de ejecución local y privacidad de los datos.
- Educación y experimentación: uso en entornos docentes con Macs para explicar cuantización, modelos base y evaluación con benchmarks sin depender de GPUs.
- Fine-tuning ligero aguas abajo: al ser un modelo base, puede servir como punto de partida para ajustes supervisados en turco (siempre que la licencia lo permita), aunque el formato MLX cuantizado no es el ideal para entrenamiento.
- Generación de texto en inglés como capacidad secundaria: continuación de texto y tareas few-shot simples, con la cautela de que el modelo está optimizado para turco.

## Benchmarks y rendimiento

Datos publicados por el autor para la variante MLX-6bit y sus alternativas, medidos sobre subconjuntos de 150 ítems por tarea en un Mac mini M4 de 16 GB. No son comparables con resultados de conjuntos completos de otros formatos.

| Variante | Tamaño (GB) | Gen tok/s | Memoria pico (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | PPL tr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit | 3,96 | 26,4 | 4,0 | n/m | n/m | n/m | n/m | n/m |
| MLX-4bit | 5,09 | 20,7 | 5,1 | 68,00 | 67,33 | 76,67 | 56,00 | 23,81 |
| MLX-5bit | 6,22 | 17,3 | 6,3 | 66,00 | 70,00 | 78,00 | 53,33 | 19,27 |
| MLX-6bit | 7,35 | 14,9 | 7,4 | 67,33 | 68,00 | 80,67 | 55,33 | 18,57 |
| MLX-8bit | 9,61 | 11,3 | 9,6 | 65,33 | 70,67 | 79,33 | 57,33 | 18,35 |
| MLX-mixed-4-6 | 5,52 | 19,1 | 5,6 | 65,33 | 70,00 | 78,00 | 52,67 | 18,85 |

No se han publicado resultados de benchmarks del modelo base completo ni comparaciones con modelos de otros autores en la información disponible.

## Requisitos de hardware

- Memoria mínima indicada por el autor: 16 GB de memoria unificada en Mac (Apple Silicon).
- Memoria pico medida para la variante de 6 bits: 7,4 GB en Mac mini M4 de 16 GB.
- Tamaño en disco del repo: 7,3 GB.
- Throughput medido: 14,9 tokens/s de generación en Mac mini M4 (16 GB).
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no está pensado para GPUs NVIDIA ni AMD.
- No cabe en GPUs de consumo tipo RTX 4090 mediante este formato; para esas GPUs habría que usar otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no disponibles en este repo.
- Despliegue mediante mlx-lm (CLI `mlx_lm.generate` o API Python `load`/`generate`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados solo para el hardware medido por el autor; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-6bit | 9B (nominal) | no disponible | MLX 6-bit | bilge-community-1.0 | Hugging Face (este repo) |
| risorc-Bilge-9B-MLX-4bit | 9B (nominal) | no disponible | MLX 4-bit | bilge-community-1.0 | Hugging Face |
| risorc-Bilge-9B-MLX-8bit | 9B (nominal) | no disponible | MLX 8-bit | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B (nominal) | no disponible | safetensors (original) | bilge-community-1.0 | Hugging Face |

La comparación relevante es entre las propias variantes de cuantización del mismo modelo, ya que no se dispone de datos de benchmarks frente a modelos de otros autores. Frente a la versión de 4 bits, la de 6 bits ocupa 2,26 GB más y genera un 28% menos de tokens por segundo, pero mejora la perplejidad en turco de 23,81 a 18,57 y mantiene puntuaciones similares en ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR. Frente a la de 8 bits, la de 6 bits es un 23% más pequeña, un 32% más rápida y con perplejidad prácticamente igual (18,57 frente a 18,35).

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; requiere continuación de texto o prompting few-shot.
- Cuantización no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Solo funciona en Apple Silicon con mlx-lm; no es portable a otras plataformas sin reconvertir.
- Idiomas limitados a turco e inglés; el rendimiento en castellano no está evaluado y probablemente sea bajo.
- Los benchmarks publicados se han medido sobre subconjuntos de 150 ítems, no sobre conjuntos completos, y no son comparables con cifras de otros formatos o modelos.
- Riesgo de alucinación inherente a un modelo base de 9B, especialmente en dominios especializados y en inglés.
- La penalización por repetición de 1,1 recomendada para texto libre degrada gravemente las tareas numéricas (el GSM8K-TR cayó por debajo de 1 según el autor); hay que desactivarla en código y matemáticas.
- La licencia bilge-community-1.0 es Apache-2.0 con términos adicionales (uso aceptable, marca registrada); es obligatorio revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- El recuento de parámetros de 9B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Variante MLX-mixed-4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmark: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
