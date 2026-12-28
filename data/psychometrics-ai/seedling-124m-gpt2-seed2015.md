# psychometrics-ai/seedling-124m-gpt2-seed2015

## Resumen

Seedling-124m-gpt2-seed2015 es un modelo de lenguaje de 124,5 millones de parámetros con arquitectura GPT-2 (decoder-only transformer) desarrollado por psychometrics-ai. Forma parte de la suite Seedling, un conjunto de modelos entrenados con exactamente los mismos datos (20.000 millones de tokens en el mismo orden), el mismo tokenizador y los mismos hiperparámetros, variando únicamente la semilla aleatoria de inicialización de pesos. Este modelo concreto usa la semilla 2015.

El propósito del modelo no es competir en capacidades con modelos de última generación, sino servir como material experimental para investigación psicométrica sobre modelos de lenguaje: medir cómo varía el comportamiento y el rendimiento entre ejecuciones idénticas salvo por la semilla. El repositorio conserva 87 checkpoints intermedios desde la inicialización hasta los 20.000 millones de tokens, lo que permite estudiar la evolución del comportamiento durante el entrenamiento.

Su relevancia actual es metodológica: ofrece un punto de referencia reproducible y de bajo coste (67,84 dólares estimados en GPU A100) para estudios de variabilidad, evaluación de benchmarks en modelos pequeños y análisis de curvas de aprendizaje. El contexto de 1.024 tokens, los idiomas limitados al inglés y su naturaleza experimental lo descartan para aplicaciones de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 con embeddings posicionales aprendidos y multi-head attention |
| Parametros totales | 124.475.904 (124,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No especificados en la informacion disponible (pesos en safetensors; cuantizable a int8/int4 con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

Detalles arquitectónicos adicionales: 12 capas de decoder, dimensión de embedding de 768, 12 cabezas de atención y 12 cabezas clave/valor. Tamaño del repositorio: 43,8 GB (incluye los 87 checkpoints en ramas separadas).

## Arquitectura y entrenamiento

El modelo es un GPT-2 estándar con embeddings posicionales aprendidos y atención multi-cabeza completa (sin mecanismos de atención lineal ni decodificación especulativa). Cuenta con 12 capas, 768 dimensiones de embedding y 12 cabezas de atención (también 12 cabezas key/value, es decir, sin GQA). El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText.

El entrenamiento consumió 20.000 millones de tokens procedentes de una mezcla al 50% de FineWeb y FineWeb-Edu (Penedo et al., 2024, ambos bajo licencia ODC-By 1.0). Se realizaron 76.293 pasos de 262.144 tokens cada uno con AdamW (weight decay 0,1; betas 0,9 y 0,95), un calentamiento lineal de 200 pasos hasta una tasa de aprendizaje de 0,0006 y un decaimiento coseno hasta 0,00006. El coste estimado fue de 67,84 dólares en una NVIDIA A100-SXM4-80GB durante 30,98 horas (63,56 dólares correspondientes solo a los pasos de entrenamiento). No se indica uso de RLHF ni DPO. El resultado final es una pérdida de validación de 3,148 y una perplejidad de 23,300 (el mejor checkpoint, en el paso 76.250, alcanza 3,148 de pérdida y 23,298 de perplejidad).

## Capacidades

- Generación de texto en inglés mediante continuación de prompts (pipeline text-generation).
- Razonamiento básico de secuencias: 84,8% de acierto en "Next in a sequence" (3-shots).
- Conocimiento gramatical del inglés: 80,1% en BLiMP (zero-shot, 67 subtests).
- Comprensión física elemental: 65,4% en PIQA (zero-shot).
- Conocimiento científico básico: 52,2% en ARC-Easy (zero-shot).
- Capacidad matemática muy limitada: 13,3% en matemáticas graduadas escritas y 38,3% en opción múltiple (3-shots); 0,0% en la tabla del 9.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de agente o razonamiento multi-paso documentadas.
- Sin modo thinking, visión ni audio.
- Multilingüismo: no disponible (solo inglés).

## Casos de uso

- Investigación psicométrica sobre modelos: comparar el comportamiento y los benchmarks de este modelo con las otras tres semillas de la suite (1974, 2012 y 2026) para cuantificar la varianza atribuible a la inicialización aleatoria.
- Estudio de dinámicas de entrenamiento: los 87 checkpoints (ramas `0`, `step1`...`20B`, `best`) permiten analizar la evolución de la pérdida, la formación de capacidades gramaticales (BLiMP) y la emergencia de sesgos a lo largo del entrenamiento.
- Evaluación reproducible de benchmarks: usar el checkpoint `best` (paso 76.250) como referencia fija para calibrar metodologías de evaluación en modelos pequeños, con pruebas como WikiText-2 (0,956 bits por byte) y LAMBADA (33,8%).
- Educación e investigación docente: ejemplos didácticos de entrenamiento de LLM desde cero con presupuesto reducido (menos de 70 dólares en GPU), incluyendo el código de carga por revisión en transformers.
- Baseline en experimentos de comparación de arquitecturas: la suite Seedling está diseñada para aislar diferencias arquitectónicas; este modelo actúa como control GPT-2 frente a otras arquitecturas entrenadas con los mismos 20.000 millones de tokens.
- Pruebas de pipelines de inferencia y cuantización: por su tamaño (124,5M) es adecuado para validar flujos de despliegue (vLLM, llama.cpp, TGI) y medir el impacto de cuantizaciones antes de pasar a modelos mayores.
- Generación de texto experimental en inglés: continuación de prompts cortos para prototipos de generación o evaluación de estilos, asumiendo las limitaciones de calidad del modelo.

## Benchmarks y rendimiento

Evaluados con la rama `best` (paso 76.250), 43 pasos antes de 20B. En WikiText-2 (62 artículos del test, zero-shot): 0,956 bits por byte (menor es mejor).

| Tarea | Shots | Ejemplos | Precisión |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matemáticas graduadas, escritas | 3 | 60 | 13,3% |
| Matemáticas graduadas, opción múltiple | 3 | 60 | 38,3% |
| Siguiente elemento de una secuencia | 3 | 33 | 84,8% |
| Siguiente número primo | 3 | 21 | 19,0% |
| Gramática (BLiMP) | 0 | 3.350 | 80,1% |
| Última palabra (LAMBADA) | 0 | 500 | 33,8% |
| Final de historia (HellaSwag) | 0 | 500 | 42,2% |
| Sentido físico (PIQA) | 0 | 500 | 65,4% |
| Ciencia (ARC-Easy) | 0 | 500 | 52,2% |

Notas metodológicas: BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 elementos. HellaSwag se limita a ActivityNet y tanto HellaSwag como PIQA usan precisión normalizada por longitud. La model card incluye una figura comparativa con seis modelos abiertos (dos tamaños cada uno de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de precisión, pero los valores numéricos de esa comparación no están disponibles en texto.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,5 GB para pesos (124,5M × 4 bytes ≈ 498 MB) más overhead de activaciones y KV cache (12 capas, 12 cabezas, 768 dimensiones, contexto 1.024).
- En fp16/bf16: aproximadamente 0,25 GB de pesos; en int8 unos 125 MB; en int4 unos 65 MB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, e incluso CPU; también en GPUs de datacenter (A100, H100) sobredimensionadas para este tamaño.
- Opciones de despliegue: transformers (biblioteca nativa), text-generation-inference (TGI, etiqueta en el Hub), endpoints compatible, y cuantización/despliegue con llama.cpp u Ollama tras conversión a GGUF.
- La carga de checkpoints alternativos requiere descargar solo la rama correspondiente; el repo completo ocupa 43,8 GB por los 87 checkpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Seedling-124m-gpt2-seed2015 | 124,5M | 1.024 | MIT | Hugging Face | Perplejidad val 23,300; WikiText-2 0,956 bpb; 87 checkpoints |
| Seedling-124m-gpt2-seed2012 | 124,5M | 1.024 | MIT | Hugging Face | Misma suite, semilla 2012; 87 checkpoints |
| Seedling-124m-gpt2-seed2026 | 124,5M | 1.024 | MIT | Hugging Face | Misma suite, semilla 2026; 87 checkpoints |
| Seedling-124m-gpt2 (seed 1974) | 124,5M | 1.024 | MIT | Hugging Face | Misma suite, semilla 1974; 11 checkpoints |
| GPT-2 124M (OpenAI) | 124M | 1.024 | MIT | Hugging Face | Modelo de referencia; entrenado con WebText (~40 GB) |
| SmolLM2 (versiones pequeñas) | no disponible | no disponible | no disponible | Hugging Face | Incluido en la comparativa de la model card; valores no disponibles en texto |
| Pythia (versiones pequeñas) | no disponible | no disponible | no disponible | Hugging Face | Incluido en la comparativa de la model card; valores no disponibles en texto |

La comparativa gráfica de la model card incluye dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas, pero los números exactos no están transcritos en la información disponible.

## Limitaciones y advertencias

- Capacidades muy limitadas: 124,5M de parámetros entrenados con 20.000 millones de tokens; matemáticas (0,0% en la tabla del 9, 19,0% en primos) y LAMBADA (33,8%) muestran razonamiento débil.
- Riesgo alto de alucinación y de generación incoherente, esperable en un modelo de este tamaño y contexto (1.024 tokens).
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto muy corto (1.024 tokens) que impide conversaciones multi-turno largas o documentos extensos.
- Sesgos conocidos: entrenado con FineWeb y FineWeb-Edu, que reflejan sesgos de la web; no se documenta ninguna mitigación (sin RLHF ni DPO).
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo es material experimental y no está recomendado para producción sin validación.
- Repositorio de 43,8 GB por los 87 checkpoints; descargar la rama completa consume mucho espacio frente al tamaño real del modelo (~0,5 GB en fp32).
- Es un modelo de propósito psicométrico; su utilidad está en la investigación, no en tareas de usuario final.
- El modelo está etiquetado con arxiv:2406.17557, pero no se detalla en la información disponible qué relación tiene ese artículo con el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015
- Repositorio con estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015-training
- Seedling-124m-gpt2 (semilla 1974): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Seedling-124m-gpt2-seed2012: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012
- Seedling-124m-gpt2-seed2026: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
- Artículo referenciado en tags (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
