# zekun-shi/FreeSolo-B-341M

## Resumen

FreeSolo-B-341M es un modelo base de lenguaje de 341 millones de parámetros desarrollado por Zekun Shi, aceptado en ICLR 2027, que propone una arquitectura de atención de largo alcance sin RoPE (rope-free) capaz de extrapolar longitud de contexto de forma zero-shot. Entrenado con una ventana de 4.096 tokens sobre FineWeb-Edu, el modelo está diseñado para manejar secuencias mucho más largas de las vistas durante el entrenamiento sin degradación significativa, un problema clásico de los transformers con RoPE.

La innovación central de FreeSolo es aprender "chunk mean keys" simples que permiten búsqueda, poda por norma y resumización jerárquica. RoPE se mantiene únicamente en la ventana local, mientras que la atención de largo alcance lee tokens originales seleccionados sin rotar sus queries y keys. La variante FS-B que implementa este checkpoint busca bosques de chunk mean keys filtrados por norma sobre el prefijo completo, reordena sus candidatos y lee cuatro chunks, con una complejidad de atención superlineal pero subcuadrática.

Es relevante ahora porque ofrece una alternativa práctica al escalado de contexto basado en RoPE y a las técnicas de extensión post-entrenamiento (como YaRN o position interpolation), con un modelo pequeño y abierto (licencia MIT) que sirve como banco de pruebas reproducible para investigación en extrapolación de longitud y para el benchmark RULER.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa rope-free (FS-B, búsqueda en bosques de chunk mean keys) |
| Parámetros totales | 373.870.592 (≈341M según nomenclatura del autor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extrapolación zero-shot a contextos mayores |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

FreeSolo-B-341M es un transformer decoder-only con una modificación sustancial en el mecanismo de atención. En lugar de aplicar RoPE a todas las posiciones, RoPE queda confinado a la ventana local; para el contexto largo, el modelo aprende chunk mean keys que actúan como representaciones agregadas de bloques de tokens. La variante FS-B realiza una búsqueda sobre bosques de estas claves filtrados por norma en el prefijo completo, reordena los candidatos recuperados y lee cuatro chunks de tokens originales sin rotar queries ni keys. El resultado es una atención de complejidad superlineal pero subcuadrática, que evita el coste cuadrático del contexto completo.

El entrenamiento se realizó sobre el dataset FineWeb-Edu con una longitud de contexto de 4.096 tokens. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO; el modelo es explícitamente un base model sin instruction tuning. El checkpoint corresponde al usado para las mediciones de velocidad de FS-B en el paper, y el autor publica protocolos de replicación de velocidad y sumas de verificación de artefactos en el repositorio de uso.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base.
- Extrapolación de longitud zero-shot: entrenado a 4k, diseñado para generalizar a contextos más largos sin ajuste adicional.
- Recuperación de información en contexto largo (evaluado en RULER), incluyendo tareas de retrieval de hechos aislados.
- Atención dispersa eficiente con complejidad subcuadrática para prefijos largos.
- No incluye instruction tuning, tool calling, function calling ni modo de razonamiento explícito.
- No soporta visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Investigación en extrapolación de longitud: el modelo sirve como banco de pruebas reproducible para comparar técnicas rope-free frente a RoPE, YaRN o position interpolation, gracias a su tamaño manejable y licencia MIT.
- Evaluación en RULER y benchmarks de contexto largo: permite medir degradación de retrieval a longitudes superiores a las de entrenamiento sin necesidad de GPUs de gran memoria.
- Recuperación de hechos en documentos largos: el mecanismo de búsqueda sobre chunk mean keys está orientado a localizar valores o números ocultos en prefijos extensos, útil en tareas de QA sobre documentos.
- Generación de texto en pipelines de bajo presupuesto: con 341M parámetros cabe en GPUs consumer y puede desplegarse para tareas de generación simple en inglés.
- Base para fine-tuning específico de dominio: al ser un base model con licencia MIT, puede ajustarse para tareas concretas de procesamiento de documentos largos.
- Estudio de eficiencia de atención dispersa: el checkpoint FS-B incluye protocolos de replicación de velocidad, útil para medir throughput y latencia de mecanismos de atención alternativos.
- Prototipado de sistemas de resumen jerárquico: las chunk mean keys soportan resumización jerárquica, aprovechable en pipelines de summarization de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluación en RULER y mediciones de velocidad de FS-B, pero no incluye cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7-0,8 GB para los pesos (373M parámetros), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos moderados.
- En cuantización de 8 bits: aproximadamente 0,4 GB de pesos; en 4 bits, aproximadamente 0,2 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con CUDA y al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son compatibles. Cabe holgadamente en GPUs consumer.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`freesolo-source.zip`) con el comando `freesolo-generate` y requiere PyTorch con CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el autor remite a un protocolo de replicación de velocidad en USAGE.md, pero no se incluyen cifras concretas en los datos proporcionados.
- Nota: la model card indica `inference: false` en los metadatos, lo que sugiere que la inferencia estándar del Hub puede no funcionar sin el paquete personalizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Extrapolación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeSolo-B-341M | 341M | 4.096 en entrenamiento, zero-shot mayor | Sí (rope-free, atención dispersa) | MIT | Hugging Face |
| GPT-2 (124M/355M) | 124M-355M | 1.024 | No documentada | MIT | Hugging Face |
| Pythia-410M | 410M | 2.048 | No documentada | Apache 2.0 | Hugging Face |
| Llama-3.2-1B | 1.200M | 131.072 | Sí (RoPE escalado) | Llama 3.2 Community | Hugging Face |

La comparativa se basa en categorías de tamaño y propósito; no se dispone de resultados de benchmarks del modelo para comparar rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- Es un base model sin instruction tuning: no responde bien a instrucciones ni a formatos conversacionales sin ajuste previo.
- Solo inglés: no hay soporte multilingüe documentado.
- La recuperación es dependiente de la tarea, especialmente cuando deben combinarse varios hechos o valores, según advierte el propio autor.
- Riesgo de alucinación inherente a modelos base de este tamaño; no se han publicado evaluaciones de fidelidad.
- La extrapolación zero-shot funciona en el diseño, pero el rendimiento a longitudes muy superiores a 4k no está cuantificado en la información disponible.
- El paquete de inferencia es personalizado y requiere PyTorch con CUDA; no hay integración documentada con frameworks estándar de serving.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo no está validado para producción.
- El checkpoint está pensado para investigación y mediciones de velocidad; su uso en producción requeriría fine-tuning y evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-B-341M
- Paper (arXiv): https://arxiv.org/abs/2610.17191
- GitHub: https://github.com/zekun-shi/freesolo
- Colección de modelos FreeSolo: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Guía de uso (USAGE.md): https://huggingface.co/zekun-shi/FreeSolo-B-341M/blob/main/USAGE.md
- Modelo base: https://huggingface.co/zekun-shi/FreeSolo-L-341M
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
