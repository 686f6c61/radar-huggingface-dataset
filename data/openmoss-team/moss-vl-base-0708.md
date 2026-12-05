# OpenMOSS-Team/MOSS-VL-Base-0708

## Resumen

MOSS-VL-Base-0708 es un checkpoint base de la familia MOSS-VL, un modelo vision-lenguaje open source desarrollado por MOSS AI, OpenMOSS y el Shanghai Innovation Institute (SII). Se trata de un modelo de 11.336 millones de parámetros orientado a la comprensión de imágenes y vídeo, con una ventana de contexto de texto de 256K tokens. Su propósito principal es servir como base de alto rendimiento para ajuste supervisado, alineamiento y adaptación a dominio, más que como modelo listo para producción conversacional.

La relevancia del modelo radica en su arquitectura de atención cruzada que desacopla la codificación visual del razonamiento lingüístico, junto con un mecanismo de RoPE tridimensional (XRoPE) que unifica coordenadas de tiempo, altura y anchura para parches visuales y tokens de texto. Esto permite procesar secuencias intercaladas de imagen, vídeo y texto en un único pipeline, con resolución dinámica nativa y marcas de tiempo absolutas en los vídeos.

El checkpoint 0708 actualiza los datos y la receta de preentrenamiento respecto a la versión anterior (0408), manteniendo el diseño de atención cruzada. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en flujos de investigación aplicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con atención cruzada (cross-attention) y XRoPE |
| Parámetros totales | 11.336.371.208 (11B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (texto) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con código personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

MOSS-VL-Base-0708 emplea una arquitectura de atención cruzada que separa el codificador visual del modelo de lenguaje: los tokens de texto se conectan con las representaciones visuales mediante capas de atención cruzada, evitando que la información visual contamine el espacio de razonamiento lingüístico. La innovación posicional es XRoPE (Cross-attention Rotary Position Embedding), que proyecta tanto tokens de texto como parches visuales en un espacio tridimensional (tiempo, altura, anchura), proporcionando una representación posicional coherente para imágenes y vídeo. El parche visual es de 16 píxeles, con parche temporal de 1, FPS por defecto de 1.0 y un máximo de 256 fotogramas por vídeo.

El preentrenamiento se estructura en cuatro etapas progresivas: alineamiento visión-lenguaje, preentrenamiento multimodal a gran escala, preentrenamiento multimodal de alta calidad y, finalmente, annealing con extensión de contexto largo hasta los 256K tokens. El modelo incorpora marcas de tiempo absolutas junto a los fotogramas muestreados, lo que permite aprender orden de eventos, duración, ritmo y localización temporal. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (este checkpoint es únicamente base, sin alineamiento).

## Capacidades

- Comprensión de imágenes con resolución dinámica nativa: procesa cada imagen a su relación de aspecto y resolución originales.
- Comprensión de vídeo de formato largo: hasta 256 fotogramas por defecto a 1 FPS, con inyección de marcas de tiempo absolutas para razonamiento temporal.
- Entrada intercalada de imagen, vídeo y texto en un mismo pipeline unificado.
- Extracción de características y representaciones visión-lenguaje de propósito general (pipeline `feature-extraction`).
- Generación de texto condicionada a entrada visual (pipeline `video-text-to-text`).
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de servir como base para ajuste supervisado, alineamiento y adaptación a dominio.
- No se documenta en la información disponible soporte de tool calling, function calling, modo thinking ni capacidades de audio.

## Casos de uso

- Indexación y búsqueda semántica de vídeo: usar las representaciones del modelo para generar embeddings de fotogramas y segmentos con marcas de tiempo, permitiendo búsquedas por contenido temporal en archivos audiovisuales largos.
- Análisis de vídeo de vigilancia o monitorización: procesar secuencias de hasta 256 fotogramas con timestamps absolutos para detectar eventos, medir duraciones y localizar momentos concretos en el metraje.
- Punto de partida para fine-tuning en dominios verticales: al ser un checkpoint base Apache 2.0, sirve para adaptar la comprensión visual a sectores como medicina, industria o teledetección mediante ajuste supervisado.
- Descripción automática de imágenes y vídeos en pipelines de accesibilidad: generar texto alternativo y descripciones temporales para plataformas de contenido, aprovechando la resolución dinámica para preservar detalles.
- Análisis de documentos con contenido visual mixto: procesar páginas escaneadas, capturas o presentaciones con texto e imágenes intercaladas en una sola secuencia.
- Investigación en alineamiento multimodal: emplear el checkpoint como base para experimentos de RLHF/DPO específicos de visión-lenguaje, dado que no incluye alineamiento previo.
- Moderación de contenido audiovisual: clasificar y describir contenido de vídeo en inglés o chino para sistemas de revisión automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas detalladas de benchmarks de la release 0708 se mantendrán en los recursos del proyecto MOSS-VL, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 23 GB solo para pesos, más overhead de activaciones y caché KV para contexto largo, lo que en la práctica requiere GPUs de 40-80 GB para contextos extensos.
- GPU recomendadas: A100 80GB o H100 para contexto de 256K completo y vídeo de 256 fotogramas; A100 40GB para contextos moderados.
- En GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) sin cuantización; no se han publicado pesos cuantizados oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `flash_attention_2`; el repositorio oficial de GitHub (OpenMOSS/MOSS-VL) proporciona instrucciones de instalación con Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MOSS-VL-Base-0708 | 11B | 256K | en, zh | Apache 2.0 | Checkpoint base, atención cruzada, vídeo largo |
| MOSS-VL-Base-0408 | no disponible | no disponible | en, zh | Apache 2.0 | Checkpoint base anterior de la misma familia |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint exclusivamente base: no ha pasado por alineamiento ni ajuste instructivo, por lo que su salida no está calibrada para conversación directa ni para seguir instrucciones de forma fiable.
- Riesgo elevado de alucinación y de respuestas incoherentes si se usa sin fine-tuning.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- El contexto de 256K y el procesamiento de 256 fotogramas implican un coste computacional y de memoria elevado; el rendimiento puede degradarse en contextos muy largos.
- No se publican datos de sesgos, evaluaciones de seguridad ni cuantizaciones oficiales.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de alineamiento hace necesario un proceso de ajuste y evaluación propio antes de cualquier despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Base-0708
- Checkpoint base anterior: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Base-0408
- Informe técnico: https://arxiv.org/pdf/2608.15045
- Referencia arXiv adicional: arxiv:2606.07639
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-VL
- Web de MOSS AI: https://www.moss-ai.com/models/moss-vl
- Documentación de API: https://platform.moss.cn/en/docs/scenarios/image-video-understanding
- OpenMOSS: https://openmoss.ai/
