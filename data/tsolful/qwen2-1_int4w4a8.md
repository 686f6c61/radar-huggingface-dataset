# tsolful/Qwen2.1_INT4W4A8

## Resumen

Qwen2.1_INT4W4A8 es una versión cuantizada a 4 bits de pesos y 8 bits de activaciones (W4A8) del modelo de generación y edición de imágenes Qwen-Image-2.1, publicado por el usuario tsolful en Hugging Face. No se trata de un modelo de lenguaje, sino de un modelo de difusión de imagen (DiT) orientado a text-to-image e image-to-image, empaquetado específicamente para su uso en ComfyUI. El modelo base pertenece a la familia Qwen y cuenta con 7B parámetros en su componente de generación visual, distribuidos en 32 capas DiT single-stream.

La relevancia de esta variante es práctica: reduce el peso en disco y la huella de VRAM del modelo original (unos 14 GB en BF16) hasta aproximadamente 4 GB, manteniendo la computación en INT8 mediante una técnica de cuantización ConvRot con codebook por tensor. Esto permite ejecutar generación y edición de imágenes de calidad en GPUs de consumo con soporte de tensor cores INT8 (RTX 30-series en adelante), a cambio de una degradación de calidad mayor que las variantes INT6 e INT8.

El modelo hereda del base capacidades poco habituales, como generación nativa de imágenes con canal alfa (RGBA), edición localizada mediante máscaras o anotaciones pintadas, y soporte de hasta 10 imágenes de referencia para preservar identidad de personas y productos. La licencia es la Qwen Research License, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) single-stream, 32 capas, atención de granularidad mixta y reutilización de prefix KV cache |
| Parámetros totales | 7B (componente de generación visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 W4A8 (esta variante); el autor publica también INT8 W8A8, INT6 W6A8 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | no disponible en la información proporcionada (repo de 9,9 GB; integración ComfyUI) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un Diffusion Transformer unificado para generación y edición de imágenes. Su componente visual emplea 32 capas DiT en configuración single-stream, con atención de granularidad mixta y reutilización de prefix KV cache para reducir el coste computacional en inferencia. Esta variante concreta no reentrena el modelo: aplica cuantización post-entrenamiento ConvRot sobre los pesos del base, con un codebook por tensor que decodifica a INT8 para la computación, de modo que se ejecuta sobre los mismos tensor cores INT8 que la variante W8A8.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo original y no se reproducen en la model card de la variante cuantizada. La innovación técnica destacable de esta publicación es precisamente el esquema de cuantización mixta W4A8 con decodificación a INT8, que permite reducir el footprint a ~4 GB sin requerir hardware de 4 bits.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes (image-to-image) con instrucciones en lenguaje natural.
- Generación nativa de imágenes con transparencia (RGBA) desde texto.
- Edición de capas transparentes y extracción de sujetos a partir de fotografías.
- Edición localizada mediante círculos, anotaciones pintadas o máscaras separadas.
- Soporte de hasta 10 imágenes de referencia por generación o edición.
- Preservación de identidad en personas y productos durante la edición.
- Mejoras en tipografía, iluminación de retratos y detalle fino respecto a versiones anteriores.
- Integración directa en flujos de trabajo de ComfyUI.

## Casos de uso

- Diseño de assets con transparencia: generación de logos, iconos y elementos de interfaz en RGBA directamente desde texto, sin postprocesado de recorte, gracias al canal alfa nativo.
- Edición de producto en e-commerce: sustitución de fondos y ajuste de iluminación conservando la identidad del producto mediante imágenes de referencia y máscaras locales.
- Extracción de sujetos para composición: separación de personas u objetos de fotografías para reutilizarlos en nuevos montajes, aprovechando la capacidad de extracción del modelo.
- Prototipado rápido en estudio de diseño: iteración sobre variantes visuales en ComfyUI con un modelo de ~4 GB que cabe en GPUs de consumo, reduciendo el coste de infraestructura frente a BF16.
- Retoque localizado en flujo fotográfico: corrección de detalles concretos (ojos, texto en carteles, accesorios) mediante anotaciones pintadas sin regenerar la imagen completa.
- Generación de material gráfico para campañas: creación de variaciones de una misma identidad visual a partir de varias imágenes de referencia, manteniendo coherencia entre piezas.
- Despliegue en estaciones de trabajo con VRAM limitada: uso en equipos con RTX 3060/4060 o similares donde la variante BF16 no cabría junto al resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB para los pesos en INT4 W4A8, más overhead de activaciones y del pipeline de ComfyUI; el autor indica ~14 GB para BF16, ~7 GB para INT8, ~5,5 GB para INT6 y ~4 GB para INT4.
- GPU recomendadas: cualquier GPU con tensor cores INT8, es decir, RTX 30-series y posteriores; en el ámbito profesional, A100, H100 y L40S.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4080 y 4090, con margen para el resto del pipeline en los modelos de mayor VRAM.
- Opciones de despliegue: ComfyUI es el entorno objetivo declarado; no se documentan otros backends (vLLM, llama.cpp, TGI) para este modelo de difusión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.1_INT4W4A8 (esta variante) | 7B | no disponible | cuantizado INT4 W4A8, ComfyUI | qwen-research | Hugging Face |
| Qwen-Image-2.1 BF16 (base) | 7B | no disponible | BF16 (~14 GB) | qwen-research | Hugging Face |
| Qwen-Image-2.1 INT8 W8A8 | 7B | no disponible | INT8 (~7 GB) | qwen-research | Hugging Face |
| Qwen-Image-2.1 INT6 W6A8 | 7B | no disponible | INT6 (~5,5 GB) | qwen-research | Hugging Face |

La comparación relevante es interna a la familia de variantes publicadas por el mismo autor: a igual arquitectura y licencia, la elección depende del compromiso entre VRAM y calidad. No se dispone de datos de benchmarks que permitan comparar cuantitativamente frente a otros modelos de difusión de la misma categoría.

## Limitaciones y advertencias

- La cuantización INT4 introduce una degradación de calidad mayor que INT6 e INT8; el autor lo advierte explícitamente.
- Es una versión modificada no oficial: no está respaldada por el equipo de Qwen.
- La licencia Qwen Research License puede restringir el uso comercial; es necesario consultar los términos del repositorio original antes de desplegar en producción.
- No se documentan sesgos específicos ni tasas de alucinación visual en la información disponible.
- No se especifican los idiomas soportados para los prompts.
- El modelo está orientado a ComfyUI; su uso fuera de ese ecosistema no está documentado.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- Al ser un modelo de imagen, los riesgos incluyen generación de contenido inapropiado o suplantación de identidad si se usan imágenes de referencia sin consentimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tsolful/Qwen2.1_INT4W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
