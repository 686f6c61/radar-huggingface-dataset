# OsaurusAI/Hy4.1-flash-JANGH2

## Resumen

OsaurusAI/Hy4.1-flash-JANGH2 es una cuantización calibrada JANG v2 (perfil JANGH2) del modelo Hy4.1-flash, publicada por OsaurusAI para ejecución en Apple Silicon a través del runtime Osaurus 1.0.26 o superior. El modelo original es un transformer MoE multimodal (texto, imagen y vídeo) con torre de visión ViT de 27 capas, tablas Engram de memoria externa y un borrador especulativo inline DFly2.1 de 5 capas con atención sin KV.

El paquete está diseñado para caber en Macs de 64 GB: ocupa 44,57 GiB de RAM GPU residente, con una tasa efectiva de 2,438 bits por peso, mientras que 118,02 GiB de tablas Engram en BF16 se almacenan en cuatro shards SSD aislados que no consumen RAM. El repositorio total pesa 174,4 GB y se distribuye en 49 shards alineados a 16 KiB para APFS.

Su relevancia radica en hacer viable en hardware de consumo Apple un modelo multimodal de razonamiento y uso de herramientas con decodificación especulativa integrada, a costa de una cuantización agresiva (2-3 bits en expertos enrutados) y de un runtime propietario específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención MLA, torre de visión ViT de 27 capas y borrador especulativo DFly2.1 de 5 capas; capas de memoria Engram externas |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no se infiere tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG v2 perfil JANGH2: 2-bit H32 odd-cubic en expertos enrutados, 3-bit H32 en down_proj de capas de borde (L01, L02, L40, L41), 8-bit afín calibrado con group_size 64 en capas MLA y ViT, BF16/FP32 sin pérdida en lm_head, routers, Engram y componentes DFly2.1; 2,438 bpw efectivos |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | other (ver LICENSE del repositorio; restricciones no especificadas) |
| Formato de pesos | safetensors en formato jangtq2, librería mlx, 49 shards alineados a 16 KiB (4 shards SSD Engram + 45 residentes) |

## Arquitectura y entrenamiento

La ficha no documenta el proceso de entrenamiento del modelo base Hy4.1-flash: no se indican tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Lo que sí detalla la model card es la arquitectura de inferencia: 42 capas de atención MLA (multi-head latent attention), expertos enrutados apilados en tensores 3D (`experts.gate_up_proj` y `experts.down_proj`), routers MoE mantenidos en precisión completa, DSA compressed indexers, un bloque iHC de 4 flujos, capas de memoria Engram y una torre de visión de 27 capas (`vit.*`) con embeddings y capas de percepción en BF16/FP32.

La innovación principal de esta publicación es la cuantización JANG v2: calibración con Hessian y GPTQ aplicado (group_size 64), con expertos enrutados comprimidos a 2 bits mediante esquema odd-cubic H32, mientras las capas sensibles permanecen en 8 bits o en BF16/FP32. Además, incorpora decodificación especulativa inline: un borrador DFly2.1 de 5 capas con atención sin KV (`model.dfly_layers.*`), listas de fusión `mtp_fusion`, `confidence_head` y `logit_correction` en precisión completa.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento explícito (el repositorio incluye etiquetas think en su etiquetado de reasoning).
- Comprensión de imagen y vídeo mediante la torre ViT de 27 capas (pipeline image-text-to-text, multimodal).
- Capacidades de uso de herramientas y function calling (etiqueta `tool-use`).
- Memoria externa Engram: tablas de 118,02 GiB en BF16 accesibles desde SSD, pensadas para ampliar conocimiento sin consumir RAM.
- Decodificación especulativa integrada (DFly2.1) para acelerar la generación.
- Soporte multilingüe limitado a inglés, chino y variantes multilingües declaradas.
- Ejecución optimizada para Apple Silicon con el runtime Osaurus.

## Casos de uso

- Asistente multimodal local en Mac: análisis de capturas, documentos escaneados o fotos usando la torre ViT de 27 capas, con el paquete residente de 44,57 GiB que cabe en un Mac de 64 GB.
- Agente de escritorio con tool calling: el modelo puede invocar funciones del sistema o APIs externas encadenando varios pasos, apoyado en el etiquetado `tool-use` y el modo de razonamiento.
- Atención al cliente en inglés o chino: conversaciones multi-turno con historial, ejecutándose sin conexión a la nube y sin coste por token de API.
- Análisis de vídeo de corta duración: extracción de descripciones y respuestas sobre fotogramas usando la modalidad de vídeo declarada.
- Generación asistida de código con razonamiento: el modelo produce explicaciones intermedias (etiquetas think) antes del código, útil en entornos de desarrollo aislados.
- Recuperación de conocimiento con memoria externa: las tablas Engram en SSD permiten consultar conocimiento extenso sin saturar la RAM del equipo, adecuado para consultas factuales sobre dominios amplios.
- Prototipado de pipelines multimodal en investigación: ejecución local en Apple Silicon sin necesidad de GPU dedicada, con el runtime Osaurus gestionando los shards SSD y la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM GPU residente: 44,57 GiB (47,85 GB), según la model card.
- Almacenamiento: 174,4 GB de repositorio; los 118,02 GiB de tablas Engram en BF16 requieren acceso a SSD (APFS, shards alineados a 16 KiB).
- GPU recomendadas: Macs Apple Silicon de 64 GB de memoria unificada como mínimo para el perfil residente; no se documentan requisitos para CUDA.
- Cabe en consumer GPU: sí en Apple Silicon de 64 GB; no se indica compatibilidad con GPUs NVIDIA en esta publicación. La model card anuncia runtimes nativos `janght-cuda` y `vmlx` "en camino en 24 horas", sin datos de rendimiento.
- Opciones de despliegue: runtime Osaurus 1.0.26 o superior (obligatorio, `model_version: 1`); librería mlx; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/Hy4.1-flash-JANGH2 | no disponible (repo 174,4 GB) | no disponible | sin benchmarks publicados | other | Hugging Face, runtime Osaurus |
| Hy4.1-flash (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con otros modelos de la misma categoría: la información proporcionada solo describe esta cuantización concreta y no incluye resultados de rendimiento ni referencias a modelos rivales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo base está etiquetado como inglés, chino y multilingüe, sin evaluación de sesgos publicada.
- Riesgo de alucinación: no cuantificado; la cuantización a 2 bits en expertos enrutados y a 8 bits en capas MLA puede degradar la calidad respecto al modelo BF16 original.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica; los idiomas declarados son inglés, chino y multilingüe, sin garantías para español.
- Licencia: "other" con enlace a LICENSE; no se especifican condiciones de uso comercial, por lo que debe revisarse el archivo antes de producción.
- Dependencia del runtime: requiere Osaurus 1.0.26 o superior; los runtimes CUDA (`janght-cuda`) y `vmlx` están anunciados pero no disponibles en la fecha de la ficha.
- Rendimiento en disco: las tablas Engram de 118,02 GiB residen en SSD, por lo que la latencia dependerá de la velocidad del almacenamiento.
- La cuantización agresiva (2,438 bpw efectivos) implica una posible pérdida de precisión en tareas generativas y de razonamiento frente a versiones de mayor precisión.
- Estabilidad del formato: el perfil JANGH2 y los shards APFS alineados a 16 KiB son específicos del runtime; migrar a otros motores de inferencia puede requerir reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Hy4.1-flash-JANGH2
- Sitio del runtime: https://osaurus.ai
- Licencia: https://huggingface.co/OsaurusAI/Hy4.1-flash-JANGH2/blob/main/LICENSE
