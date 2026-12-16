# Swight5/Moonburst-CTX-Spark-3.0

## Resumen

Moonburst-CTX-Spark-3.0 es un modelo multimodal de tipo image-text-to-text publicado por el usuario Swight5 en Hugging Face bajo licencia Apache 2.0. El modelo se distribuye en formatos MLX y GGUF, lo que indica que está pensado para inferencia local en hardware de Apple (MLX) y en entornos compatibles con llama.cpp/Ollama (GGUF). Los tags incluyen referencias a "qwen4", "moonburst", "dora" y "ocr", lo que sugiere una arquitectura derivada o inspirada en la familia Qwen, con adaptaciones mediante DoRA (Weight-Decomposed Low-Rank Adaptation) y capacidades específicas de reconocimiento óptico de caracteres.

El repositorio tiene un tamaño de 24,8 GB y el acceso es restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. El recuento de parámetros no está verificado y la información pública disponible es muy limitada: no se especifican idiomas soportados, longitud de contexto ni resultados de benchmarks. Con 47 descargas y 1 like, se trata de un modelo de reciente publicación (diciembre de 2026) y adopción incipiente, por lo que cualquier evaluación debe considerarse preliminar.

La relevancia de este modelo radica en su combinación de formatos de despliegue local (MLX + GGUF) con capacidades OCR y multimodalidad, un nicho útil para desarrolladores que necesitan procesar documentos e imágenes sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags sugieren base tipo Qwen con adaptación DoRA) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en GGUF y MLX; niveles concretos no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX y GGUF (tamaño de repo: 24,8 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. Los tags del repositorio indican "qwen4" como referencia de familia base, "dora" como técnica de adaptación de bajo rango (Weight-Decomposed Low-Rank Adaptation) y "ocr" como capacidad destacada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa imágenes y texto conjuntamente y genera texto como salida.

No hay datos públicos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la mencionada adaptación DoRA y el soporte dual MLX/GGUF. La librería principal declarada es MLX, lo que sugiere que el desarrollo y las pruebas se orientaron al ecosistema de Apple Silicon.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text).
- Reconocimiento óptico de caracteres (OCR), según el tag "ocr".
- Procesamiento multimodal de documentos e imágenes.
- Despliegue local en Apple Silicon mediante MLX.
- Despliegue en entornos GGUF compatibles con llama.cpp, Ollama y similares.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Digitalización de documentos con OCR: el modelo puede extraer texto de imágenes de documentos escaneados y devolverlo en formato estructurado, aprovechando su pipeline image-text-to-text y el tag OCR. Es adecuado para pipelines de archivo y gestión documental en local.
- Procesamiento de facturas y recibos: combinando OCR con generación de texto, puede extraer campos clave (importes, fechas, emisores) de imágenes de facturas para alimentar sistemas contables, sin enviar datos sensibles a la nube.
- Accesibilidad y lectura de imágenes: descripción de imágenes y lectura en voz alta de texto contenido en fotografías para aplicaciones de accesibilidad, ejecutándose íntegramente en un Mac con Apple Silicon vía MLX.
- Extracción de información de capturas de pantalla: análisis de screenshots para extraer tablas, formularios o texto de interfaz, útil en herramientas de automatización de pruebas o auditoría de UI.
- Asistente local de análisis de documentos: integración en una aplicación de escritorio que permita al usuario arrastrar una imagen y hacer preguntas sobre su contenido, con privacidad total al no requerir conexión externa.
- Prototipado de pipelines multimodales: gracias a la disponibilidad en GGUF y MLX, sirve como banco de pruebas para evaluar flujos image-text-to-text antes de escalar a modelos mayores o a infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El tamaño del repositorio es de 24,8 GB, lo que da una cota superior aproximada del espacio en disco necesario para los pesos; la VRAM dependerá del nivel de cuantización GGUF o MLX elegido, que no está documentado.
- GPU recomendadas: no disponible. Al distribuirse en MLX, el objetivo principal son los chips de Apple (series M1/M2/M3/M4) con memoria unificada; la variante GGUF permite GPUs NVIDIA/AMD mediante llama.cpp.
- Cabe en GPU de consumo: probablemente sí en configuraciones con 24 GB o más de memoria unificada/VRAM si se usan cuantizaciones de 4-8 bits, pero no hay datos confirmados.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI no están confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonburst-CTX-Spark-3.0 | No disponible | No disponible | Si (image-text-to-text) | Apache 2.0 | Gated en Hugging Face |
| Qwen2-VL (referencia de familia) | 2B / 7B / 72B | Hasta 32K+ | Si | Apache 2.0 (segun variante) | Abierto |
| Llama 3.2 Vision | 11B / 90B | 128K | Si | Llama Community License | Abierto con condiciones |
| InternVL 2.5 | 1B-78B | Variable | Si | MIT / Apache (por variante) | Abierto |

La comparativa es aproximada: al no disponerse de parámetros, contexto ni benchmarks del modelo analizado, solo puede contrastarse la categoría (multimodal image-text-to-text con OCR) y la licencia. La ventaja diferencial de Moonburst-CTX-Spark-3.0 es el soporte nativo MLX junto a GGUF, poco común en modelos multimodales de esta categoría.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la automatización de pipelines.
- Información técnica muy escasa: sin parámetros verificados, contexto, idiomas ni benchmarks, no es posible evaluar su calidad de forma objetiva.
- Adopción incipiente: 47 descargas y 1 like indican ausencia de validación comunitaria; el riesgo de defectos no detectados es alto.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no hay documentación sobre mitigaciones.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; no se garantiza soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del acceso gated y las licencias de los componentes base (posible Qwen) y de los datasets de entrenamiento.
- Caveat para producción: la falta de documentación sobre cuantizaciones, contexto y rendimiento desaconseja su uso en producción sin una evaluación propia exhaustiva.
- El tag "qwen4" no corresponde a una familia públicamente confirmada en la información disponible; debe tratarse como indicio, no como hecho verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Spark-3.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
