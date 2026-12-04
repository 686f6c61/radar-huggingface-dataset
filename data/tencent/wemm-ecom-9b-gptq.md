# tencent/WeMM-Ecom-9B-GPTQ

## Resumen

WeMM-Ecom-9B-GPTQ es la versión cuantizada en GPTQ W4A16 del modelo multimodal WeMM-Ecom-9B, desarrollado por WeChat Vision (Tencent). Se trata de un modelo denso de aproximadamente 9.400 millones de parámetros orientado a la comprensión de contenido multimodal en el ámbito del comercio electrónico, con capacidad para procesar texto, imágenes, múltiples imágenes y vídeo. Su propósito es resolver tareas específicas de e-commerce (atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos) sin sacrificar capacidades generales de visión-lenguaje.

El modelo se apoya en la arquitectura qwen3_5 y ofrece una ventana de contexto de 262.144 tokens, lo que permite manejar conversaciones multi-turno extensas y documentos o catálogos de producto de gran tamaño. Incorpora un modo de razonamiento híbrido (instruct y thinking), lo que lo hace adecuado tanto para respuestas directas de baja latencia como para tareas que requieren cadenas de razonamiento más elaboradas.

La relevancia de esta variante GPTQ radica en que reduce los requisitos de memoria para despliegue en producción manteniendo precisión selectiva en el codificador visual, la cabeza de salida y determinadas proyecciones sensibles. Está publicada bajo licencia Apache 2.0, lo que facilita su adopción comercial, y se distribuye en formato `compressed-tensors` compatible con el backend de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (familia qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GPTQ W4A16 (4 bits pesos, 16 bits activaciones), grupos de 128 con cuantizacion simetrica; disponibles tambien BF16, FP8 y GGUF en la familia |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en formato `compressed-tensors` |

## Arquitectura y entrenamiento

WeMM-Ecom-9B-GPTQ es un modelo transformer multimodal denso de 9B parámetros construido sobre la arquitectura qwen3_5. El modelo procesa entradas de texto, imagen, multi-imagen y vídeo, y produce salidas de texto en formato conversacional (pipeline `image-text-to-text`). La variante GPTQ aplica cuantización de 4 bits en pesos con activaciones de 16 bits (W4A16), agrupando 128 valores por grupo con cuantización simétrica. El codificador visual, la cabeza de salida y determinadas proyecciones sensibles conservan su precisión original, lo que mitiga la degradación en tareas perceptivas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la presencia de etapas de RLHF o DPO. La model card indica que el modelo base BF16 fue evaluado sobre 28 benchmarks de e-commerce en ocho escenarios y 64 benchmarks generales en ocho categorías, pero no se aportan cifras concretas en el texto disponible (los resultados se presentan como imágenes en la model card original). La familia WeMM-Ecom incluye variantes de 0,8B, 2B, 4B, 9B y 35B-A3B (esta última MoE).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imagen individual, múltiples imágenes y vídeo.
- Comprensión específica de e-commerce: atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos.
- Modo de razonamiento híbrido: modo instruct (respuestas directas) y modo thinking (cadenas de razonamiento).
- Capacidades generales de visión-lenguaje: VQA general, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen y seguimiento de instrucciones.
- Soporte multilingüe limitado a chino e inglés.
- Compatibilidad con API OpenAI a través de vLLM (peticiones de texto, imagen, multi-imagen, vídeo, multi-turno y streaming).
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Catalogación automática de productos: el modelo puede extraer atributos de producto (color, material, talla, categoría) a partir de imágenes y descripciones, aprovechando su entrenamiento específico en atributos de e-commerce y su contexto de 262.144 tokens para procesar fichas extensas.
- Moderación de contenido en marketplaces: análisis de imágenes y texto de listados para detectar contenido prohibido o de riesgo, apoyándose en los benchmarks de moderación incluidos en su suite de evaluación.
- OCR y digitalización de etiquetas: extracción de texto de imágenes de producto, etiquetas y embalajes, con conservación de precisión en el codificador visual gracias a la cuantización selectiva.
- Búsqueda y recuperación multimodal: generación de representaciones o descripciones enriquecidas de productos para motores de búsqueda visual y recuperación semántica dentro de catálogos.
- Asistente de atención al cliente: conversaciones multi-turno con contexto largo para resolver dudas sobre productos, pedidos o devoluciones, con modo instruct para respuestas rápidas y modo thinking para casos complejos.
- Análisis de vídeo de producto: comprensión de vídeos demostrativos o reseñas en vídeo para extraer información sobre uso, características o defectos.
- Verificación de coherencia entre imagen y descripción: detección de discrepancias entre la foto de un producto y su ficha textual, útil en control de calidad de listados.
- Despliegue en producción con vLLM: servicio compatible con la API de OpenAI para integrar el modelo en pipelines existentes sin reentrenamiento, con la ventaja de memoria reducida de la cuantización W4A16.

## Benchmarks y rendimiento

La model card indica que WeMM-Ecom-9B (checkpoint BF16) supera a Qwen3.5-9B en 5,19 puntos y a Valley3-8B en 10,28 puntos en la media de benchmarks de e-commerce, y supera a Qwen3.5-9B en 0,83 puntos y a Valley3-8B en 13,02 puntos en la media de benchmarks generales. Sin embargo, las tablas detalladas de resultados se presentan como imágenes en la model card original y no se incluyen cifras numéricas por benchmark en la información disponible. No se han publicado resultados numéricos desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en el texto accesible.

| Comparación | Diferencia en media de e-commerce | Diferencia en media general |
|---|---|---|
| WeMM-Ecom-9B vs Qwen3.5-9B | +5,19 puntos | +0,83 puntos |
| WeMM-Ecom-9B vs Valley3-8B | +10,28 puntos | +13,02 puntos |

Nota: estos datos corresponden al checkpoint BF16, no al GPTQ; la model card no proporciona métricas específicas de la degradación por cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,6 GB en disco en formato GPTQ W4A16; en ejecución se requiere adicionalmente memoria para el codificador visual en mayor precisión, la caché KV y las activaciones. Una estimación conservadora sitúa el mínimo en torno a 12-16 GB de VRAM para contextos moderados, aunque no se dispone de cifras oficiales.
- GPU recomendadas: para servicio en producción con vLLM, GPU de datacenter como A100 (40/80 GB) o H100; para despliegue en una sola GPU consumer, tarjetas con 24 GB o más (RTX 4090, RTX 3090) podrían ser suficientes para contextos moderados.
- Cabe en GPU consumer: probablemente sí en RTX 4090/3090 (24 GB) para contextos moderados; el contexto completo de 262.144 tokens requeriría mucha más memoria para la caché KV y no cabría en una sola GPU consumer.
- Opciones de despliegue: vLLM (recomendado, con backend `compressed-tensors`, versión >= 0.31.0), API compatible con OpenAI; la familia ofrece también GGUF para llama.cpp/Ollama, aunque esta variante concreta es GPTQ.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-GPTQ | 9,4B (denso) | 262.144 | Apache 2.0 | GPTQ, BF16, FP8, GGUF | Especializado en e-commerce, multimodal, modo thinking |
| Qwen3.5-9B | ~9B (denso) | no disponible | no disponible | no disponible | Referencia de comparación en la model card; superado por WeMM-Ecom-9B en e-commerce y ligeramente en general |
| Valley3-8B | ~8B (denso) | no disponible | no disponible | no disponible | Referencia de comparación; superado por WeMM-Ecom-9B en ambas medias |

No se dispone de datos suficientes sobre contexto, licencia y formatos de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado para e-commerce de WeChat, puede reflejar sesgos del dominio y de la plataforma.
- Alucinación: como todo modelo generativo, puede producir descripciones o atributos incorrectos; en tareas de catálogo conviene validar contra fuentes estructuradas.
- Cuantización: la variante GPTQ W4A16 puede degradar ligeramente la precisión respecto al BF16, especialmente en tareas perceptivas finas; la model card no cuantifica esta degradación.
- Contexto: aunque la ventana es de 262.144 tokens, el rendimiento efectivo en contextos muy largos no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones de los datos de entrenamiento no especificadas.
- Producción: requiere vLLM >= 0.31.0 con backend `compressed-tensors`; no se documentan latencias ni throughput para dimensionar infraestructura.
- Tool calling: no se confirma soporte explícito, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-9B-GPTQ
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-9B
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-9B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- Colección de la familia: https://huggingface.co/collections/tencent/wemm-ecom
- Modelo 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Modelo 2B: https://huggingface.co/tencent/WeMM-Ecom-2B
- Modelo 4B: https://huggingface.co/tencent/WeMM-Ecom-4B
- Modelo 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Documentación de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
