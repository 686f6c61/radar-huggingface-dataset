# tencent/WeMM-Ecom-35B-A3B-FP8

## Resumen

WeMM-Ecom-35B-A3B-FP8 es la versión cuantizada en FP8 por bloques del modelo multimodal WeMM-Ecom-35B-A3B, desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el comercio electrónico de WeChat. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.107.181.936 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, construido sobre la familia `qwen3_5_moe` y con una ventana de contexto de 262.144 tokens.

El modelo resuelve tareas de entendimiento multimodal (texto, imagen, multiimagen y vídeo) orientadas al dominio del comercio electrónico: atributos de producto, moderación de contenido, OCR, recuperación, grounding, razonamiento y conocimiento de producto. Según la model card, la familia WeMM-Ecom supera a modelos abiertos de cientos de miles de millones de parámetros en benchmarks de comercio electrónico, manteniendo capacidades generales comparables a modelos del mismo tamaño.

Esta ficha cubre específicamente el checkpoint FP8 E4M3, que reduce el peso del repositorio a 36,6 GB frente al BF16 original y está pensado para despliegue en GPUs con soporte de FP8 y motores de servicio con cuantización FP8 por bloques. La licencia es Apache 2.0 y los idiomas declarados son chino (zh) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia `qwen3_5_moe`), encoder de visión + LLM con mezcla de expertos |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3.000 millones (MoE, 35B-A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 E4M3 (esta release); la familia ofrece BF16, FP8, GPTQ y GGUF |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 E4M3, escala por bloque de 128 × 128) |

## Arquitectura y entrenamiento

WeMM-Ecom-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, sobre la base `qwen3_5_moe`, e incorpora un encoder de visión para entradas de imagen, multiimagen y vídeo. El modelo soporta dos modos de inferencia: modo instruct y modo thinking (razonamiento extendido con etiquetas think). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible en el material proporcionado y se remite al informe técnico (arXiv:2611.30662) para más detalle.

La release FP8 aplica cuantización por bloques de 128 × 128 sobre los pesos en FP8 E4M3, con cuantización dinámica de activaciones durante la inferencia. El encoder de visión, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original. El checkpoint incluye sus ajustes de cuantización, que vLLM detecta automáticamente. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen, multiimagen y vídeo.
- Comprensión de comercio electrónico: atributos de producto, moderación de contenido, OCR, recuperación, grounding, razonamiento y conocimiento de producto.
- Capacidades generales de VQA, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multiimagen y seguimiento de instrucciones.
- Modo thinking (razonamiento multi-paso con etiquetas think) e modo instruct.
- Conversación multi-turno con contexto largo (262.144 tokens).
- Soporte de streaming en peticiones compatibles con la API de OpenAI a través de vLLM.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Moderación de contenido en marketplaces: el modelo puede analizar imágenes y texto de anuncios para detectar contenido no permitido, apoyándose en sus benchmarks de moderación y en el modo thinking para casos ambiguos.
- Catalogación automática de productos: extracción de atributos de producto (color, material, talla, categoría) a partir de imágenes y descripciones, usando el modo instruct para respuestas rápidas y estructurables.
- OCR y digitalización de fichas de producto: lectura de etiquetas, embalajes y documentos escaneados gracias a las capacidades de OCR y comprensión de documentos evaluadas en la familia.
- Búsqueda y recuperación multimodal: generación de representaciones y descripciones enriquecidas para motores de búsqueda visual dentro de un catálogo, apoyándose en el contexto de 262.144 tokens para procesar lotes de resultados.
- Análisis de vídeo de producto: comprensión de vídeos demostrativos o reseñas en vídeo para extraer características y resúmenes, con soporte nativo de entrada de vídeo.
- Asistente conversacional de atención al cliente: gestión de conversaciones multi-turno con historial largo, combinando texto e imágenes enviadas por el usuario (capturas, fotos de producto).
- Grounding y conteo en imágenes de catálogo: localización de objetos y recuento de elementos en escenas de producto, útil para control de calidad de imágenes.
- Despliegue en producción con FP8: integración en pipelines existentes mediante vLLM con API compatible con OpenAI, reduciendo el coste de memoria frente al checkpoint BF16.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-35B-A3B (checkpoint BF16) supera a Qwen3.5-35B-A3B en 3,92 puntos, a Qwen3.6-35B-A3B en 3,36 puntos y a MiniCPM-V-4.7-35B-A3B en 8,22 puntos en la media de benchmarks de comercio electrónico. En capacidades generales, supera a Qwen3.5-35B-A3B en 0,17 puntos, a MiniCPM-V-4.7-35B-A3B en 5,60 puntos y a Valley3-32B en 9,13 puntos. La evaluación cubre 28 benchmarks de comercio electrónico en ocho escenarios y 64 benchmarks generales en ocho categorías, con escala 0-100.

