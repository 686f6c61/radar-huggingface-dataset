# tencent/WeMM-Ecom-9B-FP8

## Resumen

WeMM-Ecom-9B-FP8 es la version cuantizada en FP8 por bloques del modelo multimodal WeMM-Ecom-9B, desarrollado por WeChat Vision (Tencent). Se trata de un modelo denso de 9B parámetros orientado a la comprension de contenido multimodal en el contexto del comercio electronico de WeChat, capaz de procesar entradas de texto, imagen, multiples imagenes y video. La release FP8 mantiene las capacidades del checkpoint BF16 original pero reduce el peso del repositorio a 11,9 GB, lo que facilita su despliegue en infraestructura con GPUs compatibles con FP8.

El modelo se apoya en la arquitectura Qwen3.5 (tag `qwen3_5`) y ofrece una ventana de contexto de 262.144 tokens, lo que lo situa en la gama alta de modelos multimodales de su tamano. Incorpora modo de razonamiento hibrido (instruct y thinking), lo que permite alternar entre respuestas directas y cadenas de razonamiento extendidas segun la tarea. La familia WeMM-Ecom incluye variantes de 0,8B, 2B, 4B, 9B y 35B-A3B (MoE).

La relevancia actual del modelo radica en su especializacion vertical: segun la model card, supera a Qwen3.5-9B en 5,19 puntos y a Valley3-8B en 10,28 puntos en la media de benchmarks de comercio electronico, manteniendo a la vez capacidades generales competitivas. La licencia Apache 2.0 y la disponibilidad en BF16, FP8, GPTQ y GGUF lo hacen apto tanto para investigacion como para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5, multimodal (vision-lenguaje) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 E4M3 (bloques 128x128), GPTQ, GGUF; checkpoint base en BF16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 E4M3); tambien disponible GPTQ y GGUF en otros repositorios |

## Arquitectura y entrenamiento

WeMM-Ecom-9B es un modelo denso de 9B parametros construido sobre la arquitectura Qwen3.5, con un encoder de vision acoplado para el procesamiento de imagenes y video. La version FP8 aplica cuantizacion por bloques de 128x128 con escala por bloque en los pesos (E4M3) y cuantizacion dinamica de activaciones durante la inferencia; el encoder de vision, la cabeza de salida y determinadas proyecciones sensibles conservan su precision original. El checkpoint incluye la configuracion de cuantizacion, que vLLM detecta automaticamente.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, aunque indica que el modelo se evalua sobre 28 benchmarks de comercio electronico en ocho escenarios (atributos de producto, moderacion, OCR, retrieval, grounding, razonamiento, benchmarks publicos de e-commerce y conocimiento de producto) y 64 benchmarks generales en ocho categorias. Se menciona un informe tecnico (arXiv:2611.30662) como referencia, pero los detalles de RLHF/DPO y de la mezcla de datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes, multiples imagenes y video.
- Comprension de comercio electronico: atributos de producto, moderacion de contenido, OCR, retrieval, grounding y conocimiento de producto.
- Modo hibrido de razonamiento: modos instruct y thinking, con etiquetas think para cadenas de razonamiento extendidas.
- Comprension de documentos, graficos y tablas (document and chart understanding).
- Razonamiento STEM, comprension espacial, grounding y conteo, comprension multi-imagen.
- Seguimiento de instrucciones y tareas centradas en texto.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en marketplace: el modelo puede clasificar imagenes y textos de anuncios para detectar productos prohibidos o contenido inapropiado, apoyandose en sus benchmarks de moderacion y en la ventana de 262.144 tokens para procesar lotes grandes de publicaciones.
- Extraccion de atributos de producto: a partir de imagenes y descripciones, el modelo puede generar fichas estructuradas (color, material, talla, categoria) para alimentar catalogos de e-commerce, aprovechando sus capacidades de OCR y grounding.
- Busqueda y retrieval multimodal: generar embeddings o descripciones enriquecidas de productos para motores de busqueda visual, usando la comprension multi-imagen y el contexto largo para indexar lotes de imagenes por consulta.
- Atencion al cliente con vision: un asistente conversacional que recibe capturas o fotos del producto del cliente y responde sobre devoluciones, compatibilidad o estado del pedido, gracias al soporte multi-turno y de imagen.
- Analisis de resenas y contenido generado por usuarios: procesar imagenes y texto de resenas para extraer sentimiento, detectar fraude o resumir opiniones, con el modo thinking para casos que requieran razonamiento.
- Verificacion de anuncios y cumplimiento: comprobar que las imagenes de listados coinciden con la descripcion textual y las politicas de la plataforma, usando grounding y comprension de documentos.
- Procesamiento de video de producto: analizar videos de demostracion o unboxing para extraer caracteristicas y generar descripciones, aprovechando el soporte de entrada de video.

