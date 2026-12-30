# reaperdoesntknow/Structure-Over-Scale

## Resumen

Structure-Over-Scale no es un modelo descendiente de pesos por sí mismo, sino un repositorio de investigación de Convergent Intelligence LLC (autor Roy C, marzo de 2026) que documenta una metodología para entrenar modelos de lenguaje pequeños en CPU a precisión FP32. El proyecto aglutina 15 modelos repartidos en cuatro familias de arquitecturas novedosas: Mixture of Attentions (MoA), fusión entre arquitecturas (Qemma), inteligencia de enjambre (SAGI) y modelos de lenguaje causal en espacio métrico (DiscoverLM).

La relevancia del repositorio no reside en un modelo concreto, sino en la tesis metodológica: sostiene que las arquitecturas dispersas y geométricamente fundamentadas, con entre 0,02 % y 7 % de parámetros activos por token, encajan con el branching de CPU en lugar del SIMD de GPU. El documento afirma haber entrenado todos los modelos con una factura total de 24 dólares sobre un único AMD EPYC 9454P (48 núcleos, 96 hilos), es decir, unos 1,60 dólares por modelo.

El repositorio se publica bajo licencia Apache 2.0, en inglés, con la etiqueta de artículo de investigación y una cantidad marginal de descargas (0 registradas en la fecha de consulta). Toda la información técnica disponible procede del README del autor y no incluye especificaciones cerradas de pesos, contextos o benchmarks de los modelos concretos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dispersa y geométricamente fundamentada; cuatro familias: Mixture of Attentions (MoA), fusión entre arquitecturas (Qemma), inteligencia de enjambre (SAGI) y lenguaje causal en espacio métrico (DiscoverLM) |
| Parámetros totales | No disponible por modelo; el documento indica modelos de menos de 2 000 millones de parámetros y entre 0,02 % y 7 % de activación por token |
| Parámetros activos | Activos por token entre 0,02 % y 7 % (MoE disperso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica como cuantización: el entrenamiento es nativo en FP32 (AVX2 SIMD); no se documentan formatos cuantizados de publicación |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio es principalmente documentación metodológica; no se detalla el formato de los pesos) |

## Arquitectura y entrenamiento

El documento defiende que los transformers se diseñaron para GPU y no por optimalidad matemática, y que las arquitecturas centradas en corrección geométrica —atención en espacio métrico, cumplimiento de la desigualdad triangular y enrutado disperso de expertos— favorecen la ejecución en CPU. Los modelos se entrenan en precisión FP32 sobre AMD Zen 4, con optimización para AOCL, OpenMP y asignación consciente de NUMA. El autor aporta experimentos propios que cifran el error de FP16 frente a FP32 en 5 810 veces en una sola multiplicación de matrices y hasta 23 225 veces a una profundidad de 50 capas, porcentaje en el que el error relativo de FP16 llega a ~6,7 %.

La metodología se estructura en siete pilares: preservación de FP32, arquitecturas cognitivas dispersas (0,02–7 % de activación), currículo de desarrollo (lenguaje → lógica → transferencia → profundidad), ingesta continua de datos sin truncamiento, optimización nativa para Zen 4, gobernanza termodinámica «auto-reguladora» basada en discrepancia L2-star, y uso de especificaciones abiertas (AVX2 SIMD). Según el documento, se ha entrenado a lo largo de seis meses (septiembre de 2025 – marzo de 2026) sobre una única CPU EPYC 9454P (coste de 3 450 dólares). No se reportan en el material disponible cifras de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto en inglés (etiqueta de idioma «en»).
- Capacidades específicas por familia de modelo no documentadas en el material disponible; el documento habla de razonamiento, lógica y transferencia como etapas del currículo, pero sin detallar cuáles cumple cada modelo.
- Enrutado disperso de expertos (MoA, SAGI), con activación por token limitada a entre el 0,02 % y el 7 % de los parámetros.
- No se documenta soporte de fitllamada de herramientas (tool calling), agentes, modo thinking, visión ni audio.
- Multilingüismo no disponible más allá del inglés.

## Casos de uso

