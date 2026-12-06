# scottlowry/Ornith-1.5-9B-oQ6e-mtp

## Resumen

Ornith-1.5-9B-oQ6e-mtp es una cuantización mixta del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a inferencia eficiente en hardware Apple Silicon mediante la librería MLX. El checkpoint conserva el modelo de lenguaje, la torre de visión y una cabeza MTP (multi-token prediction), lo que indica que el modelo original es multimodal y emplea decodificación especulativa basada en predicción multi-token.

El artefacto pesa 8.654 GB en disco (8.060 GiB de pesos efectivos) para 9.653 millones de parámetros lógicos, con una media efectiva de 7.172 bits por peso. La cuantización se realizó con oQ, la herramienta de cuantización mixta de oMLX v0.7.4.dev1, que asigna precisión de forma selectiva: el 85,5 % de los pesos queda en affine 6-bit con grupo de 64, el 9,5 % en affine 8-bit y el 5,1 % restante se mantiene en BF16.

La relevancia de esta ficha es acotada: es un artefacto de despliegue, no una publicación de investigación. No hay información pública sobre el entrenamiento del modelo base, sus datos, su licencia ni sus idiomas en la información disponible. Su interés práctico reside en que permite ejecutar un modelo de 9,6B con visión y MTP en equipos con memoria unificada de 16 GB o más, algo que un checkpoint BF16 completo (unos 19,3 GB) no permitiría con holgura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con cabeza MTP; familia qwen3_5 segun tags |
| Parametros totales | 9.653.104.368 (9,653B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64 (8,250B), affine 8-bit grupo 64 (0,913B), BF16 (0,491B); media efectiva 7,172 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 8,7 GB (8,654 GB / 8,060 GiB de pesos) |
| Desglose por componente | Lenguaje 8,954B (6,984 GiB); vision 0,456B (0,849 GiB); cabeza MTP 0,243B (0,226 GiB) |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Herramienta de cuantizacion | oQ de oMLX v0.7.4.dev1 |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de cuantización, no el entrenamiento. El checkpoint contiene tres bloques diferenciados: un modelo de lenguaje de 8,954B parámetros, una torre de visión de 0,456B y una cabeza MTP de 0,243B. La presencia de la cabeza MTP sugiere que el modelo base incorpora predicción multi-token, técnica habitualmente asociada a decodificación especulativa para reducir la latencia de generación. Los tags del repositorio incluyen `qwen3_5`, lo que apunta a una arquitectura derivada de la familia Qwen 3.5, aunque no hay confirmación explícita en la model card.

El proceso de cuantización es el elemento técnico documentado con más detalle. oQ aplica precisión mixta por tensor: la mayoría de los pesos (8,250B, 85,464 %) se almacenan en affine 6-bit con grupo de 64 y un coste efectivo de 6,50 bits/peso; 0,913B (9,453 %) se mantienen en affine 8-bit (8,50 bits/peso); y 0,491B (5,083 %) conservan BF16 (16 bits/peso). Esta distribución busca preservar en mayor precisión las capas sensibles (probablemente embeddings, cabezas de salida y componentes de visión) mientras comprime el grueso de las matrices. El resultado es un checkpoint de 8,060 GiB frente a los aproximadamente 19,3 GB que ocuparía en BF16, es decir, una reducción de más del 58 %.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base de 9,6B.
- Procesamiento de imágenes: la torre de visión de 0,456B parámetros está incluida en el checkpoint, por lo que el modelo es multimodal entrada-imagen.
- Predicción multi-token (MTP): la cabeza dedicada permite generar varios tokens por paso, lo que habilita decodificación especulativa y reduce la latencia por token en inferencia.
- Cuantización selectiva: mantiene en BF16 el 5 % de los pesos más sensibles, lo que mitiga la degradación típica de las cuantizaciones agresivas.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint MLX de 8,06 GiB permite ejecutar un modelo de 9,6B con visión en equipos de 16 GB o 24 GB de memoria unificada, algo inviable con pesos BF16 completos. Adecuado para prototipado y demos en portátiles Apple Silicon.
- Asistentes con entrada de imágenes: al incluir la torre de visión, puede emplearse para describir capturas, extraer información de documentos escaneados o responder preguntas sobre imágenes en aplicaciones de escritorio.
- Generación de texto interactiva de baja latencia: la cabeza MTP y la cuantización a 6-bit reducen el coste por token, lo que resulta útil en interfaces de chat donde prima el tiempo hasta el primer token y la velocidad de decodificación.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la pérdida de calidad de oQ frente al modelo base en tareas concretas, útil para equipos que calibran esquemas de compresión.
- Despliegue en pipelines de investigación con MLX: integrable en scripts de evaluación o generación por lotes sobre hardware Apple, sin necesidad de GPUs dedicadas.
- Prototipos de agentes multimodales: combinado con herramientas externas, puede servir de base para asistentes que alternan texto e imagen, siempre que se valide previamente el soporte real de tool calling del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 8,06 GiB; con overhead de contexto y caché KV, se recomienda un mínimo de 16 GB de memoria unificada en Apple Silicon.
- GPU Apple Silicon recomendadas: chips M2 Pro, M3 Pro, M4 o superiores con 16 GB o más; los modelos Max y Ultra ofrecen mayor margen para contextos largos.
- GPU NVIDIA: el formato es MLX, por lo que no es directamente ejecutable en CUDA sin reconversión a otro formato (por ejemplo, GGUF o safetensors estándar).
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o más; no está pensado para GPUs discretas de consumo convencionales.
- Opciones de despliegue: MLX y mlx-lm son las vías naturales; no se dispone de versiones GGUF, Ollama, vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La cabeza MTP debería mejorar la velocidad de decodificación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ6e-mtp | 9,653B | no disponible | MLX safetensors (7,172 bits/peso) | no disponible | Hugging Face, 96 descargas |
| ornith-ai/Ornith-1.5-9B (base) | 9,653B | no disponible | safetensors BF16 | no disponible | Hugging Face |
| Alternativas de ~9B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tamaño, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de cualquier despliegue en producción.
- Artefacto de cuantización, no modelo oficial: la calidad depende del esquema oQ y puede diferir del modelo base, especialmente en tareas sensibles a la precisión numérica.
- Solo MLX: no es utilizable directamente en CUDA, vLLM, TGI o llama.cpp sin conversión previa.
- Idiomas y contexto desconocidos: no hay información sobre cobertura lingüística ni longitud de ventana, lo que impide garantizar su idoneidad en aplicaciones multilingües o con documentos largos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos: no disponibles; no se ha publicado información sobre la composición del dataset del modelo base.
- Actualización del checkpoint: la model card indica una recuantización el 2026-11-11 con oMLX v0.7.4.dev1; las copias anteriores deben descargarse de nuevo.
- Popularidad baja (96 descargas, 0 likes): no hay validación comunitaria extensa sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-9B-oQ6e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
