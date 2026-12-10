# tencent/WeMM-Decision-9B

## Resumen

WeMM-Decision-9B es un modelo multimodal desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/WeMM-Decision-9B`. Se distribuye con la librería transformers, pesos en safetensors y código personalizado (`custom_code`), y está orientado a tareas de extracción de características y de conversión imagen-texto a texto (`image-text-to-text`). Su nombre sugiere un enfoque en tareas de decisión multimodal, aunque la model card pública no detalla el propósito exacto ni el pipeline de entrenamiento.

El modelo cuenta con 8.392.695.024 parámetros totales según los metadatos de safetensors, lo que lo sitúa en la categoría de ~8B parámetros. El repositorio ocupa 16,9 GB, un tamaño coherente con pesos en precisión de 16 bits para esa cantidad de parámetros. La arquitectura declarada en los tags es `qwen3_5`, lo que indica que se apoya en la familia Qwen 3.5 como base, aunque no se especifica si incorpora un codificador visual adicional ni cómo se fusionan las modalidades.

La relevancia del modelo radica en su carácter multimodal y en la licencia Apache 2.0, que permite uso comercial amplio. No obstante, el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La información pública disponible es escasa, por lo que muchos de los datos técnicos habituales (contexto, cuantizaciones, idiomas, benchmarks) no están confirmados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer multimodal con código personalizado |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `qwen3_5` en los metadatos de Hugging Face, lo que apunta a una base derivada de la familia Qwen 3.5, presumiblemente un transformer decoder-only adaptado para entrada multimodal imagen-texto. El pipeline declarado es `image-text-to-text`, y el modelo incluye `custom_code`, lo que implica que requiere cargar código específico del repositorio para su ejecución con transformers. No se dispone de información sobre el codificador visual, la estrategia de fusión de modalidades ni el mecanismo de atención.

No hay datos públicos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta si el modelo incorpora un modo de razonamiento explícito. Toda esta información debería consultarse en la model card completa una vez aceptado el acceso restringido.

## Capacidades

- Procesamiento multimodal imagen-texto a texto: el pipeline declarado permite recibir imágenes junto con texto y generar respuestas textuales.
- Extracción de características: el tag `feature-extraction` indica que puede emplearse para obtener representaciones vectoriales de entradas multimodales.
- Conversación multi-turno: el tag `conversational` sugiere soporte para diálogos, aunque no se detalla la longitud de contexto efectiva.
- Generación de texto: capacidades heredadas de la base Qwen 3.5, no verificadas en la documentación disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): se confirma entrada de imagen por el pipeline; no se confirman otras modalidades ni modos especiales.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de un documento y generar una descripción o extracción textual, aprovechando su pipeline image-text-to-text para digitalizar y resumir contenido visual.
- Asistencia en atención al cliente con capturas de pantalla: un usuario puede adjuntar una imagen de un error o de una interfaz y el modelo generar una explicación o pasos de resolución, gracias a su naturaleza conversacional multimodal.
- Moderación de contenido visual: uso del modelo para clasificar o describir imágenes en flujos de revisión, apoyándose en la extracción de características para alimentar clasificadores posteriores.
- Búsqueda semántica multimodal: emplear las representaciones de `feature-extraction` para indexar imágenes y texto en un mismo espacio vectorial y construir motores de búsqueda que acepten consultas mixtas.
- Accesibilidad: generación de descripciones textuales de imágenes para lectores de pantalla o interfaces de asistencia, usando la capacidad imagen-texto a texto.
- Enriquecimiento de catálogos de producto: generación automática de fichas descriptivas a partir de fotografías de producto, integrable en pipelines de e-commerce.
- Prototipado de asistentes visuales: al estar bajo Apache 2.0 y disponible en transformers, sirve para experimentar con asistentes que combinan imagen y diálogo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.392.695.024 parámetros, en FP16 se requieren aproximadamente 16,8 GB solo para los pesos, más memoria para el codificador visual, el KV cache y activaciones; en cuantización de 8 bits, en torno a 8,4 GB, y en 4 bits, alrededor de 4,2 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, GPU con 24 GB o más (RTX 4090, A10G, L4 con cuantización, A100 40 GB, H100). Para cuantización 4 bits, GPU de consumo con 8-12 GB podrían ser suficientes, aunque no está verificado.
- Cabe en GPU de consumo: probablemente sí en cuantización de 4 u 8 bits en RTX 3090/4090 y GPUs con 12 GB o más, sujeto a verificación empírica.
- Opciones de despliegue: transformers (requerido por `custom_code`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, idiomas, cuantizaciones) que permitan una comparación rigurosa. Como referencia estructural, se puede situar frente a otros modelos multimodales de tamaño similar, pero sin cifras verificadas:

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| WeMM-Decision-9B | 8,39B | no disponible | Apache 2.0 | Restringido (gated) |
| Alternativas multimodales ~8B | no disponible | no disponible | variable | variable |

No disponible una comparativa cuantitativa fiable con modelos concretos.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es de descarga libre inmediata pese a la licencia Apache 2.0.
- Documentación escasa: la model card pública no detalla contexto, idiomas, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados; al derivar de una base Qwen 3.5 y entrenarse con datos no especificados, pueden persistir sesgos lingüísticos y culturales.
- Limitaciones de contexto e idioma: no disponibles; no se confirma el soporte multilingüe ni la ventana máxima.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisar su procedencia antes de desplegarlo.
- Uso comercial: permitido por Apache 2.0, pero conviene verificar las condiciones adicionales del acceso gated y las licencias de la base subyacente.
- Madurez: con 19 descargas y 6 likes en el momento de la consulta, es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-9B
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
