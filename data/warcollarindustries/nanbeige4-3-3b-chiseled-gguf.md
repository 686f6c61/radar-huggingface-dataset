# WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es una redistribución cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por WarCollarIndustries. El modelo base, desarrollado por Nanbeige, emplea una arquitectura Looped Transformer que pasa los estados ocultos por las mismas 22 capas físicas dos veces, logrando una profundidad efectiva de 44 capas sin duplicar el número de parámetros (4.169.800.704 en total). Con esa configuración, el modelo base alcanzó una puntuación de 15 en el Artificial Analysis Intelligence Index, liderando los modelos open-weights de menos de 20.000 millones de parámetros en el momento de su evaluación.

El aporte específico de esta variante "Chiseled" es la reducción del consumo excesivo de tokens: el modelo base promedia 121.000 tokens de salida por tarea en el citado índice, con bucles de razonamiento repetitivos y prosa innecesaria. Según la model card, Chiseled mejora la precisión en 2,63 puntos porcentuales y reduce un 33,4% los tokens por respuesta correcta sobre una evaluación de cinco suites y 2.691 ítems, además de recortar un 51,5% los fallos por límite de tokens.

La relevancia práctica de esta publicación reside en que ofrece el modelo en múltiples niveles de cuantización (de FP16 a Q3_K_M) con matrices de importancia de 512 chunks, curvas de fidelidad frente a FP16 y configuraciones recomendadas de memoria y contexto para GPUs de consumo, lo que facilita su despliegue local con llama.cpp, llama-server y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas fisicas recorridas dos veces, profundidad efectiva de 44 capas; GQA con 8 cabeceras KV) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 65.536+ tokens segun configuracion (recomendado 32.768 en 8 GB VRAM; 8.192-16.384 en 4 GB) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K_XL, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix de 512 chunks) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer: los estados ocultos atraviesan las mismas 22 capas físicas de forma recursiva dos veces, alcanzando una profundidad efectiva de 44 capas con solo 4,17B de parámetros. Emplea Grouped Query Attention con 8 cabeceras KV, lo que reduce el coste del caché KV en contextos largos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La variante Chiseled es un ajuste orientado a la eficiencia computacional que penaliza el razonamiento redundante y la verbosidad. Según los datos publicados, sobre 2.691 ítems de evaluación logra +2,63 puntos porcentuales de precisión, un 51,5% menos de fallos por límite de tokens, un 33,4% menos de tokens por respuesta correcta y un 50,2% más de respuestas correctas por token. La cuantización se realizó con una matriz de importancia de 512 chunks aplicada a los builds Q3 a Q6; la model card incluye una curva de fidelidad medida sobre 4.096 tokens retenidos de WikiText-103, con métricas de KLD medio, coincidencia Top-1 y perplejidad.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento explícito (etiquetas think, separables mediante `--reasoning-format deepseek` en llama-server).
- Programación y resolución de problemas matemáticos (etiquetado como "coding" y "math" por el autor).
- Soporte de tool calling y function calling a través de plantillas Jinja (`--jinja`).
- Capacidades de agente y razonamiento encadenado, con control del gasto de tokens gracias al ajuste Chiseled.
- Compatible con endpoints OpenAI mediante llama-server.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante llama-server con API compatible con OpenAI, resolviendo tareas de generación y revisión de código en máquinas con 8 GB de VRAM usando Q6_K_XL y contexto de 32.768 tokens.
- Razonamiento matemático con presupuesto de tokens ajustado: el ajuste Chiseled reduce un 33,4% los tokens por respuesta correcta, lo que lo hace adecuado para entornos donde el coste por token o la latencia importan, como cálculo de precios o verificación de expresiones.
- Atención al cliente bilingüe inglés-chino: con contexto de hasta 65.536 tokens en GPUs de 12 GB o más, puede gestionar conversaciones multi-turno largas y recuperar información de historiales extensos.
- Agentes autónomos con tool calling: la plantilla Jinja y el formato de razonamiento separado permiten orquestar llamadas a funciones en flujos de varios pasos sin exponer el razonamiento interno al usuario final.
- Despliegue en portátiles y equipos de gama media: con builds IQ4_XS (2,35 GB) o Q4_K_M (2,60 GB) cabe en GPUs de 4 GB como GTX 1650 o RTX 3050 Mobile, habilitando asistentes locales sin conexión.
- Generación de documentación técnica y resúmenes: la reducción de prosa innecesaria de Chiseled resulta útil en tareas de síntesis donde se penaliza la verbosidad, como informes o changelogs.
- Evaluación e investigación de arquitecturas Looped Transformer: al estar disponible en FP16 y con matriz de importancia, sirve como referencia para estudiar el efecto de la profundidad efectiva y la cuantización en modelos pequeños.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Los datos disponibles son:

| Metrica | Chiseled FP16 vs base |
|---|---|
| Precision (2.691 items) | +2,63 puntos porcentuales |
| Fallos por limite de tokens | -51,5% |
| Tokens por respuesta correcta | -33,4% |
| Respuestas correctas por token | +50,2% |
| Artificial Analysis Intelligence Index (base) | 15 |

