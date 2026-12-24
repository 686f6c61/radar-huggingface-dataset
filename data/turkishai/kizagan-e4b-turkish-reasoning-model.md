# turkishai/Kizagan-E4B-Turkish-Reasoning-Model

## Resumen

Kizagan-E4B es un ajuste fino (SFT) del modelo base google/gemma-4-E4B-it de Google DeepMind, desarrollado por el autor AlicanKiraz0 y redistribuido como espejo comunitario por turkishai. Su objetivo es reforzar las capacidades de razonamiento y el dominio del turco (incluyendo su estructura aglutinante, armonía vocálica y puntuación) mediante un conjunto de datos de instrucciones en turco de aproximadamente 540.000 filas (~2.000 millones de tokens) organizado en una taxonomía multidimensional.

El modelo conserva la arquitectura Gemma 4 E4B con atención PLE, con 8.000 millones de parámetros brutos y 4.000 millones efectivos, y se publica bajo licencia Apache 2.0. Su principal argumento es una mejora medible en razonamiento matemático en turco: +21,88 puntos en Turkish GSM8K (modo estricto) y +2,76 puntos de exactitud en Turkish MMLU respecto al modelo base, según los datos publicados por el autor.

Es relevante ahora porque muestra cómo un ajuste fino con datos de alta calidad en un idioma de recursos medios puede mejorar de forma sustancial tareas de razonamiento sobre un modelo base ya multilingüe, manteniendo un tamaño desplegable en GPU de consumo y una licencia permisiva. El repositorio apenas tiene tracción en el Hub (0 descargas y 0 "likes" en el momento de la consulta) y es un espejo: solo se añadieron atribución y documentación de licencia, sin modificar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención PLE (Gemma 4 E4B); multimodal image-text-to-text en el modelo base |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | ~4.000 millones efectivos (arquitectura PLE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); variantes GGUF (llama.cpp, LM Studio, Ollama) y MLX (Apple Silicon) segun la model card |
| Idiomas soportados | Turco (tr); hereda el multilingüismo del base Gemma 4 E4B-it, no detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y mantiene su arquitectura: un transformer Gemma 4 con atención PLE (per-layer embedding) que combina 8.000 millones de parámetros brutos con unos 4.000 millones efectivos en inferencia. La model card lo etiqueta como image-text-to-text, por lo que la base es multimodal nativa, aunque la ficha del pipeline en el Hub es text-generation.

El entrenamiento fue un ajuste fino supervisado (SFT) sobre una taxonomía diseñada específicamente para el turco: 8 dominios, 7 familias de habilidades, más de 25 subhabilidades y 9 personas. El subconjunto de "reasoning" incluye problemas matemáticos escritos, razonamiento cotidiano, análisis de errores y apoyo a la decisión, y es el responsable declarado del aumento de ~2,5 veces en GSM8K. No se menciona el uso de RLHF u optimización por preferencia, ni se detalla la composición de datos de las fases previas del modelo base.

## Capacidades

- Generación de texto conversacional, con etiqueta "instruction-tuned".
- Razonamiento matemático en turco (mejoras declaradas en GSM8K y MMLU).
- Resolución de problemas matemáticos escritos, análisis de errores y razonamiento cotidiano.
- Apoyo a la decisión y razonamiento paso a paso, según la taxonomía de datos de entrenamiento.
- Capacidad heredada multimodal (image-text-to-text) del modelo base Gemma 4 E4B-it.
- Diálogo multilingüe limitado, restringido de forma declarada al turco.
- Uso con tool calling: no confirmado en la información disponible, aunque el modelo base lo soporta.

## Casos de uso

- Atención al cliente en turco: el modelo está ajustado para diálogo conversacional multilingüe con matices de armonía vocálica y puntuación, lo que reduce errores de concordancia frente al base.
- Tutoría matemática en turco: los problemas escritos y el análisis de errores del conjunto de datos permiten dar pasos explicados y corregir respuestas.
- Asistente institucional o gubernamental: la taxonomía cubre 8 dominios y 9 personas, adecuados para redacción formal, resúmenes administrativos y consultas técnicas.
- Extracción de información y apoyo a decisiones: la subcategoría "decision_support" aporta ejemplos para comparar opciones y justificar recomendaciones.
- Evaluación de razonamiento en entornos de investigación: útil como referencia para medir mejoras de idioma en modelos de 4B-8B.
- Generación de documentación técnica y académica en turco: el ajuste apunta a registros formales y técnicos.
- Prototipos de agentes multilingües con intervención humana, aprovechando la arquitectura multimodal heredada para tickets con imágenes.

## Benchmarks y rendimiento

| Benchmark | google/gemma-4-E4B-it | Kizagan-E4B | Delta |
|---|---|---|---|
| Turkish MMLU (accuracy, %) | 30,42 | 33,18 | +2,76 |
| Turkish MMLU (respuestas correctas) | 4.114 | 4.486 | +372 |
| Turkish GSM8K (strict) | 14,06 | 35,94 | +21,88 |

Protocolo declarado: mismo hardware y misma receta de evaluación; GSM8K en modo "strict", sin llamadas a herramientas externas. No se han publicado resultados en otros benchmarks como HumanEval, MMLU en inglés o tareas multimodales.

## Requisitos de hardware

- VRAM para BF16: 8.000 millones de parámetros en FP16 suponen ~16 GB de pesos, más overhead de activaciones (estimado en 20-24 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S; en consumer, RTX 4090 (24 GB) con cuantización 8-bit o 4-bit.
- Tendencia: probable que no entre en BF16 en GPU consumer de 16 GB; requiere cuantización GGUF/MLX.
- Despliegue: Transformers/TRL, vLLM, GGUF mediante llama.cpp, LM Studio y Ollama; MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kizagan-E4B | 8B brutos / 4B efectivos | no disponible | Apache 2.0 | Especializado en turco, SFT propio |
| google/gemma-4-E4B-it | 8B brutos / 4B efectivos | no disponible | Gemma Terms (uso condicional) | Base oficial, MMLU 30,42 / GSM8K 14,06 |
| Alternativas turcas de 7-8B | no disponible | no disponible | varía | No hay datos disponibles en esta búsqueda |

La comparativa se limita al modelo base: el resto de alternativas turcas de este tamaño no se han evaluado en la información disponible.

## Limitaciones y advertencias

- Modelo propiedad de un autor comunitario: Kizagan-E4B no está avalado por Google y no hereda garantías del modelo base.
- Licencia declarada Apache 2.0, pero el modelo base Gemma 4 puede tener términos de uso propios; se recomienda revisar la compatibilidad antes de uso comercial.
- Exactitud baja en tareas generales: Turkish MMLU se sitúa en 33,18 %, por debajo de la mitad; el modelo no es fiable para conocimiento factual.
- Riesgo de alucinación típico de modelos SFT de 4B efectivos; sin datos de mitigación o métrica de calibración.
- Contexto: la longitud de contexto no está publicada; no asumir ventanas largas.
- Idioma: foco en turco; el rendimiento en inglés o castellano no está evaluado.
- Volumen de uso nulo en el Hub y sin registros de versiones detalladas; cuidado en producción por ausencia de mantenimiento.
- Repositorio espejo: los pesos no cambian respecto al original AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/turkishai/Kizagan-E4B-Turkish-Reasoning-Model
- Repositorio original: https://huggingface.co/AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model
- Snapshot original: https://huggingface.co/AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model/tree/cd4faaf3957c1e68772cdfac7a462b477688fec9
- Dataset Turkish MMLU: https://huggingface.co/datasets/malhajar/mmlu_tr-v0.2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
