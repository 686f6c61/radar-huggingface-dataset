# risorc/risorc-Bilge-9B-MLX-3bit

## Resumen

`risorc/risorc-Bilge-9B-MLX-3bit` es una cuantización no oficial en 3 bits, en formato MLX, del modelo base `BILGEM-AI/Bilge-9B-base`, desarrollado por TÜBİTAK BİLGEM. El modelo original es un transformer de tipo Qwen3 con aproximadamente 9 000 millones de parámetros, orientado a generación de texto en turco e inglés. Esta variante ha sido convertida y cuantizada por el usuario `risorc` con `mlx-lm 0.32.2` para su ejecución en Apple Silicon, sin entrenamiento ni ajuste fino adicional.

El interés práctico de esta ficha reside en que permite ejecutar un modelo de 9B en Macs con tan solo 8 GB de memoria unificada, a costa de una pérdida de precisión considerable. El repositorio ocupa 4,0 GB y el autor reporta 26,4 tokens por segundo en un Mac mini M4 de 16 GB, con un pico de memoria de 4,0 GB. La cuantización a 3 bits es la más agresiva de la familia de variantes MLX publicadas por el mismo autor.

Es importante señalar que se trata de un modelo base: no incluye plantilla de chat ni ha sido ajustado para instrucciones, por lo que debe utilizarse como modelo de continuación de texto o con ejemplos few-shot en el prompt. La licencia es la TÜBİTAK Bilge Community License 1.0, basada en Apache 2.0 con términos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repositorio) |
| Parámetros totales | no disponible (el recuento del repositorio no está verificado y no debe inferirse) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits (MLX); el autor publica también variantes de 4, 5, 6 y 8 bits y una mixta 4-6 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache 2.0 con términos adicionales) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Tamaño del repositorio | 4,0 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Librería de inferencia | mlx-lm (versión usada en la conversión: 0.32.2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de las etiquetas del repositorio, que lo asocian a la familia Qwen3. Se trata, por tanto, de un transformer decoder-only de aproximadamente 9 000 millones de parámetros según la nomenclatura del modelo original, aunque el recuento exacto no está verificado en esta ficha. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Esta variante concreta no ha sido entrenada ni ajustada: el autor indica explícitamente que los pesos fueron convertidos y cuantizados mediante `mlx_lm convert -q` con `mlx-lm 0.32.2`, sin entrenamiento adicional. La cuantización a 3 bits reduce el tamaño de los pesos a 3,96 GB, lo que permite ejecutar el modelo en equipos con 8 GB de memoria unificada. El autor advierte que la cuantización no está respaldada ni probada por TÜBİTAK BİLGEM y que se trata de una versión comunitaria no oficial.

## Capacidades

- Generación de texto por continuación: el modelo es de tipo base y no dispone de plantilla de chat, por lo que debe recibir texto plano para continuar.
- Razonamiento y respuesta a preguntas mediante ejemplos few-shot incluidos en el prompt.
- Capacidades multilingües limitadas a turco e inglés.
- Generación de código y matemáticas, aunque el autor advierte que con `repetition_penalty` de 1,1 la puntuación en GSM8K-TR cayó de 57,5 a menos de 1, por lo que recomienda no aplicar penalización de repetición en tareas numéricas o de código.
- No consta soporte de tool calling, function calling ni modo agente en la información disponible.
- No consta soporte de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Tokens especiales: inicio de secuencia `<|im_start|>` (BOS, id 0) y fin de texto `<|im_end|>` (id 1).

## Casos de uso

- Continuación de texto en turco en aplicaciones locales para Mac: el modelo puede generar texto libre en turco con una temperatura de 0,6 y top_p de 0,9, aprovechando su reducido consumo de memoria (4,0 GB de pico) para ejecutarse en portátiles Apple Silicon de 8 GB.
- Prototipado de asistentes conversacionales en turco mediante few-shot: aunque no tiene plantilla de chat, se pueden incluir varios ejemplos de pregunta y respuesta en el prompt para obtener respuestas estructuradas sin necesidad de ajuste fino.
- Evaluación de cuantizaciones en Apple Silicon: el repositorio incluye datos de benchmarks comparativos entre variantes MLX (3, 4, 5, 6 y 8 bits) que permiten medir el compromiso entre velocidad (26,4 tok/s en 3 bits frente a 11,3 tok/s en 8 bits) y calidad.
- Generación de texto en entornos con recursos muy limitados: con 4,0 GB de pico de memoria, es adecuado para Macs con 8 GB de RAM unificada donde no caben variantes de 4 bits o superiores.
- Tareas de continuación de código o texto técnico en inglés: el modelo soporta inglés y puede usarse para autocompletar documentación o fragmentos de código, siempre que no se aplique penalización de repetición.
- Investigación sobre el impacto de la cuantización agresiva: los scripts y datos brutos publicados en el dataset de benchmarks del autor permiten reproducir las mediciones de ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR y perplejidad en turco.
- Despliegue local sin conexión para privacidad de datos: al ejecutarse íntegramente en el equipo del usuario mediante `mlx-lm`, no requiere enviar datos a servicios externos.

## Benchmarks y rendimiento

El autor publica una tabla comparativa entre las variantes MLX del mismo modelo, medida en un Mac mini M4 de 16 GB sobre un subconjunto de 150 ítems por tarea (no comparable con los conjuntos completos de otros formatos). La variante de 3 bits no tiene métricas de calidad medidas (`n/m`), solo de velocidad y memoria.

| Variante | Tamaño (GB) | Tok/s (Mac mini M4, 16 GB) | Memoria pico (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | PPL tr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit | 3,96 | 26,4 | 4,0 | n/m | n/m | n/m | n/m | n/m |
| MLX-4bit | 5,09 | 20,7 | 5,1 | 68,00 | 67,33 | 76,67 | 56,00 | 23,81 |
| MLX-5bit | 6,22 | 17,3 | 6,3 | 66,00 | 70,00 | 78,00 | 53,33 | 19,27 |
| MLX-6bit | 7,35 | 14,9 | 7,4 | 67,33 | 68,00 | 80,67 | 55,33 | 18,57 |
| MLX-8bit | 9,61 | 11,3 | 9,6 | 65,33 | 70,67 | 79,33 | 57,33 | 18,35 |
| MLX-mixed-4-6 | 5,52 | 19,1 | 5,6 | 65,33 | 70,00 | 78,00 | 52,67 | 18,85 |

No se han publicado resultados de benchmarks de la variante de 3 bits en la información disponible.

## Requisitos de hardware

- Memoria mínima: 8 GB de memoria unificada en Mac, según indica el autor.
- Memoria pico medida: 4,0 GB en Mac mini M4 de 16 GB.
- Tamaño en disco: 4,0 GB (repositorio safetensors MLX).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores); el autor midió en un Mac mini M4 de 16 GB.
- No es compatible con GPU NVIDIA ni AMD, ya que el formato MLX está diseñado para Apple Silicon.
- Throughput medido: 26,4 tokens por segundo en Mac mini M4 de 16 GB.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` o API de Python `load` y `generate`). No consta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: no disponible de forma explícita; el throughput de 26,4 tok/s implica aproximadamente 38 ms por token en el hardware medido.

## Comparativa con modelos similares

La información disponible solo permite comparar con las otras variantes MLX del mismo modelo base, no con modelos de otros autores.

| Modelo | Tamaño (GB) | Tok/s | Memoria pico (GB) | GSM8K-TR | PPL tr | Licencia |
|---|---:|---:|---:|---:|---:|---|
| risorc-Bilge-9B-MLX-3bit | 3,96 | 26,4 | 4,0 | n/m | n/m | bilge-community-1.0 |
| risorc-Bilge-9B-MLX-4bit | 5,09 | 20,7 | 5,1 | 56,00 | 23,81 | bilge-community-1.0 |
| risorc-Bilge-9B-MLX-mixed-4-6 | 5,52 | 19,1 | 5,6 | 52,67 | 18,85 | bilge-community-1.0 |
| risorc-Bilge-9B-MLX-8bit | 9,61 | 11,3 | 9,6 | 57,33 | 18,35 | bilge-community-1.0 |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional y requiere continuación de texto o ejemplos few-shot.
- La cuantización a 3 bits es la más agresiva de la familia y no tiene métricas de calidad publicadas; se espera una degradación mayor que en las variantes de 4 bits o superiores, pero no está cuantificada.
- La cuantización es no oficial y no está respaldada, probada ni aprobada por TÜBİTAK BİLGEM; los pesos han sido modificados respecto al original.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo base, la generación libre puede producir contenido incoherente o inventado.
- Aplicar `repetition_penalty` de 1,1 en tareas numéricas o de código degrada gravemente el rendimiento (el autor reporta una caída de GSM8K-TR de 57,5 a menos de 1).
- Soporte lingüístico limitado a turco e inglés; no consta cobertura de otros idiomas, incluido el español.
- La licencia `bilge-community-1.0` incluye términos adicionales de uso aceptable más allá de Apache 2.0; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de un uso comercial.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Los benchmarks publicados se midieron sobre subconjuntos de 150 ítems y no son comparables con los conjuntos completos de otras publicaciones.
- No consta soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks de cuantización: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