Fidelidad de cuantizacion frente a FP16 (4.096 tokens de WikiText-103):

| Build | Tamano | BPW | KLD medio | Top-1 | PPL WT-103 |
|---|---:|---:|---:|---:|---:|
| F16 | 7,77 GB | 16,02 | 0,0000 | 100,00% | 24,169 |
| Q8_0 | 4,13 GB | 8,51 | 0,0091 | 95,10% | 24,054 |
| Q6_K_XL | 3,47 GB | 7,15 | 0,0191 | 92,60% | 24,322 |
| Q6_K | 3,19 GB | 6,57 | 0,0402 | 89,51% | 24,651 |
| Q5_K_M | 2,85 GB | 5,86 | 0,0433 | 88,72% | 24,432 |
| Q4_K_M | 2,60 GB | 5,36 | 0,0580 | 86,62% | 23,964 |
| Q4_K_S | 2,45 GB | 5,06 | 0,0771 | 84,90% | 24,399 |
| IQ4_XS | 2,35 GB | 4,85 | 0,0853 | 84,07% | 24,797 |
| Q3_K_M | 2,20 GB | 4,54 | 0,2180 | 75,64% | 25,502 |

Demos de latencia en Q8_0: en un ejemplo cronometrado, Chiseled respondió en 1,33 s frente a 1,94 s del base (mediana de tres ejecuciones en caliente); en una generación SVG, Chiseled empleó 5,92 s y 596 tokens frente a 7,19 s y 728 tokens del base.

## Requisitos de hardware

- 4 GB de VRAM (GTX 1650, RTX 3050 Mobile): IQ4_XS (2,35 GB) o Q4_K_M (2,60 GB), contexto de 8.192 a 16.384 tokens con `-ctk q8_0 -ctv q8_0 -fa on`.
- 6 GB de VRAM (RTX 3060 Laptop, RTX 2060): Q4_K_M (2,60 GB) o Q5_K_M (2,85 GB), contexto de 16.384 a 32.768 tokens.
- 8 GB de VRAM (RTX 3070, RTX 4060, Mac de 8 GB): Q6_K_XL (3,47 GB), contexto de 32.768 tokens.
- 12 GB+ de VRAM o 16 GB+ de Apple Silicon: Q6_K_XL (3,47 GB) o Q8_0 (4,13 GB), contexto de 32.768 a 65.536+ tokens con `-fa on`.
- Despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (Modelfile incluido en el repositorio) y cualquier runtime compatible con GGUF.
- Parámetros recomendados de muestreo: `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.0`.
- Latencia observada en Q8_0: 1,33 s frente a 1,94 s del modelo base en una tarea aritmética; 5,92 s frente a 7,19 s en generación SVG. El throughput no se detalla de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-GGUF | 4,17B | hasta 65.536+ | Apache 2.0 | GGUF (llama.cpp, Ollama) |
| Nanbeige4.3-3B (base) | 4,17B | no disponible | no disponible en la informacion | Pesos originales en Hugging Face |
| Modelos open-weights <20B (referencia Artificial Analysis) | <20B | variable | variable | Segun cada modelo |

La model card indica que el modelo base lideraba el Artificial Analysis Intelligence Index entre los modelos open-weights de menos de 20.000 millones de parámetros en el momento de la evaluación, con una puntuación de 15. No se proporcionan nombres ni cifras concretas de modelos alternativos en la información disponible, por lo que la comparativa cuantitativa con modelos específicos figura como no disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- El modelo base consume una media de 121.000 tokens por tarea en el índice de Artificial Analysis; aunque Chiseled reduce un 33,4% los tokens por respuesta correcta, el consumo sigue siendo elevado en tareas de razonamiento complejo.
- Riesgo de alucinación inherente a modelos de 4,17B parámetros; no se han publicado evaluaciones de factualidad ni de sesgos.
- Los builds Q3_K_M (75,64% de coincidencia Top-1) y IQ4_XS (84,07%) introducen pérdida apreciable de fidelidad frente a FP16; para tareas sensibles a la precisión se recomienda Q6_K_XL o superior.
- El ajuste Chiseled se evaluó en FP16 con cinco suites y 2.691 ítems; no se detalla la composición de esas suites, por lo que la mejora puede no generalizar a todos los dominios.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales declaradas en la información disponible.
- El caché KV cuantizado (`-ctk q8_0 -ctv q8_0`) es necesario para alcanzar contextos largos en GPUs de poca memoria; sin él, el contexto máximo real se reduce.
- La cuantización se realizó con una matriz de importancia de 512 chunks; requantizaciones con otras matrices pueden alterar los resultados de fidelidad publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Articulo de Artificial Analysis sobre Nanbeige4.3-3B: https://artificialanalysis.ai/articles/nanbeige4-3-3b-is-the-highest-scoring-open-weights-model-under-20b-total-parameters
