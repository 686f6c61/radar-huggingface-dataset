# ZhuYuhan/TimeLens2-35B-A3B-SFT

## Resumen

TimeLens2-35B-A3B-SFT es un modelo de grounding temporal de vídeo desarrollado por ZhuYuhan, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.6-35B-A3B. Su tarea principal es, dado un vídeo y una consulta textual, predecir los intervalos temporales relevantes expresados en segundos. El modelo forma parte del proyecto TimeLens2, cuyo artículo fue aceptado en ICLR 2027 (arXiv:2607.17423).

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.107.181.936 parámetros totales según los metadatos del Hub, heredada del Qwen3.6-35B-A3B, y se distribuye en formato safetensors con un tamaño de repositorio de 70,2 GB. Está pensado para el pipeline video-text-to-text y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en flujos de trabajo de análisis de vídeo.

Su relevancia actual radica en que aborda el grounding temporal de vídeo de forma nativa mediante un modelo de lenguaje multimodal de gran tamaño, con resultados publicados en siete benchmarks de referencia y una media de mIoU del 50,06 %. Al estar basado en un MoE, ofrece un equilibrio entre capacidad y coste computacional de activación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo `qwen3_5_moe`, basada en Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 70,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (mezcla de expertos) heredada del modelo base Qwen/Qwen3.6-35B-A3B, con 35.107.181.936 parámetros totales. La model card no detalla el número de parámetros activos ni la configuración interna de expertos. El modelo se ha obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base, orientado específicamente a la tarea de grounding temporal de vídeo: a partir de una entrada de vídeo y texto, predice intervalos temporales en segundos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre el uso de técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras) en la información disponible. El artículo asociado (arXiv:2607.17423) y el repositorio oficial de TimeLens2 son las referencias para los detalles de entrenamiento y evaluación.

## Capacidades

- Grounding temporal de vídeo: dado un vídeo y una consulta textual, predice los intervalos temporales relevantes en segundos.
- Procesamiento multimodal vídeo-texto (pipeline `video-text-to-text`).
- Capacidad de razonamiento y comprensión de vídeo heredada del modelo base Qwen3.6-35B-A3B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Búsqueda de momentos en vídeo: dado un archivo de vídeo y una consulta como "el momento en que el presentador muestra el gráfico", el modelo devuelve el intervalo temporal en segundos, lo que permite indexar y recuperar fragmentos concretos sin visionar el vídeo completo.
- Resumen y anotación automática de vídeo: integrar el modelo en un pipeline que localice segmentos relevantes para generar capítulos, subtítulos o marcadores temporales en plataformas de contenido.
- Análisis de vídeo egocéntrico (Ego4D): localizar acciones o eventos en grabaciones en primera persona para aplicaciones de asistencia o análisis de comportamiento, aprovechando el benchmark Ego4D-NLQ-v2 incluido en la evaluación.
- Moderación y cumplimiento de contenido: localizar en un vídeo los segmentos que coinciden con una descripción textual para revisión humana posterior, reduciendo el tiempo de inspección manual.
- Investigación en recuperación de vídeo: servir como componente de grounding temporal en sistemas de búsqueda y recuperación de vídeo por lenguaje natural, evaluado en benchmarks como Charades-STA, ActivityNet Captions y QVHighlights.
- Generación de datasets de vídeo anotados: usar el modelo para preanotar intervalos temporales en grandes colecciones de vídeo y acelerar la creación de conjuntos de datos de entrenamiento o evaluación.
- Integración en herramientas de edición de vídeo: localizar automáticamente tomas o escenas descritas por el usuario para facilitar el montaje y la organización de material.

## Benchmarks y rendimiento

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 58,08 |
| ActivityNet Captions | 64,13 |
| QVHighlights | 72,73 |
| VUE-TR | 51,49 |
| VUE-TR-v2 | 50,74 |
| MomentSeeker | 29,94 |
| Ego4D-NLQ-v2 | 23,26 |
| **Media** | **50,06** |

Notas de la model card: los dos benchmarks VUE utilizan los subconjuntos de vídeo disponible ("available-video subsets"). La media es la media no ponderada de los siete benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35.107.181.936 parámetros totales y pesos safetensors de unos 70,2 GB en precisión completa, la inferencia requiere cuantización o paralelismo multi-GPU; no se documentan requisitos oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, se espera que requiera GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, aunque no hay datos confirmados en la model card.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; el tamaño de los pesos (70,2 GB) hace improbable su ejecución sin cuantización en GPUs de consumo.
- Opciones de despliegue: la model card indica seguir el repositorio oficial de TimeLens2 para inferencia y evaluación, usando `ZhuYuhan/TimeLens2-35B-A3B-SFT` como ruta del modelo. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se incluyen resultados de otros modelos de grounding temporal para comparar). La model card solo publica los resultados propios en los siete benchmarks indicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no documentado en la model card; como modelo de lenguaje multimodal, puede predecir intervalos temporales inexistentes o imprecisos, especialmente en consultas ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; los benchmarks publicados están en inglés y no se garantiza un rendimiento equivalente en otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las obligaciones de atribución correspondientes; el modelo base Qwen/Qwen3.6-35B-A3B debe verificarse por separado.
- Caveats para producción: el rendimiento en benchmarks difíciles es notablemente inferior (MomentSeeker 29,94 % y Ego4D-NLQ-v2 23,26 % de mIoU), por lo que en escenarios complejos o de vídeo egocéntrico puede requerir validación adicional. Los resultados VUE se calculan sobre subconjuntos de vídeo disponible, lo que debe tenerse en cuenta al comparar. No se documentan requisitos de hardware ni recetas de cuantización para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-35B-A3B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Repositorio de código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
