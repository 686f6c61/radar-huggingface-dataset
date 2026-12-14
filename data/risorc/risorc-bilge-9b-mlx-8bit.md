# risorc/risorc-Bilge-9B-MLX-8bit

## Resumen

risorc-Bilge-9B-MLX-8bit es una cuantización no oficial en 8 bits para MLX del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. La conversión y cuantización la ha realizado el usuario independiente risorc mediante `mlx_lm convert -q` con mlx-lm 0.32.2, sin ningún tipo de entrenamiento ni ajuste fino adicional: únicamente se ha modificado el formato y la precisión de los pesos. Está pensada para ejecutarse en Apple Silicon a través del framework MLX.

El modelo subyacente es un modelo base (no instruct, sin plantilla de chat): no mantiene conversaciones, sino que continúa el texto que se le proporciona. Para tareas de pregunta-respuesta requiere ejemplos en el propio prompt (few-shot). Está orientado principalmente al turco, con soporte declarado también de inglés, y su relevancia radica en ofrecer una vía práctica de ejecutar un modelo de 9B en un Mac con memoria unificada de 24 GB o más.

La ficha se centra en esta variante de 8 bits, que ocupa 9,61 GB en disco y alcanza un pico de memoria de 9,6 GB, con una velocidad de generación de 11,3 tokens por segundo medida en un Mac mini M4 de 16 GB. Es la variante de mayor precisión de la familia MLX publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre comercial indica 9B; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye variantes de 3, 4, 5, 6, 8 bits y mixta 4-6 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License; Apache-2.0 con términos adicionales) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano del repo | 9,6 GB |
| Tokens especiales | BOS `<|im_start|>` (id 0); EOS `<|im_end|>` (id 1) |
| Herramienta de conversion | mlx-lm 0.32.2 (`mlx_lm convert -q`) |
| Memoria minima recomendada | 24 GB en Mac (no cabe cómodamente en 16 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Bilge-9B-base en la documentación proporcionada. El nombre comercial sugiere un tamaño de aproximadamente 9.000 millones de parámetros, pero el recuento no está verificado. La model card de esta variante no describe la arquitectura (transformer, MoE, híbrida u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de esta variante concreta: una conversión de formato y cuantización a 8 bits realizada con mlx-lm 0.32.2 sobre los pesos originales de BILGEM-AI/Bilge-9B-base. No hubo entrenamiento ni ajuste fino; los archivos se modificaron únicamente en formato y precisión. La model card indica que el modelo original recomienda `temperature 0.6`, `top_p 0.9` y `repetition_penalty 1.1` para texto libre, y advierte de que para números, código y formatos few-shot debe omitirse la penalización por repetición, ya que con 1.1 la puntuación GSM8K-TR cayó de 57,5 a menos de 1.

## Capacidades

- Generación y continuación de texto en turco e inglés, en modo base (sin plantilla de chat).
- Respuesta a preguntas mediante prompting few-shot incluido en el propio texto de entrada.
- Razonamiento aritmético básico: la variante de 8 bits obtiene 57,33 en GSM8K-TR sobre el subconjunto de 150 ítems.
- Comprensión lectora y sentido común en turco: HellaSwag-TR 70,67 y PIQA-TR 79,33 en el mismo subconjunto.
- Razonamiento general evaluado con ARC-TR: 65,33.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni capacidades multimodales documentadas.
- No incluye plantilla de chat: no está diseñado para diálogo multi-turno sin ejemplos previos.

## Casos de uso

- Continuación de texto en turco en aplicaciones editoriales: el modelo recibe un fragmento y lo continúa, adecuado para borradores, resúmenes o generación de variantes estilísticas en un Mac con 24 GB o más.
- Clasificación y extracción de información mediante few-shot: incluyendo varios ejemplos etiquetados en el prompt se pueden obtener respuestas estructuradas sin necesidad de ajuste fino, aprovechando el soporte de turco.
- Prototipado local en Apple Silicon: desarrolladores que trabajan en un Mac mini M4 o MacBook con chip M-series pueden ejecutar inferencia sin conexión con mlx-lm y validar ideas antes de pasar a un despliegue mayor.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de la precisión de 8 bits frente a las variantes de 4, 5 y 6 bits del mismo autor sobre tareas en turco, con los scripts publicados en el dataset de benchmarks.
- Investigación lingüística sobre turco: generación de texto controlada con temperatura y top-p ajustables para estudiar distribución léxica o coherencia en corpus turcos.
- Tareas de razonamiento aritmético sencillo en local: con ausencia de penalización por repetición y prompt adecuado, puede resolver problemas de GSM8K-TR en un entorno sin GPU dedicada.
- Generación de texto en inglés como idioma secundario: aunque el foco es el turco, el modelo declara soporte de inglés y puede emplearse para continuación de texto en ese idioma con resultados presumiblemente inferiores.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre un subconjunto de 150 ítems por tarea en un Mac mini M4 de 16 GB. La propia model card advierte de que no deben compararse con cifras de conjuntos completos de otros formatos, sino solo entre variantes MLX.

| Metrica | MLX-8bit | MLX-6bit | MLX-4bit | MLX-3bit |
|---|---:|---:|---:|---:|
| ARC-TR | 65,33 | 67,33 | 68,00 | n/m |
| HellaSwag-TR | 70,67 | 68,00 | 67,33 | n/m |
| PIQA-TR | 79,33 | 80,67 | 76,67 | n/m |
| GSM8K-TR | 57,33 | 55,33 | 56,00 | n/m |
| Perplejidad (tr) | 18,35 | 18,57 | 23,81 | n/m |
| Tamano (GB) | 9,61 | 7,35 | 5,09 | 3,96 |
| Tokens/s (gen.) | 11,3 | 14,9 | 20,7 | 26,4 |
| Memoria pico (GB) | 9,6 | 7,4 | 5,1 | 4,0 |

No se han publicado resultados de benchmarks del modelo base original en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 24 GB en Mac; la model card indica explícitamente que no cabe cómodamente en 16 GB.
- Memoria pico medida: 9,6 GB durante la inferencia en un Mac mini M4.
- GPU: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni AMD.
- No cabe en GPUs de consumo tipo RTX 4090 mediante este formato MLX; para esas GPUs habría que recurrir a otros formatos del modelo base.
- Despliegue: exclusivamente mediante la librería mlx y mlx-lm (`mlx_lm.generate` o la API de Python `load` + `generate`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Throughput medido: 11,3 tokens/s de generación en Mac mini M4 de 16 GB. La latencia de prefill no está documentada.
- La velocidad escala con el chip: los datos corresponden a un M4 base; chips Pro, Max y Ultra ofrecerán cifras superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-8bit | ~9B (no verificado) | no disponible | MLX 8 bits | bilge-community-1.0 | Hugging Face |
| risorc-Bilge-9B-MLX-4bit | ~9B (no verificado) | no disponible | MLX 4 bits | bilge-community-1.0 | Hugging Face |
| risorc-Bilge-9B-MLX-mixed-4-6 | ~9B (no verificado) | no disponible | MLX mixto 4-6 bits | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base | ~9B (no verificado) | no disponible | safetensors originales | bilge-community-1.0 | Hugging Face |

La comparación con modelos de otras familias (por ejemplo, Qwen, Llama o Mistral de tamaño similar) no está disponible en la información proporcionada. La familia MLX del mismo autor permite elegir entre precisión y velocidad: la variante de 8 bits es la de mayor fidelidad y la más lenta (11,3 tokens/s), mientras que la de 4 bits duplica aproximadamente el rendimiento (20,7 tokens/s) a costa de una perplejidad notablemente peor (23,81 frente a 18,35).

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; requiere continuación de texto o ejemplos few-shot.
- Cuantización no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM. Cualquier problema derivado de la cuantización no tiene soporte del autor original.
- Los benchmarks se han medido sobre un subconjunto de 150 ítems por tarea y no son comparables con cifras de conjuntos completos.
- La penalización por repetición de 1.1 colapsa el rendimiento en GSM8K-TR (de 57,5 a menos de 1); debe omitirse en tareas numéricas y de código.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos presentes en los datos de entrenamiento del modelo base, no especificados.
- Riesgo de alucinación: inherente a los modelos de lenguaje de tipo base; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de idioma: el foco principal es el turco; el rendimiento en inglés y en otros idiomas no está evaluado y presumiblemente es inferior. El castellano no figura entre los idiomas soportados.
- Licencia bilge-community-1.0: Apache-2.0 con términos adicionales y cláusulas de uso aceptable que aplican a estos archivos; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y se usa únicamente para identificar el origen del modelo.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con entradas largas.
- El rendimiento en hardware no Apple Silicon no está cubierto por este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks y scripts: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX mixta 4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
