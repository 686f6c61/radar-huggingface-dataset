# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" y sin censura de Mistral 5 Nano Preview, el primer modelo preentrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 95.192.439.439 parámetros totales y 6,7B parámetros activos, lo que permite servirlo en una sola GPU H100 o H200 pese a su tamaño total.

La relevancia de este repositorio es práctica: Xylolabs publica cuantizaciones desde 8,51 bpw (Q8_0, 101,3 GB) hasta 1,81 bpw (IQ1_S, 21,53 GB), calibradas con imatrix y evaluadas contra la referencia nativa MXFP4 + BF16, de modo que el usuario puede elegir el compromiso entre huella de memoria y fidelidad de la distribución de probabilidad. El modelo base conserva las capacidades de Mistral 5 Nano Preview: ventana de contexto de 1M tokens, entrada multimodal de texto e imagen, razonamiento configurable en tres niveles y soporte de aproximadamente 50 idiomas.

El repositorio se publicó el 18 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 "likes", lo que indica que es una publicación reciente y sin validación comunitaria todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con proyecciones SSM y proyecciones latentes; arquitectura `nemochonk` en llama.cpp |
| Parámetros totales | 95.192.439.439 (95,2B) |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1M tokens (según la model card del modelo base) |
| Tipos de cuantización | Q8_0, MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Aproximadamente 50 (según la model card del modelo base); no se detalla la lista |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other` en el Hub) |
| Formato de pesos | GGUF (shards en Q8_0 y MXFP4_MOE; ficheros únicos en el resto) |

Datos adicionales del repositorio: tokenizador n4-v6 con vocabulario de aproximadamente 262k entradas (tokenización `tekken` de Mistral v15), modalidades de entrada texto e imagen con salida de texto, y esfuerzo de razonamiento configurable en low, high y max (por defecto high). El tamaño total del repositorio es de 347,7 GB.

## Arquitectura y entrenamiento
El modelo base es un MoE de 95,2B parámetros totales con 6,7B activos por token, combinando atención con proyecciones SSM y proyecciones latentes. Según la model card, Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. La precisión nativa de publicación es MXFP4, con expertos enrutados almacenados en 4,25 bits y el resto de proyecciones en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF o DPO. La variante "Uncensored" procede de un proceso de abliteration aplicado por hletrd sobre el modelo original, cuyo detalle técnico no se documenta en la información disponible. Las cuantizaciones de Xylolabs mantienen los expertos enrutados en Q8_0 o MXFP4_MOE nativo hasta IQ1_S calibrado con imatrix, mientras que atención, SSM, proyecciones latentes y embeddings se conservan entre Q8_0 y Q5_K para limitar la degradación.

## Capacidades
- Generación de texto y razonamiento multi-paso, con esfuerzo de razonamiento ajustable por petición (low, high, max).
- Entrada multimodal: texto e imagen, con salida exclusivamente de texto.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agénticas extensas.
- Capacidades multilingües en aproximadamente 50 idiomas.
- Generación de código y tareas de automatización, según los resultados de AutomationBench-AA y FrontierCode 2.0-AA reportados para el modelo base.
- Flujos agénticos y descomposición de tareas en pasos explícitos con definición de herramientas, según las recomendaciones de prompting de la model card.
- Variante sin censura (abliterated) que elimina parte de los rechazos del modelo original; no se documenta el alcance exacto de la modificación.
- No se documenta soporte explícito de tool calling ni de modo de audio en la información disponible.

## Casos de uso
- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar, y el nivel de razonamiento low reduce la latencia en consultas simples.
- Generación de código en producción: los resultados de FrontierCode 2.0-AA y AutomationBench-AA del modelo base lo sitúan como candidato para asistentes de código y pipelines de automatización, con la ventaja de que solo 6,7B parámetros activos abaratan el coste por token a alto volumen.
- Análisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de 1M, con esfuerzo de razonamiento max para extracción y síntesis de alta precisión.
- Despliegue en una sola GPU: la cuantización Q3_K_XL (45,53 GB) o MXFP4_MOE (53,38 GB) permite servir el modelo en una H100 o H200, y las variantes IQ2/IQ1 lo acercan a entornos con 24-32 GB de VRAM para prototipado.
- Investigación sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento del modelo con menos rechazos, útil para análisis de seguridad, red-teaming y evaluación de sesgos.
- Procesamiento multimodal de capturas y documentos: al aceptar imagen y texto, puede extraer información de capturas de pantalla o páginas escaneadas y devolver texto estructurado.
- Traducción y resumen multilingüe: con aproximadamente 50 idiomas soportados, es apto para resumen y traducción de contenido corporativo en varios idiomas.
- Agentes de múltiples pasos: la model card recomienda descomponer la tarea en pasos explícitos y definir las herramientas disponibles, lo que encaja con flujos agénticos de automatización.

## Benchmarks y rendimiento

Evaluación de las cuantizaciones GGUF frente a la referencia nativa MXFP4 + BF16 (perplejidad con `llama-perplexity`, 160×512 tokens en WikiText-2, Mistral v15 chat y texto reservado):

| Cuantización | Tamaño | bpw | KL media | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 101,30 GB | 8,51 | 0,00253 | 97,91% | 7/7 |
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04279 | 91,78% | 7/7 |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06522 | 89,81% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09622 | 87,75% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,35171 | 76,59% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,53645 | 71,01% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,83815 | 64,46% | 5/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,13719 | 58,99% | 5/7 |

Benchmarks del modelo base (Mistral 5 Nano Preview, configuración Max), según la model card:

| Benchmark | Mistral 5 Nano Preview | Inkling 2 Small | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next |
|---|---:|---:|---:|---:|
| Intelligence Index total (AA v5.0.2) | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28 (valor truncado en la información disponible) | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia según cuantización: 101,3 GB (Q8_0), 53,4 GB (MXFP4_MOE), 45,5 GB (Q3_K_XL), 40,6 GB (IQ3_XXS), 32,4 GB (IQ2_XS), 28,2 GB (IQ2_XXS), 24,7 GB (IQ1_M) y 21,5 GB (IQ1_S), más el espacio de caché KV para el contexto elegido.
- GPU recomendadas: 1× H100 o 1× H200 en FP8 según la model card del modelo base; para las cuantizaciones GGUF de menor tamaño, GPUs con 24-48 GB de VRAM.
- Compatibilidad con GPU de consumo: las variantes IQ1_S, IQ1_M e IQ2_XXS caben en GPUs de 24 GB (RTX 4090, RTX 3090); IQ2_XS e IQ3_XXS requieren 32-48 GB; Q3_K_XL y superiores quedan fuera de las GPU de consumo actuales.
- Opciones de despliegue: llama.cpp / llama-server con soporte de la arquitectura `nemochonk` (PR #35025 y #35028), pasando `-fit off` y `--special` con la tokenización `tekken` de Mistral v15. Ejemplo de la model card: `llama-server -hf hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF:Q3_K_XL -ngl 99 -c 8192 -fit off --special`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La model card solo indica que 6,7B parámetros activos mantienen bajo el coste de inferencia a alto volumen.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (base de esta ficha) | 95,2B / 6,7B | 1M | 35,7 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

La comparativa se limita a los datos de la model card del modelo base; no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos alternativos.

## Limitaciones y advertencias
- La variante "Uncensored" ha sido sometida a abliteration: el comportamiento de rechazo se ha reducido de forma no documentada, lo que aumenta el riesgo de generar contenido inapropiado o dañino y complica el cumplimiento de políticas de contenido en producción.
- Riesgo de alucinación no cuantificado en la información disponible; la model card advierte explícitamente de que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Las cuantizaciones por debajo de 4,5 bpw muestran degradación notable: IQ2_XS pierde casi 24 puntos de Top-1 frente a Q8_0 (76,59% frente a 97,91%) e IQ1_S cae al 58,99%, con 5/7 en el answer check. No se recomiendan para tareas sensibles a la precisión.
- La licencia mistral-5-ecosystem-open-weight-license (`license: other`) impone condiciones específicas de uso comercial que deben revisarse en LICENSE.md antes de desplegar en producción.
- La arquitectura `nemochonk` requiere versiones de llama.cpp con los PR #35025 y #35028; el soporte en otros runtimes (vLLM, TGI, Ollama) no está documentado.
- El repositorio tiene 0 descargas y 0 "likes" y se publicó el 18 de diciembre de 2026: no existe validación comunitaria de las cuantizaciones.
- La lista concreta de los aproximadamente 50 idiomas soportados no está disponible, por lo que el rendimiento en idiomas distintos del inglés y los principales idiomas europeos no puede verificarse.
- Los resultados de benchmarks del modelo base corresponden a la configuración Max y no reflejan necesariamente el rendimiento de las cuantizaciones GGUF de este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base (variante sin cuantizar): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio GGUF del modelo base: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Resultados por corpus: BENCHMARKS.md (en el repositorio)
- Precisión por tamaño: accuracy-by-size.csv (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
- Organización Mistral en Hugging Face: https://huggingface.co/mistralai
- llama.cpp, PR #35025 y PR #35028 (soporte de la arquitectura `nemochonk`): no se proporciona URL en la información disponible