Los resultados numéricos desglosados por benchmark se presentan en la model card únicamente como imágenes (tablas de modo instruct y modo thinking), por lo que no se reproducen cifras individuales en esta ficha. No se han publicado resultados específicos del checkpoint FP8 en la información disponible; las cifras anteriores corresponden al checkpoint BF16.

| Comparativa (media de benchmarks) | Diferencia frente a WeMM-Ecom-35B-A3B (BF16) |
|---|---|
| Comercio electrónico vs Qwen3.5-35B-A3B | +3,92 puntos |
| Comercio electrónico vs Qwen3.6-35B-A3B | +3,36 puntos |
| Comercio electrónico vs MiniCPM-V-4.7-35B-A3B | +8,22 puntos |
| General vs Qwen3.5-35B-A3B | +0,17 puntos |
| General vs MiniCPM-V-4.7-35B-A3B | +5,60 puntos |
| General vs Valley3-32B | +9,13 puntos |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 36,6 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, más overhead de activaciones y caché KV para el contexto largo.
- GPU recomendadas: GPUs con soporte nativo de FP8, como H100, H200 o GPUs de la serie Blackwell; también A100 mediante kernels compatibles, aunque el rendimiento FP8 óptimo requiere hardware con soporte dedicado.
- GPU de consumo: no se dispone de datos confirmados sobre ejecución en GPUs de consumo; el tamaño de 36,6 GB supera la VRAM de la mayoría de tarjetas consumer actuales, por lo que se requeriría cuantización adicional (GPTQ o GGUF de la familia).
- Opciones de despliegue: vLLM (versión >= 0.31.0 según la guía de inicio rápido) con soporte de FP8 por bloques; la familia ofrece además formatos GPTQ y GGUF para otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B-FP8 | 35B totales / ~3B activos | 262.144 | Referencia de la familia | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-35B-A3B | 35B-A3B | no disponible | Inferior en e-commerce (-3,92) y general (-0,17) según la model card | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B-A3B | no disponible | Inferior en e-commerce (-3,36) según la model card | no disponible | no disponible |
| MiniCPM-V-4.7-35B-A3B | 35B-A3B | no disponible | Inferior en e-commerce (-8,22) y general (-5,60) según la model card | no disponible | no disponible |
| Valley3-32B | 32B | no disponible | Inferior en general (-9,13) según la model card | no disponible | no disponible |

Los datos de rendimiento relativo proceden de la model card del propio autor y corresponden al checkpoint BF16; no se dispone de verificación independiente en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar orientado al comercio electrónico de WeChat, puede reflejar sesgos del dominio y de los datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo multimodal, puede producir descripciones o atributos incorrectos en tareas de OCR, grounding o conocimiento de producto.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones de los componentes base.
- Precisión FP8: la cuantización puede introducir degradación frente al checkpoint BF16; no se han publicado métricas comparativas del FP8 en la información disponible.
- Requisitos de despliegue: necesita GPU con soporte FP8 y un motor con cuantización FP8 por bloques (vLLM >= 0.31.0); otros motores pueden no detectar automáticamente los ajustes de cuantización.
- Contexto largo: el uso de la ventana de 262.144 tokens incrementa significativamente el consumo de memoria de la caché KV.
- Soporte de tool calling: no documentado, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Versión GPTQ: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GPTQ
- Versión GGUF: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Colección de la familia en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentación de instalación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
- Modelos de la familia: [0.8B](https://huggingface.co/tencent/WeMM-Ecom-0.8B), [2B](https://huggingface.co/tencent/WeMM-Ecom-2B), [4B](https://huggingface.co/tencent/WeMM-Ecom-4B), [9B](https://huggingface.co/tencent/WeMM-Ecom-9B)
