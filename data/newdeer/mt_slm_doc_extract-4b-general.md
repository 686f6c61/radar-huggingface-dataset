# newdeer/mt_slm_doc_extract-4b-general

## Resumen
`newdeer/mt_slm_doc_extract-4b-general` es un ajuste fino (fine-tune) de apenas unas horas de vida en el Hub, publicado por el usuario newdeer y derivado del modelo Qwen/Qwen3.5-4B de Alibaba. Por su nombre y su origen, se trata de un intento de especialización en extracción de información de documentos, orientado a tareas de document AI, aunque la model card pública no contiene más metadatos que la declaración de modelo base y la licencia.

El checkpoint cuenta con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones), lo que lo sitúa en la gama compacta de modelos de lenguaje utilizables en hardware de consumo. Es relevante únicamente como referencia experimental: no tiene descargas ni likes, la model card está vacía más allá del front matter y no se han publicado evaluaciones, datos de entrenamiento ni detalles del proceso de adaptación.

Para evaluar su aptitud práctica en extracción documental habría que consultar directamente los pesos y el repositorio, dado que no existe documentación que describa el corpus, la técnica de ajuste o el comportamiento esperado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; el repo se distribuye en safetensors |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento
La información disponible solo indica que el modelo parte de `Qwen/Qwen3.5-4B` mediante ajuste fino, tal y como reflejan los tags `base_model:Qwen/Qwen3.5-4B` y `base_model:finetune:Qwen/Qwen3.5-4B`. La arquitectura heredada corresponde a la familia Qwen3.5, pero no se documenta el número de capas, la dimensión de atención ni si emplea algún mecanismo adicional como atención lineal o decodificación especulativa.

No hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, la técnica de adaptación (LoRA, full fine-tune, SFT) ni la ventana de contexto configurada. El nombre `mt_slm_doc_extract-4b-general` sugiere un ajuste destinado a extracción documental en un contexto multilingüe ("mt"), pero no hay evidencia publicada en la model card que lo confirme.

## Capacidades
No hay documentación en la model card que describa capacidades concretas. Por herencia del modelo base Qwen/Qwen3.5-4B, cabe esperar lo habitual y propio de un modelo de su categoría, pero no está verificado en este checkpoint:
- Generación de texto y razonamiento general (heredados del base, no documentados).
- Generación de código y matemáticas: no disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Visión, audio o modo de razonamiento explícito: no disponibles.
- Extracción de información de documentos: inferida únicamente por el nombre del repositorio, no documentada.

## Casos de uso
Dado que la model card no documenta el entrenamiento, los casos siguientes son propuestas de uso potenciales derivadas del nombre del modelo y del tamaño; de ningún modo están validados por el autor.
- Extracción de entidades y campos estructurados en documentos: el checkpoint parece pensado para convertir texto no estructurado (facturas, contratos, partes médicos) en JSON o tablas. La aptitud real no está verificada.
- Prototipado de pipelines de document AI en local: su tamaño de aproximadamente 4,66B permite ejecutarlo en GPUs de consumo como la RTX 4090 (ver sección de hardware), lo que facilita iterar sobre el preprocesado antes de escalar a modelos mayores.
- Ajuste adicional específico del dominio: al estar licenciado como Apache-2.0 y derivar de Qwen3.5-4B, podría utilizarse como punto de partida para fine-tune adicional en un dominio concreto (legal, seguros, administración pública) sin restricciones de licencia comercial.
- Clasificación y etiquetado de documentos: uso razonable como modelo base para tareas de clasificación de tipo documental o enrutado dentro de un pipeline RAG.
- Extracción en entornos con presupuesto de memoria limitado: en cuantización de 4 bits el modelo rondaría los 2,5-3 GB, lo que lo haría viable en portátiles con GPU de 8 GB (no validado).
- Evaluación comparativa de fine-tunes: por el repositorio se puede inspeccionar si el ajuste produce mejoras frente al Qwen3.5-4B original en tareas de extracción, aunque el autor no ha publicado métricas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: sin cuantizar, el repo de safetensors ocupa 9,3 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16 o fp32 parcial). En bf16 se necesitarían aproximadamente 10-12 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB (estimación, no confirmada por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para bf16 con holgura; A100/H100 sobredimensionadas para este tamaño. Una RTX 3060 de 12 GB o una RTX 4070 de 12 GB deberían ser suficientes en bf16.
- Cabe en GPU de consumo: sí, en bf16 a partir de 12 GB de VRAM; en cuantización de 4 bits cabría en GPUs de 8 GB (no validado).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles en principio con checkpoints derivados de Qwen3.5 en safetensors, previa conversión a GGUF para llama.cpp/Ollama (no hay guías oficiales del autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| newdeer/mt_slm_doc_extract-4b-general | 4,66B | No disponible | Apache-2.0 | Hugging Face | Fine-tune reciente, sin benchmarks ni documentación |
| Qwen/Qwen3.5-4B | ~4,66B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base oficial con documentación del proveedor |
| Qwen2.5-3B / Qwen2.5-7B | 3B / 7,6B | 128k (según versión) | Apache-2.0 | Hugging Face | Alternativas consolidadas de la misma familia con benchmarks publicados |
| Llama-3.2-3B | 3,2B | 128k | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar, licencia menos permisiva |

La comparación con Qwen/Qwen3.5-4B es la más directa: se trata del mismo checkpoint de referencia, pero carece de documentación pública en este momento, lo que impide contrastar si el ajuste mejora o degrada el comportamiento del base.

## Limitaciones y advertencias
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones, por lo que no es posible evaluar su fiabilidad para producción.
- Riesgo de alucinación desconocido; en un ajuste tan reciente y sin validación, el riesgo de fabricación de campos en extracción documental es alto.
- No se declara el idioma soportado; "mt" en el nombre podría indicar multilingüismo, pero es una inferencia sin respaldo.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, siempre que se conserve la nota de copyright y avisos de licencia; el modelo base Qwen3.5-4B también es Apache-2.0.
- El ecosistema específico de este checkpoint no está maduro: sin tokenizer documentado ni ejemplos de inferencia, su integración en pipelines requerirá pruebas propias.
- El repositorio se actualizó el mismo día de su creación (2026-12-29), lo que sugiere una publicación experimental sin garantías de mantenimiento.
- No existen resultados de benchmarks, descargas ni "likes", lo que impide valorar su comunidad y soporte.

## Enlaces
- Hugging Face: https://huggingface.co/newdeer/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Issues y pull requests del repo: https://huggingface.co/newdeer/mt_slm_doc_extract-4b-general/discussions (sección de comunidad del Hub)