## Benchmarks y rendimiento

La model card incluye comparaciones agregadas, pero los resultados numericos completos se presentan en imagenes (tablas) no accesibles en el texto proporcionado. Los datos agregados disponibles son:

| Comparacion | Diferencia en media de benchmark |
|---|---|
| WeMM-Ecom-9B vs Qwen3.5-9B (e-commerce) | +5,19 puntos |
| WeMM-Ecom-9B vs Valley3-8B (e-commerce) | +10,28 puntos |
| WeMM-Ecom-9B vs Qwen3.5-9B (general) | +0,83 puntos |
| WeMM-Ecom-9B vs Valley3-8B (general) | +13,02 puntos |

No se han publicado en la informacion disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K, etc.) ni los resultados de la version FP8 frente a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 11,9 GB en disco; en inferencia se requiere ademas memoria para el encoder de vision, cache KV y activaciones. Con contexto completo de 262.144 tokens la cache KV puede ser muy exigente; se recomienda al menos 24-32 GB de VRAM para uso con contexto moderado.
- GPU recomendadas: GPUs con soporte FP8 nativo (H100, H200, L40S, Ada Lovelace en adelante). Para GPUs sin FP8 nativo se recomienda usar las variantes BF16, GPTQ o GGUF.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 4090, RTX 5090) usando la variante GPTQ o GGUF, o FP8 en Ada Lovelace con contexto reducido.
- Opciones de despliegue: vLLM (>= 0.31.0, con soporte de FP8 por bloques detectado automaticamente), llama.cpp/Ollama mediante la variante GGUF, y motores compatibles con GPTQ.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-FP8 | 9,4B denso | 262.144 | Multimodal e-commerce | Apache 2.0 | FP8, BF16, GPTQ, GGUF |
| Qwen3.5-9B | 9B (aprox.) | no disponible | Multimodal general | no disponible | no disponible |
| Valley3-8B | 8B (aprox.) | no disponible | Multimodal general | no disponible | no disponible |

Segun la model card, WeMM-Ecom-9B supera a Qwen3.5-9B y Valley3-8B tanto en benchmarks de e-commerce como en capacidades generales. No se dispone de datos de contexto, licencia ni formatos de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al estar especializado en e-commerce de WeChat, puede reflejar sesgos del dominio y de la plataforma.
- Alucinacion: riesgo inherente en tareas de generacion y en modo thinking; conviene validar salidas en produccion, especialmente en moderacion y atributos de producto.
- Contexto: aunque la ventana es de 262.144 tokens, el uso intensivo de contexto largo incrementa mucho el consumo de VRAM por la cache KV.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones de los modelos base subyacentes (Qwen3.5).
- Despliegue FP8: requiere GPU con soporte FP8 y un motor con soporte de cuantizacion por bloques; en hardware sin FP8 nativo puede degradarse el rendimiento o no ser compatible.
- Datos de benchmarks: los resultados completos estan en imagenes no verificables en el texto; los valores agregados proceden de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-9B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-9B
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-9B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- Coleccion WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-9B-FP8/blob/main/LICENSE
