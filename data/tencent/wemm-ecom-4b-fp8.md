# tencent/WeMM-Ecom-4B-FP8

## Resumen

WeMM-Ecom-4B-FP8 es la versión cuantizada en FP8 por bloques del modelo multimodal WeMM-Ecom-4B, desarrollado por WeChat Vision (Tencent) para la comprensión de contenido en el contexto del comercio electrónico de WeChat. El modelo parte de una arquitectura Qwen3.5 densa de 4B parámetros (4.539.265.536 parámetros reales según los safetensors) y está especializado en tareas de entendimiento de producto, moderación, OCR, recuperación visual, grounding y razonamiento sobre imágenes y vídeo.

La relevancia de esta variante FP8 radica en que reduce el peso del checkpoint a 5,5 GB manteniendo la ventana de contexto de 262.144 tokens del modelo base, lo que permite desplegarlo en GPUs con soporte de FP8 y motores de serving como vLLM. Según la model card, la familia WeMM-Ecom supera a Qwen3.5-4B en 6,47 puntos de media en benchmarks de comercio electrónico y en 0,40 puntos en capacidades generales (resultados del checkpoint BF16).

El modelo soporta entradas de texto, imagen, multi-imagen y vídeo, y ofrece un modo híbrido de razonamiento (instruct y thinking). Está publicado bajo licencia Apache 2.0 y orientado a idiomas chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5), 4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 E4M3 con escala por bloque de 128x128 (esta release); el modelo base ofrece BF16, FP8, GPTQ y GGUF |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 E4M3) |

## Arquitectura y entrenamiento

WeMM-Ecom-4B es un modelo denso de 4B parámetros construido sobre la arquitectura Qwen3.5, con un encoder de visión que procesa imágenes, multi-imagen y vídeo junto con entradas de texto. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información se remite al informe técnico (arXiv:2611.30662).

La innovación principal de esta release es la cuantización FP8 E4M3 con una escala por cada bloque de 128x128 en los pesos y cuantización dinámica de activaciones durante la inferencia. El encoder de visión, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original. El checkpoint incluye su configuración de cuantización, que vLLM detecta automáticamente. Además, el modelo incorpora un modo híbrido de razonamiento con modo instruct y modo thinking.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes, multi-imagen y vídeo.
- Comprensión de producto: atributos, moderación de contenido, OCR, recuperación visual, grounding y razonamiento sobre catálogo.
- Modo thinking con etiquetas think para razonamiento multi-paso y modo instruct para respuestas directas.
- Comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo.
- Comprensión multi-imagen e instrucciones complejas.
- Tareas centradas en texto (text-centric tasks) según la suite de evaluación general.
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante API compatible con OpenAI a través de vLLM (texto, imagen, multi-imagen, vídeo, multi-turno y streaming).
- No se documenta explícitamente soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Moderación de contenido en marketplace: el modelo puede analizar imágenes y texto de anuncios para detectar productos prohibidos o contenido inapropiado, apoyándose en su especialización en moderación y en el modo thinking para casos ambiguos.
- Extracción de atributos de producto: a partir de fotos de catálogo, generar fichas con tallas, materiales, colores y categorías, usando OCR y grounding visual sobre la imagen.
- Búsqueda visual y recuperación: generar descripciones y representaciones de imágenes de producto para alimentar sistemas de búsqueda por similitud en catálogos de comercio electrónico.
- Atención al cliente multimodal: gestionar conversaciones multi-turno donde el usuario envía fotos de un producto o de un defecto, aprovechando la ventana de 262.144 tokens para mantener contexto largo de la conversación.
- Verificación de reseñas con imagen: comprobar si la foto adjunta a una reseña corresponde al producto descrito, combinando comprensión de imagen y razonamiento.
- Automatización de soporte postventa: analizar vídeos cortos enviados por clientes para evaluar daños o mal funcionamiento y clasificar la incidencia.
- Procesamiento de documentos comerciales: extraer datos de facturas, albaranes o etiquetas escaneadas gracias a las capacidades de OCR y comprensión de documentos.
- Despliegue en producción con vLLM: servir el checkpoint FP8 mediante API compatible con OpenAI para integrarlo en pipelines existentes con menor huella de memoria que la versión BF16.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-4B (BF16) supera a Qwen3.5-4B en 6,47 puntos de media en la suite de comercio electrónico (28 benchmarks, 8 escenarios) y en 0,40 puntos en la suite general (64 benchmarks, 8 categorías), con puntuaciones en escala 0-100. Los resultados detallados se presentan en imágenes dentro de la model card y en el informe técnico, no como tablas de texto extraíbles.

| Comparacion | Diferencia media (escala 0-100) |
|---|---|
| Comercio electronico vs Qwen3.5-4B | +6,47 puntos |
| Capacidades generales vs Qwen3.5-4B | +0,40 puntos |

No se dispone de resultados numéricos por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 5,5 GB en disco; en memoria se requiere espacio adicional para activaciones, caché KV y el encoder de visión. Con contexto largo la caché KV crece de forma significativa.
- GPU recomendadas: se requiere una GPU con soporte de FP8 (por ejemplo, H100, H200, L40S o A100 con kernels compatibles) y un motor de serving con soporte de FP8 por bloques.
- GPU de consumo: no se documenta soporte de FP8 por bloques en GPUs consumer en la información disponible; para estas se recomienda la variante GGUF del modelo base.
- Opciones de despliegue: vLLM (>= 0.31.0 recomendado en la model card) con API compatible con OpenAI; el modelo base ofrece además formatos GPTQ y GGUF para otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WeMM-Ecom-4B-FP8 | 4,54B (denso) | 262.144 | Apache 2.0 | Especializado en e-commerce, multimodal, FP8 |
| Qwen3.5-4B | 4B (denso) | no disponible | no disponible | Referencia de comparación en la model card; el WeMM-Ecom-4B lo supera en e-commerce y capacidades generales |
| WeMM-Ecom-9B | 9B (denso) | 262.144 (familia) | Apache 2.0 | Misma familia, mayor tamaño |
| WeMM-Ecom-35B-A3B | 35B totales (MoE) | 262.144 (familia) | Apache 2.0 | Variante MoE de la familia, mayor capacidad |

No se dispone de datos de benchmarks comparativos numéricos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Es un modelo especializado en comercio electrónico: fuera de ese dominio su ventaja frente a modelos generalistas se reduce (solo +0,40 puntos en la suite general).
- Riesgo de alucinación en descripciones de producto, atributos y OCR, especialmente con imágenes de baja calidad o productos poco frecuentes.
- La cuantización FP8 puede introducir degradación adicional respecto al checkpoint BF16; la model card no cuantifica esa pérdida.
- Requiere GPU con soporte de FP8 y un motor de serving con FP8 por bloques; no es desplegable directamente en todos los entornos.
- La ventana de 262.144 tokens implica un consumo elevado de memoria para la caché KV en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio por si incluye condiciones adicionales.
- No se documenta soporte explícito de tool calling ni de agentes, lo que limita su uso en pipelines agénticos sin capas adicionales.
- Los resultados de benchmarks publicados corresponden al checkpoint BF16, no a esta variante FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-4B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-4B
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-4B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Colección de la familia WeMM-Ecom: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