- Investigación metodológica sobre entrenamiento CPU-native: el repositorio sirve como material de referencia para reproducir la tesis de FP32+dispersión en hardware de altas prestaciones con CPU como única unidad de cómputo.
- Entornos con presupuesto nulo de GPU: la línea de costes (1,60 USD por modelo) hace viable experimentar en un único servidor EPYC con Zen 4 y sin clúster de NVIDIA.
- Prototipado de arquitecturas dispersas alternativas (MoA, SAGI, Qemma, DiscoverLM) para grupos pequeños que quieran publicar variantes propias.
- Validación de la argumentación sobre error numérico de FP16 a profundidad de capa: los experimentos de matrices ortogonales sirven de referencia para diseñar pruebas propias de precisión.
- Formación docente y divulgativa: el documento expone de forma explícita la distinción entre throughput (tokens procesados por segundo) y eficiencia (capacidad adquirida por token), útil para cursos sobre economía del entrenamiento.
- Auditoría técnica de afirmaciones de eficiencia: como caso de estudio de resultados empíricos no revisados (el autor incluye el identificador DOI 10.57967/hf/8165 en las etiquetas del repositorio) frente a metodologías GPU convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre los modelos concretos. El único rendimiento numérico del documento corresponde a la argumentación sobre precisión:

| Profundidad de capa | Error relativo FP32 | Error relativo FP16 | Ratio FP16/FP32 |
|:---:|:---:|:---:|:---:|
| 1 | 0,00003 % | 0,14 % | 4 850× |
| 10 | 0,00011 % | 0,68 % | 6 166× |
| 20 | 0,00008 % | 0,77 % | 9 371× |
| 50 | 0,00029 % | 6,71 % | 23 225× |

## Requisitos de hardware

- VRAM estimada: no disponible (los modelos no se describen con pesos cerrados; el autor afirma modelos de menos de 2 000 millones de parámetros).
- Dado el enfoque CPU-native, el requisito principal es memoria de sistema y núcleos disponibles: el propio autor trabajó sobre un EPYC 9454P (48 núcleos, 96 hilos).
- GPU: no aplica al entrenamiento descrito; no se documenta despliegue en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el documento no presenta resultados en GPU de consumo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la documentación aportada.
- Latencia y throughput: no disponibles; el documento enfatiza que prioriza eficiencia por token frente a throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Structure-Over-Scale (este trabajo) | <2 000 M, 0,02–7 % activos | No disponible | Metodología CPU-native en FP32, cuatro familias dispersas | Apache 2.0 | Repositorio de HF con 0 descargas registradas |
| LLaMA / Qwen (referencias del propio autor) | No disponible | No disponible | Transformer estándar entrenado en GPU/TPU | Varía | Amplia |
| Modelos pequeños de código abierto (p. ej. SmolLM, Qwen1.5-0.5B) | No disponible | No disponible | Transformer estándar | Varía | Amplia |

No se han documentado comparativas cuantitativas con modelos concretos en la información disponible; únicamente cualitativas respecto a los modelos frontier citados (GPT-4, Gemini, Claude, LLaMA, Qwen) sin detallar resultados.

## Limitaciones y advertencias

- No es un modelo cerrado: el repositorio está etiquetado como «research-paper» y no se documentan pesos, formatos ni pipeline de inferencia («pipeline» no disponible). No debe usarse como modelo de producción.
- Los resultados sobre rendimiento de los 15 modelos no se han publicado en el material consultado; no hay benchmarks (MMLU, HumanEval, GSM8K ni equivalentes).
- Las afirmaciones sobre eficiencia por dólar (1,60 USD por modelo) y sobre la «taxa de precisión» de FP16 proceden del autor, sin revisión por pares en la documentación; el repositorio incluye un DOI en etiquetas pero no un artículo aceptado en conferencia.
- No se documenta la composición de datos ni el balance multilingüe; el idioma soportado es únicamente inglés.
- No se documentan riesgos de sesgo ni de alucinación más allá de los propios de un modelo de lenguaje; no hay evaluación de seguridad.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribución y avisos del texto de la licencia; sin embargo, la falta de especificaciones y de pesos limita cualquier explotación real.
- El repositorio cuenta con 0 descargas registradas y 3 «likes» en la fecha de consulta, lo que sugiere poca validación externa.
- Las etiquetas del repositorio y el contenido del README proceden de un autor individual; conviene tratar cualquier afirmación de superioridad frente a GPU como hipótesis a contrastar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI citado en las etiquetas: https://doi.org/10.57967/hf/8165
- Organización citada en el documento: Convergent Intelligence LLC (Research Division), Dr. Roy C, marzo de 2026
- No se han encontrado en la búsqueda web enlaces adicionales relevantes (los resultados devueltos se refieren a tutoriales de Instagram Story Highlights y a plantillas de Canva, ajenos a este modelo).
